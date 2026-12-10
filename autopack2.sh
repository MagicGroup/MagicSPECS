#!/bin/bash -x
# 返回值说明：
# 1 = 无法准备源码（下载失败等）
# 2 = spec 格式错误
# 3 = 打包过程出错
# 4 = 安装过程出错
# 5 = 使用方法错误
# 6 = 需要的命令没有安装
# 7 = 没有 dnf
# 8 = spec 名或目录名有问题
# 9 = 不支持的架构
# 10 = 没有中文翻译
# 11 = 没有清理语句
# 12 = 自动更新出错
# 13 = 跳过编译

set -euo pipefail  # 严格模式：未定义变量、命令失败、管道失败都退出

# ---------- 常量 ----------
readonly VERSION="2.0 (Optimized 2025)"                          # 脚本版本号
readonly DEFAULT_TOPDIR=$(rpm --eval "%{_topdir}")               # 默认 rpmbuild 顶层目录
readonly DEFAULT_PACKAGER="Magic Group <magicgroup@linuxfans.org>" # 默认打包者
readonly DEFAULT_ARCH=$(uname -m)                                # 默认架构
readonly DEFAULT_DOWNCOMMAND="wget"                              # 默认下载命令
readonly MAGIC_SERVER="https://apt.linuxfans.org/magic/5.0/sources" # 源码镜像地址

# ---------- 默认配置 ----------
DEBUG=0            # 调试模式开关
LOG=1              # 日志开关
AUTOBUMP=0         # 自动 bump release 开关
AUTOUPDATE=1       # 自动更新开关
INSTALLRPMS=0      # 构建后安装 RPM 开关
FORCEINSTALLRPMS=0 # 强制安装开关
CHECK=0            # 是否运行 rpmbuild 的 check
NODEPS=0           # 是否忽略依赖
HAVECNUTF8=0       # 是否要求中文 Summary
HAVECLEAN=0        # 是否要求清理语句
BUMP_COMMENT=""    # bump 时的注释

# ---------- 解析参数 ----------
PKGNAME="$1"       # 第一个参数是包名
shift              # 移除第一个参数
while [[ $# -gt 0 ]]; do
    case "$1" in
        --debug) DEBUG=1; shift ;;                             # 开启调试
        --bump-comment) BUMP_COMMENT="$2"; AUTOBUMP=1; shift 2 ;; # 设置 bump 注释并开启 bump
        --no-update) AUTOUPDATE=0; shift ;;                    # 关闭自动更新
        --install) INSTALLRPMS=1; shift ;;                     # 构建后安装
        --force-install) FORCEINSTALLRPMS=1; shift ;;          # 强制安装
        --nocheck) CHECK=0; shift ;;                           # 跳过 check
        --nodeps) NODEPS=1; shift ;;                           # 忽略依赖
        -h|--help)                                             # 帮助
            echo "用法: $0 包名 [--debug] [--bump-comment \"注释\"] [--no-update] [--install] [--force-install] [--nocheck] [--nodeps]"
            echo "  构建RPM包，支持自动下载/更新/安装。"
            exit 0
            ;;
        *) echo "未知选项: $1"; exit 5 ;;                      # 未知选项
    esac
done

if [[ -z "$PKGNAME" ]]; then                               # 包名为空则报错
    echo "错误: 未指定包名"
    exit 5
fi

# ---------- 加载配置 ----------
[[ -f ~/.magicspec ]] && . ~/.magicspec                     # 用户级配置
[[ -f ./packspec ]] && . ./packspec                         # 包级配置
[[ -f ~/.magicspecrc ]] && . ~/.magicspecrc                 # 用户级 rc 配置

export PACKAGER="${PACKAGER:-$DEFAULT_PACKAGER}"            # 导出打包者
export RPM_PACKAGER="$PACKAGER"                             # rpmbuild 用的打包者变量

# ---------- 工具配置 ----------
ARCH="${ARCH:-$DEFAULT_ARCH}"                               # 架构，默认 uname -m
if [[ "$ARCH" == "mips64" ]]; then ARCH="mips64el"; fi      # mips64 特殊处理

