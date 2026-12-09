#!/bin/bash -x 
# 返回值 
# 1 = 无法准备源码，即不能下载源码或其它问题
# 2 = spec 格式错误
# 3 = 打包过程出错
# 4 = 安装过程出错
# 5 = 使用方法错误
# 6 = 需要的命令没有安装
# 7 = 没有 dnf
# 8 = spec名 或 目录名有问题
# 9 = 不支持的架构
#10 = 没有中文翻译
#11 = 没有清理语句
#12 = 自动更新出错
#13 = 跳过编译
# 用法: $0 [包名] [--debug] [--bump-comment "注释"] [--no-update] [--install] [--force-install] [--nocheck] [--nodeps]

set -euo pipefail  # 严格模式: 未定义变量/错误/管道失败退出

# 常量
readonly VERSION="2.0 (Optimized 2025)"
readonly DEFAULT_TOPDIR=$(rpm --eval "%{_topdir}")
readonly DEFAULT_PACKAGER="Magic Group <magicgroup@linuxfans.org>"
readonly DEFAULT_ARCH=$(uname -m)
readonly DEFAULT_DOWNCOMMAND="wget"
readonly MAGIC_SERVER="https://apt.linuxfans.org/magic/5.0/sources"  # HTTPS升级

# 默认配置
DEBUG=0
LOG=1
AUTOBUMP=0
AUTOUPDATE=1
INSTALLRPMS=0
FORCEINSTALLRPMS=0
CHECK=1
NODEPS=0
HAVECNUTF8=0
HAVECLEAN=0
BUMP_COMMENT=""

# 解析参数
PKGNAME="$1"
shift
while [[ $# -gt 0 ]]; do
    case "$1" in
        --debug) DEBUG=1; shift ;;
        --bump-comment) BUMP_COMMENT="$2"; AUTOBUMP=1; shift 2 ;;
        --no-update) AUTOUPDATE=0; shift ;;
        --install) INSTALLRPMS=1; shift ;;
        --force-install) FORCEINSTALLRPMS=1; shift ;;
        --nocheck) CHECK=0; shift ;;
        --nodeps) NODEPS=1; shift ;;
        -h|--help)
            echo "用法: $0 包名 [--debug] [--bump-comment \"注释\"] [--no-update] [--install] [--force-install] [--nocheck] [--nodeps]"
            echo "  构建RPM包，支持自动下载/更新/安装。"
            exit 0
            ;;
        *) echo "未知选项: $1"; exit 5 ;;
    esac
done

if [[ -z "$PKGNAME" ]]; then
    echo "错误: 未指定包名"
    exit 5
fi

# 加载配置 (优先级: 用户 > 包 > 默认)
[[ -f ~/.magicspec ]] && . ~/.magicspec
[[ -f ./packspec ]] && . ./packspec
[[ -f ~/.magicspecrc ]] && . ~/.magicspecrc

# 导出环境
export PACKAGER="${PACKAGER:-$DEFAULT_PACKAGER}"
export RPM_PACKAGER="$PACKAGER"

# 工具配置
ARCH="${ARCH:-$DEFAULT_ARCH}"
if [[ "$ARCH" == "mips64" ]]; then ARCH="mips64el"; fi

case "${DOWNCOMMAND:-$DEFAULT_DOWNCOMMAND}" in
    wget) DOWN="wget --ca-certificate=/etc/ssl/certs/ca-bundle.crt -c -P" ;;  # 安全证书
    aria2c) DOWN="aria2c --check-certificate=true -c -x5 -s5 -d" ;;
    lftp) DOWN="lftp -c pget -O" ;;
    *) echo "不支持的下载命令: $DOWNCOMMAND"; exit 6 ;;
esac

NOCHECK="${CHECK:-1}" && [[ "$NOCHECK" == 1 ]] || NOCHECK="--nocheck"
BUILDDEPS="${NODEPS:-0}" && [[ "$BUILDDEPS" == 1 ]] && BUILDDEPS="--nodeps" || BUILDDEPS=""

# 日志 (mktemp安全)
LOGFILE="/dev/null"
[[ "$LOG" == 1 ]] && LOGFILE=$(mktemp -t "${PKGNAME}_build.XXXXXX.log") && echo "日志: $LOGFILE"

