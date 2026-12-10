# build against xz?
%bcond_without xz
# build with plugins?
%bcond_without plugins
# build with libimaevm.so
%bcond_without libimaevm
# build with fsverity support?
%if 0%{?rhel}
%bcond_with fsverity
%else
%bcond_without fsverity
%endif
# build with zstd support?
%bcond_without zstd
# build with ndb backend?
%bcond_without ndb
# build with sqlite support?
%bcond_without sqlite

# https://fedoraproject.org/wiki/Changes/Unify_bin_and_sbin
%bcond merged_sbin 1

# https://fedoraproject.org/wiki/Changes/Enforcing_signature_checking_by_default
# Upstream defaults to enforcing in >= 6.0, this is backwards compat switch
%bcond legacy_verify 0

# https://fedoraproject.org/wiki/Changes/RPMv6_package_format
# Upstream defaults to v6 format in >= 6.0, this is a backwards compat switch
%bcond legacy_v4format 1

# Avoid double-rebuilds of rpm when switching
%if %{with legacy_v4format}
%define _rpmformat 4
%else
%define _rpmformat 6
%endif

%define rpmhome /usr/lib/rpm

%global rpmver 6.1.0
#global snapver rc1
%global baserelease 2
%global sover 10

%global srcver %{rpmver}%{?snapver:-%{snapver}}
%global srcdir %{?snapver:testing}%{!?snapver:rpm-%(echo %{rpmver} | cut -d'.' -f1-2).x}

Summary: The RPM package management system
Summary (zh_CN.UTF-8): RPM包管理系统
Name: rpm
Version: %{rpmver}
Release: %{?snapver:0.%{snapver}.}%{baserelease}%{?dist}
Url: https://rpm.org/
License: GPL-2.0-or-later
Source0: http://ftp.rpm.org/releases/%{srcdir}/rpm-%{srcver}.tar.bz2

Source10: rpmdb-rebuild.service

Requires: coreutils
Requires: popt%{_isa} >= 1.10.2.1
Requires: curl
Conflicts: systemd < 253.5-6

# RPM used to require an %%install hack (shipped by magic-rpm-config) in order
# to enable debuginfo.  Version 4.19.91 implements this functionality properly
# so this hack is no longer necessary and, in fact, is no longer supported.
# More details: https://github.com/rpm-software-management/rpm/issues/2204
Conflicts: magic-rpm-config < 291-1

Obsoletes: python2-rpm < %{version}-%{release}

# XXX generally assumed to be installed but make it explicit as rpm
# is a bit special...
BuildRequires: magic-rpm-config >= 94
BuildRequires: systemd-rpm-macros
BuildRequires: gcc gcc-c++ make
BuildRequires: cmake >= 3.18
BuildRequires: gawk
BuildRequires: elfutils-devel >= 0.112
BuildRequires: elfutils-libelf-devel
BuildRequires: readline-devel zlib-devel
# The popt version here just documents an older known-good version
BuildRequires: popt-devel >= 1.10.2
BuildRequires: file-devel
BuildRequires: gettext-devel
BuildRequires: ncurses-devel
BuildRequires: bzip2-devel >= 0.9.0c-2
BuildRequires: lua-devel >= 5.1
BuildRequires: libcap-devel
BuildRequires: libacl-devel
%if %{with xz}
BuildRequires: xz-devel >= 4.999.8
%endif
BuildRequires: libarchive-devel
%if %{with zstd}
BuildRequires: libzstd-devel
%endif
%if %{with sqlite}
BuildRequires: sqlite-devel
%endif

BuildRequires: doxygen scdoc
BuildRequires: rpm-sequoia-devel >= 1.9.0

# Couple of patches change makefiles so, require for now...
BuildRequires: automake libtool

%if %{with plugins}
BuildRequires: libselinux-devel
BuildRequires: dbus-devel
BuildRequires: audit-libs-devel
%endif

%if %{with libimaevm}
BuildRequires: ima-evm-utils-devel >= 1.0
%endif