case "${DOWNCOMMAND:-$DEFAULT_DOWNCOMMAND}" in              # 根据下载命令设置 DOWN 变量
    wget) DOWN="wget --ca-certificate=/etc/ssl/certs/ca-bundle.crt -c -P" ;; # wget 带证书
    aria2c) DOWN="aria2c --check-certificate=true -c -x5 -s5 -d" ;;         # aria2c
    lftp) DOWN="lftp -c pget -O" ;;                                        # lftp
    *) echo "不支持的下载命令: $DOWNCOMMAND"; exit 6 ;;                     # 不支持
esac

NOCHECK="${CHECK:-1}" && [[ "$NOCHECK" == 1 ]] || NOCHECK="--nocheck"  # 根据 CHECK 设置 rpmbuild 参数
BUILDDEPS="${NODEPS:-0}" && [[ "$BUILDDEPS" == 1 ]] && BUILDDEPS="--nodeps" || BUILDDEPS="" # 根据 NODEPS 设置

# ---------- 日志 ----------
LOGFILE="/dev/null"                                         # 默认日志到 /dev/null
[[ "$LOG" == 1 ]] && LOGFILE=$(mktemp -t "${PKGNAME}_build.XXXXXX.log") && echo "日志: $LOGFILE" # 开启日志则创建临时文件

debug_echo() { [[ "$DEBUG" == 1 ]] && echo "[DEBUG] $*" >&2; } # 调试输出
debug_run() { if [[ "$DEBUG" == 1 ]]; then "$@"; else "$@" 2>&1 | tee -a "$LOGFILE"; fi; } # 运行命令并记录日志

# ---------- 清理 ----------
cleanup() {
    popd >/dev/null 2>&1 || true                            # 恢复目录（可能没有 pushd，忽略错误）
    [[ "$LOG" == 1 && -f "$LOGFILE" ]] && rm -f "$LOGFILE"  # 删除临时日志
}
trap cleanup EXIT INT TERM                                  # 退出/中断时清理

# ---------- 进入脚本所在目录 ----------
pushd "$(dirname "$0")" >/dev/null || exit 1                # 切换到脚本所在目录

# ---------- 检查命令 ----------
checkcommand() {
    if ! command -v dnf >/dev/null 2>&1; then               # 检查 dnf 是否存在
        echo "错误: 需要dnf命令 (退出7)"
        return 7
    fi
    if ! command -v sudo >/dev/null 2>&1; then              # 检查 sudo
        echo "警告: 无sudo, 安装依赖将失败"
    fi
    local cmds=(rpm rpmbuild rpmspec spectool rpmdev-bumpspec) # 需要的命令列表
    cmds+=("${DOWNCOMMAND:-$DEFAULT_DOWNCOMMAND}")             # 加入下载命令
    for cmd in "${cmds[@]}"; do                             # 逐个检查
        if ! command -v "$cmd" >/dev/null 2>&1; then        # 命令不存在
            echo "安装 $cmd..."
            local pkg
            pkg=$(dnf provides "*/$cmd" 2>/dev/null | head -1 | awk '{print $1}') || { echo "无法找到$cmd包 (退出6)"; return 6; } # 查找提供该命令的包
            debug_run sudo dnf install -y "$pkg" || { echo "安装$cmd失败 (退出6)"; return 6; } # 安装
        fi
    done
    return 0
}