debug_echo() { [[ "$DEBUG" == 1 ]] && echo "[DEBUG] $*" >&2; }
debug_run() { if [[ "$DEBUG" == 1 ]]; then "$@"; else "$@" 2>&1 | tee -a "$LOGFILE"; fi; }

# Trap清理
cleanup() {
    popd >/dev/null 2>&1 || true
    [[ "$LOG" == 1 && -f "$LOGFILE" ]] && rm -f "$LOGFILE"
}
trap cleanup EXIT INT TERM

# 进入脚本目录
pushd "$(dirname "$0")" >/dev/null || exit 1

# 检查命令 (修复逻辑: 先dnf, 再sudo, 再命令)
checkcommand() {
    if ! command -v yum >/dev/null 2>&1; then
        echo "错误: 需要dnf命令 (退出7)"
        return 7
    fi
    if ! command -v sudo >/dev/null 2>&1; then
        echo "警告: 无sudo, 安装依赖将失败"
    fi
    local cmds=(rpm rpmbuild rpmspec spectool rpmdev-bumpspec)
    cmds+=("$DOWNCOMMAND")
    for cmd in "${cmds[@]}"; do
        if ! command -v "$cmd" >/dev/null 2>&1; then
            echo "安装 $cmd..."
            local pkg
            pkg=$(dnf provides "*/$cmd" 2>/dev/null | head -1 | awk '{print $1}') || { echo "无法找到$cmd包 (退出6)"; return 6; }
            debug_run sudo dnf install -y "$pkg" || { echo "安装$cmd失败 (退出6)"; return 6; }
        fi
    done
    return 0
}