%if %{with fsverity}
BuildRequires: fsverity-utils-devel
%endif

%patchlist
# Set rpmdb path to /usr/lib/sysimage/rpm
rpm-4.17.x-rpm_dbpath.patch
# Disable autoconf config.site processing (#962837)
rpm-6.1.x-siteconfig.patch
# In current Fedora, man-pages pkg owns all the localized man directories
rpm-4.9.90-no-man-dirs.patch

# Use systemd-sysusers due to https://github.com/shadow-maint/shadow/issues/940
rpm-4.20-sysusers.patch

# Temporarily disable the deprecation warning for
# %%clamp_mtime_to_source_date_epoch, details here:
# https://src.fedoraproject.org/rpms/magic-rpm-config/pull-request/298
0001-Revert-Add-a-deprecation-warning-for-clamp_mtime_to_.patch

# Patches already upstream:

# These are not yet upstream
rpm-4.7.1-geode-i686.patch

%if %{with merged_sbin}
# Make %%_sbindir and %%_bindir the same
rpm-4.19.1-unify-bindir-sbindir.patch
%endif

%description
The RPM Package Manager (RPM) is a powerful command line driven
package management system capable of installing, uninstalling,
verifying, querying, and updating software packages. Each software
package consists of an archive of files along with information about
the package like its version, a description, etc.

%description -l zh_CN.UTF-8
RPM包管理器（RPM）是一个功能强大的命令行驱动包管理系统，能够安装、卸载、验证、查询和更新软件包。每个软件包都包含一个文件存档以及有关软件包的信息，如版本、描述等。

%package libs
Summary:  Libraries for manipulating RPM packages
Summary (zh_CN.UTF-8): 用于操作RPM包的库
License:  GPL-2.0-or-later OR LGPL-2.1-or-later
# Either full systemd or systemd-standalone-sysusers
Requires: /usr/bin/systemd-sysusers
Requires(meta): %{name} = %{version}-%{release}
# >= 1.9.0 required for pgpDigParamsSalt()
Requires: rpm-sequoia%{_isa} >= 1.9.0
# Most systems should have a central package operations log
Recommends: rpm-plugin-audit

%description libs
This package contains the RPM shared libraries.

%description -l zh_CN.UTF-8 libs
此包包含RPM共享库。

%package build-libs
Summary:  Libraries for building RPM packages
Summary (zh_CN.UTF-8): 用于构建RPM包的库
Requires: rpm-libs%{_isa} = %{version}-%{release}

%description build-libs
This package contains the RPM shared libraries for building packages.

%description -l zh_CN.UTF-8 build-libs
此包包含用于构建包的RPM共享库。

%package sign-libs
Summary:  Libraries for signing RPM packages
Summary (zh_CN.UTF-8): 用于签名RPM包的库
Requires: rpm-libs%{_isa} = %{version}-%{release}
Requires: %{_bindir}/gpg2

%description sign-libs
This package contains the RPM shared libraries for signing packages.

%description -l zh_CN.UTF-8 sign-libs
此包包含用于签名包的RPM共享库。

%package devel
Summary:  Development files for manipulating RPM packages
Summary (zh_CN.UTF-8): 用于操作RPM包的开发文件
License:  GPL-2.0-or-later OR LGPL-2.1-or-later
Requires: %{name} = %{version}-%{release}
Requires: %{name}-libs%{_isa} = %{version}-%{release}
Requires: %{name}-build-libs%{_isa} = %{version}-%{release}
Requires: %{name}-sign-libs%{_isa} = %{version}-%{release}
Requires: popt-devel%{_isa}

%description devel
This package contains the RPM C library and header files. These
development files will simplify the process of writing programs that
manipulate RPM packages and databases. These files are intended to
simplify the process of creating graphical package managers or any
other tools that need an intimate knowledge of RPM packages in order
to function.

This package should be installed if you want to develop programs that
will manipulate RPM packages and databases.