# ---------- 检查 spec ----------
checkspec() {
    local DIR="SPECS.${PKGNAME:0:1}/$PKGNAME"                           # 匹配 SPECS.x/包名
    DIR=$(ls -d $DIR 2>/dev/null | head -1) || { echo "目录$PKGNAME不存在 (退出8)"; return 8; } # 找目录
    local specs=($(ls "$DIR"/*.spec 2>/dev/null)) || { echo "无.spec文件 (退出8)"; return 8; }    # 找 spec 文件
    if [[ ${#specs[@]} -gt 1 ]]; then echo "多spec文件 (退出8)"; return 8; fi                      # 多个 spec 报错
    local SPECNAME="${specs[0]}"                            # 取第一个 spec
    local NAME=$(basename "$SPECNAME")                      # spec 文件名

    if [[ "$NAME" != "${PKGNAME}.spec" ]]; then echo "spec名不匹配 (退出8)"; return 8; fi         # 名字必须匹配

    [[ -f "$DIR/ignorespeccheck" ]] || debug_run rpmspec -P "$SPECNAME" || { echo "spec格式错误 (退出2)"; return 2; } # 语法检查

    if ! rpmspec -P "$SPECNAME" | grep -q "Summary(zh_CN.UTF-8)"; then # 检查中文 Summary
        [[ "$HAVECNUTF8" == 1 ]] && { echo "缺少中文Summary (退出10)"; return 10; }
        debug_echo "无中文Summary"
    fi
    if ! rpmspec -P "$SPECNAME" | grep -q "magic_rpm_clean.sh"; then   # 检查清理语句
        [[ "$HAVECLEAN" == 1 ]] && { echo "缺少清理语句 (退出11)"; return 11; }
        debug_echo "无清理语句"
    fi
    return 0                                                # 成功（不再 echo SPECNAME）
}

# ---------- 准备目录 ----------
preparefiles() {

    local DIR="SPECS.${PKGNAME:0:1}/$PKGNAME"                           # 包目录
    DIR=$(ls -d $DIR 2>/dev/null | head -1) || return 1   # 找目录
    for d in SOURCES RPMS SRPMS BUILD BUILDROOT; do         # 创建 rpmbuild 子目录
        mkdir -p "${TOPDIR:-$DEFAULT_TOPDIR}/$d"
    done
    cp -f "$DIR"/* "${TOPDIR:-$DEFAULT_TOPDIR}/SOURCES/" || return 1 # 复制 spec 和补丁到 SOURCES
    return 0
}

# ---------- 下载源码/补丁 ----------
download_files() {
    local type="$1"                                         # source 或 patch
    local flag="-S"                                         # spectool 参数
    [[ "$type" == "patch" ]] && flag="-P"                   # patch 用 -P
    local DIR="SPECS.${PKGNAME:0:1}/$PKGNAME"                           # 包目录
    DIR=$(ls -d $DIR 2>/dev/null | head -1)               # 找目录
    local SPECNAME=$(ls "$DIR"/*.spec)                      # spec 文件
    local list=($(spectool "$flag" "$SPECNAME" | grep -i "^$type[0-9]*:" | awk '{print $2}')) || return 1 # 提取 URL 列表（不区分大小写）

    local SDIR="SOURCES.$(dirname "$DIR" | cut -f2 -d.)"    # 服务器上的子目录名
    for url in "${list[@]}"; do                             # 逐个下载
        local file="${url##*/}"                             # 文件名
        local localfile="${TOPDIR:-$DEFAULT_TOPDIR}/SOURCES/$file" # 本地路径
        if [[ ! -f "$localfile" ]]; then                    # 本地不存在才下载
            if ! debug_run $DOWN "$localfile" "$MAGIC_SERVER/$SDIR/$PKGNAME/$file"; then # 优先镜像
                [[ "$url" =~ ^(http|ftp) ]] || { echo "无效URL: $url (退出1)"; return 1; } # 检查原始 URL
                if ! debug_run $DOWN "$localfile" "$url"; then # 回退原始 URL
                    echo "下载失败: $file (退出1)"
                    return 1
                fi
            fi
            local cksum_line=$(grep "^%checksum sha256 $file" "$SPECNAME") # 查找校验和
            if [[ -n "$cksum_line" ]]; then                 # 有校验和则校验
                local expected="${cksum_line#*sha256 $file }"
                if ! echo "$expected $localfile" | sha256sum -c >/dev/null 2>&1; then
                    echo "校验失败: $file (退出1)"
                    rm -f "$localfile"
                    return 1
                fi
            fi
        fi
    done
    return 0
}

# ---------- VCS 源码下载 ----------
downvcssources() {
    [[ "$AUTOUPDATE" == 0 ]] && return 0                    # 关闭自动更新则跳过
    local DIR="SPECS.${PKGNAME:0:1}/$PKGNAME"                           # 包目录
    DIR=$(ls -d $DIR 2>/dev/null | head -1)               # 找目录
    local SPECNAME=$(ls "$DIR"/*.spec)                      # spec 文件
    local vcsdate=$(grep "^%define vcsdate" "$SPECNAME" | cut -d ' ' -f3) # 提取 vcsdate
    local today=$(date +%Y%m%d)                             # 今天
    if [[ "$vcsdate" != "$today" ]]; then                   # 日期不同则更新
        sed -i "s|^%define vcsdate.*|%define vcsdate $today|" "$SPECNAME" # 更新日期
        debug_run rpmdev-bumpspec -c "更新VCS到$today" "$SPECNAME"        # bump
        cp -f $SPECNAME "${TOPDIR:-$DEFAULT_TOPDIR}/SOURCES/"           # 复制 spec
    fi

    local vcs_type=""                                       # VCS 类型
    if grep -q "^%define git 1" "$SPECNAME"; then vcs_type="git"       # git
    elif grep -q "^%define cvs 1" "$SPECNAME"; then vcs_type="cvs"     # cvs
    elif grep -q "^%define svn 1" "$SPECNAME"; then vcs_type="svn"     # svn
    elif grep -q "^%define hg 1" "$SPECNAME"; then vcs_type="hg"       # hg
    fi
    [[ -n "$vcs_type" ]] || return 0                        # 没有 VCS 则跳过

    echo "下载${vcs_type}源码..."                            # 注意变量名小写
    pushd "${TOPDIR:-$DEFAULT_TOPDIR}/SOURCES/" >/dev/null  # 进入 SOURCES
    local script="make_${PKGNAME}_${vcs_type}_package.sh"   # 下载脚本名
    [[ -f "$script" ]] || { echo "无脚本: $script (退出1)"; popd >/dev/null; return 1; } # 脚本不存在
    debug_run ./"$script" "$today" || { echo "VCS下载失败 (退出1)"; popd >/dev/null; return 1; } # 执行
    popd >/dev/null                                         # 返回
    return 0
}

# ---------- 安装构建依赖 ----------
installbuildrequires() {
    [[ "$NODEPS" == 1 ]] && return 0                        # 忽略依赖则跳过
    local DIR="SPECS.${PKGNAME:0:1}/$PKGNAME"                           # 包目录
    DIR=$(ls -d $DIR 2>/dev/null | head -1)               # 找目录
    local SPECNAME=$(ls "$DIR"/*.spec)                      # spec 文件
    local reqs=($(rpmspec -q --buildrequires "$SPECNAME" | cut -d ' ' -f1 | sort -u)) # 提取构建依赖
    for req in "${reqs[@]}"; do                             # 逐个检查
        if ! rpm -q --whatprovides "$req" >/dev/null 2>&1; then # 未安装
            echo "安装依赖: $req"
            debug_run sudo dnf install -y "$req" || return 1 # 安装（去掉 magic repo 限制）
        fi
    done
    return 0
}

# ---------- 构建 ----------
build() {
    local DIR="SPECS.${PKGNAME:0:1}/$PKGNAME"                           # 包目录
    DIR=$(ls -d $DIR 2>/dev/null | head -1)               # 找目录
    local SPECNAME=$(ls "$DIR"/*.spec)                      # spec 文件
    local NAME=$(basename "$SPECNAME")                      # spec 文件名
    echo "构建 $PKGNAME..."
    debug_run rpmbuild -ba --clean --rmsource --rmspec $BUILDDEPS $NOCHECK "${TOPDIR:-$DEFAULT_TOPDIR}/SOURCES/$NAME" || { echo "构建失败, 检查$LOGFILE (退出3)"; return 3; } # 构建
    rm -f "$DIR"/*fail "$DIR"/hasupdate                     # 清理标记
    return 0
}

# ---------- 安装 RPM ----------
installrpms() {
    local DIR="SPECS.${PKGNAME:0:1}/$PKGNAME"                           # 包目录
    DIR=$(ls -d $DIR 2>/dev/null | head -1)               # 找目录
    local SPECNAME=$(ls "$DIR"/*.spec)                      # spec 文件
    pushd "${TOPDIR:-$DEFAULT_TOPDIR}/RPMS/$ARCH/" >/dev/null # 进入 RPMS 目录
    [[ -d ../noarch ]] && mv ../noarch/*.rpm . 2>/dev/null || true # 合并 noarch
    [[ ! -d debuginfo ]] & mkdir debuginfo                 # 创建 debuginfo 目录
    mv *debuginfo*.rpm debuginfo/ 2>/dev/null || true       # 移走 debuginfo
    local cmd="dnf install -y"                              # 默认安装命令
    [[ "$FORCEINSTALLRPMS" == 1 ]] && cmd="rpm -Uvh --nodeps --force" # 强制安装
    debug_run sudo $cmd $(rpmspec -q --rpms "$SPECNAME") || { echo "安装失败 (退出4)"; popd >/dev/null; return 4; } # 安装
    popd >/dev/null
    return 0
}

# ---------- 自动更新 spec ----------
autoupdate() {
    local DIR="SPECS.${PKGNAME:0:1}/$PKGNAME"                           # 包目录
    DIR=$(ls -d $DIR 2>/dev/null | head -1)               # 找目录
    [[ -f "$DIR/getnewver" && -f autoupdate.sh ]] || return 0 # 没有更新脚本则跳过
    ./autoupdate.sh "$PKGNAME" || { echo "更新失败 (退出12)"; return 12; } # 执行更新
    [[ -f "$DIR/hasupdate" ]] && cp -f $(ls "$DIR"/*.spec) "${TOPDIR:-$DEFAULT_TOPDIR}/SOURCES/" || return 12 # 有更新则复制 spec
    return 0
}

# ---------- 自动 bump ----------
autobumpspec() {
    local DIR="SPECS.${PKGNAME:0:1}/$PKGNAME"                           # 包目录
    DIR=$(ls -d $DIR 2>/dev/null | head -1)               # 找目录
    local SPECNAME=$(ls "$DIR"/*.spec)                      # spec 文件
    local comment="${BUMP_COMMENT:-为 Magic 3.0 重建}"       # bump 注释
    debug_run rpmdev-bumpspec -c "$comment" "$SPECNAME" || return 12 # bump
    cp -f "$SPECNAME" "${TOPDIR:-$DEFAULT_TOPDIR}/SOURCES/" || return 12 # 复制 spec
    return 0
}

# ---------- 主流程 ----------
main() {
    local DIR="SPECS.${PKGNAME:0:1}/$PKGNAME"                           # 包目录
    [[ $(ls -d $DIR 2>/dev/null | wc -l) -ne 1 ]] && { echo "$PKGNAME目录不存在 (退出1)"; return 1; } # 目录必须唯一存在
    DIR=$(ls -d $DIR | head -1)                           # 取目录
    [[ -f "$DIR/ignore" ]] && { echo "$PKGNAME已忽略 (退出13)"; return 13; } # 忽略标记
    if [[ -f "$DIR/ignorearch" ]]; then                     # 架构忽略标记
        if grep -q "^$ARCH$" "$DIR/ignorearch"; then { echo "架构不支持: $ARCH (退出9)"; return 9; } fi
    fi

    checkcommand || return $?                               # 检查命令

    preparefiles || return 1                                # 准备目录
    checkspec || return $?                                  # 检查 spec

    local SPECNAME=$(ls "$DIR"/*.spec)                      # 获取 spec 文件名（不再从 checkspec 输出获取）

    if [[ "$AUTOUPDATE" == 1 ]]; then                       # 自动更新
        autoupdate || { echo "更新警告, 继续..."; }          # 非致命
        if [[ `grep -q vcsdate $SPECNAME` ]]; then
	    downvcssources || return 1                          # VCS 下载
	fi
    fi
    if [[ "$AUTOBUMP" == 1 ]]; then                         # 自动 bump
        if ! ls "$DIR"/*fail "$DIR"/hasupdate 2>/dev/null | grep -q .; then # 没有失败标记
            autobumpspec || return $?
        else
            echo "有失败标记, 跳过bump"
        fi
    fi

    download_files "source" || return 1                     # 下载源码
    download_files "patch" || return 1                      # 下载补丁
    installbuildrequires || return 1                        # 安装依赖
    build || return $?                                      # 构建
    if [[ "$INSTALLRPMS" == 1 ]]; then                      # 安装
        installrpms || return $?
    fi

    echo "构建成功! RPM在 ${TOPDIR:-$DEFAULT_TOPDIR}/RPMS/"
    return 0
}

# ---------- 运行 ----------
TOPDIR="${TOPDIR:-$DEFAULT_TOPDIR}"                         # 设置 TOPDIR
main; exit $?                                               # 执行主流程并退出