# 检查spec (缓存SPECNAME, 修复grep)
checkspec() {
    local DIR="SPECS.?*/$PKGNAME"  # 更精确匹配
    DIR=$(ls -d "$DIR" 2>/dev/null | head -1) || { echo "目录$PKGNAME不存在 (退出8)"; return 8; }
    local specs=($(ls "$DIR"/*.spec 2>/dev/null)) || { echo "无.spec文件 (退出8)"; return 8; }
    if [[ ${#specs[@]} -gt 1 ]]; then echo "多spec文件 (退出8)"; return 8; fi
    local SPECNAME="${specs[0]}"
    local NAME=$(basename "$SPECNAME")

    if [[ "$NAME" != "${PKGNAME}.spec" ]]; then echo "spec名不匹配 (退出8)"; return 8; fi

    [[ -f "$DIR/ignorespeccheck" ]] || debug_run rpmspec -P "$SPECNAME" || { echo "spec格式错误 (退出2)"; return 2; }

    if ! rpmspec -P "$SPECNAME" | grep -q "Summary(zh_CN.UTF-8)"; then
        [[ "$HAVECNUTF8" == 1 ]] && { echo "缺少中文Summary (退出10)"; return 10; }
        debug_echo "无中文Summary"
    fi
    if ! rpmspec -P "$SPECNAME" | grep -q "magic_rpm_clean.sh"; then
        [[ "$HAVECLEAN" == 1 ]] && { echo "缺少清理语句 (退出11)"; return 11; }
        debug_echo "无清理语句"
    fi
    echo "$SPECNAME"  # 返回SPECNAME for 缓存
    return 0
}

# 准备目录
preparefiles() {
    local DIR="SPECS.?*/$PKGNAME"
    DIR=$(ls -d "$DIR" 2>/dev/null | head -1) || return 1
    for d in SOURCES RPMS SRPMS BUILD BUILDROOT; do
        mkdir -p "${TOPDIR:-$DEFAULT_TOPDIR}/$d"
    done
    cp -f "$DIR"/* "${TOPDIR:-$DEFAULT_TOPDIR}/SOURCES/" || return 1
    return 0
}

# 提取并下载文件 (通用, 支持source/patch, 添加校验)
download_files() {
    local type="$1"  # source or patch
    local flag="-S"  # -S for source, -P for patch
    [[ "$type" == "patch" ]] && flag="-P"
    local DIR="SPECS.?*/$PKGNAME"
    DIR=$(ls -d "$DIR" 2>/dev/null | head -1)
    local SPECNAME=$(ls "$DIR"/*.spec)
    local list=($(spectool "$flag" "$SPECNAME" | grep "^$type[0-9]*:" | awk '{print $2}')) || return 1

    local SDIR="SOURCES.$(dirname "$DIR" | cut -f2 -d.)"
    for url in "${list[@]}"; do
        local file="${url##*/}"
        local localfile="${TOPDIR:-$DEFAULT_TOPDIR}/SOURCES/$file"
        if [[ ! -f "$localfile" ]]; then
            # 优先Magic服务器
            if ! debug_run $DOWN "$localfile" "$MAGIC_SERVER/$SDIR/$PKGNAME/$file"; then
                # fallback官方URL
                [[ "$url" =~ ^(http|ftp) ]] || { echo "无效URL: $url (退出1)"; return 1; }
                if ! debug_run $DOWN "$localfile" "$url"; then
                    echo "下载失败: $file (退出1)"
                    return 1
                fi
            fi
            # 校验 (假设spec有 %checksum sha256 file sum)
            local cksum_line=$(grep "^%checksum sha256 $file" "$SPECNAME")
            if [[ -n "$cksum_line" ]]; then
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

# VCS下载 (用case简化)
downvcssources() {
    [[ "$AUTOUPDATE" == 0 ]] && return 0
    local DIR="SPECS.?*/$PKGNAME"
    DIR=$(ls -d "$DIR" 2>/dev/null | head -1)
    local SPECNAME=$(ls "$DIR"/*.spec)
    local vcsdate=$(grep "^%define vcsdate" "$SPECNAME" | cut -d ' ' -f3)
    local today=$(date +%Y%m%d)
    if [[ "$vcsdate" != "$today" ]]; then
        sed -i "s|^%define vcsdate.*|%define vcsdate $today|" "$SPECNAME"
        debug_run rpmdev-bumpspec -c "更新VCS到$today" "$SPECNAME"
        cp -f "$SPECNAME" "${TOPDIR:-$DEFAULT_TOPDIR}/SOURCES/"
    fi

    local vcs_type=""
    if grep -q "^%define git 1" "$SPECNAME"; then vcs_type="git"
    elif grep -q "^%define cvs 1" "$SPECNAME"; then vcs_type="cvs"
    elif grep -q "^%define svn 1" "$SPECNAME"; then vcs_type="svn"
    elif grep -q "^%define hg 1" "$SPECNAME"; then vcs_type="hg"  # 修复hgm
    fi
    [[ -n "$vcs_type" ]] || return 0

    echo "下载$VCS_TYPE源码..."
    pushd "${TOPDIR:-$DEFAULT_TOPDIR}/SOURCES/" >/dev/null
    local script="make_${PKGNAME}_${vcs_type}_package.sh"
    [[ -f "$script" ]] || { echo "无脚本: $script (退出1)"; popd >/dev/null; return 1; }
    debug_run ./"$script" "$today" || { echo "VCS下载失败 (退出1)"; popd >/dev/null; return 1; }
    popd >/dev/null
    return 0
}

# 安装依赖 (改进版本检查)
installbuildrequires() {
    [[ "$NODEPS" == 1 ]] && return 0
    local DIR="SPECS.?*/$PKGNAME"
    DIR=$(ls -d "$DIR" 2>/dev/null | head -1)
    local SPECNAME=$(ls "$DIR"/*.spec)
    local reqs=($(rpmspec -q --buildrequires "$SPECNAME" | cut -d ' ' -f1 | sort -u))
    for req in "${reqs[@]}"; do
        if ! rpm -q --whatprovides "$req" >/dev/null 2>&1; then  # 更好检查
            echo "安装依赖: $req"
            debug_run sudo dnf install -y --disablerepo="*" --enablerepo=magic "$req" || return 1
        fi
    done
    return 0
}

# 构建
build() {
    local DIR="SPECS.?*/$PKGNAME"
    DIR=$(ls -d "$DIR" 2>/dev/null | head -1)
    local SPECNAME=$(ls "$DIR"/*.spec)
    local NAME=$(basename "$SPECNAME")
    echo "构建 $PKGNAME..."
    debug_run rpmbuild -ba --clean --rmsource --rmspec $BUILDDEPS $NOCHECK "${TOPDIR:-$DEFAULT_TOPDIR}/SOURCES/$NAME" || { echo "构建失败, 检查$LOGFILE (退出3)"; return 3; }
    # 清理标记
    rm -f "$DIR"/*fail "$DIR"/hasupdate
    return 0
}

# 安装RPM
installrpms() {
    local DIR="SPECS.?*/$PKGNAME"
    DIR=$(ls -d "$DIR" 2>/dev/null | head -1)
    local SPECNAME=$(ls "$DIR"/*.spec)
    pushd "${TOPDIR:-$DEFAULT_TOPDIR}/RPMS/$ARCH/" >/dev/null
    [[ -d ../noarch ]] && mv ../noarch/*.rpm . 2>/dev/null || true
    [[ ! -d debuginfo ]] && mkdir debuginfo
    mv *debuginfo*.rpm debuginfo/ 2>/dev/null || true
    local cmd="dnf install -y"
    [[ "$FORCEINSTALLRPMS" == 1 ]] && cmd="rpm -Uvh --nodeps --force"
    debug_run sudo $cmd $(rpmspec -q --rpms "$SPECNAME") || { echo "安装失败 (退出4)"; popd >/dev/null; return 4; }
    popd >/dev/null
    return 0
}

# 自动更新spec (简化)
autoupdate() {
    local DIR="SPECS.?*/$PKGNAME"
    DIR=$(ls -d "$DIR" 2>/dev/null | head -1)
    [[ -f "$DIR/getnewver" && -f autoupdate.sh ]] || return 0  # 无脚本则跳过
    ./autoupdate.sh "$PKGNAME" || { echo "更新失败 (退出12)"; return 12; }
    # 如果hasupdate, 复制spec
    [[ -f "$DIR/hasupdate" ]] && cp -f $(ls "$DIR"/*.spec) "${TOPDIR:-$DEFAULT_TOPDIR}/SOURCES/" || return 12
    return 0
}

# Bump release (简化)
autobumpspec() {
    local DIR="SPECS.?*/$PKGNAME"
    DIR=$(ls -d "$DIR" 2>/dev/null | head -1)
    local SPECNAME=$(ls "$DIR"/*.spec)
    local comment="${BUMP_COMMENT:-为 Magic 3.0 重建}"
    debug_run rpmdev-bumpspec -c "$comment" "$SPECNAME" || return 12
    cp -f "$SPECNAME" "${TOPDIR:-$DEFAULT_TOPDIR}/SOURCES/" || return 12
    return 0
}

# 主流程 (线性, 无重复)
main() {
    # 目录/ignore检查
    local DIR="SPECS.?*/$PKGNAME"
    [[ $(ls -d "$DIR" 2>/dev/null | wc -l) -ne 1 ]] && { echo "$PKGNAME目录不存在 (退出1)"; return 1; }
    DIR=$(ls -d "$DIR" | head -1)
    [[ -f "$DIR/ignore" ]] && { echo "$PKGNAME已忽略 (退出13)"; return 13; }
    if [[ -f "$DIR/ignorearch" ]]; then
        if grep -q "^$ARCH$" "$DIR/ignorearch"; then { echo "架构不支持: $ARCH (退出9)"; return 9; } fi
    fi

    checkcommand || return $?

    preparefiles || return 1
    checkspec || return $?

    local SPECNAME  # 缓存
    SPECNAME=$(checkspec) || return $?  # 复用检查

    # 更新逻辑 (简化: 先update, 后bump if no fail)
    if [[ "$AUTOUPDATE" == 1 ]]; then
        autoupdate || { echo "更新警告, 继续..."; }  # 非致命
        downvcssources || return 1
    fi
    if [[ "$AUTOBUMP" == 1 ]]; then
        # 检查无fail标记 (原子: 用临时检查)
        if ! ls "$DIR"/*fail "$DIR"/hasupdate 2>/dev/null | grep -q .; then
            autobumpspec || return $?
        else
            echo "有失败标记, 跳过bump"
        fi
    fi

    download_files "source" || return 1
    download_files "patch" || return 1
    installbuildrequires || return 1
    build || return $?
    [[ "$INSTALLRPMS" == 1 ]] && installrpms || return $?

    echo "构建成功! RPM在 ${TOPDIR:-$DEFAULT_TOPDIR}/RPMS/"
    return 0
}

# 运行
TOPDIR="${TOPDIR:-$DEFAULT_TOPDIR}"
main; exit $?  # 统一退出