%description -l zh_CN.UTF-8 devel
此包包含RPM C库和头文件。这些开发文件将简化编写操作RPM包和数据库的程序的过程。这些文件旨在简化创建图形包管理器或任何其他需要深入了解RPM包才能运行的工具的过程。如果你想开发操作RPM包和数据库的程序，应该安装这个包。

%package build
Summary: Scripts and executable programs used to build packages
Summary (zh_CN.UTF-8): 用于构建包的脚本和可执行程序
Requires: rpm = %{version}-%{release}
Requires: elfutils >= 0.128 binutils
Requires: findutils sed grep gawk diffutils file patch >= 2.5
Requires: tar unzip gzip bzip2 cpio xz
%if %{with zstd}
Requires: zstd
%endif
Requires: debugedit >= 0.3
Requires: pkgconfig >= 1:0.24
Requires: /usr/bin/gdb-add-index
# https://fedoraproject.org/wiki/Changes/Minimal_GDB_in_buildroot
Suggests: gdb-minimal
# Technically rpmbuild doesn't require any external configuration, but
# creating distro-compatible packages does. To make the common case
# "just work" while allowing for alternatives, depend on a virtual
# provide, typically coming from magic-rpm-config.
Requires: system-rpm-config

%description build
The rpm-build package contains the scripts and executable programs
that are used to build packages using the RPM Package Manager.

%description -l zh_CN.UTF-8 build
rpm构建包包含用于使用rpm包管理器构建包的脚本和可执行程序。

%package sign
Summary: Package signing support
Summary (zh_CN.UTF-8): 包签名支持
Requires: rpm-sign-libs%{_isa} = %{version}-%{release}

%description sign
This package contains support for digitally signing RPM packages.

%description -l zh_CN.UTF-8 sign
此软件包支持对RPM软件包进行数字签名。

%package -n python3-%{name}
Summary: Python 3 bindings for apps which will manipulate RPM packages
Summary (zh_CN.UTF-8): 用于操作RPM包的应用程序的Python 3绑定
BuildRequires: python3-devel
%{?python_provide:%python_provide python3-%{name}}
Requires: %{name}-libs%{?_isa} = %{version}-%{release}
Provides: %{name}-python3 = %{version}-%{release}
Obsoletes: %{name}-python3 < %{version}-%{release}

%description -n python3-%{name}
The python3-rpm package contains a module that permits applications
written in the Python programming language to use the interface
supplied by RPM Package Manager libraries.

This package should be installed if you want to develop Python 3
programs that will manipulate RPM packages and databases.

%description -l zh_CN.UTF-8 -n python3-%{name}
python3-rpm包包含一个模块，该模块允许用Python编程语言编写的应用程序使用rpm包管理器库提供的接口。如果你想开发能够操作RPM包和数据库的Python 3程序，就应该安装这个包。

%package apidocs
Summary: API documentation for RPM libraries
Summary (zh_CN.UTF-8): RPM库的API文档
BuildArch: noarch

%description apidocs
This package contains API documentation for developing applications
that will manipulate RPM packages and databases.

%description -l zh_CN.UTF-8 apidocs
此软件包包含API文档，用于开发操作RPM软件包和数据库的应用程序。

%package cron
Summary: Create daily logs of installed packages.
Summary (zh_CN.UTF-8): 创建已安装软件包的每日日志。
BuildArch: noarch
Requires: crontabs logrotate rpm = %{version}-%{release}

%description cron
This package contains a cron job which creates daily logs of installed
packages on a system.

%description -l zh_CN.UTF-8 cron
此包包含一个cron作业，该作业创建系统上已安装包的每日日志。

%if %{with plugins}
%package plugin-selinux
Summary: Rpm plugin for SELinux functionality
Summary (zh_CN.UTF-8): 用于SELinux功能的Rpm插件
Requires: rpm-libs%{_isa} = %{version}-%{release}
Requires(meta): selinux-policy-base

%description plugin-selinux
%{summary}.

%package plugin-unshare
Summary: Rpm plugin for Linux namespace isolation functionality
Summary (zh_CN.UTF-8): 用于Linux命名空间隔离功能的Rpm插件
Requires: rpm-libs%{_isa} = %{version}-%{release}

%description plugin-unshare
%{summary}.

%package plugin-syslog
Summary: Rpm plugin for syslog functionality
Summary (zh_CN.UTF-8): 用于syslog功能的Rpm插件
Requires: rpm-libs%{_isa} = %{version}-%{release}

%description plugin-syslog
%{summary}.

%package plugin-systemd-inhibit
Summary: Rpm plugin for systemd inhibit functionality
Summary (zh_CN.UTF-8): 用于systemd抑制功能的Rpm插件
Requires: rpm-libs%{_isa} = %{version}-%{release}

%description plugin-systemd-inhibit
This plugin blocks systemd from entering idle, sleep or shutdown while an rpm
transaction is running using the systemd-inhibit mechanism.

%description -l zh_CN.UTF-8 plugin-systemd-inhibit
当rpmtransaction正在使用systemd抑制机制运行时，此插件阻止systemd进入空闲、睡眠或关闭状态。

%if %{with libimaevm}
%package plugin-ima
Summary: Rpm plugin ima file signatures
Summary (zh_CN.UTF-8): Rpm插件ima文件签名
Requires: rpm-libs%{_isa} = %{version}-%{release}

%description plugin-ima
%{summary}.
%endif

%package plugin-prioreset
Summary: Rpm plugin for resetting scriptlet priorities for SysV init
Summary (zh_CN.UTF-8): 用于重置SysV init的scriptlet优先级的Rpm插件
Requires: rpm-libs%{_isa} = %{version}-%{release}

%description plugin-prioreset
%{summary}.

Useful on legacy SysV init systems if you run rpm transactions with
nice/ionice priorities. Should not be used on systemd systems.

%package plugin-audit
Summary: Rpm plugin for logging audit events on package operations
Summary (zh_CN.UTF-8): 用于记录包操作审计事件的Rpm插件
Requires: rpm-libs%{_isa} = %{version}-%{release}

%description plugin-audit
%{summary}.

%if %{with fsverity}
%package plugin-fsverity
Summary: Rpm plugin for fsverity file signatures
Summary (zh_CN.UTF-8): fsverity文件签名的Rpm插件
Requires: rpm-libs%{_isa} = %{version}-%{release}

%description plugin-fsverity
%{summary}.
%endif

%package plugin-fapolicyd
Summary: Rpm plugin for fapolicyd support
Summary (zh_CN.UTF-8): 用于fapolicied支持的Rpm插件
Requires: rpm-libs%{_isa} = %{version}-%{release}
Provides: fapolicyd-plugin = %{version}-%{release}
# fapolicyd-dnf-plugin currently at 1.0.4
Obsoletes: fapolicyd-dnf-plugin < 1.0.5

%description plugin-fapolicyd
%{summary}.

See https://people.magic.com/sgrubb/fapolicyd/ for information about
the fapolicyd daemon.

%package plugin-dbus-announce
Summary: Rpm plugin for announcing transactions on the DBUS
Summary (zh_CN.UTF-8): 用于在DBUS上宣布交易的Rpm插件
Requires: rpm-libs%{_isa} = %{version}-%{release}

%description plugin-dbus-announce
The plugin announces basic information about rpm transactions to the
system DBUS - like packages installed or removed.  Other programs can
subscribe to the signals to get notified when packages on the system
change.

# with plugins
%description -l zh_CN.UTF-8 plugin-dbus-announce
该插件向安装或删除的系统DBUS类包宣布有关rpm事务的基本信息。其他程序可以订阅这些信号，以便在系统上的包发生更改时收到通知。#使用插件

%endif

%prep
%autosetup -n rpm-%{srcver} -p1

%if %{with legacy_verify}
sed -i -e "s:%%_pkgverify_level all:%%_pkgverify_level digest:g" macros.in
%endif

%if %{with legacy_v4format}
sed -i -e "s:%%_rpmformat 6:%%_rpmformat 4:g" macros.in
%endif

%build
%set_build_flags

mkdir _build
cd _build
cmake \
      -DCMAKE_INSTALL_PREFIX=%{_usr} \
      -DCMAKE_INSTALL_SHAREDSTATEDIR:PATH=%{_var}/lib \
      -DENABLE_BDB_RO=ON \
      %{!?with_ndb:-DENABLE_NDB=OFF} \
      %{!?with_sqlite:-DENABLE_SQLITE=OFF} \
      %{!?with_plugins:-DENABLE_PLUGINS=OFF} \
      %{?with_fsverity:-DWITH_FSVERITY=ON} \
      %{?with_libimaevm:-DWITH_IMAEVM=ON} \
      %{!?with_check:-DENABLE_TESTSUITE=OFF} \
      -DWITH_DOXYGEN=ON \
      -DRPM_VENDOR=magic \
  ..

%make_build

%check
# We can't run the actual test-suite from %%check,
# at least check the Python module is importable:
LD_LIBRARY_PATH=%{buildroot}%{_libdir} %py3_check_import rpm rpm.transaction

%install
cd _build
%make_install
cd ..

mkdir -p $RPM_BUILD_ROOT%{_unitdir}
install -m 644 %{SOURCE10} $RPM_BUILD_ROOT/%{_unitdir}

# Save list of packages through cron
mkdir -p ${RPM_BUILD_ROOT}%{_sysconfdir}/cron.daily
install -m 755 scripts/rpm.daily ${RPM_BUILD_ROOT}%{_sysconfdir}/cron.daily/rpm

mkdir -p ${RPM_BUILD_ROOT}%{_sysconfdir}/logrotate.d
install -m 644 scripts/rpm.log ${RPM_BUILD_ROOT}%{_sysconfdir}/logrotate.d/rpm

mkdir -p $RPM_BUILD_ROOT/usr/lib/sysimage/rpm
cd _build

# init an empty database for %ghost'ing for all supported backends
for be in %{?with_ndb:ndb} %{?with_sqlite:sqlite}; do
    mkdir ${be}
    tools/rpmdb --rcfile rpmrc --define "_db_backend ${be}" --dbpath=${PWD}/${be} --initdb
    cp -va ${be}/. $RPM_BUILD_ROOT/usr/lib/sysimage/rpm/
done

# some packages invoke find-debuginfo directly, preserve compat for now
ln -s ../../bin/find-debuginfo $RPM_BUILD_ROOT/usr/lib/rpm/find-debuginfo.sh

%find_lang rpm

# These live in perl-generators and python-rpm-generators now
rm -f $RPM_BUILD_ROOT/%{rpmhome}/{perldeps.pl,perl.*,pythond*}
rm -f $RPM_BUILD_ROOT/%{_fileattrsdir}/{perl*,python*}
rm -rf $RPM_BUILD_ROOT/var/tmp

%pre
# Symlink all rpmdb files to the new location if we're still using /var/lib/rpm
if [ -d /var/lib/rpm ]; then
    mkdir -p /usr/lib/sysimage/rpm
    rpmdb_files=$(find /var/lib/rpm -maxdepth 1 -type f | sed 's|^/var/lib/rpm/||g' | sort)
    for rpmdb_file in ${rpmdb_files[@]}; do
        ln -sfr /var/lib/rpm/${rpmdb_file} /usr/lib/sysimage/rpm/${rpmdb_file}
    done
fi

%post
%systemd_post rpmdb-rebuild.service

%preun
%systemd_preun rpmdb-rebuild.service

%postun
%systemd_postun rpmdb-rebuild.service

%files -f _build/rpm.lang
%license COPYING
%doc CREDITS docs/manual/[a-z]*
%doc %{_defaultdocdir}/rpm/CONTRIBUTING.md
%doc %{_defaultdocdir}/rpm/COPYING
%doc %{_defaultdocdir}/rpm/INSTALL
%doc %{_defaultdocdir}/rpm/README

%{_unitdir}/rpmdb-rebuild.service

%dir %{_sysconfdir}/rpm

%attr(0755, root, root) %dir /usr/lib/sysimage/rpm
%attr(0644, root, root) %ghost %config(missingok,noreplace) /usr/lib/sysimage/rpm/*
%attr(0644, root, root) %ghost /usr/lib/sysimage/rpm/.*.lock

%{_bindir}/rpm
%{_bindir}/rpm2archive
%{_bindir}/rpm2cpio
%{_bindir}/rpmdb
%{_bindir}/rpmkeys
%{_bindir}/rpmquery
%{_bindir}/rpmverify
%{_bindir}/rpmsort

%{_mandir}/man1/rpm2archive.1*
%{_mandir}/man1/rpm2cpio.1*
%{_mandir}/man1/rpmsort.1*
%{_mandir}/man5/rpm-config.5*
%{_mandir}/man5/rpm-macrofile.5*
%{_mandir}/man5/rpm-manifest.5*
%{_mandir}/man5/rpm-rpmrc.5*
%{_mandir}/man7/rpm-design.7*
%{_mandir}/man7/rpm-lua.7*
%{_mandir}/man7/rpm-macros.7*
%{_mandir}/man7/rpm-payloadflags.7*
%{_mandir}/man7/rpm-queryformat.7*
%{_mandir}/man7/rpm-version.7*
%{_mandir}/man8/rpm.8*
%{_mandir}/man8/rpmdb.8*
%{_mandir}/man8/rpmkeys.8*
%{_mandir}/man8/rpm-common.8*
%{_mandir}/man8/rpm-plugins.8*

%attr(0755, root, root) %dir %{rpmhome}
%{rpmhome}/macros
%exclude %{rpmhome}/macros.d/macros.transaction*
%{rpmhome}/macros.d
%{rpmhome}/lua
%{rpmhome}/rpmpopt*
%{rpmhome}/rpmrc

%{rpmhome}/rpmdb_*
%{rpmhome}/rpm.daily
%{rpmhome}/rpm.log
%{rpmhome}/rpm.supp
%{rpmhome}/rpm2cpio.sh
%{rpmhome}/tgpg

%{rpmhome}/platform
%{rpmhome}/sysusers.sh

%dir %{rpmhome}/fileattrs

%files libs
%{_libdir}/librpmio.so.%{sover}
%{_libdir}/librpm.so.%{sover}
%{_libdir}/librpmio.so.%{sover}.*
%{_libdir}/librpm.so.%{sover}.*
%if %{with plugins}
%dir %{_libdir}/rpm-plugins

%files plugin-syslog
%{rpmhome}/macros.d/macros.transaction_syslog
%{_libdir}/rpm-plugins/syslog.so
%{_mandir}/man8/rpm-plugin-syslog.8*

%files plugin-selinux
%{rpmhome}/macros.d/macros.transaction_selinux
%{_libdir}/rpm-plugins/selinux.so
%{_mandir}/man8/rpm-plugin-selinux.8*

%files plugin-systemd-inhibit
%{rpmhome}/macros.d/macros.transaction_systemd_inhibit
%{_libdir}/rpm-plugins/systemd_inhibit.so
%{_mandir}/man8/rpm-plugin-systemd-inhibit.8*

%if %{with libimaevm}
%files plugin-ima
%{rpmhome}/macros.d/macros.transaction_ima
%{_libdir}/rpm-plugins/ima.so
%{_mandir}/man8/rpm-plugin-ima.8*
%endif

%if %{with fsverity}
%{rpmhome}/macros.d/macros.transaction_fsverity
%files plugin-fsverity
%{_libdir}/rpm-plugins/fsverity.so
%endif

%files plugin-fapolicyd
%{rpmhome}/macros.d/macros.transaction_fapolicyd
%{_libdir}/rpm-plugins/fapolicyd.so
%{_mandir}/man8/rpm-plugin-fapolicyd.8*

%files plugin-prioreset
%{rpmhome}/macros.d/macros.transaction_prioreset
%{_libdir}/rpm-plugins/prioreset.so
%{_mandir}/man8/rpm-plugin-prioreset.8*

%files plugin-audit
%{rpmhome}/macros.d/macros.transaction_audit
%{_libdir}/rpm-plugins/audit.so
%{_mandir}/man8/rpm-plugin-audit.8*
# with plugins

%files plugin-dbus-announce
%{rpmhome}/macros.d/macros.transaction_dbus_announce
%{_libdir}/rpm-plugins/dbus_announce.so
%{_mandir}/man8/rpm-plugin-dbus-announce.8*
%{_datadir}/dbus-1/system.d/org.rpm.conf
%endif

%files plugin-unshare
%{rpmhome}/macros.d/macros.transaction_unshare
%{_libdir}/rpm-plugins/unshare.so
%{_mandir}/man8/rpm-plugin-unshare.8*

%files build-libs
%{_libdir}/librpmbuild.so.%{sover}
%{_libdir}/librpmbuild.so.%{sover}.*

%files sign-libs
%{_libdir}/librpmsign.so.%{sover}
%{_libdir}/librpmsign.so.%{sover}.*

%files build
%{_bindir}/rpmbuild
%{_bindir}/gendiff
%{_bindir}/rpmspec
%{_bindir}/rpmlua
%{_bindir}/rpmuncompress
%{_bindir}/rpm-setup-autosign

%{_mandir}/man1/elfdeps.1*
%{_mandir}/man1/gendiff.1*
%{_mandir}/man1/rpmbuild.1*
%{_mandir}/man1/rpmdeps.1*
%{_mandir}/man1/rpmspec.1*
%{_mandir}/man1/rpmlua.1*
%{_mandir}/man1/rpm-setup-autosign.1*
%{_mandir}/man1/rpmuncompress.1*
%{_mandir}/man5/rpmbuild-config.5.*
%{_mandir}/man7/rpm-dependency-generators.7*
%{_mandir}/man7/rpm-scriptlets.7*
%{_mandir}/man7/rpm-sysusers.7*


%{rpmhome}/brp-*
%{rpmhome}/check-*
%{rpmhome}/find-lang.sh
%{rpmhome}/*provides*
%{rpmhome}/*requires*
%{rpmhome}/*deps*
%{rpmhome}/*.prov
%{rpmhome}/*.req
%{rpmhome}/fileattrs/*
%{rpmhome}/find-debuginfo.sh
%{rpmhome}/rpmuncompress
%{rpmhome}/rpmdump
%{rpmhome}/rpm-setup-autosign

%files sign
%{_bindir}/rpmsign
%{_mandir}/man1/rpmsign.1*

%files -n python3-%{name}
%dir %{python3_sitearch}/rpm
%{python3_sitearch}/rpm-%{rpmver}*.egg-info
%{python3_sitearch}/rpm/__init__.py
%{python3_sitearch}/rpm/transaction.py
%{python3_sitearch}/rpm/_rpm.so
%artifact %{python3_sitearch}/rpm/__pycache__/

# Python examples
%{_defaultdocdir}/rpm/examples/

%files devel
%{_mandir}/man1/rpmgraph.1*
%{_bindir}/rpmgraph
%{_libdir}/librp*[a-z].so
%{_libdir}/pkgconfig/rpm.pc
%{_libdir}/cmake/rpm/
%{_includedir}/rpm/

%files cron
%{_sysconfdir}/cron.daily/rpm
%config(noreplace) %{_sysconfdir}/logrotate.d/rpm

%files apidocs
%license COPYING
%doc %{_defaultdocdir}/rpm/API/

%changelog
* Thu Nov 19 2026 Panu Matilainen <pmatilai@magic.com> - 6.1.0-2
- Make default package format switchable with a bcond
