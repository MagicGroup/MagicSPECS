%global DATE 20261204
%global gitrev b7e1b7cdaffdc8c57e3b889e76ab4f70bcd4baea
%global gcc_version 16.2.1
%global gcc_major 16
# Note, gcc_release must be integer, if you want to add suffixes to
# %%{release}, append them after %%{gcc_release} on Release: line.
%global gcc_release 5
%global nvptx_tools_gitrev 212da2e781ed0f9423824e85eb04819958513f7a
%global newlib_cygwin_gitrev d35cc82b5ec15bb8a5fe0fe11e183d1887992e99
%global _unpackaged_files_terminate_build 0
%global _find_debuginfo_opts --keep-section .a68_exports
%if 0%{?fedora:1}
%global _performance_build 1
# Hardening slows the compiler way too much.
%undefine _hardened_build
%endif
%undefine _auto_set_build_flags
%if 0%{?fedora} > 27 || 0%{?rhel} > 7
# Until annobin is fixed (#1519165).
%undefine _annotated_build
%endif
# Strip will fail on nvptx-none *.a archives and the brp-* scripts will
# fail randomly depending on what is stripped last.
%if 0%{?__brp_strip_static_archive:1}
%global __brp_strip_static_archive %{__brp_strip_static_archive} || :
%endif
%if 0%{?__brp_strip_lto:1}
%global __brp_strip_lto %{__brp_strip_lto} || :
%endif
%if 0%{?rhel} > 0
%define bugurl https://issues.redhat.com
%else
%define bugurl https://bugzilla.redhat.com/bugzilla
%endif
%{!?dist_bug_report_url: %global dist_bug_report_url %bugurl}

%if 0%{?fedora} < 32 && 0%{?rhel} < 8
%global multilib_64_archs sparc64 ppc64 ppc64p7 s390x x86_64
%else
%global multilib_64_archs sparc64 ppc64 ppc64p7 x86_64
%endif
%if 0%{?rhel} > 7
%global build_ada 0
%global build_objc 0
%global build_go 0
%global build_d 0
%global build_m2 0
%global build_cobol 0
%global build_algol68 0
%else
%ifarch %{ix86} x86_64 ia64 ppc %{power64} alpha s390x %{arm} aarch64 riscv64 loongarch64
%global build_ada 1
%else
%global build_ada 0
%endif
%global build_objc 1
%ifarch %{ix86} x86_64 ppc ppc64 ppc64le ppc64p7 s390 s390x %{arm} aarch64 %{mips} riscv64
%global build_go 1
%else
%global build_go 0
%endif
%ifarch %{ix86} x86_64 %{arm} aarch64 %{mips} s390 s390x riscv64 loongarch64
%global build_d 1
%else
%global build_d 0
%endif
%ifarch %{ix86} x86_64 ppc ppc64 ppc64le ppc64p7 s390 s390x %{arm} aarch64 %{mips} riscv64 loongarch64
%global build_m2 1
%else
%global build_m2 0
%endif
%ifarch x86_64 aarch64 ppc64le loongarch64
%global build_cobol 1
%else
%global build_cobol 0
%endif
%global build_algol68 1
%endif
%ifarch %{ix86} x86_64 ia64 ppc64le
%global build_libquadmath 1
%else
%global build_libquadmath 0
%endif
%ifarch %{ix86} x86_64 ppc ppc64 ppc64le ppc64p7 s390 s390x %{arm} aarch64 riscv64 loongarch64
%global build_libasan 1
%else
%global build_libasan 0
%endif
%ifarch x86_64 aarch64
%global build_libhwasan 1
%else
%global build_libhwasan 0
%endif
%ifarch x86_64 ppc64 ppc64le aarch64 s390x riscv64 loongarch64
%global build_libtsan 1
%else
%global build_libtsan 0
%endif
%ifarch x86_64 ppc64 ppc64le aarch64 s390x riscv64 loongarch64
%global build_liblsan 1
%else
%global build_liblsan 0
%endif
%ifarch %{ix86} x86_64 ppc ppc64 ppc64le ppc64p7 s390 s390x %{arm} aarch64 riscv64 loongarch64
%global build_libubsan 1
%else
%global build_libubsan 0
%endif
%ifarch %{ix86} x86_64 ppc ppc64 ppc64le ppc64p7 s390 s390x %{arm} aarch64 %{mips} riscv64 loongarch64
%global build_libatomic 1
%else
%global build_libatomic 0
%endif
%ifarch %{ix86} x86_64 %{arm} alpha ppc ppc64 ppc64le ppc64p7 s390 s390x aarch64 riscv64 loongarch64
%global build_libitm 1
%else
%global build_libitm 0
%endif
%if 0%{?rhel} > 8
%global build_isl 0
%else
%global build_isl 1
%endif
%global build_libstdcxx_docs 1
%ifarch %{ix86} x86_64 ppc ppc64 ppc64le ppc64p7 s390 s390x %{arm} aarch64 %{mips} riscv64 loongarch64
%global attr_ifunc 1
%else
%global attr_ifunc 0
%endif
%ifarch x86_64 ppc64le loongarch64
%global build_offload_nvptx 1
%else
%global build_offload_nvptx 0
%endif
%ifarch x86_64 loongarch64
%global build_offload_amdgcn 1
%else
%global build_offload_amdgcn 0
%endif
%if 0%{?fedora} < 32 && 0%{?rhel} < 8
%ifarch s390x
%global multilib_32_arch s390
%endif
%endif
%ifarch sparc64
%global multilib_32_arch sparcv9
%endif
%ifarch ppc64 ppc64p7
%global multilib_32_arch ppc
%endif
%ifarch x86_64
%global multilib_32_arch i686
%endif
%if 0%{?fedora} >= 36 || 0%{?rhel} >= 10
%global build_annobin_plugin 1
%else
%global build_annobin_plugin 0
%endif
%if 0%{?rhel} >= 10
%ifarch x86_64
%global build_cross 0
%else
%global build_cross 0
%endif
%else
%dnl rhel != 10
%if 0%{?fedora} >= 46
%ifnarch %{ix86}
%global build_cross 1
%else
%global build_cross 0
%endif
%else
%global build_cross 0
%endif
%endif
%if 0%{?rhel} >= 10
%global build_sysroot 0
%else
%if 0%{?fedora} >= 46
%global build_sysroot 1
%else
%global build_sysroot 0
%endif
%endif
%global cross_targets aarch64-redhat-linux ppc64le-redhat-linux s390x-redhat-linux x86_64-redhat-linux
%if %{build_sysroot}
# sysroot package support (taken from that for glibc).  These contain
# arch-specific packages, so turn off the rpmbuild check.
%global _binaries_in_noarch_packages_terminate_build 0
# Variant of %%dist that contains just the distribution release, no affixes.
%{?fedora:%global sysroot_dist fc%{fedora}}
%{?rhel:%global sysroot_dist el%{rhel}}
%{?!sysroot_dist:%global sysroot_dist root}
# The name of the sysroot package (suffixed with a library name).
%global sysroot_package_arch sysroot-%{_arch}-%{sysroot_dist}
# Installed path for the sysroot tree.  Must contain /sys-root/, which
# triggers filtering.
%global sysroot_prefix /usr/%{_arch}-redhat-linux/sys-root/%{sysroot_dist}
%endif
Summary: Various compilers (C, C++, Objective-C, ...)
Summary (zh_CN.UTF-8): 各种编译器（C、C++、Objective-C等）
Name: gcc
Version: %{gcc_version}
Release: %{gcc_release}%{?dist}
# License notes for some of the less obvious ones:
#   gcc/doc/cppinternals.texi: Linux-man-pages-copyleft-2-para
#   isl: MIT, BSD-2-Clause
#   libcody: Apache-2.0
#   libphobos/src/etc/c/curl.d: curl
# All of the remaining license soup is in newlib.
License: GPL-3.0-or-later AND LGPL-3.0-or-later AND (GPL-3.0-or-later WITH GCC-exception-3.1) AND (GPL-3.0-or-later WITH Texinfo-exception) AND (LGPL-2.1-or-later WITH GCC-exception-2.0) AND (GPL-2.0-or-later WITH GCC-exception-2.0) AND (GPL-2.0-or-later WITH GNU-compiler-exception) AND BSL-1.0 AND GFDL-1.3-or-later AND Linux-man-pages-copyleft-2-para AND SunPro AND BSD-1-Clause AND BSD-2-Clause AND BSD-2-Clause-Views AND BSD-3-Clause AND BSD-4-Clause AND BSD-Source-Code AND Zlib AND MIT AND Apache-2.0 AND (Apache-2.0 WITH LLVM-Exception) AND ZPL-2.1 AND ISC AND LicenseRef-Fedora-Public-Domain AND HP-1986 AND curl AND Martin-Birgmeier AND HPND-Markus-Kuhn AND dtoa AND SMLNJ AND AMD-newlib AND OAR AND HPND-merchantability-variant AND HPND-Intel
# The source for this package was pulled from upstream's vcs.
# %%{gitrev} is some commit from the
# https://gcc.gnu.org/git/?p=gcc.git;h=refs/vendors/redhat/heads/gcc-%%{gcc_major}-branch
# branch.  Use the following command to generate the tarball:
# ./update-gcc.sh %%{gitrev}
# optionally if say /usr/src/gcc/.git/ is an existing gcc git clone
# ./update-gcc.sh %%{gitrev} /usr/src/gcc/.git/
# to speed up the clone operations.  Note, %%{gitrev} macro in
# gcc.spec shouldn't be updated before running the script, the script
# will update it, fill in some %%changelog details etc.
Source0: gcc-%{version}-%{DATE}.tar.xz
# The source for nvptx-tools package was pulled from upstream's vcs.  Use the
# following commands to generate the tarball:
# git clone --depth 1 https://github.com/MentorEmbedded/nvptx-tools.git nvptx-tools-dir.tmp
# git --git-dir=nvptx-tools-dir.tmp/.git fetch --depth 1 origin %%{nvptx_tools_gitrev}
# git --git-dir=nvptx-tools-dir.tmp/.git archive --prefix=nvptx-tools-%%{nvptx_tools_gitrev}/ %%{nvptx_tools_gitrev} | xz -9e > nvptx-tools-%%{nvptx_tools_gitrev}.tar.xz
# rm -rf nvptx-tools-dir.tmp
Source1: nvptx-tools-%{nvptx_tools_gitrev}.tar.xz
# The source for nvptx-newlib package was pulled from upstream's vcs.  Use the
# following commands to generate the tarball:
# git clone https://sourceware.org/git/newlib-cygwin.git newlib-cygwin-dir.tmp
# git --git-dir=newlib-cygwin-dir.tmp/.git archive --prefix=newlib-cygwin-%%{newlib_cygwin_gitrev}/ %%{newlib_cygwin_gitrev} ":(exclude)newlib/libc/sys/linux/include/rpc/*.[hx]" | xz -9e > newlib-cygwin-%%{newlib_cygwin_gitrev}.tar.xz
# rm -rf newlib-cygwin-dir.tmp
Source2: newlib-cygwin-%{newlib_cygwin_gitrev}.tar.xz
%global isl_version 0.24
Source3: https://gcc.gnu.org/pub/gcc/infrastructure/isl-%{isl_version}.tar.bz2
URL: http://gcc.gnu.org
# Need binutils with -pie support >= 2.14.90.0.4-4
# Need binutils which can omit dot symbols and overlap .opd on ppc64 >= 2.15.91.0.2-4
# Need binutils which handle -msecure-plt on ppc >= 2.16.91.0.2-2
# Need binutils which support .weakref >= 2.16.91.0.3-1
# Need binutils which support --hash-style=gnu >= 2.17.50.0.2-7
# Need binutils which support mffgpr and mftgpr >= 2.17.50.0.2-8
# Need binutils which support --build-id >= 2.17.50.0.17-3
# Need binutils which support %%gnu_unique_object >= 2.19.51.0.14
# Need binutils which support .cfi_sections >= 2.19.51.0.14-33
# Need binutils which support --no-add-needed >= 2.20.51.0.2-12
# Need binutils which support -plugin
# Need binutils which support .loc view >= 2.30
# Need binutils which support --generate-missing-build-notes=yes >= 2.31
# Need binutils which support .base64 >= 2.43
BuildRequires: binutils >= 2.43
# While gcc doesn't include statically linked binaries, during testing
# -static is used several times.
BuildRequires: glibc-static
BuildRequires: zlib-devel, gettext, dejagnu, bison, flex, sharutils
BuildRequires: texinfo, texinfo-tex, /usr/bin/pod2man
BuildRequires: systemtap-sdt-devel >= 1.3
BuildRequires: gmp-devel >= 4.1.2-8, mpfr-devel >= 3.1.0, libmpc-devel >= 0.8.1
BuildRequires: python3-devel, /usr/bin/python
BuildRequires: gcc, gcc-c++, make
%if %{build_go}
BuildRequires: hostname, procps
%endif
%if %{build_cobol}
BuildRequires: libxml2-devel
%endif
# For VTA guality testing
BuildRequires: gdb
# Make sure pthread.h doesn't contain __thread tokens
# Make sure glibc supports stack protector
# Make sure glibc supports DT_GNU_HASH
BuildRequires: glibc-devel >= 2.4.90-13
BuildRequires: elfutils-devel >= 0.147
BuildRequires: elfutils-libelf-devel >= 0.147
BuildRequires: libzstd-devel
%ifarch ppc ppc64 ppc64le ppc64p7 s390 s390x sparc sparcv9 alpha
# Make sure glibc supports TFmode long double
BuildRequires: glibc >= 2.3.90-35
%endif
%ifarch %{multilib_64_archs}
BuildRequires: (glibc32 or glibc-devel(%{__isa_name}-32))
%endif
%ifarch sparcv9 ppc
BuildRequires: (glibc64 or glibc-devel(%{__isa_name}-64))
%endif
%if %{build_ada}
# Ada requires Ada to build
BuildRequires: gcc-gnat >= 3.1, libgnat >= 3.1
%endif
%if %{build_d}
# D requires D to build
BuildRequires: gcc-gdc >= 11.0.0, libgphobos-static >= 11.0.0
%endif
%ifarch ia64
BuildRequires: libunwind >= 0.98
%endif
%if %{build_libstdcxx_docs}
BuildRequires: doxygen >= 1.7.1
BuildRequires: graphviz, dblatex, texlive-collection-latex, docbook5-style-xsl
%endif
%if %{build_offload_amdgcn}
BuildRequires: llvm >= 15, lld >= 15
%endif
Requires: cpp = %{version}-%{release}
# Need .eh_frame ld optimizations
# Need proper visibility support
# Need -pie support
# Need --as-needed/--no-as-needed support
# On ppc64, need omit dot symbols support and --non-overlapping-opd
# Need binutils that owns /usr/bin/c++filt
# Need binutils that support .weakref
# Need binutils that supports --hash-style=gnu
# Need binutils that support mffgpr/mftgpr
# Need binutils that support --build-id
# Need binutils that support %%gnu_unique_object
# Need binutils that support .cfi_sections
# Need binutils that support --no-add-needed
# Need binutils that support -plugin
# Need binutils that support .loc view >= 2.30
# Need binutils which support --generate-missing-build-notes=yes >= 2.31
# Need binutils that support .base64 >= 2.43
Requires: binutils >= 2.43
# Make sure gdb will understand DW_FORM_strp
Conflicts: gdb < 5.1-2
Requires: glibc-devel >= 2.2.90-12
%ifarch ppc ppc64 ppc64le ppc64p7 s390 s390x sparc sparcv9 alpha
# Make sure glibc supports TFmode long double
Requires: glibc >= 2.3.90-35
%endif
%if 0%{?fedora} >= 18 || 0%{?rhel} >= 7
%ifarch %{arm}
Requires: glibc >= 2.16
%endif
%endif
Requires: libgcc >= %{version}-%{release}
Requires: libgomp = %{version}-%{release}
%if %{build_libatomic}
Requires: libatomic = %{version}-%{release}
Obsoletes: libatomic-static < %{version}-%{release}
Provides: libatomic-static = %{version}-%{release}
%endif
# lto-wrapper invokes make
Requires: make
%if !%{build_ada}
Obsoletes: gcc-gnat < %{version}-%{release}
%endif
Obsoletes: gcc-java < %{version}-%{release}
AutoReq: true
Provides: bundled(libiberty)
Provides: bundled(libbacktrace)
Provides: bundled(libffi)
Provides: gcc(major) = %{gcc_major}

Patch0: gcc16-hack.patch
Patch2: gcc16-sparc-config-detection.patch
Patch3: gcc16-libgomp-omp_h-multilib.patch
Patch4: gcc16-libtool-no-rpath.patch
Patch5: gcc16-isl-dl.patch
Patch6: gcc16-isl-dl2.patch
Patch7: gcc16-libstdc++-docs.patch
Patch8: gcc16-no-add-needed.patch
Patch9: gcc16-Wno-format-security.patch
Patch10: gcc16-rh1574936.patch
Patch11: gcc16-d-shared-libphobos.patch
Patch12: gcc16-pr119006.patch

Patch50: isl-rh2155127.patch

Patch100: gcc16-fortran-fdec-duplicates.patch

# On ARM EABI systems, we do want -gnueabi to be part of the
# target triple.
%ifnarch %{arm}
%global _gnu %{nil}
%else
%global _gnu -gnueabi
%endif
%ifarch sparcv9
%global gcc_target_platform sparc64-%{_vendor}-%{_target_os}
%endif
%ifarch ppc ppc64p7
%global gcc_target_platform ppc64-%{_vendor}-%{_target_os}
%endif
%ifarch loongarch64
%global gcc_target_platform loongarch64-%{_vendor}-%{_target_os}
%endif
%ifnarch sparcv9 ppc ppc64p7
%global gcc_target_platform %{_target_platform}
%endif

%if %{build_go}
# Avoid stripping these libraries and binaries.
%global __os_install_post \
chmod 644 %{buildroot}%{_prefix}/%{_lib}/libgo.so.25.* \
chmod 644 %{buildroot}%{_prefix}/bin/go.gcc \
chmod 644 %{buildroot}%{_prefix}/bin/gofmt.gcc \
chmod 644 %{buildroot}%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/cgo \
chmod 644 %{buildroot}%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/buildid \
chmod 644 %{buildroot}%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/test2json \
chmod 644 %{buildroot}%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/vet \
%__os_install_post \
chmod 755 %{buildroot}%{_prefix}/%{_lib}/libgo.so.25.* \
chmod 755 %{buildroot}%{_prefix}/bin/go.gcc \
chmod 755 %{buildroot}%{_prefix}/bin/gofmt.gcc \
chmod 755 %{buildroot}%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/cgo \
chmod 755 %{buildroot}%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/buildid \
chmod 755 %{buildroot}%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/test2json \
chmod 755 %{buildroot}%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/vet \
%{nil}
%endif

%description
The gcc package contains the GNU Compiler Collection version %{gcc_major}.
You'll need this package in order to compile C code.

%description -l zh_CN.UTF-8
gcc包包含GNU编译器集合版本%{gcc_major}。你需要这个包来编译C代码。

%package -n libgcc
Summary: GCC version %{gcc_major} shared support library
Summary (zh_CN.UTF-8): GCC版本%{GCC_major}共享支持库
Autoreq: false
%if !%{build_ada}
Obsoletes: libgnat < %{version}-%{release}
%endif
Obsoletes: libmudflap < %{version}-%{release}
Obsoletes: libmudflap-devel < %{version}-%{release}
Obsoletes: libmudflap-static < %{version}-%{release}
Obsoletes: libgcj < %{version}-%{release}
Obsoletes: libgcj-devel < %{version}-%{release}
Obsoletes: libgcj-src < %{version}-%{release}
%ifarch %{ix86} x86_64
Obsoletes: libcilkrts < %{version}-%{release}
Obsoletes: libcilkrts-static < %{version}-%{release}
Obsoletes: libmpx < %{version}-%{release}
Obsoletes: libmpx-static < %{version}-%{release}
%endif

%description -n libgcc
This package contains GCC shared support library which is needed
e.g. for exception handling support.

%description -l zh_CN.UTF-8 -n libgcc
此包包含GCC共享支持库，这是异常处理支持所必需的。

%package c++
Summary: C++ support for GCC
Summary (zh_CN.UTF-8): C++对GCC的支持
Requires: gcc = %{version}-%{release}
Requires: libstdc++ = %{version}-%{release}
Requires: libstdc++-devel = %{version}-%{release}
Provides: gcc-g++ = %{version}-%{release}
Provides: g++ = %{version}-%{release}
Autoreq: true

%description c++
This package adds C++ support to the GNU Compiler Collection.
It includes support for most of the current C++ specification,
including templates and exception handling.

%description -l zh_CN.UTF-8 c++
此软件包为GNU编译器集合添加了C++支持。它包括对当前大多数C++规范的支持，包括模板和异常处理。

%package -n libstdc++
Summary: GNU Standard C++ Library
Summary (zh_CN.UTF-8): GNU标准C++库
Autoreq: true
Requires: glibc >= 2.10.90-7
BuildRequires: tzdata >= 2017c
%if 0%{?fedora} > 38 || 0%{?rhel} > 9
Recommends: tzdata >= 2017c
%else
Requires: tzdata >= 2017c
%endif

%description -n libstdc++
The libstdc++ package contains a rewritten standard compliant GCC Standard
C++ Library.

%description -l zh_CN.UTF-8 -n libstdc++
libstdc++包包含一个重写的符合标准的GCC标准C++库。

%package -n libstdc++-devel
Summary: Header files and libraries for C++ development
Summary (zh_CN.UTF-8): C++开发的头文件和库
Requires: libstdc++%{?_isa} = %{version}-%{release}
Autoreq: true

%description -n libstdc++-devel
This is the GNU implementation of the standard C++ libraries.  This
package includes the header files and libraries needed for C++
development. This includes rewritten implementation of STL.

%description -l zh_CN.UTF-8 -n libstdc++-devel
这是标准C++库的GNU实现。此包包括C++开发所需的头文件和库。这包括STL的重写实现。

%package -n libstdc++-static
Summary: Static libraries for the GNU standard C++ library
Summary (zh_CN.UTF-8): GNU标准C++库的静态库
Requires: libstdc++-devel = %{version}-%{release}
Autoreq: true

%description -n libstdc++-static
Static libraries for the GNU standard C++ library.

%description -l zh_CN.UTF-8 -n libstdc++-static
GNU标准C++库的静态库。

%package -n libstdc++-docs
Summary: Documentation for the GNU standard C++ library
Summary (zh_CN.UTF-8): GNU标准C++库文档
Autoreq: true

%description -n libstdc++-docs
Manual, doxygen generated API information and Frequently Asked Questions
for the GNU standard C++ library.

%description -l zh_CN.UTF-8 -n libstdc++-docs
手册中，doxygen为GNU标准C++库生成了API信息和常见问题解答。

%package objc
Summary: Objective-C support for GCC
Summary (zh_CN.UTF-8): Objective-C支持GCC
Requires: gcc = %{version}-%{release}
Requires: libobjc = %{version}-%{release}
Autoreq: true

%description objc
gcc-objc provides Objective-C support for the GCC.
Mainly used on systems running NeXTSTEP, Objective-C is an
object-oriented derivative of the C language.

%description -l zh_CN.UTF-8 objc
gcc objc为gcc提供了Objective-C支持。Objective-C主要用于运行NeXTSTEP的系统，是C语言的一个面向对象的派生语言。

%package objc++
Summary: Objective-C++ support for GCC
Summary (zh_CN.UTF-8): Objective-C++支持GCC
Requires: gcc-c++ = %{version}-%{release}, gcc-objc = %{version}-%{release}
Autoreq: true

%description objc++
gcc-objc++ package provides Objective-C++ support for the GCC.

%description -l zh_CN.UTF-8 objc++
gcc objc++包为gcc提供了Objective-C++支持。

%package -n libobjc
Summary: Objective-C runtime
Summary (zh_CN.UTF-8): Objective-C运行时
Autoreq: true

%description -n libobjc
This package contains Objective-C shared library which is needed to run
Objective-C dynamically linked programs.

%description -l zh_CN.UTF-8 -n libobjc
此包包含运行Objective-C动态链接程序所需的Objective-C共享库。

%package gfortran
Summary: Fortran support
Summary (zh_CN.UTF-8): Fortran支持
Requires: gcc = %{version}-%{release}
Requires: libgfortran = %{version}-%{release}
%if %{build_libquadmath}
Requires: libquadmath = %{version}-%{release}
Requires: libquadmath-devel = %{version}-%{release}
%endif
Provides: gcc-fortran = %{version}-%{release}
Provides: gfortran = %{version}-%{release}
Autoreq: true

%description gfortran
The gcc-gfortran package provides support for compiling Fortran
programs with the GNU Compiler Collection.

%description -l zh_CN.UTF-8 gfortran
gcc gfortran包支持使用GNU编译器集合编译Fortran程序。

%package -n libgfortran
Summary: Fortran runtime
Summary (zh_CN.UTF-8): Fortran运行时
Autoreq: true
%if 0%{?fedora} < 28 && 0%{?rhel} < 8
%if %{build_libquadmath}
Requires: libquadmath = %{version}-%{release}
%endif
%endif

%description -n libgfortran
This package contains Fortran shared library which is needed to run
Fortran dynamically linked programs.

%description -l zh_CN.UTF-8 -n libgfortran
此包包含运行Fortran动态链接程序所需的Fortran共享库。

%package -n libgfortran-static
Summary: Static Fortran libraries
Summary (zh_CN.UTF-8): 静态Fortran库
Requires: libgfortran = %{version}-%{release}
Requires: gcc = %{version}-%{release}
%if %{build_libquadmath}
Requires: libquadmath-static = %{version}-%{release}
%endif

%description -n libgfortran-static
This package contains static Fortran libraries.

%description -l zh_CN.UTF-8 -n libgfortran-static
此包包含静态Fortran库。

%package gdc
Summary: D support
Summary (zh_CN.UTF-8): D支持
Requires: gcc = %{version}-%{release}
Requires: libgphobos = %{version}-%{release}
Provides: gcc-d = %{version}-%{release}
Provides: gdc = %{version}-%{release}
Autoreq: true

%description gdc
The gcc-gdc package provides support for compiling D
programs with the GNU Compiler Collection.

%description -l zh_CN.UTF-8 gdc
gcc gdc包支持使用GNU编译器集合编译Dprograms。

%package -n libgphobos
Summary: D runtime
Summary (zh_CN.UTF-8): D运行时间
Autoreq: true

%description -n libgphobos
This package contains D shared library which is needed to run
D dynamically linked programs.

%description -l zh_CN.UTF-8 -n libgphobos
此包包含运行D动态链接程序所需的D共享库。

%package -n libgphobos-static
Summary: Static D libraries
Summary (zh_CN.UTF-8): 静态D库
Requires: libgphobos = %{version}-%{release}
Requires: gcc-gdc = %{version}-%{release}

%description -n libgphobos-static
This package contains static D libraries.

%description -l zh_CN.UTF-8 -n libgphobos-static
此包包含静态D库。

%package gm2
Summary: Modula-2 support
Summary (zh_CN.UTF-8): 模块化2支持
Requires: gcc = %{version}-%{release}
Requires: libgm2 = %{version}-%{release}
Provides: gcc-m2 = %{version}-%{release}
Provides: gm2 = %{version}-%{release}
Autoreq: true

%description gm2
The gcc-gm2 package provides support for compiling Modula-2
programs with the GNU Compiler Collection.

%description -l zh_CN.UTF-8 gm2
gcc-gm2包支持使用GNU编译器集合编译Modula-2程序。

%package -n libgm2
Summary: Modula-2 runtime
Summary (zh_CN.UTF-8): Modula-2运行时
Autoreq: true

%description -n libgm2
This package contains Modula-2 shared libraries which are needed to run
Modula-2 dynamically linked programs.

%description -l zh_CN.UTF-8 -n libgm2
此包包含运行Modula-2动态链接程序所需的Modula-2共享库。

%package -n libgm2-static
Summary: Static Modula-2 libraries
Summary (zh_CN.UTF-8): 静态模块化2库
Requires: libgm2 = %{version}-%{release}
Requires: gcc-gm2 = %{version}-%{release}

%description -n libgm2-static
This package contains static Modula-2 libraries.

%description -l zh_CN.UTF-8 -n libgm2-static
此包包含静态Modula-2库。

%package gcobol
Summary: COBOL support
Summary (zh_CN.UTF-8): COBOL支持
Requires: gcc = %{version}-%{release}
Requires: gcc-c++ = %{version}-%{release}
Requires: libgcobol = %{version}-%{release}
Autoreq: true

%description gcobol
The gcc-gcobol package provides support for compiling COBOL
programs with the GNU Compiler Collection.

%description -l zh_CN.UTF-8 gcobol
gcc gcobol包支持使用GNU编译器集合编译COBOL程序。

%package -n libgcobol
Summary: COBOL runtime
Summary (zh_CN.UTF-8): COBOL运行时
Autoreq: true

%description -n libgcobol
This package contains COBOL shared libraries which are needed to run
COBOL dynamically linked programs.

%description -l zh_CN.UTF-8 -n libgcobol
此包包含运行COBOL动态链接程序所需的COBOL共享库。

%package -n libgcobol-static
Summary: Static COBOL libraries
Summary (zh_CN.UTF-8): 静态COBOL库
Requires: libgcobol = %{version}-%{release}
Requires: gcc-gcobol = %{version}-%{release}

%description -n libgcobol-static
This package contains static COBOL libraries.

%description -l zh_CN.UTF-8 -n libgcobol-static
此包包含静态COBOL库。

%package algol68
Summary: Algol 68 support
Summary (zh_CN.UTF-8): Algol 68支持
Requires: gcc = %{version}-%{release}
Requires: libga68 = %{version}-%{release}
Autoreq: true

%description algol68
The gcc-algol68 package provides support for compiling Algol 68
programs with the GNU Compiler Collection.

%description -l zh_CN.UTF-8 algol68
gcc-algol68包支持使用GNU编译器集合编译Algol 68程序。

%package -n libga68
Summary: Algol 68 runtime
Summary (zh_CN.UTF-8): Algol 68运行时
Autoreq: true

%description -n libga68
This package contains Algol 68 shared libraries which are needed to run
Algol 68 dynamically linked programs.

%description -l zh_CN.UTF-8 -n libga68
此包包含运行Algol 68动态链接程序所需的Algol 68共享库。

%package -n libga68-static
Summary: Static Algol 68 libraries
Summary (zh_CN.UTF-8): 静态Algol 68库
Requires: libga68 = %{version}-%{release}
Requires: gcc-algol68 = %{version}-%{release}

%description -n libga68-static
This package contains static Algol 68 libraries.

%description -l zh_CN.UTF-8 -n libga68-static
此包包含静态Algol 68库。

%package -n libgomp
Summary: GCC OpenMP v5.2 shared support library
Summary (zh_CN.UTF-8): GCC OpenMP v5.2共享支持库

%description -n libgomp
This package contains GCC shared support library which is needed
for OpenMP v5.2 support.

%description -l zh_CN.UTF-8 -n libgomp
此软件包包含GCC共享支持库，这是OpenMP v5.2支持所必需的。

%package -n libgomp-offload-nvptx
Summary: GCC OpenMP v5.2 plugin for offloading to NVPTX
Summary (zh_CN.UTF-8): GCC OpenMP v5.2插件，用于卸载到NVPTX
Requires: libgomp = %{version}-%{release}

%description -n libgomp-offload-nvptx
This package contains libgomp plugin for offloading to NVidia
PTX.  The plugin needs libcuda.so.1 shared library that has to be
installed separately.

%description -l zh_CN.UTF-8 -n libgomp-offload-nvptx
此包包含用于卸载到NVidiaPTX的libgomp插件。该插件需要libcuda.so.1共享库，必须单独安装。

%package -n libgomp-offload-amdgcn
Summary: GCC OpenMP v5.2 plugin for offloading to AMD GCN
Summary (zh_CN.UTF-8): GCC OpenMP v5.2插件，用于卸载到AMD GCN
Requires: libgomp = %{version}-%{release}
%if 0%{?fedora:1}
Requires: rocm-runtime >= 6.0.0
%endif

%description -n libgomp-offload-amdgcn
This package contains libgomp plugin for offloading to AMD ROCm capable
devices.

%description -l zh_CN.UTF-8 -n libgomp-offload-amdgcn
此软件包包含libgomp插件，用于卸载到AMD ROCm功能设备。

%package gdb-plugin
Summary: GCC plugin for GDB
Summary (zh_CN.UTF-8): GDB的GCC插件
Requires: gcc = %{version}-%{release}

%description gdb-plugin
This package contains GCC plugin for GDB C expression evaluation.

%description -l zh_CN.UTF-8 gdb-plugin
此包包含用于GDB C表达式求值的GCC插件。

%package -n libgccjit
Summary: Library for embedding GCC inside programs and libraries
Summary (zh_CN.UTF-8): 用于在程序和库中嵌入GCC的库
Requires: gcc = %{version}-%{release}

%description -n libgccjit
This package contains shared library with GCC JIT front-end.

%description -l zh_CN.UTF-8 -n libgccjit
此包包含与GCC JIT前端共享的库。

%package -n libgccjit-devel
Summary: Support for embedding GCC inside programs and libraries
Summary (zh_CN.UTF-8): 支持在程序和库中嵌入GCC
%if 0%{?fedora} > 27 || 0%{?rhel} > 7
BuildRequires: python3-sphinx
%else
BuildRequires: python-sphinx
%endif
Requires: libgccjit = %{version}-%{release}

%description -n libgccjit-devel
This package contains header files and documentation for GCC JIT front-end.

%description -l zh_CN.UTF-8 -n libgccjit-devel
此包包含GCC JIT前端的头文件和文档。

%package -n libgdiagnostics
Summary: Library for emitting diagnostics
Summary (zh_CN.UTF-8): 用于发布诊断的库

%description -n libgdiagnostics
This package contains libgdiagnostics shared library and sarif-replay program.

%description -l zh_CN.UTF-8 -n libgdiagnostics
此包包含libgdiagnostics共享库和sarif重播程序。

%package -n libgdiagnostics-devel
Summary: Support for emitting diagnostics
Summary (zh_CN.UTF-8): 支持发射诊断
Requires: libgdiagnostics = %{version}-%{release}

%description -n libgdiagnostics-devel
This package contains header files and documentation for the libgdiagnostics
library.

%description -l zh_CN.UTF-8 -n libgdiagnostics-devel
此包包含libgdiagnostics库的头文件和文档。

%package -n libquadmath
Summary: GCC __float128 shared support library
Summary (zh_CN.UTF-8): GCC __float128共享支持库

%description -n libquadmath
This package contains GCC shared support library which is needed
for __float128 math support and for Fortran REAL*16 support.

%description -l zh_CN.UTF-8 -n libquadmath
此包包含GCC共享支持库，这是__float128数学支持和Fortran REAL*16支持所必需的。

%package -n libquadmath-devel
Summary: GCC __float128 support
Summary (zh_CN.UTF-8): GCC __float128支持
Requires: libquadmath = %{version}-%{release}
Requires: gcc = %{version}-%{release}

%description -n libquadmath-devel
This package contains headers for building Fortran programs using
REAL*16 and programs using __float128 math.

%description -l zh_CN.UTF-8 -n libquadmath-devel
此包包含使用REAL*16构建Fortran程序和使用__float128 math构建程序的头文件。

%package -n libquadmath-static
Summary: Static libraries for __float128 support
Summary (zh_CN.UTF-8): 支持__float128的静态库
Requires: libquadmath-devel = %{version}-%{release}

%description -n libquadmath-static
This package contains static libraries for building Fortran programs
using REAL*16 and programs using __float128 math.

%description -l zh_CN.UTF-8 -n libquadmath-static
此包包含用于使用REAL*16构建Fortran程序和使用__float128 math构建程序的静态库。

%package -n libitm
Summary: The GNU Transactional Memory library
Summary (zh_CN.UTF-8): GNU事务内存库

%description -n libitm
This package contains the GNU Transactional Memory library
which is a GCC transactional memory support runtime library.

%description -l zh_CN.UTF-8 -n libitm
此包包含GNU事务内存库，这是一个GCC事务内存支持运行时库。

%package -n libitm-devel
Summary: The GNU Transactional Memory support
Summary (zh_CN.UTF-8): GNU事务内存支持
Requires: libitm = %{version}-%{release}
Requires: gcc = %{version}-%{release}

%description -n libitm-devel
This package contains headers and support files for the
GNU Transactional Memory library.

%description -l zh_CN.UTF-8 -n libitm-devel
此包包含GNU事务内存库的头文件和支持文件。

%package -n libitm-static
Summary: The GNU Transactional Memory static library
Summary (zh_CN.UTF-8): GNU事务内存静态库
Requires: libitm-devel = %{version}-%{release}

%description -n libitm-static
This package contains GNU Transactional Memory static libraries.

%description -l zh_CN.UTF-8 -n libitm-static
此软件包包含GNU事务内存静态库。

%package -n libatomic
Summary: The GNU Atomic library
Summary (zh_CN.UTF-8): GNU原子库

%description -n libatomic
This package contains the GNU Atomic library
which is a GCC support runtime library for atomic operations not supported
by hardware.

%description -l zh_CN.UTF-8 -n libatomic
此包包含GNU Atomic库，这是一个GCC支持的运行时库，用于硬件不支持的原子操作。

%package -n libasan
Summary: The Address Sanitizer runtime library
Summary (zh_CN.UTF-8): Address Sanitizer运行时库

%description -n libasan
This package contains the Address Sanitizer library
which is used for -fsanitize=address instrumented programs.

%description -l zh_CN.UTF-8 -n libasan
此包包含用于-fsanitize=地址检测程序的Address Sanitizer库。

%package -n libasan-static
Summary: The Address Sanitizer static library
Summary (zh_CN.UTF-8): 地址消毒器静态库
Requires: libasan = %{version}-%{release}

%description -n libasan-static
This package contains Address Sanitizer static runtime library.

%description -l zh_CN.UTF-8 -n libasan-static
此包包含Address Sanitizer静态运行时库。

%package -n libhwasan
Summary: The Hardware-assisted Address Sanitizer runtime library
Summary (zh_CN.UTF-8): 硬件辅助地址消毒器运行库

%description -n libhwasan
This package contains the Hardware-assisted Address Sanitizer library
which is used for -fsanitize=hwaddress instrumented programs.

%description -l zh_CN.UTF-8 -n libhwasan
此包包含用于-fsanitize=hwaddress检测程序的硬件辅助地址净化库。

%package -n libhwasan-static
Summary: The Hardware-assisted Address Sanitizer static library
Summary (zh_CN.UTF-8): 硬件辅助地址消毒器静态库
Requires: libhwasan = %{version}-%{release}

%description -n libhwasan-static
This package contains Hardware-assisted Address Sanitizer static runtime
library.

%description -l zh_CN.UTF-8 -n libhwasan-static
此包包含硬件辅助的地址消毒器静态运行时库。

%package -n libtsan
Summary: The Thread Sanitizer runtime library
Summary (zh_CN.UTF-8): Thread Sanitizer运行库

%description -n libtsan
This package contains the Thread Sanitizer library
which is used for -fsanitize=thread instrumented programs.

%description -l zh_CN.UTF-8 -n libtsan
此包包含用于-fsanitize=线程检测程序的线程清理器库。

%package -n libtsan-static
Summary: The Thread Sanitizer static library
Summary (zh_CN.UTF-8): Thread Sanitizer静态库
Requires: libtsan = %{version}-%{release}

%description -n libtsan-static
This package contains Thread Sanitizer static runtime library.

%description -l zh_CN.UTF-8 -n libtsan-static
此包包含Thread Sanitizer静态运行时库。

%package -n libubsan
Summary: The Undefined Behavior Sanitizer runtime library
Summary (zh_CN.UTF-8): Undefined Behavior Sanitizer运行时库

%description -n libubsan
This package contains the Undefined Behavior Sanitizer library
which is used for -fsanitize=undefined instrumented programs.

%description -l zh_CN.UTF-8 -n libubsan
此包包含用于-fsanitize=Undefined检测程序的Undefined Behavior Sanitizer库。

%package -n libubsan-static
Summary: The Undefined Behavior Sanitizer static library
Summary (zh_CN.UTF-8): 未定义行为消毒器静态库
Requires: libubsan = %{version}-%{release}

%description -n libubsan-static
This package contains Undefined Behavior Sanitizer static runtime library.

%description -l zh_CN.UTF-8 -n libubsan-static
此包包含未定义的行为消毒器静态运行时库。

%package -n liblsan
Summary: The Leak Sanitizer runtime library
Summary (zh_CN.UTF-8): 泄漏消毒器运行库

%description -n liblsan
This package contains the Leak Sanitizer library
which is used for -fsanitize=leak instrumented programs.

%description -l zh_CN.UTF-8 -n liblsan
此包包含用于-fsanitize=泄漏检测程序的泄漏消毒器库。

%package -n liblsan-static
Summary: The Leak Sanitizer static library
Summary (zh_CN.UTF-8): 泄漏消毒器静态库
Requires: liblsan = %{version}-%{release}

%description -n liblsan-static
This package contains Leak Sanitizer static runtime library.

%description -l zh_CN.UTF-8 -n liblsan-static
此软件包包含Leak Sanitizer静态运行时库。

%package -n cpp
Summary: The C Preprocessor
Summary (zh_CN.UTF-8): C预处理器
Requires: filesystem >= 3
Provides: /lib/cpp
Autoreq: true

%description -n cpp
Cpp is the GNU C-Compatible Compiler Preprocessor.
Cpp is a macro processor which is used automatically
by the C compiler to transform your program before actual
compilation. It is called a macro processor because it allows
you to define macros, abbreviations for longer
constructs.

The C preprocessor provides four separate functionalities: the
inclusion of header files (files of declarations that can be
substituted into your program); macro expansion (you can define macros,
and the C preprocessor will replace the macros with their definitions
throughout the program); conditional compilation (using special
preprocessing directives, you can include or exclude parts of the
program according to various conditions); and line control (if you use
a program to combine or rearrange source files into an intermediate
file which is then compiled, you can use line control to inform the
compiler about where each source line originated).

You should install this package if you are a C programmer and you use
macros.

%description -l zh_CN.UTF-8 -n cpp
Cpp是GNU C兼容编译器预处理器。Cpp是一个宏处理器，C编译器会自动使用它在实际编译之前转换程序。它被称为宏处理器，因为它允许您定义宏，即长指令的缩写。C预处理器提供四个独立的功能：包含头文件（可以替换到程序中的声明文件）；宏扩展（您可以定义宏，C预处理器将在整个程序中用宏的定义替换宏）；条件编译（使用特殊的预处理指令，可以根据各种条件包含或排除程序的某些部分）；以及行控制（如果您使用程序将源文件组合或重新排列为中间文件，然后进行编译，则可以使用行控制通知编译器每行源代码的来源）。如果您是C程序员并且使用宏，则应该安装此软件包。

%package gnat
Summary: Ada 83, 95, 2005 and 2012 support for GCC
Summary (zh_CN.UTF-8): Ada 83、95、2005和2012对GCC的支持
Requires: gcc = %{version}-%{release}
Requires: libgnat = %{version}-%{release}, libgnat-devel = %{version}-%{release}
Autoreq: true

%description gnat
GNAT is a GNU Ada 83, 95, 2005 and 2012 front-end to GCC. This package includes
development tools, the documents and Ada compiler.

%description -l zh_CN.UTF-8 gnat
GNAT是GCC的GNU Ada 83,952005和2012前端。该软件包包括开发工具、文档和Ada编译器。

%package -n libgnat
Summary: GNU Ada 83, 95, 2005 and 2012 runtime shared libraries
Summary (zh_CN.UTF-8): GNU Ada 83,952005和2012运行时共享库
Autoreq: true

%description -n libgnat
GNAT is a GNU Ada 83, 95, 2005 and 2012 front-end to GCC. This package includes
shared libraries, which are required to run programs compiled with the GNAT.

%description -l zh_CN.UTF-8 -n libgnat
GNAT是GCC的GNU Ada 83,952005和2012前端。此包包含共享库，这些库是运行使用GNAT编译的程序所必需的。

%package -n libgnat-devel
Summary: GNU Ada 83, 95, 2005 and 2012 libraries
Summary (zh_CN.UTF-8): GNU Ada 83、95、2005和2012库
Autoreq: true

%description -n libgnat-devel
GNAT is a GNU Ada 83, 95, 2005 and 2012 front-end to GCC. This package includes
libraries, which are required to compile with the GNAT.

%description -l zh_CN.UTF-8 -n libgnat-devel
GNAT是GCC的GNU Ada 83,952005和2012前端。此包包括与GNAT编译所需的库。

%package -n libgnat-static
Summary: GNU Ada 83, 95, 2005 and 2012 static libraries
Summary (zh_CN.UTF-8): GNU Ada 83,952005和2012静态库
Requires: libgnat-devel = %{version}-%{release}
Autoreq: true

%description -n libgnat-static
GNAT is a GNU Ada 83, 95, 2005 and 2012 front-end to GCC. This package includes
static libraries.

%description -l zh_CN.UTF-8 -n libgnat-static
GNAT是GCC的GNU Ada 83,952005和2012前端。此包包括静态库。

%package go
Summary: Go support
Summary (zh_CN.UTF-8): Go支持
Requires: gcc = %{version}-%{release}
Requires: libgo = %{version}-%{release}
Requires: libgo-devel = %{version}-%{release}
Requires(post): %{_sbindir}/update-alternatives
Requires(postun): %{_sbindir}/update-alternatives
Provides: gccgo = %{version}-%{release}
Autoreq: true

%description go
The gcc-go package provides support for compiling Go programs
with the GNU Compiler Collection.

%description -l zh_CN.UTF-8 go
gcc-go包支持使用GNU编译器集合编译go程序。

%package -n libgo
Summary: Go runtime
Summary (zh_CN.UTF-8): Go运行时
Autoreq: true

%description -n libgo
This package contains Go shared library which is needed to run
Go dynamically linked programs.

%description -l zh_CN.UTF-8 -n libgo
此包包含运行Go动态链接程序所需的Go共享库。

%package -n libgo-devel
Summary: Go development libraries
Summary (zh_CN.UTF-8): Go开发库
Requires: libgo = %{version}-%{release}
Autoreq: true

%description -n libgo-devel
This package includes libraries and support files for compiling
Go programs.

%description -l zh_CN.UTF-8 -n libgo-devel
此软件包包括用于编译Go程序的库和支持文件。

%package -n libgo-static
Summary: Static Go libraries
Summary (zh_CN.UTF-8): 静态Go库
Requires: libgo = %{version}-%{release}
Requires: gcc = %{version}-%{release}

%description -n libgo-static
This package contains static Go libraries.

%description -l zh_CN.UTF-8 -n libgo-static
此包包含静态Go库。

%package plugin-devel
Summary: Support for compiling GCC plugins
Summary (zh_CN.UTF-8): 支持编译GCC插件
Requires: gcc = %{version}-%{release}
Requires: gmp-devel >= 4.1.2-8, mpfr-devel >= 3.1.0, libmpc-devel >= 0.8.1

%description plugin-devel
This package contains header files and other support files
for compiling GCC plugins.  The GCC plugin ABI is currently
not stable, so plugins must be rebuilt any time GCC is updated.

%description -l zh_CN.UTF-8 plugin-devel
此包包含用于编译GCC插件的头文件和其他支持文件。GCC插件ABI目前不稳定，因此每次更新GCC时都必须重建插件。

%package offload-nvptx
Summary: Offloading compiler to NVPTX
Summary (zh_CN.UTF-8): 将编译器卸载到NVPTX
Requires: gcc = %{version}-%{release}
Requires: libgomp-offload-nvptx = %{version}-%{release}

%description offload-nvptx
The gcc-offload-nvptx package provides offloading support for
NVidia PTX.  OpenMP and OpenACC programs linked with -fopenmp will
by default add PTX code into the binaries, which can be offloaded
to NVidia PTX capable devices if available.

%description -l zh_CN.UTF-8 offload-nvptx
gcc卸载nvptx包为NVidia PTX提供卸载支持。默认情况下，与-fopenmp链接的OpenMP和OpenACC程序会将PTX代码添加到二进制文件中，如果可用，可以将其卸载到支持NVidia PTX的设备上。

%package offload-amdgcn
Summary: Offloading compiler to AMD GCN
Summary (zh_CN.UTF-8): 将编译器卸载到AMD GCN
Requires: gcc = %{version}-%{release}
Requires: libgomp-offload-amdgcn = %{version}-%{release}
Requires: llvm >= 15, lld >= 15

%description offload-amdgcn
The gcc-offload-amdgcn package provides offloading support for
AMD GCN.  OpenMP and OpenACC programs linked with -fopenmp will
by default add GCN code into the binaries, which can be offloaded
to AMD ROCm capable devices if available.

%description -l zh_CN.UTF-8 offload-amdgcn
gcc卸载amdgcn包为AMD GCN提供卸载支持。默认情况下，与-fopenmp链接的OpenMP和OpenACC程序会将GCN代码添加到二进制文件中，如果可用，可以将其卸载到支持AMD ROCm的设备上。

%package plugin-annobin
Summary: The annobin plugin for gcc, built by the installed version of gcc
Summary (zh_CN.UTF-8): gcc的annobin插件，由安装的gcc版本构建
Requires: gcc = %{version}-%{release}
%if %{build_annobin_plugin}
BuildRequires: annobin-plugin-gcc >= 10.62, rpm-devel, binutils-devel, xz
%endif

%description plugin-annobin
This package adds a version of the annobin plugin for gcc.  This version
of the plugin is explicitly built by the same version of gcc that is installed
so that there cannot be any synchronization problems.

%description -l zh_CN.UTF-8 plugin-annobin
此包为gcc添加了annobin插件的一个版本。此版本的插件是由安装的同一版本的gcc显式构建的，因此不会出现任何同步问题。

%package -n cross-gcc-aarch64
Summary: Cross targeted AArch64 gcc for developer use.  Not intended for production.
Summary (zh_CN.UTF-8): 跨目标AArch64gcc供开发人员使用。不打算用于生产。
Provides: cross-gcc-aarch64 = %{version}-%{release}
%if %{build_cross}
%if 0%{?fedora:1}%{?eln:1}
Requires: binutils-aarch64-linux-gnu >= 2.41
BuildRequires: binutils-aarch64-linux-gnu >= 2.41
%else
Requires: cross-binutils-aarch64 >= 2.41
BuildRequires: cross-binutils-aarch64 >= 2.41
%endif
BuildRequires: sysroot-aarch64-%{sysroot_dist}-glibc >= 2.39
%endif
# Don't provide e.g. liblto_plugin.so()(64bit).
AutoReqProv: no

%description -n cross-gcc-aarch64
This package contains a version of gcc that can compile code for AArch64
(cross compiler).  This cross compiler is intended for developers to use
during application development.  This cross compiler is not intended for
production use, and output binary artifacts should not be used in
production.  Generated binary artifacts contain binary annotations that
mark them as cross compiled.

%description -l zh_CN.UTF-8 -n cross-gcc-aarch64
此包包含一个可以为AArch64（交叉编译器）编译代码的gcc版本。此交叉编译器旨在供开发人员在应用程序开发过程中使用。此交叉编译器不适用于生产环境，输出二进制工件不应用于生产环境。生成的二进制工件包含二进制注释，将其标记为交叉编译。

%package -n cross-gcc-c++-aarch64
Summary: Cross targeted AArch64 gcc-c++ for developer use.  Not intended for production.
Summary (zh_CN.UTF-8): 跨目标AArch64 gcc-c++供开发人员使用。不打算用于生产。
Provides: cross-gcc-c++-aarch64 = %{version}-%{release}
%if %{build_cross}
Requires: cross-gcc-aarch64 = %{version}-%{release}
%endif
# ??? Otherwise this subpackage couldn't be installed, depends on libm.so
# and libgcc_s.so
AutoReqProv: no

%description -n cross-gcc-c++-aarch64
This package contains a version of g++ that can compile code for AArch64
(cross compiler).  This cross compiler is intended for developers to use
during application development.  This cross compiler is not intended for
production use, and output binary artifacts should not be used in
production.  Generated binary artifacts contain binary annotations that
mark them as cross compiled.

%description -l zh_CN.UTF-8 -n cross-gcc-c++-aarch64
此包包含一个g++版本，可以为AArch64（交叉编译器）编译代码。此交叉编译器旨在供开发人员在应用程序开发过程中使用。此交叉编译器不适用于生产环境，输出二进制工件不应用于生产环境。生成的二进制工件包含二进制注释，将其标记为交叉编译。

%package -n cross-gcc-plugin-aarch64
Summary: Plugin headers for cross targeted AArch64 gcc for developer use.  Not intended for production.
Summary (zh_CN.UTF-8): 跨目标AArch64-gcc的插件头供开发人员使用。不打算用于生产。
Provides: cross-gcc-plugin-aarch64 = %{version}-%{release}
%if %{build_cross}
Requires: cross-gcc-aarch64 = %{version}-%{release}
%endif
AutoReqProv: no

%description -n cross-gcc-plugin-aarch64
This package contains header files and other support files for compiling GCC
plugins for use with the non-production AArch64 cross compiler.

%description -l zh_CN.UTF-8 -n cross-gcc-plugin-aarch64
此包包含用于编译GCCplugins以与非生产AArch64交叉编译器一起使用的头文件和其他支持文件。

%package -n cross-gcc-ppc64le
Summary: Cross targeted PPC64le gcc for developer use.  Not intended for production.
Summary (zh_CN.UTF-8): 跨目标PPC64le-gcc供开发人员使用。不打算用于生产。
Provides: cross-gcc-ppc64le = %{version}-%{release}
%if %{build_cross}
%if 0%{?fedora:1}%{?eln:1}
Requires: binutils-powerpc64le-linux-gnu >= 2.41
BuildRequires: binutils-powerpc64le-linux-gnu >= 2.41
%else
Requires: cross-binutils-ppc64le >= 2.41
BuildRequires: cross-binutils-ppc64le >= 2.41
%endif
BuildRequires: sysroot-ppc64le-%{sysroot_dist}-glibc >= 2.39
%endif
# Don't provide e.g. liblto_plugin.so()(64bit).
AutoReqProv: no

%description -n cross-gcc-ppc64le
This package contains a version of gcc that can compile code for PPC64le
(cross compiler).  This cross compiler is intended for developers to use
during application development.  This cross compiler is not intended for
production use, and output binary artifacts should not be used in
production.  Generated binary artifacts contain binary annotations that
mark them as cross compiled.

%description -l zh_CN.UTF-8 -n cross-gcc-ppc64le
此包包含一个可以编译PPC64le（交叉编译器）代码的gcc版本。此交叉编译器旨在供开发人员在应用程序开发过程中使用。此交叉编译器不适用于生产环境，输出二进制工件不应用于生产环境。生成的二进制工件包含二进制注释，将其标记为交叉编译。

%package -n cross-gcc-c++-ppc64le
Summary: Cross targeted PPC64le gcc-c++ for developer use.  Not intended for production.
Summary (zh_CN.UTF-8): 跨目标PPC64le gcc-c++供开发人员使用。不打算用于生产。
Provides: cross-gcc-c++-ppc64le = %{version}-%{release}
%if %{build_cross}
Requires: cross-gcc-ppc64le = %{version}-%{release}
%endif
# ??? Otherwise this subpackage couldn't be installed, depends on libm.so
# and libgcc_s.so
AutoReqProv: no

%description -n cross-gcc-c++-ppc64le
This package contains a version of g++ that can compile code for PPC64le
(cross compiler).  This cross compiler is intended for developers to use
during application development.  This cross compiler is not intended for
production use, and output binary artifacts should not be used in
production.  Generated binary artifacts contain binary annotations that
mark them as cross compiled.

%description -l zh_CN.UTF-8 -n cross-gcc-c++-ppc64le
此包包含一个g++版本，可以编译PPC64le（交叉编译器）的代码。此交叉编译器旨在供开发人员在应用程序开发过程中使用。此交叉编译器不适用于生产环境，输出二进制工件不应用于生产环境。生成的二进制工件包含二进制注释，将其标记为交叉编译。

%package -n cross-gcc-plugin-ppc64le
Summary: Plugin headers for cross targeted PPC64le gcc for developer use.  Not intended for production.
Summary (zh_CN.UTF-8): 供开发人员使用的跨目标PPC64le-gcc插件头。不打算用于生产。
Provides: cross-gcc-plugin-ppc64le = %{version}-%{release}
%if %{build_cross}
Requires: cross-gcc-ppc64le = %{version}-%{release}
%endif
AutoReqProv: no

%description -n cross-gcc-plugin-ppc64le
This package contains header files and other support files for compiling GCC
plugins for use with the non-production PPC64le cross compiler.

%description -l zh_CN.UTF-8 -n cross-gcc-plugin-ppc64le
此包包含用于编译GCCplugins以与非生产PPC64le交叉编译器一起使用的头文件和其他支持文件。

%package -n cross-gcc-s390x
Summary: Cross targeted S/390 gcc for developer use.  Not intended for production.
Summary (zh_CN.UTF-8): 跨目标S/390 gcc供开发人员使用。不打算用于生产。
Provides: cross-gcc-s390x = %{version}-%{release}
%if %{build_cross}
%if 0%{?fedora:1}%{?eln:1}
Requires: binutils-s390x-linux-gnu >= 2.41
BuildRequires: binutils-s390x-linux-gnu >= 2.41
%else
Requires: cross-binutils-s390x >= 2.41
BuildRequires: cross-binutils-s390x >= 2.41
%endif
BuildRequires: sysroot-s390x-%{sysroot_dist}-glibc >= 2.39
%endif
# Don't provide e.g. liblto_plugin.so()(64bit).
AutoReqProv: no

%description -n cross-gcc-s390x
This package contains a version of gcc that can compile code for S/390
(cross compiler).  This cross compiler is intended for developers to use
during application development.  This cross compiler is not intended for
production use, and output binary artifacts should not be used in
production.  Generated binary artifacts contain binary annotations that
mark them as cross compiled.

%description -l zh_CN.UTF-8 -n cross-gcc-s390x
此包包含一个可以为S/390（交叉编译器）编译代码的gcc版本。此交叉编译器旨在供开发人员在应用程序开发过程中使用。此交叉编译器不适用于生产环境，输出二进制工件不应用于生产环境。生成的二进制工件包含二进制注释，将其标记为交叉编译。

%package -n cross-gcc-c++-s390x
Summary: Cross targeted S/390 gcc-c++ for developer use.  Not intended for production.
Summary (zh_CN.UTF-8): 跨目标S/390 gcc-c++供开发人员使用。不打算用于生产。
Provides: cross-gcc-c++-s390x = %{version}-%{release}
%if %{build_cross}
Requires: cross-gcc-s390x = %{version}-%{release}
%endif
# ??? Otherwise this subpackage couldn't be installed, depends on libm.so
# and libgcc_s.so
AutoReqProv: no

%description -n cross-gcc-c++-s390x
This package contains a version of g++ that can compile code for S/390
(cross compiler).  This cross compiler is intended for developers to use
during application development.  This cross compiler is not intended for
production use, and output binary artifacts should not be used in
production.  Generated binary artifacts contain binary annotations that
mark them as cross compiled.

%description -l zh_CN.UTF-8 -n cross-gcc-c++-s390x
此软件包包含一个g++版本，可以编译S/390（交叉编译器）的代码。此交叉编译器旨在供开发人员在应用程序开发过程中使用。此交叉编译器不适用于生产环境，输出二进制工件不应用于生产环境。生成的二进制工件包含二进制注释，将其标记为交叉编译。

%package -n cross-gcc-plugin-s390x
Summary: Plugin headers for cross targeted S/390 gcc for developer use.  Not intended for production.
Summary (zh_CN.UTF-8): 供开发人员使用的跨目标S/390-gcc插件头。不打算用于生产。
Provides: cross-gcc-plugin-s390x = %{version}-%{release}
%if %{build_cross}
Requires: cross-gcc-s390x = %{version}-%{release}
%endif
AutoReqProv: no

%description -n cross-gcc-plugin-s390x
This package contains header files and other support files for compiling GCC
plugins for use with the non-production S/390 cross compiler.

%description -l zh_CN.UTF-8 -n cross-gcc-plugin-s390x
此包包含用于编译GCCplugins以与非生产S/390交叉编译器一起使用的头文件和其他支持文件。

%package -n cross-gcc-x86_64
Summary: Cross targeted x86-64 gcc for developer use.  Not intended for production.
Summary (zh_CN.UTF-8): 跨目标x86-64 gcc供开发人员使用。不打算用于生产。
Provides: cross-gcc-x86_64 = %{version}-%{release}
%if %{build_cross}
%if 0%{?fedora:1}%{?eln:1}
Requires: binutils-x86_64-linux-gnu >= 2.41
BuildRequires: binutils-x86_64-linux-gnu >= 2.41
%else
Requires: cross-binutils-x86_64 >= 2.41
BuildRequires: cross-binutils-x86_64 >= 2.41
%endif
BuildRequires: sysroot-x86_64-%{sysroot_dist}-glibc >= 2.39
%endif
# Don't provide e.g. liblto_plugin.so()(64bit).
AutoReqProv: no

%description -n cross-gcc-x86_64
This package contains a version of gcc that can compile code for x86-64
(cross compiler).  This cross compiler is intended for developers to use
during application development.  This cross compiler is not intended for
production use, and output binary artifacts should not be used in
production.  Generated binary artifacts contain binary annotations that
mark them as cross compiled.

%description -l zh_CN.UTF-8 -n cross-gcc-x86_64
此包包含一个可以编译x86-64（交叉编译器）代码的gcc版本。此交叉编译器旨在供开发人员在应用程序开发过程中使用。此交叉编译器不适用于生产环境，输出二进制工件不应用于生产环境。生成的二进制工件包含二进制注释，将其标记为交叉编译。

%package -n cross-gcc-c++-x86_64
Summary: Cross targeted x86-64 gcc-c++ for developer use.  Not intended for production.
Summary (zh_CN.UTF-8): 跨目标x86-64 gcc-c++供开发人员使用。不打算用于生产。
Provides: cross-gcc-c++-x86_64 = %{version}-%{release}
%if %{build_cross}
Requires: cross-gcc-x86_64 = %{version}-%{release}
%endif
# ??? Otherwise this subpackage couldn't be installed, depends on libm.so
# and libgcc_s.so
AutoReqProv: no

%description -n cross-gcc-c++-x86_64
This package contains a version of g++ that can compile code for x86-64
(cross compiler).  This cross compiler is intended for developers to use
during application development.  This cross compiler is not intended for
production use, and output binary artifacts should not be used in
production.  Generated binary artifacts contain binary annotations that
mark them as cross compiled.

%description -l zh_CN.UTF-8 -n cross-gcc-c++-x86_64
此包包含一个g++版本，可以编译x86-64（交叉编译器）的代码。此交叉编译器旨在供开发人员在应用程序开发过程中使用。此交叉编译器不适用于生产环境，输出二进制工件不应用于生产环境。生成的二进制工件包含二进制注释，将其标记为交叉编译。

%package -n cross-gcc-plugin-x86_64
Summary: Plugin headers for cross targeted x86-64 gcc for developer use.  Not intended for production.
Summary (zh_CN.UTF-8): 用于跨目标x86-64gcc的插件头供开发人员使用。不打算用于生产。
Provides: cross-gcc-plugin-x86_64 = %{version}-%{release}
%if %{build_cross}
Requires: cross-gcc-x86_64 = %{version}-%{release}
%endif
AutoReqProv: no

%description -n cross-gcc-plugin-x86_64
This package contains header files and other support files for compiling GCC
plugins for use with the non-production x86-64 cross compiler.

%description -l zh_CN.UTF-8 -n cross-gcc-plugin-x86_64
此包包含用于编译GCCplugins以与非生产x86-64交叉编译器一起使用的头文件和其他支持文件。

%package -n %{sysroot_package_arch}-libgcc
Summary: Sysroot package for libgcc, %{_arch} architecture
Summary (zh_CN.UTF-8): libgcc的Sysroot包，%{_arch}架构
BuildArch: noarch
Provides: sysroot-%{_arch}-libgcc
# The files are not usable for execution, so do not provide nor
# require anything.
AutoReqProv: no

%description -n %{sysroot_package_arch}-libgcc
This package contains development files for the libgcc package
that can be installed across architectures.

%description -l zh_CN.UTF-8 -n %{sysroot_package_arch}-libgcc
此包包含可跨体系结构安装的libgcc包的开发文件。

%package -n %{sysroot_package_arch}-libgomp
Summary: Sysroot package for libgomp, %{_arch} architecture
Summary (zh_CN.UTF-8): libgomp的Sysroot包，%{_arch}架构
BuildArch: noarch
Provides: sysroot-%{_arch}-libgomp
# The files are not usable for execution, so do not provide nor
# require anything.
AutoReqProv: no

%description -n %{sysroot_package_arch}-libgomp
This package contains development files for the libgomp package
that can be installed across architectures.

%description -l zh_CN.UTF-8 -n %{sysroot_package_arch}-libgomp
此包包含可跨架构安装的libgomp包的开发文件。

%package -n %{sysroot_package_arch}-libstdc++
Summary: Sysroot package for libstdc++, %{_arch} architecture
Summary (zh_CN.UTF-8): libstdc++的Sysroot包，%{_arch}架构
BuildArch: noarch
Provides: sysroot-%{_arch}-libstdc++
# The files are not usable for execution, so do not provide nor
# require anything.
AutoReqProv: no

%description -n %{sysroot_package_arch}-libstdc++
This package contains development files for the libstdc++ package
that can be installed across architectures.

%description -l zh_CN.UTF-8 -n %{sysroot_package_arch}-libstdc++
此包包含可跨体系结构安装的libstdc++包的开发文件。

%package -n %{sysroot_package_arch}-libatomic
Summary: Sysroot package for libatomic, %{_arch} architecture
Summary (zh_CN.UTF-8): 用于libatomic、%{_arch}架构的Sysroot包
BuildArch: noarch
Provides: sysroot-%{_arch}-libatomic
# The files are not usable for execution, so do not provide nor
# require anything.
AutoReqProv: no

%description -n %{sysroot_package_arch}-libatomic
This package contains development files for the libatomic package
that can be installed across architectures.

%description -l zh_CN.UTF-8 -n %{sysroot_package_arch}-libatomic
此包包含可跨体系结构安装的libatomic包的开发文件。

%package -n %{sysroot_package_arch}-libitm
Summary: Sysroot package for libitm, %{_arch} architecture
Summary (zh_CN.UTF-8): libitm的Sysroot包，%{_arch}架构
BuildArch: noarch
Provides: sysroot-%{_arch}-libitm
# The files are not usable for execution, so do not provide nor
# require anything.
AutoReqProv: no

%description -n %{sysroot_package_arch}-libitm
This package contains development files for the libitm package
that can be installed across architectures.

%description -l zh_CN.UTF-8 -n %{sysroot_package_arch}-libitm
此包包含可跨体系结构安装的libitm包的开发文件。

%package -n %{sysroot_package_arch}-libsanitizer
Summary: Sysroot package for sanitizer libraries, %{_arch} architecture
Summary (zh_CN.UTF-8): 消毒剂库的Sysroot包，%{_arch}架构
BuildArch: noarch
Provides: sysroot-%{_arch}-libsanitizer
# The files are not usable for execution, so do not provide nor
# require anything.
AutoReqProv: no

%description -n %{sysroot_package_arch}-libsanitizer
This package contains development files for the sanitizer library packages
that can be installed across architectures.

%description -l zh_CN.UTF-8 -n %{sysroot_package_arch}-libsanitizer
此包包含可跨体系结构安装的消毒剂库包的开发文件。

%package -n %{sysroot_package_arch}-test-support
Summary: GCC testsuite support files, %{_arch} architecture
Summary (zh_CN.UTF-8): GCC测试套件支持文件，%{_arch}架构
BuildArch: noarch
Provides: sysroot-%{_arch}-test-support
# The files are not usable for execution, so do not provide nor
# require anything.
AutoReqProv: no

%description -n %{sysroot_package_arch}-test-support
This package contains files from the GCC build to support running the GCC
testsuites that can be installed across architectures.

%description -l zh_CN.UTF-8 -n %{sysroot_package_arch}-test-support
此包包含GCC构建中的文件，以支持运行可以跨架构安装的GCC测试套件。

%prep
%setup -q -n gcc-%{version}-%{DATE} -a 1 -a 2 -a 3
%autopatch -p0 -m 0 -M 4
%if %{build_isl}
%autopatch -p0 -m 5 -M 6
%endif
%if %{build_libstdcxx_docs}
%autopatch -p0 7
%endif
%autopatch -p0 -m 8 -M 9
%if 0%{?fedora} >= 29 || 0%{?rhel} > 7
%autopatch -p0 10
%endif
%autopatch -p0 -m 11 -M 99
touch -r isl-0.24/m4/ax_prog_cxx_for_build.m4 isl-0.24/m4/ax_prog_cc_for_build.m4

%if 0%{?rhel} >= 9
%autopatch -p1 100
%endif

%ifarch %{arm}
rm -f gcc/testsuite/go.test/test/fixedbugs/issue19182.go
%endif
rm -f libphobos/testsuite/libphobos.gc/forkgc2.d
#rm -rf libphobos/testsuite/libphobos.gc

echo 'Magic %{version}-%{gcc_release}' > gcc/DEV-PHASE.native
echo 'Magic %{version}-%{gcc_release} cross from %{_arch}' > gcc/DEV-PHASE.cross
cp -p gcc/DEV-PHASE{.native,}

./contrib/gcc_update --touch

LC_ALL=C sed -i -e 's/\xa0/ /' gcc/doc/options.texi

sed -i -e 's/Common Driver Var(flag_report_bug)/& Init(1)/' gcc/common.opt
sed -i -e 's/m_report_bug = false;/m_report_bug = true;/' gcc/diagnostics/context.cc

%ifarch ppc
if [ -d libstdc++-v3/config/abi/post/powerpc64-linux-gnu ]; then
  mkdir -p libstdc++-v3/config/abi/post/powerpc64-linux-gnu/64
  mv libstdc++-v3/config/abi/post/powerpc64-linux-gnu/{,64/}baseline_symbols.txt
  mv libstdc++-v3/config/abi/post/powerpc64-linux-gnu/{32/,}baseline_symbols.txt
  rm -rf libstdc++-v3/config/abi/post/powerpc64-linux-gnu/32
fi
%endif
%ifarch sparc
if [ -d libstdc++-v3/config/abi/post/sparc64-linux-gnu ]; then
  mkdir -p libstdc++-v3/config/abi/post/sparc64-linux-gnu/64
  mv libstdc++-v3/config/abi/post/sparc64-linux-gnu/{,64/}baseline_symbols.txt
  mv libstdc++-v3/config/abi/post/sparc64-linux-gnu/{32/,}baseline_symbols.txt
  rm -rf libstdc++-v3/config/abi/post/sparc64-linux-gnu/32
fi
%endif

# This test causes fork failures, because it spawns way too many threads
rm -f gcc/testsuite/go.test/test/chan/goroutines.go

%build

# Undo the broken autoconf change in recent Fedora versions
export CONFIG_SITE=NONE

CC=gcc
CXX=g++
OPT_FLAGS="%{optflags}"
OPT_FLAGS=`echo $OPT_FLAGS|sed -e 's/-Wp,-U_FORTIFY_SOURCE,-D_FORTIFY_SOURCE=[123]//g'`
OPT_FLAGS=`echo $OPT_FLAGS|sed -e 's/\(-Wp,\)\?-D_FORTIFY_SOURCE=[123]//g'`
OPT_FLAGS=`echo $OPT_FLAGS|sed -e 's/\(-Wp,\)\?-U_FORTIFY_SOURCE//g'`
OPT_FLAGS=`echo $OPT_FLAGS|sed -e 's/-flto=auto//g;s/-flto//g;s/-ffat-lto-objects//g'`
OPT_FLAGS=`echo $OPT_FLAGS|sed -e 's/-m64//g;s/-m32//g;s/-m31//g'`
OPT_FLAGS=`echo $OPT_FLAGS|sed -e 's/-mfpmath=sse/-mfpmath=sse -msse2/g'`
OPT_FLAGS=`echo $OPT_FLAGS|sed -e 's/ -pipe / /g'`
OPT_FLAGS=`echo $OPT_FLAGS|sed -e 's/-fno-omit-frame-pointer//g;s/-mbackchain//g;s/-mno-omit-leaf-frame-pointer//g'`
OPT_FLAGS=`echo $OPT_FLAGS|sed -e 's/-Werror=format-security/-Wformat-security/g'`
%ifarch sparc
OPT_FLAGS=`echo $OPT_FLAGS|sed -e 's/-mcpu=ultrasparc/-mtune=ultrasparc/g;s/-mcpu=v[78]//g'`
%endif
%ifarch %{ix86}
OPT_FLAGS=`echo $OPT_FLAGS|sed -e 's/-march=i.86//g'`
%endif
%ifarch loongarch64
OPT_FLAGS="$OPT_FLAGS -gdwarf-4"
%endif
OPT_FLAGS=`echo "$OPT_FLAGS" | sed -e 's/[[:blank:]]\+/ /g'`
case "$OPT_FLAGS" in
  *-fasynchronous-unwind-tables*)
    sed -i -e 's/-fno-exceptions /-fno-exceptions -fno-asynchronous-unwind-tables /' \
      libgcc/Makefile.in
    ;;
esac

%if %{build_offload_nvptx}
mkdir obji
IROOT=`pwd`/obji
cd nvptx-tools-%{nvptx_tools_gitrev}
rm -rf obj-%{gcc_target_platform}
mkdir obj-%{gcc_target_platform}
cd obj-%{gcc_target_platform}
CC="$CC" CXX="$CXX" CFLAGS="%{optflags}" CXXFLAGS="%{optflags}" \
../configure --prefix=%{_prefix}
make %{?_smp_mflags}
make install prefix=${IROOT}%{_prefix}
cd ../..

ln -sf newlib-cygwin-%{newlib_cygwin_gitrev}/newlib newlib
rm -rf obj-offload-nvptx-none
mkdir obj-offload-nvptx-none

cd obj-offload-nvptx-none
CC="$CC" CXX="$CXX" CFLAGS="$OPT_FLAGS" \
	CXXFLAGS="`echo " $OPT_FLAGS " | sed 's/ -Wall / /g;s/ -fexceptions / /g' \
		  | sed 's/ -Wformat-security / -Wformat -Wformat-security /'`" \
	XCFLAGS="$OPT_FLAGS" TCFLAGS="$OPT_FLAGS" \
	../configure --disable-bootstrap --disable-sjlj-exceptions \
	--enable-newlib-io-long-long --with-build-time-tools=${IROOT}%{_prefix}/nvptx-none/bin \
	--target nvptx-none --enable-as-accelerator-for=%{gcc_target_platform} \
	--enable-languages=c,c++,fortran,lto \
	--prefix=%{_prefix} --mandir=%{_mandir} --infodir=%{_infodir} \
	--with-bugurl=%dist_bug_report_url \
	--enable-checking=release --with-system-zlib \
	--with-gcc-major-version-only --without-isl
make %{?_smp_mflags}
cd ..
rm -f newlib
%endif

%if %{build_offload_amdgcn}
mkdir -p objia%{_prefix}/bin objia%{_prefix}/amdgcn-amdhsa/bin
IAROOT=`pwd`/objia
ln -sf %{_prefix}/bin/llvm-ar ${IAROOT}%{_prefix}/bin/amdgcn-amdhsa-ar
ln -sf %{_prefix}/bin/llvm-ar ${IAROOT}%{_prefix}/bin/amdgcn-amdhsa-ranlib
ln -sf %{_prefix}/bin/llvm-mc ${IAROOT}%{_prefix}/bin/amdgcn-amdhsa-as
ln -sf %{_prefix}/bin/llvm-nm ${IAROOT}%{_prefix}/bin/amdgcn-amdhsa-nm
ln -sf %{_prefix}/bin/lld ${IAROOT}%{_prefix}/bin/amdgcn-amdhsa-ld
ln -sf ../../bin/amdgcn-amdhsa-ar ${IAROOT}%{_prefix}/amdgcn-amdhsa/bin/ar
ln -sf ../../bin/amdgcn-amdhsa-ranlib ${IAROOT}%{_prefix}/amdgcn-amdhsa/bin/ranlib
ln -sf ../../bin/amdgcn-amdhsa-as ${IAROOT}%{_prefix}/amdgcn-amdhsa/bin/as
ln -sf ../../bin/amdgcn-amdhsa-nm ${IAROOT}%{_prefix}/amdgcn-amdhsa/bin/nm
ln -sf ../../bin/amdgcn-amdhsa-ld ${IAROOT}%{_prefix}/amdgcn-amdhsa/bin/ld

ln -sf newlib-cygwin-%{newlib_cygwin_gitrev}/newlib newlib
rm -rf obj-offload-amdgcn-amdhsa
mkdir obj-offload-amdgcn-amdhsa

cd obj-offload-amdgcn-amdhsa
CC="$CC" CXX="$CXX" CFLAGS="$OPT_FLAGS" \
	CXXFLAGS="`echo " $OPT_FLAGS " | sed 's/ -Wall / /g;s/ -fexceptions / /g' \
		  | sed 's/ -Wformat-security / -Wformat -Wformat-security /'`" \
	XCFLAGS="$OPT_FLAGS" TCFLAGS="$OPT_FLAGS" \
	../configure --disable-bootstrap --disable-sjlj-exceptions \
	--with-build-time-tools=${IAROOT}%{_prefix}/amdgcn-amdhsa/bin \
	--target amdgcn-amdhsa --enable-as-accelerator-for=%{gcc_target_platform} \
	--enable-languages=c,c++,fortran,lto \
	--prefix=%{_prefix} --mandir=%{_mandir} --infodir=%{_infodir} \
	--with-bugurl=%dist_bug_report_url \
	--enable-checking=release --with-system-zlib \
	--with-gcc-major-version-only --without-isl --disable-libquadmath
make %{?_smp_mflags}
cd ..
rm -f newlib
%endif

rm -rf obj-%{gcc_target_platform}
mkdir obj-%{gcc_target_platform}
cd obj-%{gcc_target_platform}

%if %{build_isl}
mkdir isl-build isl-install
%ifarch s390 s390x
ISL_FLAG_PIC=-fPIC
%else
ISL_FLAG_PIC=-fpic
%endif
cd isl-build

%ifarch riscv64 loongarch64
# Update config.{sub,guess} scripts for riscv64 (the original ones are too old)
cp -f -v /usr/lib/rpm/%{_vendor}/config.guess ../../isl-%{isl_version}/config.guess
cp -f -v /usr/lib/rpm/%{_vendor}/config.sub ../../isl-%{isl_version}/config.sub
%endif

sed -i 's|libisl\([^-]\)|libgcc%{gcc_major}privateisl\1|g' \
  ../../isl-%{isl_version}/Makefile.{am,in}
../../isl-%{isl_version}/configure \
  CC=/usr/bin/gcc CXX=/usr/bin/g++ \
  CFLAGS="${CFLAGS:-%optflags} $ISL_FLAG_PIC" --prefix=`cd ..; pwd`/isl-install
make %{?_smp_mflags} CFLAGS="${CFLAGS:-%optflags} $ISL_FLAG_PIC"
make install
cd ../isl-install/lib
rm libgcc%{gcc_major}privateisl.so{,.23}
mv libgcc%{gcc_major}privateisl.so.23.1.0 libisl.so.23
ln -sf libisl.so.23 libisl.so
cd ../..
%endif

enablelgo=
enablelada=
enablelobjc=
enableld=
enablelm2=
enablelcob=
enablela68=
%if %{build_objc}
enablelobjc=,objc,obj-c++
%endif
%if %{build_ada}
enablelada=,ada
%endif
%if %{build_go}
enablelgo=,go
%endif
%if %{build_d}
enableld=,d
%endif
%if %{build_m2}
enablelm2=,m2
%endif
%if %{build_cobol}
enablelcob=,cobol
%endif
%if %{build_algol68}
enablela68=,algol68
%endif
offloadtgts=
%if %{build_offload_nvptx}
offloadtgts=nvptx-none
%endif
%if %{build_offload_amdgcn}
offloadtgts=${offloadtgts:+${offloadtgts},}amdgcn-amdhsa
%endif
# CONFIGURE_OPTS_BASE are the configure options common to the native and cross
# builds.  E.g., --prefix.  This cannot include arch-specific configure options.
# CONFIGURE_OPTS_NATIVE are the configure options used for the native build
# (that is, the regular non-cross build) and libgccjit.  This includes arch-specific
# configure options (default -march and such).
# CONFIGURE_OPTS = CONFIGURE_OPTS_BASE + CONFIGURE_OPTS_NATIVE
# CONFIGURE_OPTS_CROSS are the configure options common to all the cross
# builds.  E.g., only build C/C++.  This shall not be used for the native build.
# Each cross compiler's configure options will be:
# CONFIGURE_OPTS_BASE + CONFIGURE_OPTS_CROSS + --target= + --with-sysroot= + <arch-specific-opts>
# It it very important that the arch-specific configure options used in
# CONFIGURE_OPTS_NATIVE are in lockstep with the <arch-specific-opts>
# used in the cross builds.
CONFIGURE_OPTS_BASE="\
	--prefix=%{_prefix} --mandir=%{_mandir} --infodir=%{_infodir} \
	--with-bugurl=%dist_bug_report_url \
	--enable-shared --enable-threads=posix --enable-checking=release \
	--with-system-zlib --enable-__cxa_atexit --disable-libunwind-exceptions \
	--enable-gnu-unique-object --enable-linker-build-id --with-gcc-major-version-only \
	--enable-plugin --enable-initfini-array \
	--enable-libstdcxx-backtrace --with-libstdcxx-zoneinfo=%{_datadir}/zoneinfo \
%if %{build_isl}
	--with-isl=`pwd`/isl-install \
%else
	--without-isl \
%endif
%if 0%{?rhel:1}
	--enable-host-pie --enable-host-bind-now \
%endif
%if 0%{?fedora} >= 21 || 0%{?rhel} >= 7
%if %{attr_ifunc}
	--enable-gnu-indirect-function \
%endif
%endif
	"

# NB: When updating CONFIGURE_OPTS_NATIVE, make sure to update the cross
# compiler options as well (look for CONFIGURE_OPTS_FOR_ARCH).
CONFIGURE_OPTS_NATIVE="\
%ifarch ppc64le
	--enable-targets=powerpcle-linux \
%endif
%ifarch ppc64le %{mips} s390x
%ifarch s390x
%if 0%{?fedora} < 32 && 0%{?rhel} < 8
	--enable-multilib \
%else
	--disable-multilib \
%endif
%else
	--disable-multilib \
%endif
%else
	--enable-multilib \
%endif
%ifnarch %{mips}
	--with-linker-hash-style=gnu \
%endif
%if %{build_offload_nvptx} || %{build_offload_amdgcn}
	--enable-offload-targets=$offloadtgts --enable-offload-defaulted \
%endif
%if %{build_offload_nvptx}
	--without-cuda-driver \
%endif
%ifarch %{arm}
	--disable-sjlj-exceptions \
%endif
%ifarch ppc ppc64 ppc64le ppc64p7
	--enable-secureplt \
%endif
%ifarch sparc sparcv9 sparc64 ppc ppc64 ppc64le ppc64p7 s390 s390x alpha
	--with-long-double-128 \
%endif
%ifarch ppc64le
	--with-long-double-format=ieee \
%endif
%ifarch sparc
	--disable-linux-futex \
%endif
%ifarch sparc64
	--with-cpu=ultrasparc \
%endif
%ifarch sparc sparcv9
	--host=%{gcc_target_platform} --build=%{gcc_target_platform} --target=%{gcc_target_platform} --with-cpu=v7
%endif
%ifarch ppc ppc64 ppc64p7
%if 0%{?rhel} >= 7
	--with-cpu-32=power7 --with-tune-32=power7 --with-cpu-64=power7 --with-tune-64=power7 \
%endif
%if 0%{?rhel} == 6
	--with-cpu-32=power4 --with-tune-32=power6 --with-cpu-64=power4 --with-tune-64=power6 \
%endif
%endif
%ifarch ppc64le
%if 0%{?rhel} >= 9
%if 0%{?rhel} >= 10
	--with-cpu-32=power9 --with-tune-32=power10 --with-cpu-64=power9 --with-tune-64=power10 \
%else
	--with-cpu-32=power9 --with-tune-32=power9 --with-cpu-64=power9 --with-tune-64=power9 \
%endif
%else
	--with-cpu-32=power8 --with-tune-32=power8 --with-cpu-64=power8 --with-tune-64=power8 \
%endif
%endif
%ifarch ppc
	--build=%{gcc_target_platform} --target=%{gcc_target_platform} --with-cpu=default32
%endif
%ifarch loongarch64
        --host=%{gcc_target_platform} --build=%{gcc_target_platform} --target=%{gcc_target_platform} --with-arch=la664 --with-simd=lasx 
%endif
%ifarch %{ix86} x86_64
	--enable-cet \
	--with-tune=generic \
%if 0%{?fedora} >= 44 || 0%{?rhel} >= 11
	--with-tls=gnu2 \
%endif
%endif
%if 0%{?rhel} >= 7
%ifarch %{ix86}
	--with-arch=x86-64 \
%endif
%ifarch x86_64
%if 0%{?rhel} > 8
%if 0%{?rhel} > 9
	--with-arch_64=x86-64-v3 \
%else
	--with-arch_64=x86-64-v2 \
%endif
%endif
	--with-arch_32=x86-64 \
%endif
%else
%ifarch %{ix86}
	--with-arch=i686 \
%endif
%ifarch x86_64
	--with-arch_32=i686 \
%endif
%endif
%ifarch s390 s390x
%if 0%{?rhel} >= 11
	--with-arch=z15 --with-tune=z17 \
%else
%if 0%{?rhel} >= 10
	--with-arch=z14 --with-tune=z16 \
%else
%if 0%{?rhel} >= 9
	--with-arch=z14 --with-tune=z15 \
%else
%if 0%{?rhel} == 8
	--with-arch=z13 --with-tune=z14 \
%else
%if 0%{?rhel} == 7
	--with-arch=z196 --with-tune=zEC12 \
%else
%if 0%{?fedora} >= 45
	--with-arch=z15 --with-tune=z17 \
%else
%if 0%{?fedora} >= 38
	--with-arch=z13 --with-tune=z14 \
%else
%if 0%{?fedora} >= 26
	--with-arch=zEC12 --with-tune=z13 \
%else
	--with-arch=z9-109 --with-tune=z10 \
%endif
%endif
%endif
%endif
%endif
%endif
%endif
%endif
	--enable-decimal-float \
%endif
%ifarch armv7hl
	--with-tune=generic-armv7-a --with-arch=armv7-a \
	--with-float=hard --with-fpu=vfpv3-d16 --with-abi=aapcs-linux \
%endif
%ifarch mips mipsel
	--with-arch=mips32r2 --with-fp-32=xx \
%endif
%ifarch mips64 mips64el
	--with-arch=mips64r2 --with-abi=64 \
%endif
%ifarch riscv64
%if 0%{?rhel} >= 11
	--with-arch=rva23u64 --with-abi=lp64d --with-multilib-list=lp64d \
%else
	--with-arch=rv64gc --with-abi=lp64d --with-multilib-list=lp64d \
%endif
%endif
%ifnarch sparc sparcv9 ppc
	--build=%{gcc_target_platform} \
%endif
%if 0%{?fedora} >= 35 || 0%{?rhel} >= 9
%ifnarch %{arm}
	--with-build-config=bootstrap-lto --enable-link-serialization=1 \
%endif
%endif
	--disable-libssp \
%if %{build_libquadmath} == 0
	--disable-libquadmath \
%endif
%if %{build_libatomic} == 0
	--disable-libatomic \
%endif
%if %{build_libitm} == 0
	--disable-libitm \
%endif
	"
CONFIGURE_OPTS="$CONFIGURE_OPTS_BASE $CONFIGURE_OPTS_NATIVE"

CONFIGURE_OPTS_CROSS="\
	--enable-languages=c,c++ --disable-bootstrap \
	--host=%{gcc_target_platform} --build=%{gcc_target_platform} \
	--disable-multilib --disable-libstdcxx-pch --disable-libcc1 \
	"

CC="$CC" CXX="$CXX" CFLAGS="$OPT_FLAGS" \
	CXXFLAGS="`echo " $OPT_FLAGS " | sed 's/ -Wall / /g;s/ -fexceptions / /g' \
		  | sed 's/ -Wformat-security / -Wformat -Wformat-security /'`" \
	XCFLAGS="$OPT_FLAGS" TCFLAGS="$OPT_FLAGS" \
	../configure --enable-bootstrap \
	--enable-languages=c,c++,fortran${enablelobjc}${enablelada}${enablelgo}${enableld}${enablelm2}${enablelcob}${enablela68},lto \
	$CONFIGURE_OPTS

%ifarch sparc sparcv9 sparc64
make %{?_smp_mflags} BOOT_CFLAGS="$OPT_FLAGS" LDFLAGS_FOR_TARGET=-Wl,-z,relro,-z,now bootstrap
%else
make %{?_smp_mflags} BOOT_CFLAGS="$OPT_FLAGS" LDFLAGS_FOR_TARGET=-Wl,-z,relro,-z,now profiledbootstrap
%endif

CC="`%{gcc_target_platform}/libstdc++-v3/scripts/testsuite_flags --build-cc`"
CXX="`%{gcc_target_platform}/libstdc++-v3/scripts/testsuite_flags --build-cxx` `%{gcc_target_platform}/libstdc++-v3/scripts/testsuite_flags --build-includes`"

# Build libgccjit separately, so that normal compiler binaries aren't -fpic
# unnecessarily.
mkdir objlibgccjit
cd objlibgccjit
CC="$CC" CXX="$CXX" CFLAGS="$OPT_FLAGS" \
	CXXFLAGS="`echo " $OPT_FLAGS " | sed 's/ -Wall / /g;s/ -fexceptions / /g' \
		  | sed 's/ -Wformat-security / -Wformat -Wformat-security /'`" \
	XCFLAGS="$OPT_FLAGS" TCFLAGS="$OPT_FLAGS" \
	../../configure --disable-bootstrap --enable-host-shared \
	--enable-languages=jit --enable-libgdiagnostics $CONFIGURE_OPTS
make %{?_smp_mflags} BOOT_CFLAGS="$OPT_FLAGS" all-gcc
cp -a gcc/libgccjit.so* ../gcc/
cd ../gcc/
ln -sf xgcc %{gcc_target_platform}-gcc-%{gcc_major}
cp -a Makefile{,.orig}
sed -i -e '/^CHECK_TARGETS/s/$/ check-jit/' Makefile
touch -r Makefile.orig Makefile
rm Makefile.orig
make jit.sphinx.html
make jit.sphinx.install-html jit_htmldir=`pwd`/../../rpm.doc/libgccjit-devel/html
cd ..

# Build cross compilers here.
%if %{build_cross}
echo ==================== BUILD CROSS =========================
# Get out of obj-%{gcc_target_platform}.
pushd ..
for crossarch in %{cross_targets}; do
  CONFIGURE_OPTS_FOR_ARCH=
  case $crossarch in
    aarch64*)
%ifarch aarch64
      continue
%endif
      CONFIGURE_OPTS_FOR_ARCH="$CONFIGURE_OPTS_FOR_ARCH --disable-libquadmath"
      ;;
    s390x*)
%ifarch s390x
      continue
%endif
%if 0%{?rhel} >= 11
      CONFIGURE_OPTS_FOR_ARCH="--with-arch=z15 --with-tune=z17"
%else
%if 0%{?rhel} >= 10
      CONFIGURE_OPTS_FOR_ARCH="--with-arch=z14 --with-tune=z16"
%else
%if 0%{?fedora} >= 45
      CONFIGURE_OPTS_FOR_ARCH="--with-arch=z15 --with-tune=z17"
%endif
%endif
%endif
      CONFIGURE_OPTS_FOR_ARCH="$CONFIGURE_OPTS_FOR_ARCH --enable-decimal-float"
      CONFIGURE_OPTS_FOR_ARCH="$CONFIGURE_OPTS_FOR_ARCH --disable-libquadmath"
      ;;
    ppc64le*)
%ifarch ppc64le
      continue
%endif
%if 0%{?rhel} >= 10
      CONFIGURE_OPTS_FOR_ARCH="--with-cpu-32=power9 --with-tune-32=power10 --with-cpu-64=power9 --with-tune-64=power10"
%else
      CONFIGURE_OPTS_FOR_ARCH="--with-cpu-32=power8 --with-tune-32=power8 --with-cpu-64=power8 --with-tune-64=power8"
%endif
      CONFIGURE_OPTS_FOR_ARCH="$CONFIGURE_OPTS_FOR_ARCH --enable-secureplt --with-long-double-format=ieee --enable-targets=powerpcle-linux"
      ;;
    x86_64*)
%ifarch x86_64
      continue
%endif
%if 0%{?rhel} >= 10
      CONFIGURE_OPTS_FOR_ARCH="--with-arch_64=x86-64-v3 --with-arch_32=x86-64"
%else
      CONFIGURE_OPTS_FOR_ARCH="--with-arch_32=i686"
%endif
      CONFIGURE_OPTS_FOR_ARCH="$CONFIGURE_OPTS_FOR_ARCH --enable-cet --with-tune=generic"
%if 0%{?fedora} >= 44 || 0%{?rhel} >= 11
      CONFIGURE_OPTS_FOR_ARCH="$CONFIGURE_OPTS_FOR_ARCH --with-tls=gnu2"
%endif
      ;;
    *)
      echo >&2 "ERROR: unknown cross arch $crossarch"
      exit 1
      ;;
  esac
  CONFIGURE_OPTS_FOR_ARCH="$CONFIGURE_OPTS_FOR_ARCH --with-linker-hash-style=gnu --disable-libssp"

  mkdir obj-$crossarch
  cd obj-$crossarch

  # Workaround for Fedora/ELN cross-binutils providing *-linux-gnu-{as,ld} etc.
  # programs rather then the RHEL *-redhat-linux-{as,ld} etc.
%if 0%{?fedora:1}%{?eln:1}
  OLDPATH=$PATH
  ALTCROSS=`echo $crossarch | sed 's/redhat-linux/linux-gnu/;s/ppc64le/powerpc64le/'`
  mkdir binutils-bin
  for i in addr2line ar as c++filt ld ld.bfd nm objcopy objdump ranlib readelf \
	   size strings strip; do
    ln -sf %{_prefix}/bin/${ALTCROSS}-$i binutils-bin/${crossarch}-$i
  done
  PATH=`pwd`/binutils-bin:$PATH
%endif

  # Temporarily replace DEV-PHASE.
  cp -p ../gcc/DEV-PHASE{.cross,}

  CC="$CC" CXX="$CXX" CFLAGS="$OPT_FLAGS" \
	  CXXFLAGS="`echo " $OPT_FLAGS " | sed 's/ -Wall / /g;s/ -fexceptions / /g' \
		    | sed 's/ -Wformat-security / -Wformat -Wformat-security /'`" \
	  XCFLAGS="$OPT_FLAGS" TCFLAGS="$OPT_FLAGS" \
	  ../configure $CONFIGURE_OPTS_BASE $CONFIGURE_OPTS_CROSS \
	  --with-sysroot=/usr/$crossarch/sys-root/%{sysroot_dist}/ \
	  --with-gxx-include-dir="/usr/$crossarch/sys-root/%{sysroot_dist}/%{_prefix}/include/c++/%{gcc_major}" \
	  --target=$crossarch \
	  $CONFIGURE_OPTS_FOR_ARCH
  make %{?_smp_mflags} LDFLAGS_FOR_TARGET=-Wl,-z,relro,-z,now

%if 0%{?fedora:1}%{?eln:1}
  PATH=$OLDPATH
%endif
  # Restore DEV-PHASE.
  cp -p ../gcc/DEV-PHASE{.native,}
  # Out of obj-$crossarch.
  cd ..
done
# Go back to obj-%{gcc_target_platform}.
popd
echo ==================== BUILD CROSS END =========================
%endif

%if %{build_isl}
cp -a isl-install/lib/libisl.so.23 gcc/
%endif

# Make generated man pages even if Pod::Man is not new enough
perl -pi -e 's/head3/head2/' ../contrib/texi2pod.pl
for i in ../gcc/doc/*.texi; do
  cp -a $i $i.orig; sed 's/ftable/table/' $i.orig > $i
done
make -C gcc generated-manpages
for i in ../gcc/doc/*.texi; do mv -f $i.orig $i; done

# Make generated doxygen pages.
%if %{build_libstdcxx_docs}
cd %{gcc_target_platform}/libstdc++-v3
make doc-html-doxygen
make doc-man-doxygen
cd ../..
%endif

# Copy various doc files here and there
cd ..
mkdir -p rpm.doc/{gfortran,objc,gdc,libphobos,gm2,libgm2,libgdiagnostics-devel,gcobol,libgcobol,algol68,libga68}
mkdir -p rpm.doc/go rpm.doc/libgo rpm.doc/libquadmath rpm.doc/libitm
mkdir -p rpm.doc/changelogs/{gcc/cp,gcc/ada,gcc/jit,libstdc++-v3,libobjc,libgomp,libcc1,libatomic,libsanitizer}

for i in {gcc,gcc/cp,gcc/ada,gcc/jit,libstdc++-v3,libobjc,libgomp,libcc1,libatomic,libsanitizer}/ChangeLog*; do
	cp -p $i rpm.doc/changelogs/$i
done

(cd gcc/fortran; for i in ChangeLog*; do
	cp -p $i ../../rpm.doc/gfortran/$i
done)
(cd libgfortran; for i in ChangeLog*; do
	cp -p $i ../rpm.doc/gfortran/$i.libgfortran
done)
%if %{build_objc}
(cd libobjc; for i in README*; do
	cp -p $i ../rpm.doc/objc/$i.libobjc
done)
%endif
%if %{build_d}
(cd gcc/d; for i in ChangeLog*; do
	cp -p $i ../../rpm.doc/gdc/$i.gdc
done)
(cd libphobos; for i in ChangeLog*; do
	cp -p $i ../rpm.doc/libphobos/$i.libphobos
done
cp -a src/LICENSE*.txt libdruntime/LICENSE.txt ../rpm.doc/libphobos/)
%endif
%if %{build_m2}
(cd gcc/m2; for i in ChangeLog*; do
	cp -p $i ../../rpm.doc/gm2/$i.gm2
done)
(cd libgm2; for i in ChangeLog*; do
	cp -p $i ../rpm.doc/libgm2/$i.libgm2
done)
%endif
%if %{build_cobol}
(cd gcc/cobol; for i in ChangeLog*; do
	cp -p $i ../../rpm.doc/gcobol/$i.gcobol
done)
(cd libgcobol; for i in ChangeLog*; do
	cp -p $i ../rpm.doc/libgcobol/$i.libgcobol
done)
%endif
%if %{build_algol68}
(cd gcc/algol68; for i in ChangeLog*; do
	cp -p $i ../../rpm.doc/algol68/$i.algol68
done)
(cd libga68; for i in ChangeLog*; do
	cp -p $i ../rpm.doc/libga68/$i.libga68
done)
%endif
%if %{build_libquadmath}
(cd libquadmath; for i in ChangeLog* COPYING.LIB; do
	cp -p $i ../rpm.doc/libquadmath/$i.libquadmath
done;
sed -n '/==========/,/==========/{/==========/d;s/^ \* *//p}' math/cosq.c \
  > ../rpm.doc/libquadmath/LICENSE.SunPro)
%endif
%if %{build_libitm}
(cd libitm; for i in ChangeLog*; do
	cp -p $i ../rpm.doc/libitm/$i.libitm
done)
%endif
%if %{build_go}
(cd gcc/go; for i in README* ChangeLog*; do
	cp -p $i ../../rpm.doc/go/$i
done)
(cd libgo; for i in LICENSE* PATENTS* README; do
	cp -p $i ../rpm.doc/libgo/$i.libgo
done)
%endif
(cd gcc/doc/libgdiagnostics; make html; \
mv _build/html ../../../rpm.doc/libgdiagnostics-devel/html )

rm -f rpm.doc/changelogs/gcc/ChangeLog.[1-9]
find rpm.doc -name \*ChangeLog\* | xargs bzip2 -9

%if %{build_annobin_plugin}
mkdir annobin-plugin
cd annobin-plugin
tar xf %{_usrsrc}/annobin/latest-annobin.tar.xz
cd annobin*
touch aclocal.m4 configure Makefile.in */configure */config.h.in */Makefile.in
%ifarch loongarch64
autoreconf -fisv
%endif
ANNOBIN_FLAGS=../../obj-%{gcc_target_platform}/%{gcc_target_platform}/libstdc++-v3/scripts/testsuite_flags
ANNOBIN_CFLAGS1="%build_cflags -I %{_builddir}/gcc-%{version}-%{DATE}/gcc"
ANNOBIN_CFLAGS1="$ANNOBIN_CFLAGS1 -I %{_builddir}/gcc-%{version}-%{DATE}/obj-%{gcc_target_platform}/gcc"
ANNOBIN_CFLAGS2="-I %{_builddir}/gcc-%{version}-%{DATE}/include -I %{_builddir}/gcc-%{version}-%{DATE}/libcpp/include"
ANNOBIN_LDFLAGS="%build_ldflags -L%{_builddir}/gcc-%{version}-%{DATE}/obj-%{gcc_target_platform}/%{gcc_target_platform}/libstdc++-v3/src/.libs"
CC="`$ANNOBIN_FLAGS --build-cc`" CXX="`$ANNOBIN_FLAGS --build-cxx`" \
  CFLAGS="$ANNOBIN_CFLAGS1 $ANNOBIN_CFLAGS2 $ANNOBIN_LDFLAGS" \
  CXXFLAGS="$ANNOBIN_CFLAGS1 `$ANNOBIN_FLAGS --build-includes` $ANNOBIN_CFLAGS2 $ANNOBIN_LDFLAGS" \
  ./configure --with-gcc-plugin-dir=%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/plugin \
	      --without-annocheck --without-tests --without-docs --disable-rpath --without-debuginfod \
	      --without-clang-plugin --without-llvm-plugin
make
cd ../..
%endif

%install
rm -rf %{buildroot}
mkdir -p %{buildroot}

# RISC-V ABI wants to install everything in /lib64/lp64d or /usr/lib64/lp64d.
# Make these be symlinks to /lib64 or /usr/lib64 respectively. See:
# https://lists.fedoraproject.org/archives/list/devel@lists.fedoraproject.org/thread/DRHT5YTPK4WWVGL3GIN5BF2IKX2ODHZ3/
%ifarch riscv64
for d in %{buildroot}%{_libdir} %{buildroot}/%{_lib} \
	  %{buildroot}%{_datadir}/gdb/auto-load/%{_prefix}/%{_lib} \
	  %{buildroot}%{_prefix}/include/c++/%{gcc_major}/%{gcc_target_platform}/%{_lib}; do
  mkdir -p $d
  (cd $d && ln -sf . lp64d)
done
%endif

%if %{build_offload_nvptx}
cd nvptx-tools-%{nvptx_tools_gitrev}
cd obj-%{gcc_target_platform}
make install prefix=%{buildroot}%{_prefix}
cd ../..

ln -sf newlib-cygwin-%{newlib_cygwin_gitrev}/newlib newlib
cd obj-offload-nvptx-none
make prefix=%{buildroot}%{_prefix} mandir=%{buildroot}%{_mandir} \
  infodir=%{buildroot}%{_infodir} install
rm -rf %{buildroot}%{_prefix}/libexec/gcc/nvptx-none/%{gcc_major}/install-tools
rm -rf %{buildroot}%{_prefix}/libexec/gcc/nvptx-none/%{gcc_major}/g++-mapper-server
rm -rf %{buildroot}%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/accel/nvptx-none/{install-tools,plugin,cc1,cc1plus,f951}
rm -rf %{buildroot}%{_infodir} %{buildroot}%{_mandir}/man7 %{buildroot}%{_prefix}/share/locale
rm -rf %{buildroot}%{_prefix}/lib/gcc/nvptx-none/%{gcc_major}/{install-tools,plugin}
rm -rf %{buildroot}%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/accel/nvptx-none/{install-tools,plugin,include-fixed}
rm -rf %{buildroot}%{_prefix}/%{_lib}/libc[cp]1*
mv -f %{buildroot}%{_prefix}/nvptx-none/lib/*.{a,spec} %{buildroot}%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/accel/nvptx-none/
mv -f %{buildroot}%{_prefix}/nvptx-none/lib/mgomp/*.{a,spec} %{buildroot}%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/accel/nvptx-none/mgomp/
mv -f %{buildroot}%{_prefix}/lib/gcc/nvptx-none/%{gcc_major}/*.a %{buildroot}%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/accel/nvptx-none/
mv -f %{buildroot}%{_prefix}/lib/gcc/nvptx-none/%{gcc_major}/mgomp/*.a %{buildroot}%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/accel/nvptx-none/mgomp/
find %{buildroot}%{_prefix}/lib/gcc/nvptx-none %{buildroot}%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/accel/nvptx-none \
     %{buildroot}%{_prefix}/nvptx-none/lib -name \*.la | xargs rm
cd ..
rm -f newlib
%endif

%if %{build_offload_amdgcn}
mkdir -p %{buildroot}%{_prefix}/bin %{buildroot}%{_prefix}/amdgcn-amdhsa/bin
ln -sf llvm-ar %{buildroot}%{_prefix}/bin/amdgcn-amdhsa-ar
ln -sf llvm-ar %{buildroot}%{_prefix}/bin/amdgcn-amdhsa-ranlib
ln -sf llvm-mc %{buildroot}%{_prefix}/bin/amdgcn-amdhsa-as
ln -sf llvm-nm %{buildroot}%{_prefix}/bin/amdgcn-amdhsa-nm
ln -sf lld %{buildroot}%{_prefix}/bin/amdgcn-amdhsa-ld
ln -sf ../../bin/amdgcn-amdhsa-ar %{buildroot}%{_prefix}/amdgcn-amdhsa/bin/ar
ln -sf ../../bin/amdgcn-amdhsa-ranlib %{buildroot}%{_prefix}/amdgcn-amdhsa/bin/ranlib
ln -sf ../../bin/amdgcn-amdhsa-as %{buildroot}%{_prefix}/amdgcn-amdhsa/bin/as
ln -sf ../../bin/amdgcn-amdhsa-nm %{buildroot}%{_prefix}/amdgcn-amdhsa/bin/nm
ln -sf ../../bin/amdgcn-amdhsa-ld %{buildroot}%{_prefix}/amdgcn-amdhsa/bin/ld

ln -sf newlib-cygwin-%{newlib_cygwin_gitrev}/newlib newlib
cd obj-offload-amdgcn-amdhsa
make prefix=%{buildroot}%{_prefix} mandir=%{buildroot}%{_mandir} \
  infodir=%{buildroot}%{_infodir} install
rm -rf %{buildroot}%{_prefix}/libexec/gcc/amdgcn-amdhsa/%{gcc_major}/install-tools
rm -rf %{buildroot}%{_prefix}/libexec/gcc/amdgcn-amdhsa/%{gcc_major}/g++-mapper-server
rm -rf %{buildroot}%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/accel/amdgcn-amdhsa/{install-tools,plugin,cc1,cc1plus,f951}
rm -rf %{buildroot}%{_infodir} %{buildroot}%{_mandir}/man7 %{buildroot}%{_prefix}/share/locale
rm -rf %{buildroot}%{_prefix}/lib/gcc/amdgcn-amdhsa/%{gcc_major}/{install-tools,plugin}
rm -rf %{buildroot}%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/accel/amdgcn-amdhsa/{install-tools,plugin,include-fixed}
rm -rf %{buildroot}%{_prefix}/%{_lib}/libc[cp]1*
mv -f %{buildroot}%{_prefix}/amdgcn-amdhsa/lib/*.{a,spec} %{buildroot}%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/accel/amdgcn-amdhsa/
mv -f %{buildroot}%{_prefix}/lib/gcc/amdgcn-amdhsa/%{gcc_major}/*.a %{buildroot}%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/accel/amdgcn-amdhsa/
pushd %{buildroot}%{_prefix}/amdgcn-amdhsa/lib
for i in gfx*; do
mv -f %{buildroot}%{_prefix}/amdgcn-amdhsa/lib/$i/*.{a,spec} %{buildroot}%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/accel/amdgcn-amdhsa/$i/
mv -f %{buildroot}%{_prefix}/lib/gcc/amdgcn-amdhsa/%{gcc_major}/$i/*.a %{buildroot}%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/accel/amdgcn-amdhsa/$i/
done
popd
find %{buildroot}%{_prefix}/lib/gcc/amdgcn-amdhsa %{buildroot}%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/accel/amdgcn-amdhsa \
     %{buildroot}%{_prefix}/amdgcn-amdhsa/lib -name \*.la | xargs rm
cd ..
rm -f newlib
%endif

cd obj-%{gcc_target_platform}

TARGET_PLATFORM=%{gcc_target_platform}

# There are some MP bugs in libstdc++ Makefiles
make -C %{gcc_target_platform}/libstdc++-v3

make prefix=%{buildroot}%{_prefix} mandir=%{buildroot}%{_mandir} \
  infodir=%{buildroot}%{_infodir} install
%if %{build_ada}
chmod 644 %{buildroot}%{_infodir}/gnat*
%endif

%if %{build_cross}
echo ==================== INSTALL CROSS =========================
# Out of obj-%{gcc_target_platform}.
pushd ..
for crossarch in %{cross_targets}; do
  [ -d obj-$crossarch ] || continue
  cd obj-$crossarch

  CROSS_LIBPATH=%{buildroot}%{_prefix}/lib/gcc/$crossarch/%{gcc_major}/

  # Temporarily replace DEV-PHASE.
  cp -p ../gcc/DEV-PHASE{.cross,}

  # Workaround for Fedora/ELN cross-binutils providing *-linux-gnu-{as,ld} etc.
  # programs rather then the RHEL *-redhat-linux-{as,ld} etc.
%if 0%{?fedora:1}%{?eln:1}
  OLDPATH=$PATH
  PATH=`pwd`/binutils-bin:$PATH
%endif

  # --with-gxx-include-dir= doesn't prefix its argument with $(DESTDIR)
  # and you can't install things into /usr unless you're root.
  mkdir scratch
  scratchdir=`pwd`/scratch
  pushd $crossarch/libstdc++-v3
  for i in `find . -name Makefile`; do
    cp -a $i $i.save
    sed -i -e 's?^gxx_include_dir = .*$?gxx_include_dir = '$scratchdir'?' $i
    touch -r $i.save $i
  done
  popd

  # Use -j1, because build-many-glibcs says:
  # Parallel "make install" for GCC has race conditions that can
  # cause it to fail; see
  # <https://gcc.gnu.org/bugzilla/show_bug.cgi?id=42980>.  Such
  # problems are not known for binutils, but doing the
  # installation in parallel within a particular toolchain build
  # (as opposed to installation of one toolchain from
  # build-many-glibcs.py running in parallel to the installation
  # of other toolchains being built) is not known to be
  # significantly beneficial, so it is simplest just to disable
  # parallel install for cross tools here.
  make -j1 prefix=%{buildroot}%{_prefix} mandir=%{buildroot}%{_mandir} \
    infodir=%{buildroot}%{_infodir} install

  # Restore DEV-PHASE.
  cp -p ../gcc/DEV-PHASE{.native,}

  # Restore Makefiles with the old gxx_include_dir.
  pushd $crossarch/libstdc++-v3
  for i in `find . -name Makefile`; do
    mv -f $i.save $i
  done
  popd
  # We're not shipping C++ headers; nuke 'em.
  rm -rf $scratchdir

  # We do not ship these and GDB fails with:
  # *** ERROR:: GDB exited with exit status 1 during index generation
  rm -rf %{buildroot}%{_prefix}/$crossarch/lib64/libssp.so.*
  rm -rf %{buildroot}%{_prefix}/$crossarch/lib64/libitm.so.*
  rm -rf %{buildroot}%{_prefix}/$crossarch/lib64/libgomp.so.*
  rm -rf %{buildroot}%{_prefix}/$crossarch/lib64/libatomic.so.*
  rm -rf %{buildroot}%{_prefix}/$crossarch/lib64/libstdc++.so.*
  rm -rf %{buildroot}%{_prefix}/$crossarch/lib64/libquadmath.so.*
  rm -rf %{buildroot}%{_prefix}/$crossarch/lib64/libasan.so.*
  rm -rf %{buildroot}%{_prefix}/$crossarch/lib64/libhwasan.so.*
  rm -rf %{buildroot}%{_prefix}/$crossarch/lib64/libtsan.so.*
  rm -rf %{buildroot}%{_prefix}/$crossarch/lib64/liblsan.so.*
  rm -rf %{buildroot}%{_prefix}/$crossarch/lib64/libubsan.so.*

  # Move libgomp.spec to where it belongs for %files.
  mv $crossarch/libgomp/libgomp.spec $CROSS_LIBPATH
  # Likewise for libitm.spec
  %if %{build_libitm}
  mv $crossarch/libitm/libitm.spec $CROSS_LIBPATH
  %endif
  # Likewise for libsanitizer.spec
  mv $crossarch/libsanitizer/libsanitizer.spec $CROSS_LIBPATH

  # Workaround for Fedora/ELN cross-binutils providing *-linux-gnu-{as,ld} etc.
  # programs rather then the RHEL *-redhat-linux-{as,ld} etc.
%if %{?fedora:1}%{?eln:1}
  ALTCROSS=`echo $crossarch | sed 's/redhat-linux/linux-gnu/;s/ppc64le/powerpc64le/'`
  for i in as ld ld.bfd nm strip; do
    ln -sf ../../../../bin/${ALTCROSS}-$i \
      %{buildroot}%{_prefix}/libexec/gcc/$crossarch/%{gcc_major}/$i
  done
%endif

  cd ..

  # No longer present.
  #pushd $CROSS_LIBPATH
  #mv include-fixed/syslimits.h include/syslimits.h
  #mv include-fixed/limits.h include/limits.h
  #popd

  case $crossarch in
    aarch64*)
      OUTPUT_FORMAT_FOR_ARCH="elf64-littleaarch64"
      ;;
    s390x*)
      OUTPUT_FORMAT_FOR_ARCH="elf64-s390"
      ;;
    ppc64le*)
      OUTPUT_FORMAT_FOR_ARCH="elf64-powerpcle"
      ;;
    x86_64*)
      OUTPUT_FORMAT_FOR_ARCH="elf64-x86-64"
      ;;
    *)
      echo >&2 "ERROR: unknown cross arch $crossarch"
      exit 1
      ;;
  esac

  # The sysroot package creation should copy the same files as
  # referenced in these linker scripts to the sysroot package
  # location.
  echo "/* GNU ld script
   Use the shared library, but some functions are only in
   the static library.  */
OUTPUT_FORMAT($OUTPUT_FORMAT_FOR_ARCH)
GROUP ( =/lib64/libgcc_s.so.1 libgcc.a )" > $CROSS_LIBPATH/libgcc_s.so

  echo "/* GNU ld script
   Add DT_NEEDED entry for libgcc_s.so only if needed.  */
OUTPUT_FORMAT($OUTPUT_FORMAT_FOR_ARCH)
INPUT ( AS_NEEDED ( -lgcc_s ) )" > $CROSS_LIBPATH/libgcc_s_asneeded.so

  echo "/* GNU ld script
   Use the shared library from sysroot.  */
OUTPUT_FORMAT($OUTPUT_FORMAT_FOR_ARCH)
INPUT ( =%{_prefix}/lib64/libgomp.so.1 )" > $CROSS_LIBPATH/libgomp.so

  echo "/* GNU ld script
   Use the shared library from sysroot.  */
OUTPUT_FORMAT($OUTPUT_FORMAT_FOR_ARCH)
INPUT ( =/%{_prefix}/lib64/libstdc++.so.6 )" > $CROSS_LIBPATH/libstdc++.so

  echo "/* GNU ld script
   Use the static library from sysroot.  */
OUTPUT_FORMAT($OUTPUT_FORMAT_FOR_ARCH)
INPUT( =%{_prefix}/lib/gcc/$crossarch/%{gcc_major}/libstdc++.a )" > $CROSS_LIBPATH/libstdc++.a

  echo "/* GNU ld script
   Use the static library from sysroot.  */
OUTPUT_FORMAT($OUTPUT_FORMAT_FOR_ARCH)
INPUT( =%{_prefix}/lib/gcc/$crossarch/%{gcc_major}/libstdc++fs.a )" > $CROSS_LIBPATH/libstdc++fs.a

  echo "/* GNU ld script
   Use the static library from sysroot.  */
OUTPUT_FORMAT($OUTPUT_FORMAT_FOR_ARCH)
INPUT( =%{_prefix}/lib/gcc/$crossarch/%{gcc_major}/libstdc++exp.a )" > $CROSS_LIBPATH/libstdc++exp.a

  echo "/* GNU ld script
   Use the static library from sysroot.  */
OUTPUT_FORMAT($OUTPUT_FORMAT_FOR_ARCH)
INPUT( =%{_prefix}/lib/gcc/$crossarch/%{gcc_major}/libsupc++.a )" > $CROSS_LIBPATH/libsupc++.a

  echo "/* GNU ld script
   Use the shared library from sysroot.  */
OUTPUT_FORMAT($OUTPUT_FORMAT_FOR_ARCH)
INPUT ( =%{_prefix}/lib64/libatomic.so.1 )" > $CROSS_LIBPATH/libatomic.so

  echo "/* GNU ld script
   Add DT_NEEDED entry for -latomic only if needed.  */
OUTPUT_FORMAT($OUTPUT_FORMAT_FOR_ARCH)
INPUT ( AS_NEEDED ( -latomic ) )" > $CROSS_LIBPATH/libatomic_asneeded.so

  echo "/* GNU ld script
   Use the static library from sysroot.  */
OUTPUT_FORMAT($OUTPUT_FORMAT_FOR_ARCH)
INPUT( =%{_prefix}/lib/gcc/$crossarch/%{gcc_major}/libatomic.a )" > $CROSS_LIBPATH/libatomic.a

  ln -sf libatomic.a $CROSS_LIBPATH/libatomic_asneeded.a

  echo "/* GNU ld script
   Use the shared library from sysroot.  */
OUTPUT_FORMAT($OUTPUT_FORMAT_FOR_ARCH)
INPUT ( =%{_prefix}/lib64/libitm.so.1 )" > $CROSS_LIBPATH/libitm.so

  echo "/* GNU ld script
   Use the static library from sysroot.  */
OUTPUT_FORMAT($OUTPUT_FORMAT_FOR_ARCH)
INPUT( =%{_prefix}/lib/gcc/$crossarch/%{gcc_major}/libitm.a )" > $CROSS_LIBPATH/libitm.a

  echo "/* GNU ld script
   Use the shared library from sysroot.  */
OUTPUT_FORMAT($OUTPUT_FORMAT_FOR_ARCH)
INPUT ( =%{_prefix}/lib64/libasan.so.8 )" > $CROSS_LIBPATH/libasan.so

  echo "/* GNU ld script
   Use the object from sysroot.  */
OUTPUT_FORMAT($OUTPUT_FORMAT_FOR_ARCH)
INPUT( =%{_prefix}/lib/gcc/$crossarch/%{gcc_major}/libasan_preinit.o )" > $CROSS_LIBPATH/libasan_preinit.o

  case $crossarch in
    aarch64* | x86_64*)
      echo "/* GNU ld script
   Use the shared library from sysroot.  */
OUTPUT_FORMAT($OUTPUT_FORMAT_FOR_ARCH)
INPUT ( =%{_prefix}/lib64/libhwasan.so.0 )" > $CROSS_LIBPATH/libhwasan.so
      ;;
  esac

  echo "/* GNU ld script
   Use the object from sysroot.  */
OUTPUT_FORMAT($OUTPUT_FORMAT_FOR_ARCH)
INPUT( =%{_prefix}/lib/gcc/$crossarch/%{gcc_major}/libhwasan_preinit.o )" > $CROSS_LIBPATH/libhwasan_preinit.o

  echo "/* GNU ld script
   Use the shared library from sysroot.  */
OUTPUT_FORMAT($OUTPUT_FORMAT_FOR_ARCH)
INPUT ( =%{_prefix}/lib64/libtsan.so.2 )" > $CROSS_LIBPATH/libtsan.so

  echo "/* GNU ld script
   Use the object from sysroot.  */
OUTPUT_FORMAT($OUTPUT_FORMAT_FOR_ARCH)
INPUT( =%{_prefix}/lib/gcc/$crossarch/%{gcc_major}/libtsan_preinit.o )" > $CROSS_LIBPATH/libtsan_preinit.o

  echo "/* GNU ld script
   Use the shared library from sysroot.  */
OUTPUT_FORMAT($OUTPUT_FORMAT_FOR_ARCH)
INPUT ( =%{_prefix}/lib64/liblsan.so.0 )" > $CROSS_LIBPATH/liblsan.so

  echo "/* GNU ld script
   Use the object from sysroot.  */
OUTPUT_FORMAT($OUTPUT_FORMAT_FOR_ARCH)
INPUT( =%{_prefix}/lib/gcc/$crossarch/%{gcc_major}/liblsan_preinit.o )" > $CROSS_LIBPATH/liblsan_preinit.o

  echo "/* GNU ld script
   Use the shared library from sysroot.  */
OUTPUT_FORMAT($OUTPUT_FORMAT_FOR_ARCH)
INPUT ( =%{_prefix}/lib64/libubsan.so.1 )" > $CROSS_LIBPATH/libubsan.so

  # Help plugins find out nvra.
  echo gcc-%{version}-%{release}.%{_arch} > $CROSS_LIBPATH/rpmver

%if 0%{?fedora:1}%{?eln:1}
  PATH=$OLDPATH
%endif

  # TODO
  # Add symlink to lto plugin in the binutils plugin directory.
  #%{__mkdir_p} %{buildroot}%{_libdir}/bfd-plugins/
  #ln -s ../../libexec/gcc/$crossarch/%{gcc_major}/liblto_plugin.so \
  #   %{buildroot}%{_libdir}/$crossarch/bfd-plugins/
done
# Back to obj-%{gcc_target_platform}.
popd
echo ==================== INSTALL CROSS END =========================
%endif
FULLPATH=%{buildroot}%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
FULLEPATH=%{buildroot}%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}

%if %{build_isl}
cp -a isl-install/lib/libisl.so.23 $FULLPATH/
%endif

# fix some things
ln -sf gcc %{buildroot}%{_prefix}/bin/cc
rm -f %{buildroot}%{_prefix}/lib/cpp
ln -sf ../bin/cpp %{buildroot}/%{_prefix}/lib/cpp
ln -sf gfortran %{buildroot}%{_prefix}/bin/f95
rm -f %{buildroot}%{_infodir}/dir
gzip -9 %{buildroot}%{_infodir}/*.info*
%if %{build_ada}
ln -sf gcc %{buildroot}%{_prefix}/bin/gnatgcc
%endif
mkdir -p %{buildroot}%{_fmoddir}

%if %{build_go}
mv %{buildroot}%{_prefix}/bin/go{,.gcc}
mv %{buildroot}%{_prefix}/bin/gofmt{,.gcc}
ln -sf /etc/alternatives/go %{buildroot}%{_prefix}/bin/go
ln -sf /etc/alternatives/gofmt %{buildroot}%{_prefix}/bin/gofmt
%endif

cxxconfig="`find %{gcc_target_platform}/libstdc++-v3/include -name c++config.h`"
for i in `find %{gcc_target_platform}/[36]*/libstdc++-v3/include -name c++config.h 2>/dev/null`; do
  if ! diff -up $cxxconfig $i; then
    cat > %{buildroot}%{_prefix}/include/c++/%{gcc_major}/%{gcc_target_platform}/bits/c++config.h <<EOF
#ifndef _CPP_CPPCONFIG_WRAPPER
#define _CPP_CPPCONFIG_WRAPPER 1
#include <bits/wordsize.h>
#if __WORDSIZE == 32
%ifarch %{multilib_64_archs}
`cat $(find %{gcc_target_platform}/32/libstdc++-v3/include -name c++config.h)`
%else
`cat $(find %{gcc_target_platform}/libstdc++-v3/include -name c++config.h)`
%endif
#else
%ifarch %{multilib_64_archs}
`cat $(find %{gcc_target_platform}/libstdc++-v3/include -name c++config.h)`
%else
`cat $(find %{gcc_target_platform}/64/libstdc++-v3/include -name c++config.h)`
%endif
#endif
#endif
EOF
    break
  fi
done

for f in `find %{buildroot}%{_prefix}/include/c++/%{gcc_major}/%{gcc_target_platform}/ -name c++config.h`; do
  for i in 1 2 4 8; do
    sed -i -e 's/#define _GLIBCXX_ATOMIC_BUILTINS_'$i' 1/#ifdef __GCC_HAVE_SYNC_COMPARE_AND_SWAP_'$i'\
&\
#endif/' $f
  done
done

# Nuke bits/*.h.gch dirs
# 1) sometimes it is hard to match the exact options used for building
#    libstdc++-v3 or they aren't desirable
# 2) there are multilib issues, conflicts etc. with this
# 3) it is huge
# People can always precompile on their own whatever they want, but
# shipping this for everybody is unnecessary.
rm -rf %{buildroot}%{_prefix}/include/c++/%{gcc_major}/%{gcc_target_platform}/bits/*.h.gch

%if %{build_libstdcxx_docs}
libstdcxx_doc_builddir=%{gcc_target_platform}/libstdc++-v3/doc/doxygen
mkdir -p ../rpm.doc/libstdc++-v3
cp -r -p ../libstdc++-v3/doc/html ../rpm.doc/libstdc++-v3/html
cp -r -p $libstdcxx_doc_builddir/html ../rpm.doc/libstdc++-v3/html/api
mkdir -p %{buildroot}%{_mandir}/man3
cp -r -p $libstdcxx_doc_builddir/man/man3/* %{buildroot}%{_mandir}/man3/
find ../rpm.doc/libstdc++-v3 -name \*~ -o -name \*.orig | xargs rm -f
%endif

%ifarch sparcv9 sparc64
ln -f %{buildroot}%{_prefix}/bin/%{gcc_target_platform}-gcc \
  %{buildroot}%{_prefix}/bin/sparc-%{_vendor}-%{_target_os}-gcc
%endif
%ifarch ppc ppc64 ppc64p7
ln -f %{buildroot}%{_prefix}/bin/%{gcc_target_platform}-gcc \
  %{buildroot}%{_prefix}/bin/ppc-%{_vendor}-%{_target_os}-gcc
%endif

FULLLSUBDIR=
%ifarch sparcv9 ppc
FULLLSUBDIR=lib32
%endif
%ifarch sparc64 ppc64 ppc64p7
FULLLSUBDIR=lib64
%endif
if [ -n "$FULLLSUBDIR" ]; then
  FULLLPATH=$FULLPATH/$FULLLSUBDIR
  mkdir -p $FULLLPATH
else
  FULLLPATH=$FULLPATH
fi

find %{buildroot} -name \*.la | xargs rm -f

mv %{buildroot}%{_prefix}/%{_lib}/libgfortran.spec $FULLPATH/
%if %{build_d}
mv %{buildroot}%{_prefix}/%{_lib}/libgphobos.spec $FULLPATH/
%endif
%if %{build_libitm}
mv %{buildroot}%{_prefix}/%{_lib}/libitm.spec $FULLPATH/
%endif
%if %{build_libasan}
mv %{buildroot}%{_prefix}/%{_lib}/libsanitizer.spec $FULLPATH/
%endif
%ifnarch loongarch64
%if %{build_cobol}
mv %{buildroot}%{_prefix}/%{_lib}/libgcobol.spec $FULLPATH/
%endif
%endif
%if %{build_algol68}
mv %{buildroot}%{_prefix}/%{_lib}/libga68.spec $FULLPATH/
%endif

mkdir -p %{buildroot}/%{_lib}
mv -f %{buildroot}%{_prefix}/%{_lib}/libgcc_s.so.1 %{buildroot}/%{_lib}/libgcc_s-%{gcc_major}-%{DATE}.so.1
chmod 755 %{buildroot}/%{_lib}/libgcc_s-%{gcc_major}-%{DATE}.so.1
ln -sf libgcc_s-%{gcc_major}-%{DATE}.so.1 %{buildroot}/%{_lib}/libgcc_s.so.1
%ifarch %{ix86} x86_64 ppc ppc64 ppc64p7 ppc64le %{arm} aarch64 riscv64 loongarch64
rm -f $FULLPATH/libgcc_s.so
echo '/* GNU ld script
   Use the shared library, but some functions are only in
   the static library, so try that secondarily.  */
OUTPUT_FORMAT('`gcc -Wl,--print-output-format -nostdlib -r -o /dev/null`')
GROUP ( /%{_lib}/libgcc_s.so.1 libgcc.a )' > $FULLPATH/libgcc_s.so
%else
ln -sf /%{_lib}/libgcc_s.so.1 $FULLPATH/libgcc_s.so
%endif
rm -f $FULLPATH/libgcc_s_asneeded.so
echo '/* GNU ld script
   Add DT_NEEDED entry for libgcc_s.so only if needed.  */
OUTPUT_FORMAT('`gcc -Wl,--print-output-format -nostdlib -r -o /dev/null`')
INPUT ( AS_NEEDED ( -lgcc_s ) )' > $FULLPATH/libgcc_s_asneeded.so
%ifarch sparcv9 ppc
%ifarch ppc
rm -f $FULLPATH/64/libgcc_s.so
echo '/* GNU ld script
   Use the shared library, but some functions are only in
   the static library, so try that secondarily.  */
OUTPUT_FORMAT('`gcc -m64 -Wl,--print-output-format -nostdlib -r -o /dev/null`')
GROUP ( /lib64/libgcc_s.so.1 libgcc.a )' > $FULLPATH/64/libgcc_s.so
%else
ln -sf /lib64/libgcc_s.so.1 $FULLPATH/64/libgcc_s.so
%endif
rm -f $FULLPATH/64/libgcc_s_asneeded.so
echo '/* GNU ld script
   Add DT_NEEDED entry for libgcc_s.so only if needed.  */
OUTPUT_FORMAT('`gcc -m64 -Wl,--print-output-format -nostdlib -r -o /dev/null`')
INPUT ( AS_NEEDED ( -lgcc_s ) )' > $FULLPATH/64/libgcc_s_asneeded.so
%endif
%ifarch %{multilib_64_archs}
%ifarch x86_64 ppc64 ppc64p7
rm -f $FULLPATH/64/libgcc_s.so
echo '/* GNU ld script
   Use the shared library, but some functions are only in
   the static library, so try that secondarily.  */
OUTPUT_FORMAT('`gcc -m32 -Wl,--print-output-format -nostdlib -r -o /dev/null`')
GROUP ( /lib/libgcc_s.so.1 libgcc.a )' > $FULLPATH/32/libgcc_s.so
%else
ln -sf /lib/libgcc_s.so.1 $FULLPATH/32/libgcc_s.so
%endif
rm -f $FULLPATH/32/libgcc_s_asneeded.so
echo '/* GNU ld script
   Add DT_NEEDED entry for libgcc_s.so only if needed.  */
OUTPUT_FORMAT('`gcc -m32 -Wl,--print-output-format -nostdlib -r -o /dev/null`')
INPUT ( AS_NEEDED ( -lgcc_s ) )' > $FULLPATH/32/libgcc_s_asneeded.so
%endif

mv -f %{buildroot}%{_prefix}/%{_lib}/libgomp.spec $FULLPATH/

%if %{build_ada}
mv -f $FULLPATH/adalib/libgnarl-*.so %{buildroot}%{_prefix}/%{_lib}/
mv -f $FULLPATH/adalib/libgnat-*.so %{buildroot}%{_prefix}/%{_lib}/
rm -f $FULLPATH/adalib/libgnarl.so* $FULLPATH/adalib/libgnat.so*
%endif

mkdir -p %{buildroot}%{_prefix}/libexec/getconf
if gcc/xgcc -B gcc/ -E -P -dD -xc /dev/null | grep '__LONG_MAX__.*\(2147483647\|0x7fffffff\($\|[LU]\)\)'; then
  ln -sf POSIX_V6_ILP32_OFF32 %{buildroot}%{_prefix}/libexec/getconf/default
else
  ln -sf POSIX_V6_LP64_OFF64 %{buildroot}%{_prefix}/libexec/getconf/default
fi

mkdir -p %{buildroot}%{_datadir}/gdb/auto-load/%{_prefix}/%{_lib}
mv -f %{buildroot}%{_prefix}/%{_lib}/libstdc++*gdb.py* \
      %{buildroot}%{_datadir}/gdb/auto-load/%{_prefix}/%{_lib}/
%py_byte_compile %{python3} %{buildroot}%{_prefix}/share/gcc-%{gcc_major}/python/
%py_byte_compile %{python3} %{buildroot}%{_datadir}/gdb/auto-load/%{_prefix}/%{_lib}/

rm -f $FULLEPATH/libgccjit.so
cp -a objlibgccjit/gcc/libgccjit.so* %{buildroot}%{_prefix}/%{_lib}/
cp -a ../gcc/jit/libgccjit*.h %{buildroot}%{_prefix}/include/
/usr/bin/install -c -m 644 objlibgccjit/gcc/doc/libgccjit.info %{buildroot}/%{_infodir}/
gzip -9 %{buildroot}/%{_infodir}/libgccjit.info

rm -f $FULLEPATH/libgdiagnostics.so
cp -a objlibgccjit/gcc/libgdiagnostics.so* %{buildroot}%{_prefix}/%{_lib}/
cp -a ../gcc/libgdiagnostics*.h %{buildroot}%{_prefix}/include/
cp -a objlibgccjit/gcc/sarif-replay %{buildroot}%{_prefix}/bin/

sed -e 's,\.\./include/,../../../../include/,' \
  %{buildroot}%{_prefix}/%{_lib}/libstdc++.modules.json \
  > $FULLPATH/libstdc++.modules.json

pushd $FULLPATH
if [ "%{_lib}" = "lib" ]; then
%if %{build_objc}
ln -sf ../../../libobjc.so.4 libobjc.so
%endif
ln -sf ../../../libstdc++.so.6.*[0-9] libstdc++.so
ln -sf ../../../libgfortran.so.5.* libgfortran.so
ln -sf ../../../libgomp.so.1.* libgomp.so
%if %{build_go}
ln -sf ../../../libgo.so.25.* libgo.so
%endif
%if %{build_libquadmath}
ln -sf ../../../libquadmath.so.0.* libquadmath.so
%endif
%if %{build_d}
ln -sf ../../../libgdruntime.so.7.* libgdruntime.so
ln -sf ../../../libgphobos.so.7.* libgphobos.so
%endif
%if %{build_m2}
for i in cor iso log min pim; do
  ln -sf ../../../libm2$i.so.21.* libm2$i.so
done
%endif
%if %{build_cobol}
ln -sf ../../../libgcobol.so.2.* libgcobol.so
%endif
%if %{build_algol68}
ln -sf ../../../libga68.so.2.* libga68.so
objcopy --dump-section .a68_exports=ga68.m68 ../../../libga68.so.2.*
%endif
%if %{build_libitm}
ln -sf ../../../libitm.so.1.* libitm.so
%endif
%if %{build_libatomic}
ln -sf ../../../libatomic.so.1.* libatomic.so
rm -f libatomic_asneeded.so libatomic_asneeded.a
echo '/* GNU ld script
   Add DT_NEEDED entry for -latomic only if needed.  */
OUTPUT_FORMAT('`gcc -Wl,--print-output-format -nostdlib -r -o /dev/null`')
INPUT ( AS_NEEDED ( -latomic ) )' > libatomic_asneeded.so
ln -sf libatomic.a libatomic_asneeded.a
%endif
%if %{build_libasan}
ln -sf ../../../libasan.so.8.* libasan.so
mv ../../../libasan_preinit.o libasan_preinit.o
%endif
%if %{build_libubsan}
ln -sf ../../../libubsan.so.1.* libubsan.so
%endif
else
%if %{build_objc}
ln -sf ../../../../%{_lib}/libobjc.so.4 libobjc.so
%endif
ln -sf ../../../../%{_lib}/libstdc++.so.6.*[0-9] libstdc++.so
ln -sf ../../../../%{_lib}/libgfortran.so.5.* libgfortran.so
ln -sf ../../../../%{_lib}/libgomp.so.1.* libgomp.so
%if %{build_go}
ln -sf ../../../../%{_lib}/libgo.so.25.* libgo.so
%endif
%if %{build_libquadmath}
ln -sf ../../../../%{_lib}/libquadmath.so.0.* libquadmath.so
%endif
%if %{build_d}
ln -sf ../../../../%{_lib}/libgdruntime.so.7.* libgdruntime.so
ln -sf ../../../../%{_lib}/libgphobos.so.7.* libgphobos.so
%endif
%if %{build_m2}
for i in cor iso log min pim; do
  ln -sf ../../../../%{_lib}/libm2$i.so.21.* libm2$i.so
done
%endif
%if %{build_cobol}
ln -sf ../../../../%{_lib}/libgcobol.so.2.* libgcobol.so
%endif
%if %{build_algol68}
ln -sf ../../../../%{_lib}/libga68.so.2.* libga68.so
objcopy --dump-section .a68_exports=ga68.m68 ../../../../%{_lib}/libga68.so.2.*
%endif
%if %{build_libitm}
ln -sf ../../../../%{_lib}/libitm.so.1.* libitm.so
%endif
%if %{build_libatomic}
ln -sf ../../../../%{_lib}/libatomic.so.1.* libatomic.so
rm -f libatomic_asneeded.so libatomic_asneeded.a
echo '/* GNU ld script
   Add DT_NEEDED entry for -latomic only if needed.  */
OUTPUT_FORMAT('`gcc -Wl,--print-output-format -nostdlib -r -o /dev/null`')
INPUT ( AS_NEEDED ( -latomic ) )' > libatomic_asneeded.so
ln -sf libatomic.a libatomic_asneeded.a
%endif
%if %{build_libasan}
ln -sf ../../../../%{_lib}/libasan.so.8.* libasan.so
mv ../../../../%{_lib}/libasan_preinit.o libasan_preinit.o
%endif
%if %{build_libubsan}
ln -sf ../../../../%{_lib}/libubsan.so.1.* libubsan.so
%endif
%if %{build_libtsan}
rm -f libtsan.so
echo 'INPUT ( %{_prefix}/%{_lib}/'`echo ../../../../%{_lib}/libtsan.so.2.* | sed 's,^.*libt,libt,'`' )' > libtsan.so
mv ../../../../%{_lib}/libtsan_preinit.o libtsan_preinit.o
%endif
%if %{build_libhwasan}
rm -f libhwasan.so
echo 'INPUT ( %{_prefix}/%{_lib}/'`echo ../../../../%{_lib}/libhwasan.so.0.* | sed 's,^.*libh,libh,'`' )' > libhwasan.so
mv ../../../../%{_lib}/libhwasan_preinit.o libhwasan_preinit.o
%endif
%if %{build_liblsan}
rm -f liblsan.so
echo 'INPUT ( %{_prefix}/%{_lib}/'`echo ../../../../%{_lib}/liblsan.so.0.* | sed 's,^.*libl,libl,'`' )' > liblsan.so
mv ../../../../%{_lib}/liblsan_preinit.o liblsan_preinit.o
%endif
fi
mv -f %{buildroot}%{_prefix}/%{_lib}/libstdc++.*a $FULLLPATH/
mv -f %{buildroot}%{_prefix}/%{_lib}/libstdc++fs.*a $FULLLPATH/
mv -f %{buildroot}%{_prefix}/%{_lib}/libstdc++exp.*a $FULLLPATH/
mv -f %{buildroot}%{_prefix}/%{_lib}/libsupc++.*a $FULLLPATH/
mv -f %{buildroot}%{_prefix}/%{_lib}/libgfortran.*a $FULLLPATH/
%if %{build_objc}
mv -f %{buildroot}%{_prefix}/%{_lib}/libobjc.*a .
%endif
mv -f %{buildroot}%{_prefix}/%{_lib}/libgomp.*a .
%if %{build_libquadmath}
mv -f %{buildroot}%{_prefix}/%{_lib}/libquadmath.*a $FULLLPATH/
%endif
%if %{build_d}
mv -f %{buildroot}%{_prefix}/%{_lib}/libgdruntime.*a $FULLLPATH/
mv -f %{buildroot}%{_prefix}/%{_lib}/libgphobos.*a $FULLLPATH/
%endif
%if %{build_m2}
for i in cor iso log min pim; do
  mv -f %{buildroot}%{_prefix}/%{_lib}/libm2$i.*a $FULLLPATH/
  rm -f m2/m2$i/*.{a,la}
  ln -sf ../../libm2$i.so m2/m2$i/
  ln -sf ../../libm2$i.a m2/m2$i/
done
%endif
%if %{build_cobol}
%ifnarch loongarch64
mv -f %{buildroot}%{_prefix}/%{_lib}/libgcobol.*a $FULLLPATH/
%endif
%endif
%if %{build_algol68}
mv -f %{buildroot}%{_prefix}/%{_lib}/libga68.*a $FULLLPATH/
%endif
%if %{build_libitm}
mv -f %{buildroot}%{_prefix}/%{_lib}/libitm.*a $FULLLPATH/
%endif
%if %{build_libatomic}
mv -f %{buildroot}%{_prefix}/%{_lib}/libatomic.*a $FULLPATH/
%endif
%if %{build_libasan}
mv -f %{buildroot}%{_prefix}/%{_lib}/libasan.*a $FULLLPATH/
%endif
%if %{build_libubsan}
mv -f %{buildroot}%{_prefix}/%{_lib}/libubsan.*a $FULLLPATH/
%endif
%if %{build_libtsan}
mv -f %{buildroot}%{_prefix}/%{_lib}/libtsan.*a $FULLPATH/
%endif
%if %{build_libhwasan}
mv -f %{buildroot}%{_prefix}/%{_lib}/libhwasan.*a $FULLPATH/
%endif
%if %{build_liblsan}
mv -f %{buildroot}%{_prefix}/%{_lib}/liblsan.*a $FULLPATH/
%endif
%if %{build_go}
mv -f %{buildroot}%{_prefix}/%{_lib}/libgo.*a $FULLLPATH/
mv -f %{buildroot}%{_prefix}/%{_lib}/libgobegin.*a $FULLLPATH/
mv -f %{buildroot}%{_prefix}/%{_lib}/libgolibbegin.*a $FULLLPATH/
%endif

%if %{build_ada}
%ifarch sparcv9 ppc
rm -rf $FULLPATH/64/ada{include,lib}
%endif
%ifarch %{multilib_64_archs}
rm -rf $FULLPATH/32/ada{include,lib}
%endif
if [ "$FULLPATH" != "$FULLLPATH" ]; then
mv -f $FULLPATH/ada{include,lib} $FULLLPATH/
pushd $FULLLPATH/adalib
if [ "%{_lib}" = "lib" ]; then
ln -sf ../../../../../libgnarl-*.so libgnarl.so
ln -sf ../../../../../libgnarl-*.so libgnarl-%{gcc_major}.so
ln -sf ../../../../../libgnat-*.so libgnat.so
ln -sf ../../../../../libgnat-*.so libgnat-%{gcc_major}.so
else
ln -sf ../../../../../../%{_lib}/libgnarl-*.so libgnarl.so
ln -sf ../../../../../../%{_lib}/libgnarl-*.so libgnarl-%{gcc_major}.so
ln -sf ../../../../../../%{_lib}/libgnat-*.so libgnat.so
ln -sf ../../../../../../%{_lib}/libgnat-*.so libgnat-%{gcc_major}.so
fi
popd
else
pushd $FULLPATH/adalib
if [ "%{_lib}" = "lib" ]; then
ln -sf ../../../../libgnarl-*.so libgnarl.so
ln -sf ../../../../libgnarl-*.so libgnarl-%{gcc_major}.so
ln -sf ../../../../libgnat-*.so libgnat.so
ln -sf ../../../../libgnat-*.so libgnat-%{gcc_major}.so
else
ln -sf ../../../../../%{_lib}/libgnarl-*.so libgnarl.so
ln -sf ../../../../../%{_lib}/libgnarl-*.so libgnarl-%{gcc_major}.so
ln -sf ../../../../../%{_lib}/libgnat-*.so libgnat.so
ln -sf ../../../../../%{_lib}/libgnat-*.so libgnat-%{gcc_major}.so
fi
popd
fi
%endif

%ifarch sparcv9 ppc
%if %{build_objc}
ln -sf ../../../../../lib64/libobjc.so.4 64/libobjc.so
%endif
ln -sf ../`echo ../../../../lib/libstdc++.so.6.*[0-9] | sed s~/lib/~/lib64/~` 64/libstdc++.so
ln -sf ../`echo ../../../../lib/libgfortran.so.5.* | sed s~/lib/~/lib64/~` 64/libgfortran.so
ln -sf ../`echo ../../../../lib/libgomp.so.1.* | sed s~/lib/~/lib64/~` 64/libgomp.so
%if %{build_go}
rm -f libgo.so
echo 'INPUT ( %{_prefix}/lib/'`echo ../../../../lib/libgo.so.25.* | sed 's,^.*libg,libg,'`' )' > libgo.so
echo 'INPUT ( %{_prefix}/lib64/'`echo ../../../../lib/libgo.so.25.* | sed 's,^.*libg,libg,'`' )' > 64/libgo.so
%endif
%if %{build_libquadmath}
rm -f libquadmath.so
echo 'INPUT ( %{_prefix}/lib/'`echo ../../../../lib/libquadmath.so.0.* | sed 's,^.*libq,libq,'`' )' > libquadmath.so
echo 'INPUT ( %{_prefix}/lib64/'`echo ../../../../lib/libquadmath.so.0.* | sed 's,^.*libq,libq,'`' )' > 64/libquadmath.so
%endif
%if %{build_d}
rm -f libgdruntime.so libgphobos.so
echo 'INPUT ( %{_prefix}/lib/'`echo ../../../../lib/libgdruntime.so.7.* | sed 's,^.*libg,libg,'`' )' > libgdruntime.so
echo 'INPUT ( %{_prefix}/lib64/'`echo ../../../../lib/libgdruntime.so.7.* | sed 's,^.*libg,libg,'`' )' > 64/libgdruntime.so
echo 'INPUT ( %{_prefix}/lib/'`echo ../../../../lib/libgphobos.so.7.* | sed 's,^.*libg,libg,'`' )' > libgphobos.so
echo 'INPUT ( %{_prefix}/lib64/'`echo ../../../../lib/libgphobos.so.7.* | sed 's,^.*libg,libg,'`' )' > 64/libgphobos.so
%endif
%if %{build_m2}
for i in cor iso log min pim; do
  rm -f libm2$i.so
  echo 'INPUT ( %{_prefix}/lib/'`echo ../../../../lib/libm2$i.so.21.* | sed 's,^.*libm,libm,'`' )' > libm2$i.so
  echo 'INPUT ( %{_prefix}/lib64/'`echo ../../../../lib/libm2$i.so.21.* | sed 's,^.*libm,libm,'`' )' > 64/libm2$i.so
  rm -f 64/m2/m2$i/*.{a,la}
  ln -sf ../../libm2$i.so 64/m2/m2$i/
  ln -sf ../../libm2$i.a 64/m2/m2$i/
done
%endif
%if %{build_cobol}
rm -f libgcobol.so
echo 'INPUT ( %{_prefix}/lib/'`echo ../../../../lib/libgcobol.so.2.* | sed 's,^.*libg,libg,'`' )' > libgcobol.so
echo 'INPUT ( %{_prefix}/lib64/'`echo ../../../../lib/libgcobol.so.2.* | sed 's,^.*libg,libg,'`' )' > 64/libgcobol.so
%endif
%if %{build_algol68}
rm -f libga68.so
echo 'INPUT ( %{_prefix}/lib/'`echo ../../../../lib/libga68.so.2.* | sed 's,^.*libg,libg,'`' )' > libga68.so
echo 'INPUT ( %{_prefix}/lib64/'`echo ../../../../lib/libga68.so.2.* | sed 's,^.*libg,libg,'`' )' > 64/libga68.so
objcopy --dump-section .a68_exports=64/ga68.m68 ../../../../lib/libga68.so.2.*
%endif
%if %{build_libitm}
rm -f libitm.so
echo 'INPUT ( %{_prefix}/lib/'`echo ../../../../lib/libitm.so.1.* | sed 's,^.*libi,libi,'`' )' > libitm.so
echo 'INPUT ( %{_prefix}/lib64/'`echo ../../../../lib/libitm.so.1.* | sed 's,^.*libi,libi,'`' )' > 64/libitm.so
%endif
%if %{build_libatomic}
rm -f libatomic.so
echo 'INPUT ( %{_prefix}/lib/'`echo ../../../../lib/libatomic.so.1.* | sed 's,^.*liba,liba,'`' )' > libatomic.so
echo 'INPUT ( %{_prefix}/lib64/'`echo ../../../../lib/libatomic.so.1.* | sed 's,^.*liba,liba,'`' )' > 64/libatomic.so
mv -f %{buildroot}%{_prefix}/lib64/libatomic.*a 64/
rm -f libatomic_asneeded.so libatomic_asneeded.a 64/libatomic_asneeded.so 64/libatomic_asneeded.a
echo '/* GNU ld script
   Add DT_NEEDED entry for -latomic only if needed.  */
OUTPUT_FORMAT('`gcc -Wl,--print-output-format -nostdlib -r -o /dev/null`')
INPUT ( AS_NEEDED ( -latomic ) )' > libatomic_asneeded.so
ln -sf libatomic.a libatomic_asneeded.a
echo '/* GNU ld script
   Add DT_NEEDED entry for -latomic only if needed.  */
OUTPUT_FORMAT('`gcc -m64 -Wl,--print-output-format -nostdlib -r -o /dev/null`')
INPUT ( AS_NEEDED ( -latomic ) )' > 64/libatomic_asneeded.so
ln -sf libatomic.a 64/libatomic_asneeded.a
%endif
%if %{build_libasan}
rm -f libasan.so
echo 'INPUT ( %{_prefix}/lib/'`echo ../../../../lib/libasan.so.8.* | sed 's,^.*liba,liba,'`' )' > libasan.so
echo 'INPUT ( %{_prefix}/lib64/'`echo ../../../../lib/libasan.so.8.* | sed 's,^.*liba,liba,'`' )' > 64/libasan.so
mv ../../../../lib64/libasan_preinit.o 64/libasan_preinit.o
%endif
%if %{build_libubsan}
rm -f libubsan.so
echo 'INPUT ( %{_prefix}/lib/'`echo ../../../../lib/libubsan.so.1.* | sed 's,^.*libu,libu,'`' )' > libubsan.so
echo 'INPUT ( %{_prefix}/lib64/'`echo ../../../../lib/libubsan.so.1.* | sed 's,^.*libu,libu,'`' )' > 64/libubsan.so
%endif
ln -sf lib32/libgfortran.a libgfortran.a
ln -sf ../lib64/libgfortran.a 64/libgfortran.a
%if %{build_objc}
mv -f %{buildroot}%{_prefix}/lib64/libobjc.*a 64/
%endif
mv -f %{buildroot}%{_prefix}/lib64/libgomp.*a 64/
ln -sf lib32/libstdc++.a libstdc++.a
ln -sf ../lib64/libstdc++.a 64/libstdc++.a
ln -sf lib32/libstdc++fs.a libstdc++fs.a
ln -sf ../lib64/libstdc++fs.a 64/libstdc++fs.a
ln -sf lib32/libstdc++exp.a libstdc++exp.a
ln -sf ../lib64/libstdc++exp.a 64/libstdc++exp.a
ln -sf lib32/libsupc++.a libsupc++.a
ln -sf ../lib64/libsupc++.a 64/libsupc++.a
%if %{build_libquadmath}
ln -sf lib32/libquadmath.a libquadmath.a
ln -sf ../lib64/libquadmath.a 64/libquadmath.a
%endif
%if %{build_d}
ln -sf lib32/libgdruntime.a libgdruntime.a
ln -sf ../lib64/libgdruntime.a 64/libgdruntime.a
ln -sf lib32/libgphobos.a libgphobos.a
ln -sf ../lib64/libgphobos.a 64/libgphobos.a
%endif
%if %{build_m2}
for i in cor iso log min pim; do
  ln -sf lib32/libm2$i.a libm2$i.a
  ln -sf ../lib64/libm2$i.a 64/libm2$i.a
done
%endif
%if %{build_cobol}
%ifnarch loongarch64
ln -sf lib32/libgcobol.a libgcobol.a
ln -sf ../lib64/libgcobol.a 64/libgcobol.a
%endif
%endif
%if %{build_algol68}
ln -sf lib32/libga68.a libga68.a
ln -sf ../lib64/libga68.a 64/libga68.a
%endif
%if %{build_libitm}
ln -sf lib32/libitm.a libitm.a
ln -sf ../lib64/libitm.a 64/libitm.a
%endif
%if %{build_libasan}
ln -sf lib32/libasan.a libasan.a
ln -sf ../lib64/libasan.a 64/libasan.a
%endif
%if %{build_libubsan}
ln -sf lib32/libubsan.a libubsan.a
ln -sf ../lib64/libubsan.a 64/libubsan.a
%endif
%if %{build_go}
ln -sf lib32/libgo.a libgo.a
ln -sf ../lib64/libgo.a 64/libgo.a
ln -sf lib32/libgobegin.a libgobegin.a
ln -sf ../lib64/libgobegin.a 64/libgobegin.a
ln -sf lib32/libgolibbegin.a libgolibbegin.a
ln -sf ../lib64/libgolibbegin.a 64/libgolibbegin.a
%endif
%if %{build_ada}
ln -sf lib32/adainclude adainclude
ln -sf ../lib64/adainclude 64/adainclude
ln -sf lib32/adalib adalib
ln -sf ../lib64/adalib 64/adalib
%endif
%endif
%ifarch %{multilib_64_archs}
mkdir -p 32
%if %{build_objc}
ln -sf ../../../../libobjc.so.4 32/libobjc.so
%endif
ln -sf ../`echo ../../../../lib64/libstdc++.so.6.*[0-9] | sed s~/../lib64/~/~` 32/libstdc++.so
ln -sf ../`echo ../../../../lib64/libgfortran.so.5.* | sed s~/../lib64/~/~` 32/libgfortran.so
ln -sf ../`echo ../../../../lib64/libgomp.so.1.* | sed s~/../lib64/~/~` 32/libgomp.so
%if %{build_go}
rm -f libgo.so
echo 'INPUT ( %{_prefix}/lib64/'`echo ../../../../lib64/libgo.so.25.* | sed 's,^.*libg,libg,'`' )' > libgo.so
echo 'INPUT ( %{_prefix}/lib/'`echo ../../../../lib64/libgo.so.25.* | sed 's,^.*libg,libg,'`' )' > 32/libgo.so
%endif
%if %{build_libquadmath}
rm -f libquadmath.so
echo 'INPUT ( %{_prefix}/lib64/'`echo ../../../../lib64/libquadmath.so.0.* | sed 's,^.*libq,libq,'`' )' > libquadmath.so
echo 'INPUT ( %{_prefix}/lib/'`echo ../../../../lib64/libquadmath.so.0.* | sed 's,^.*libq,libq,'`' )' > 32/libquadmath.so
%endif
%if %{build_d}
rm -f libgdruntime.so libgphobos.so
echo 'INPUT ( %{_prefix}/lib64/'`echo ../../../../lib64/libgdruntime.so.7.* | sed 's,^.*libg,libg,'`' )' > libgdruntime.so
echo 'INPUT ( %{_prefix}/lib/'`echo ../../../../lib64/libgdruntime.so.7.* | sed 's,^.*libg,libg,'`' )' > 32/libgdruntime.so
echo 'INPUT ( %{_prefix}/lib64/'`echo ../../../../lib64/libgphobos.so.7.* | sed 's,^.*libg,libg,'`' )' > libgphobos.so
echo 'INPUT ( %{_prefix}/lib/'`echo ../../../../lib64/libgphobos.so.7.* | sed 's,^.*libg,libg,'`' )' > 32/libgphobos.so
%endif
%if %{build_m2}
for i in cor iso log min pim; do
  rm -f libm2$i.so
  echo 'INPUT ( %{_prefix}/lib64/'`echo ../../../../lib64/libm2$i.so.21.* | sed 's,^.*libm,libm,'`' )' > libm2$i.so
  echo 'INPUT ( %{_prefix}/lib/'`echo ../../../../lib64/libm2$i.so.21.* | sed 's,^.*libm,libm,'`' )' > 32/libm2$i.so
  rm -f 32/m2/m2$i/*.{a,la}
  ln -sf ../../libm2$i.so 32/m2/m2$i/
  ln -sf ../../libm2$i.a 32/m2/m2$i/
done
%endif
%if %{build_cobol}
rm -f libgcobol.so
echo 'INPUT ( %{_prefix}/lib64/'`echo ../../../../lib64/libgcobol.so.2.* | sed 's,^.*libg,libg,'`' )' > libgcobol.so
#echo 'INPUT ( %{_prefix}/lib/'`echo ../../../../lib64/libgcobol.so.2.* | sed 's,^.*libg,libg,'`' )' > 32/libgcobol.so
%endif
%if %{build_algol68}
rm -f libga68.so
echo 'INPUT ( %{_prefix}/lib64/'`echo ../../../../lib64/libga68.so.2.* | sed 's,^.*libg,libg,'`' )' > libga68.so
echo 'INPUT ( %{_prefix}/lib/'`echo ../../../../lib64/libga68.so.2.* | sed 's,^.*libg,libg,'`' )' > 32/libga68.so
objcopy --dump-section .a68_exports=32/ga68.m68 ../../../../lib64/libga68.so.2.*
%endif
%if %{build_libitm}
rm -f libitm.so
echo 'INPUT ( %{_prefix}/lib64/'`echo ../../../../lib64/libitm.so.1.* | sed 's,^.*libi,libi,'`' )' > libitm.so
echo 'INPUT ( %{_prefix}/lib/'`echo ../../../../lib64/libitm.so.1.* | sed 's,^.*libi,libi,'`' )' > 32/libitm.so
%endif
%if %{build_libatomic}
rm -f libatomic.so
echo 'INPUT ( %{_prefix}/lib64/'`echo ../../../../lib64/libatomic.so.1.* | sed 's,^.*liba,liba,'`' )' > libatomic.so
echo 'INPUT ( %{_prefix}/lib/'`echo ../../../../lib64/libatomic.so.1.* | sed 's,^.*liba,liba,'`' )' > 32/libatomic.so
mv -f %{buildroot}%{_prefix}/lib/libatomic.*a 32/
rm -f libatomic_asneeded.so libatomic_asneeded.a 32/libatomic_asneeded.so 32/libatomic_asneeded.a
echo '/* GNU ld script
   Add DT_NEEDED entry for -latomic only if needed.  */
OUTPUT_FORMAT('`gcc -Wl,--print-output-format -nostdlib -r -o /dev/null`')
INPUT ( AS_NEEDED ( -latomic ) )' > libatomic_asneeded.so
ln -sf libatomic.a libatomic_asneeded.a
echo '/* GNU ld script
   Add DT_NEEDED entry for -latomic only if needed.  */
OUTPUT_FORMAT('`gcc -m32 -Wl,--print-output-format -nostdlib -r -o /dev/null`')
INPUT ( AS_NEEDED ( -latomic ) )' > 32/libatomic_asneeded.so
ln -sf libatomic.a 32/libatomic_asneeded.a
%endif
%if %{build_libasan}
rm -f libasan.so
echo 'INPUT ( %{_prefix}/lib64/'`echo ../../../../lib64/libasan.so.8.* | sed 's,^.*liba,liba,'`' )' > libasan.so
echo 'INPUT ( %{_prefix}/lib/'`echo ../../../../lib64/libasan.so.8.* | sed 's,^.*liba,liba,'`' )' > 32/libasan.so
mv ../../../../lib/libasan_preinit.o 32/libasan_preinit.o
%endif
%if %{build_libubsan}
rm -f libubsan.so
echo 'INPUT ( %{_prefix}/lib64/'`echo ../../../../lib64/libubsan.so.1.* | sed 's,^.*libu,libu,'`' )' > libubsan.so
echo 'INPUT ( %{_prefix}/lib/'`echo ../../../../lib64/libubsan.so.1.* | sed 's,^.*libu,libu,'`' )' > 32/libubsan.so
%endif
%if %{build_objc}
mv -f %{buildroot}%{_prefix}/lib/libobjc.*a 32/
%endif
mv -f %{buildroot}%{_prefix}/lib/libgomp.*a 32/
%endif
%ifarch sparc64 ppc64 ppc64p7
ln -sf ../lib32/libgfortran.a 32/libgfortran.a
ln -sf lib64/libgfortran.a libgfortran.a
ln -sf ../lib32/libstdc++.a 32/libstdc++.a
ln -sf lib64/libstdc++.a libstdc++.a
ln -sf ../lib32/libstdc++fs.a 32/libstdc++fs.a
ln -sf lib64/libstdc++fs.a libstdc++fs.a
ln -sf ../lib32/libstdc++exp.a 32/libstdc++exp.a
ln -sf lib64/libstdc++exp.a libstdc++exp.a
ln -sf ../lib32/libsupc++.a 32/libsupc++.a
ln -sf lib64/libsupc++.a libsupc++.a
%if %{build_libquadmath}
ln -sf ../lib32/libquadmath.a 32/libquadmath.a
ln -sf lib64/libquadmath.a libquadmath.a
%endif
%if %{build_d}
ln -sf ../lib32/libgdruntime.a 32/libgdruntime.a
ln -sf lib64/libgdruntime.a libgdruntime.a
ln -sf ../lib32/libgphobos.a 32/libgphobos.a
ln -sf lib64/libgphobos.a libgphobos.a
%endif
%if %{build_m2}
for i in cor iso log min pim; do
  ln -sf ../lib32/libm2$i.a 32/libm2$i.a
  ln -sf lib64/libm2$i.a libm2$i.a
done
%endif
%if %{build_cobol}
ln -sf ../lib32/libgcobol.a 32/libgcobol.a
ln -sf lib64/libgcobol.a libgcobol.a
%endif
%if %{build_algol68}
ln -sf ../lib32/libga68.a 32/libga68.a
ln -sf lib64/libga68.a libga68.a
%endif
%if %{build_libitm}
ln -sf ../lib32/libitm.a 32/libitm.a
ln -sf lib64/libitm.a libitm.a
%endif
%if %{build_libasan}
ln -sf ../lib32/libasan.a 32/libasan.a
ln -sf lib64/libasan.a libasan.a
%endif
%if %{build_libubsan}
ln -sf ../lib32/libubsan.a 32/libubsan.a
ln -sf lib64/libubsan.a libubsan.a
%endif
%if %{build_go}
ln -sf ../lib32/libgo.a 32/libgo.a
ln -sf lib64/libgo.a libgo.a
ln -sf ../lib32/libgobegin.a 32/libgobegin.a
ln -sf lib64/libgobegin.a libgobegin.a
ln -sf ../lib32/libgolibbegin.a 32/libgolibbegin.a
ln -sf lib64/libgolibbegin.a libgolibbegin.a
%endif
%if %{build_ada}
ln -sf ../lib32/adainclude 32/adainclude
ln -sf lib64/adainclude adainclude
ln -sf ../lib32/adalib 32/adalib
ln -sf lib64/adalib adalib
%endif
%else
%ifarch %{multilib_64_archs}
ln -sf ../../../%{multilib_32_arch}-%{_vendor}-%{_target_os}/%{gcc_major}/libgfortran.a 32/libgfortran.a
ln -sf ../../../%{multilib_32_arch}-%{_vendor}-%{_target_os}/%{gcc_major}/libstdc++.a 32/libstdc++.a
ln -sf ../../../%{multilib_32_arch}-%{_vendor}-%{_target_os}/%{gcc_major}/libstdc++fs.a 32/libstdc++fs.a
ln -sf ../../../%{multilib_32_arch}-%{_vendor}-%{_target_os}/%{gcc_major}/libstdc++exp.a 32/libstdc++exp.a
ln -sf ../../../%{multilib_32_arch}-%{_vendor}-%{_target_os}/%{gcc_major}/libsupc++.a 32/libsupc++.a
%if %{build_libquadmath}
ln -sf ../../../%{multilib_32_arch}-%{_vendor}-%{_target_os}/%{gcc_major}/libquadmath.a 32/libquadmath.a
%endif
%if %{build_d}
ln -sf ../../../%{multilib_32_arch}-%{_vendor}-%{_target_os}/%{gcc_major}/libgdruntime.a 32/libgdruntime.a
ln -sf ../../../%{multilib_32_arch}-%{_vendor}-%{_target_os}/%{gcc_major}/libgphobos.a 32/libgphobos.a
%endif
%if %{build_m2}
for i in cor iso log min pim; do
  ln -sf ../../../%{multilib_32_arch}-%{_vendor}-%{_target_os}/%{gcc_major}/libm2$i.a 32/libm2$i.a
done
%endif
%if %{build_cobol}
#ln -sf ../../../%{multilib_32_arch}-%{_vendor}-%{_target_os}/%{gcc_major}/libgcobol.a 32/libgcobol.a
%endif
%if %{build_algol68}
ln -sf ../../../%{multilib_32_arch}-%{_vendor}-%{_target_os}/%{gcc_major}/libga68.a 32/libga68.a
%endif
%if %{build_libitm}
ln -sf ../../../%{multilib_32_arch}-%{_vendor}-%{_target_os}/%{gcc_major}/libitm.a 32/libitm.a
%endif
%if %{build_libasan}
ln -sf ../../../%{multilib_32_arch}-%{_vendor}-%{_target_os}/%{gcc_major}/libasan.a 32/libasan.a
%endif
%if %{build_libubsan}
ln -sf ../../../%{multilib_32_arch}-%{_vendor}-%{_target_os}/%{gcc_major}/libubsan.a 32/libubsan.a
%endif
%if %{build_go}
ln -sf ../../../%{multilib_32_arch}-%{_vendor}-%{_target_os}/%{gcc_major}/libgo.a 32/libgo.a
ln -sf ../../../%{multilib_32_arch}-%{_vendor}-%{_target_os}/%{gcc_major}/libgobegin.a 32/libgobegin.a
ln -sf ../../../%{multilib_32_arch}-%{_vendor}-%{_target_os}/%{gcc_major}/libgolibbegin.a 32/libgolibbegin.a
%endif
%if %{build_ada}
ln -sf ../../../%{multilib_32_arch}-%{_vendor}-%{_target_os}/%{gcc_major}/adainclude 32/adainclude
ln -sf ../../../%{multilib_32_arch}-%{_vendor}-%{_target_os}/%{gcc_major}/adalib 32/adalib
%endif
%endif
%endif

# If we are building a debug package then copy all of the static archives
# into the debug directory to keep them as unstripped copies.
# if 0%{?_enable_debug_packages}
%if 0
for d in . $FULLLSUBDIR; do
  mkdir -p $RPM_BUILD_ROOT%{_prefix}/lib/debug%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/$d
  for f in `find $d -maxdepth 1 -a \
		\( -name libasan.a -o -name libatomic.a \
		-o -name libcaf_single.a -o -name libcaf_shmem.a \
		-o -name libgcc.a -o -name libgcc_eh.a \
		-o -name libgcov.a -o -name libgfortran.a \
		-o -name libgo.a -o -name libgobegin.a \
		-o -name libgolibbegin.a -o -name libgomp.a \
		-o -name libitm.a -o -name liblsan.a \
		-o -name libobjc.a -o -name libgdruntime.a -o -name libgphobos.a \
		-o -name libm2\*.a -o -name libquadmath.a -o -name libstdc++.a \
		-o -name libstdc++fs.a -o -name libstdc++exp.a \
		-o -name libsupc++.a -o -name libgcobol.a \
		-o -name libtsan.a -o -name libubsan.a \) -a -type f`; do
    cp -a $f $RPM_BUILD_ROOT%{_prefix}/lib/debug%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/$d/
  done
done
%endif

# Strip debug info from Fortran/ObjC/Java static libraries
strip -g `find . \( -name libgfortran.a -o -name libobjc.a -o -name libgomp.a \
		    -o -name libgcc.a -o -name libgcov.a -o -name libquadmath.a \
		    -o -name libgdruntime.a -o -name libgphobos.a -o -name libm2\*.a \
		    -o -name libitm.a -o -name libgo.a -o -name libcaf\*.a \
		    -o -name libatomic.a -o -name libasan.a -o -name libtsan.a \
		    -o -name libubsan.a -o -name liblsan.a -o -name libcc1.a \
		    -o -name libgcobol.a \) \
		 -a -type f`
popd
chmod 755 %{buildroot}%{_prefix}/%{_lib}/libgfortran.so.5.*
chmod 755 %{buildroot}%{_prefix}/%{_lib}/libgomp.so.1.*
chmod 755 %{buildroot}%{_prefix}/%{_lib}/libcc1.so.0.*
%if %{build_libquadmath}
chmod 755 %{buildroot}%{_prefix}/%{_lib}/libquadmath.so.0.*
%endif
%if %{build_d}
chmod 755 %{buildroot}%{_prefix}/%{_lib}/libgdruntime.so.7.*
chmod 755 %{buildroot}%{_prefix}/%{_lib}/libgphobos.so.7.*
%endif
%if %{build_m2}
for i in cor iso log min pim; do
  chmod 755 %{buildroot}%{_prefix}/%{_lib}/libm2$i.so.21.*
done
%endif
%if %{build_cobol}
%ifnarch loongarch64
chmod 755 %{buildroot}%{_prefix}/%{_lib}/libgcobol.so.2.*
%endif
%endif
%if %{build_algol68}
chmod 755 %{buildroot}%{_prefix}/%{_lib}/libga68.so.2.*
%endif
%if %{build_libitm}
chmod 755 %{buildroot}%{_prefix}/%{_lib}/libitm.so.1.*
%endif
%if %{build_libatomic}
chmod 755 %{buildroot}%{_prefix}/%{_lib}/libatomic.so.1.*
%endif
%if %{build_libasan}
chmod 755 %{buildroot}%{_prefix}/%{_lib}/libasan.so.8.*
%endif
%if %{build_libubsan}
chmod 755 %{buildroot}%{_prefix}/%{_lib}/libubsan.so.1.*
%endif
%if %{build_libtsan}
chmod 755 %{buildroot}%{_prefix}/%{_lib}/libtsan.so.2.*
%endif
%if %{build_libhwasan}
chmod 755 %{buildroot}%{_prefix}/%{_lib}/libhwasan.so.0.*
%endif
%if %{build_liblsan}
chmod 755 %{buildroot}%{_prefix}/%{_lib}/liblsan.so.0.*
%endif
%if %{build_go}
# Avoid stripping these libraries and binaries.
chmod 644 %{buildroot}%{_prefix}/%{_lib}/libgo.so.25.*
chmod 644 %{buildroot}%{_prefix}/bin/go.gcc
chmod 644 %{buildroot}%{_prefix}/bin/gofmt.gcc
chmod 644 %{buildroot}%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/cgo
chmod 644 %{buildroot}%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/buildid
chmod 644 %{buildroot}%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/test2json
chmod 644 %{buildroot}%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/vet
%endif
%if %{build_objc}
chmod 755 %{buildroot}%{_prefix}/%{_lib}/libobjc.so.4.*
%endif

%if %{build_ada}
chmod 755 %{buildroot}%{_prefix}/%{_lib}/libgnarl*so*
chmod 755 %{buildroot}%{_prefix}/%{_lib}/libgnat*so*
%endif

for h in `find $FULLPATH/include -name \*.h`; do
  if grep -q 'It has been auto-edited by fixincludes from' $h; then
    rh=`grep -A2 'It has been auto-edited by fixincludes from' $h | tail -1 | sed 's|^.*"\(.*\)".*$|\1|'`
    diff -up $rh $h || :
    rm -f $h
  fi
done

cat > %{buildroot}%{_prefix}/bin/c89 <<"EOF"
#!/bin/sh
fl="-std=c89"
for opt; do
  case "$opt" in
    -ansi|-std=c89|-std=iso9899:1990) fl="";;
    -std=*) echo "`basename $0` called with non ANSI/ISO C option $opt" >&2
	    exit 1;;
  esac
done
exec gcc $fl ${1+"$@"}
EOF
cat > %{buildroot}%{_prefix}/bin/c99 <<"EOF"
#!/bin/sh
fl="-std=c99"
for opt; do
  case "$opt" in
    -std=c99|-std=iso9899:1999) fl="";;
    -std=*) echo "`basename $0` called with non ISO C99 option $opt" >&2
	    exit 1;;
  esac
done
exec gcc $fl ${1+"$@"}
EOF
chmod 755 %{buildroot}%{_prefix}/bin/c?9

cd ..
%find_lang %{name}
%find_lang cpplib

# Remove binaries we will not be including, so that they don't end up in
# gcc-debuginfo
rm -f %{buildroot}%{_prefix}/%{_lib}/{libffi*,libiberty.a} || :
rm -f $FULLEPATH/install-tools/{mkheaders,fixincl}
rm -f %{buildroot}%{_prefix}/lib/{32,64}/libiberty.a
rm -f %{buildroot}%{_prefix}/%{_lib}/libvtv* || :
rm -f %{buildroot}%{_prefix}/bin/%{_target_platform}-gfortran || :
rm -f %{buildroot}%{_prefix}/bin/%{_target_platform}-gccgo || :
rm -f %{buildroot}%{_prefix}/bin/%{_target_platform}-gcj || :
rm -f %{buildroot}%{_prefix}/bin/%{_target_platform}-gcc-ar || :
rm -f %{buildroot}%{_prefix}/bin/%{_target_platform}-gcc-nm || :
rm -f %{buildroot}%{_prefix}/bin/%{_target_platform}-gcc-ranlib || :
rm -f %{buildroot}%{_prefix}/bin/%{_target_platform}-gdc || :
rm -f %{buildroot}%{_prefix}/bin/%{_target_platform}-gm2 || :
rm -f %{buildroot}%{_prefix}/bin/%{_target_platform}-gcobc || :
rm -f %{buildroot}%{_prefix}/bin/%{_target_platform}-gcobol || :
rm -f %{buildroot}%{_prefix}/bin/%{_target_platform}-ga68 || :

%ifarch %{multilib_64_archs}
# Remove libraries for the other arch on multilib arches
rm -f %{buildroot}%{_prefix}/lib/lib*.so*
rm -f %{buildroot}%{_prefix}/lib/lib*.a
rm -f %{buildroot}/lib/libgcc_s*.so*
%if %{build_go}
rm -rf %{buildroot}%{_prefix}/lib/go/%{gcc_major}/%{gcc_target_platform}
%ifnarch sparc64 ppc64 ppc64p7
ln -sf %{multilib_32_arch}-%{_vendor}-%{_target_os} %{buildroot}%{_prefix}/lib/go/%{gcc_major}/%{gcc_target_platform}
%endif
%endif
%else
%ifarch sparcv9 ppc
rm -f %{buildroot}%{_prefix}/lib64/lib*.so*
rm -f %{buildroot}%{_prefix}/lib64/lib*.a
rm -f %{buildroot}/lib64/libgcc_s*.so*
%if %{build_go}
rm -rf %{buildroot}%{_prefix}/lib64/go/%{gcc_major}/%{gcc_target_platform}
%endif
%endif
%endif

rm -f %{buildroot}%{_prefix}/lib*/lib*.spec || :
rm -f %{buildroot}%{_prefix}/lib*/libstdc++.modules.json || :
rm -f %{buildroot}%{_prefix}/%{_lib}/lib{asan,atomic,gcc_s,gcobol,ga68,gdruntime,gfortran,go,gomp-plugin-*,gomp,gphobos,hwasan}.so || :
rm -f %{buildroot}%{_prefix}/%{_lib}/lib{itm,lsan,m2{cor,iso,log,min,pim},objc,quadmath,stdc++,tsan,ubsan,gcc_s_asneeded,atomic_asneeded}.so || :
rm -f %{buildroot}%{_prefix}/%{_lib}/libatomic_asneeded.a || :
rm -f %{buildroot}%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/install-tools/{fixinc.sh,mkinstalldirs} || :
rm -f %{buildroot}%{_prefix}/share/locale/*/LC_MESSAGES/libstdc++.mo || :
rm -f %{buildroot}%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include-fixed/README || :
rm -rf %{buildroot}%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/ssp || :
rm -rf %{buildroot}%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/install-tools || :
%ifarch ppc ppc64 ppc64le ppc64p7
rm -f %{buildroot}%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/{e,n}crt{i,n}.o || :
%endif

%if %{build_offload_nvptx}
rm -f %{buildroot}%{_mandir}/man1/*-accel-*nvptx*
find %{buildroot}%{_prefix}/nvptx-none/lib -name libstdc++.a-gdb.py | xargs rm -f || :
find %{buildroot}%{_prefix}/nvptx-none/lib -name libstdc++.modules.json | xargs rm -f || :
%endif
%if %{build_offload_amdgcn}
rm -f %{buildroot}%{_mandir}/man1/*-accel-*amdgcn*
find %{buildroot}%{_prefix}/amdgcn-amdhsa/lib -name libstdc++.a-gdb.py | xargs rm -f || :
find %{buildroot}%{_prefix}/amdgcn-amdhsa/lib -name libstdc++.modules.json | xargs rm -f || :
%endif
rm -f %{buildroot}%{_mandir}/man7/{gpl,gfdl,fsf-funding}.7*

# Help plugins find out nvra.
echo gcc-%{version}-%{release}.%{_arch} > $FULLPATH/rpmver

# Add symlink to lto plugin in the binutils plugin directory.
%{__mkdir_p} %{buildroot}%{_libdir}/bfd-plugins/
ln -s ../../libexec/gcc/%{gcc_target_platform}/%{gcc_major}/liblto_plugin.so \
  %{buildroot}%{_libdir}/bfd-plugins/

%if %{build_annobin_plugin}
mkdir -p $FULLPATH/plugin
rm -f $FULLPATH/plugin/gcc-annobin*
cp -a %{_builddir}/gcc-%{version}-%{DATE}/annobin-plugin/annobin*/gcc-plugin/.libs/annobin.so.0.0.0 \
  $FULLPATH/plugin/gcc-annobin.so.0.0.0
ln -sf gcc-annobin.so.0.0.0 $FULLPATH/plugin/gcc-annobin.so.0
ln -sf gcc-annobin.so.0.0.0 $FULLPATH/plugin/gcc-annobin.so
%endif

%if %{build_sysroot}
###############################################################################
# Sysroot package creation.
###############################################################################
mkdir -p %{buildroot}/%{sysroot_prefix}
pushd %{buildroot}/%{sysroot_prefix}
mkdir -p usr/lib usr/lib64
ln -s usr/lib lib
ln -s usr/lib64 lib64
# These match the files referenced in linker scripts generated for cross
# compilers.
for f in /%{_lib}/libgcc_s.so.1 \
  %{_prefix}/%{_lib}/libgomp.so.1 \
  %{_prefix}/%{_lib}/libstdc++.so.6 \
  %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libstdc++.a \
  %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libstdc++fs.a \
  %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libstdc++exp.a \
  %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libsupc++.a \
%if %{build_libatomic}
  %{_prefix}/%{_lib}/libatomic.so.1 \
  %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libatomic.a \
%endif
%if %{build_libitm}
  %{_prefix}/%{_lib}/libitm.so.1 \
  %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libitm.a \
%endif
%if %{build_libasan}
  %{_prefix}/%{_lib}/libasan.so.8 \
  %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libasan_preinit.o \
%endif
%if %{build_libhwasan}
  %{_prefix}/%{_lib}/libhwasan.so.0 \
  %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libhwasan_preinit.o \
%endif
%if %{build_libtsan}
  %{_prefix}/%{_lib}/libtsan.so.2 \
  %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libtsan_preinit.o \
%endif
%if %{build_liblsan}
  %{_prefix}/%{_lib}/liblsan.so.0 \
  %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/liblsan_preinit.o \
%endif
%if %{build_libubsan}
  %{_prefix}/%{_lib}/libubsan.so.1 \
%endif
  ; do
    mkdir -p %{buildroot}/%{sysroot_prefix}/$(dirname $f)
    cp %{buildroot}$f %{buildroot}/%{sysroot_prefix}/$f
done
mkdir -p usr/include
cp -a %{buildroot}%{_prefix}/include/c++ usr/include/c++
popd
# For cross testing.
mkdir %{buildroot}/%{sysroot_prefix}/test-support
cp obj-%{gcc_target_platform}/gcc/auto-host.h %{buildroot}/%{sysroot_prefix}/test-support/
%endif

%check
cd obj-%{gcc_target_platform}

# run the tests.
LC_ALL=C make %{?_smp_mflags} -k check ALT_CC_UNDER_TEST=gcc ALT_CXX_UNDER_TEST=g++ \
%if 0%{?fedora} >= 20 || 0%{?rhel} > 7
     RUNTESTFLAGS="--target_board=unix/'{-foffload=disable,-fstack-protector-strong/-foffload=disable}'" || :
%else
     RUNTESTFLAGS="--target_board=unix/'{-foffload=disable,-fstack-protector/-foffload=disable}'" || :
%endif
%if !%{build_annobin_plugin}
if [ -f %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/plugin/annobin.so ]; then
  # Test whether current annobin plugin won't fail miserably with the newly built gcc.
  echo -e '#include <stdio.h>\nint main () { printf ("Hello, world!\\n"); return 0; }' > annobin-test.c
  echo -e '#include <iostream>\nint main () { std::cout << "Hello, world!" << std::endl; return 0; }' > annobin-test.C
  `%{gcc_target_platform}/libstdc++-v3/scripts/testsuite_flags --build-cc` \
  -O2 -g -Wall -Werror=format-security -Wp,-D_FORTIFY_SOURCE=2 -Wp,-D_GLIBCXX_ASSERTIONS \
  -fexceptions -fstack-protector-strong -grecord-gcc-switches -o annobin-test{c,.c} \
  -Wl,-rpath,%{gcc_target_platform}/libgcc/ \
  -fplugin=%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/plugin/annobin.so \
  2> ANNOBINOUT1 || echo Annobin test 1 FAIL > ANNOBINOUT2;
  `%{gcc_target_platform}/libstdc++-v3/scripts/testsuite_flags --build-cxx` \
  `%{gcc_target_platform}/libstdc++-v3/scripts/testsuite_flags --build-includes` \
  -O2 -g -Wall -Werror=format-security -Wp,-D_FORTIFY_SOURCE=2 -Wp,-D_GLIBCXX_ASSERTIONS \
  -fexceptions -fstack-protector-strong -grecord-gcc-switches -o annobin-test{C,.C} \
  -Wl,-rpath,%{gcc_target_platform}/libgcc/:%{gcc_target_platform}/libstdc++-v3/src/.libs/ \
  -fplugin=%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/plugin/annobin.so \
  -B %{gcc_target_platform}/libstdc++-v3/src/.libs/ \
  2> ANNOBINOUT3 || echo Annobin test 2 FAIL > ANNOBINOUT4;
  [ -f ./annobin-testc ] || echo Annobin test 1 MISSING > ANNOBINOUT5;
  [ -f ./annobin-testc ] && \
  ( ./annobin-testc > ANNOBINRES1 2>&1 || echo Annobin test 1 RUNFAIL > ANNOBINOUT6 );
  [ -f ./annobin-testC ] || echo Annobin test 2 MISSING > ANNOBINOUT7;
  [ -f ./annobin-testC ] && \
  ( ./annobin-testC > ANNOBINRES2 2>&1 || echo Annobin test 2 RUNFAIL > ANNOBINOUT8 );
  cat ANNOBINOUT[1-8] > ANNOBINOUT
  touch ANNOBINRES1 ANNOBINRES2
  [ -s ANNOBINOUT ] && echo Annobin testing FAILed > ANNOBINRES
  cat ANNOBINOUT ANNOBINRES[12] >> ANNOBINRES
  rm -f ANNOBINOUT* ANNOBINRES[12] annobin-test{c,C}
fi
%endif
echo ====================TESTING=========================
( LC_ALL=C ../contrib/test_summary || : ) 2>&1 | sed -n '/^cat.*EOF/,/^EOF/{/^cat.*EOF/d;/^EOF/d;/^LAST_UPDATED:/d;p;}'
%if !%{build_annobin_plugin}
[ -f ANNOBINRES ] && cat ANNOBINRES
%endif
echo ====================TESTING END=====================
mkdir testlogs-%{_target_platform}-%{version}-%{release}
for i in `find . -name \*.log -o -name \*.sum | grep -F testsuite/ | grep -v 'config.log\|acats.*/tests/'`; do
  ln $i testlogs-%{_target_platform}-%{version}-%{release}/ || :
done
tar cf - testlogs-%{_target_platform}-%{version}-%{release} | xz -9e \
  | uuencode testlogs-%{_target_platform}.tar.xz || :
rm -rf testlogs-%{_target_platform}-%{version}-%{release}

%post go
%{_sbindir}/update-alternatives --install \
  %{_prefix}/bin/go go %{_prefix}/bin/go.gcc 92 \
  --slave %{_prefix}/bin/gofmt gofmt %{_prefix}/bin/gofmt.gcc

%preun go
if [ $1 = 0 ]; then
  %{_sbindir}/update-alternatives --remove go %{_prefix}/bin/go.gcc
fi

%{?ldconfig:
# Because glibc Prereq's libgcc and /sbin/ldconfig
# comes from glibc, it might not exist yet when
# libgcc is installed
%post -n libgcc -p <lua>
if posix.access ("%ldconfig", "x") then
  rpm.execute ("%ldconfig")
end

%postun -n libgcc -p <lua>
if posix.access ("%ldconfig", "x") then
  rpm.execute ("%ldconfig")
end
}

%ldconfig_scriptlets -n libstdc++

%ldconfig_scriptlets -n libobjc

%ldconfig_scriptlets -n libgfortran

%ldconfig_scriptlets -n libgphobos

%ldconfig_scriptlets -n libgm2

%ldconfig_scriptlets -n libgnat

%ldconfig_scriptlets -n libgomp

%ldconfig_scriptlets gdb-plugin

%ldconfig_scriptlets -n libgccjit

%ldconfig_scriptlets -n libgdiagnostics

%ldconfig_scriptlets -n libquadmath

%ldconfig_scriptlets -n libitm

%ldconfig_scriptlets -n libatomic

%ldconfig_scriptlets -n libasan

%ldconfig_scriptlets -n libubsan

%ldconfig_scriptlets -n libtsan

%ldconfig_scriptlets -n liblsan

%ldconfig_scriptlets -n libhwasan

%ldconfig_scriptlets -n libgo

%files -f %{name}.lang
%{_prefix}/bin/cc
%{_prefix}/bin/c89
%{_prefix}/bin/c99
%{_prefix}/bin/gcc
%{_prefix}/bin/gcov
%{_prefix}/bin/gcov-tool
%{_prefix}/bin/gcov-dump
%{_prefix}/bin/gcc-ar
%{_prefix}/bin/gcc-nm
%{_prefix}/bin/gcc-ranlib
%{_prefix}/bin/lto-dump
%ifarch ppc
%{_prefix}/bin/%{_target_platform}-gcc
%endif
%ifarch sparc64 sparcv9
%{_prefix}/bin/sparc-%{_vendor}-%{_target_os}-gcc
%endif
%ifarch ppc64 ppc64p7
%{_prefix}/bin/ppc-%{_vendor}-%{_target_os}-gcc
%endif
%{_prefix}/bin/%{gcc_target_platform}-gcc
%{_prefix}/bin/%{gcc_target_platform}-gcc-%{gcc_major}
%{_mandir}/man1/gcc.1*
%{_mandir}/man1/gcov.1*
%{_mandir}/man1/gcov-tool.1*
%{_mandir}/man1/gcov-dump.1*
%{_mandir}/man1/lto-dump.1*
%{_infodir}/gcc*
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%dir %{_prefix}/libexec/gcc
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include
%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/lto1
%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/lto-wrapper
%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/liblto_plugin.so*
%{_libdir}/bfd-plugins/liblto_plugin.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/rpmver
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/stddef.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/stdarg.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/stdfix.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/varargs.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/float.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/limits.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/stdbool.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/iso646.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/syslimits.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/unwind.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/omp.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/openacc.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/acc_prof.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/stdint.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/stdint-gcc.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/stdalign.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/stdnoreturn.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/stdatomic.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/gcov.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/stdckdint.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/stdcountof.h
%ifarch %{ix86} x86_64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/mmintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/xmmintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/emmintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/pmmintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/tmmintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/ammintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/smmintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/nmmintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/bmmintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/wmmintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/immintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avxintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/x86intrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/fma4intrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/xopintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/lwpintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/popcntintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/bmiintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/tbmintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/ia32intrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx2intrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/bmi2intrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/f16cintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/fmaintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/lzcntintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/rtmintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/xtestintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/adxintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/prfchwintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/rdseedintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/fxsrintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/xsaveintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/xsaveoptintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx512cdintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx512fintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/shaintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/mm_malloc.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/mm3dnow.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/cpuid.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/cross-stdarg.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx512bwintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx512dqintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx512ifmaintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx512ifmavlintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx512vbmiintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx512vbmivlintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx512vlbwintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx512vldqintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx512vlintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/clflushoptintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/clwbintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/mwaitxintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/xsavecintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/xsavesintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/clzerointrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/pkuintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx512vpopcntdqintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/sgxintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/gfniintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/cetintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/cet.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx512vbmi2intrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx512vbmi2vlintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx512vnniintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx512vnnivlintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/vaesintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/vpclmulqdqintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx512vpopcntdqvlintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx512bitalgintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/pconfigintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/wbnoinvdintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/movdirintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/waitpkgintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/cldemoteintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx512bf16vlintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx512bf16intrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/enqcmdintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx512vp2intersectintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx512vp2intersectvlintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/serializeintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/tsxldtrkintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/amxtileintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/amxint8intrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/amxbf16intrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/x86gprintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/uintrintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/hresetintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/keylockerintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avxvnniintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/mwaitintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx512fp16intrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx512fp16vlintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avxifmaintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avxvnniint8intrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avxneconvertintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/cmpccxaddintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/amxfp16intrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/prfchiintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/raointintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/amxcomplexintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx512bitalgvlintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avxvnniint16intrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/sha512intrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/sm3intrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/sm4intrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/usermsrintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/amxavx512intrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/amxfp8intrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/amxmovrsintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/amxtf32intrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx10_2bf16intrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx10_2convertintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx10_2copyintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx10_2mediaintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx10_2minmaxintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx10_2satcvtintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/movrsintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx512bmmintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/avx512bmmvlintrin.h
%endif
%ifarch ia64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/ia64intrin.h
%endif
%ifarch ppc ppc64 ppc64le ppc64p7
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/ppc-asm.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/altivec.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/ppu_intrinsics.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/si2vmx.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/spu2vmx.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/vec_types.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/htmintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/htmxlintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/bmi2intrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/bmiintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/xmmintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/mm_malloc.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/emmintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/mmintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/x86intrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/pmmintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/tmmintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/smmintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/amo.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/nmmintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/immintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/x86gprintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/rs6000-vecdefines.h
%endif
%ifarch %{arm}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/unwind-arm-common.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/mmintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/arm_neon.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/arm_acle.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/arm_cmse.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/arm_fp16.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/arm_bf16.h
%endif
%ifarch aarch64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/arm_neon.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/arm_acle.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/arm_fp16.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/arm_bf16.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/arm_sve.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/arm_sme.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/arm_neon_sve_bridge.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/arm_private_fp8.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/arm_private_neon_types.h
%endif
%ifarch sparc sparcv9 sparc64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/visintrin.h
%endif
%ifarch s390 s390x
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/s390intrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/htmintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/htmxlintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/vecintrin.h
%endif
%ifarch riscv64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/riscv_vector.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/riscv_crypto.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/riscv_bitmanip.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/riscv_th_vector.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/sifive_vector.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/andes_vector.h
%endif
%ifarch loongarch64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/larchintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/lasxintrin.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/lsxintrin.h
%endif
%if %{build_libasan}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/sanitizer
%endif
%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/collect2
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/crt*.o
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgcc.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgcov.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgcc_eh.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgcc_s.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgcc_s_asneeded.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgomp.spec
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgomp.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgomp.so
%if %{build_libitm}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libitm.spec
%endif
%if %{build_libasan}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libsanitizer.spec
%endif
%if %{build_isl}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libisl.so.*
%endif
%ifarch sparcv9 ppc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/crt*.o
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libgcc.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libgcov.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libgcc_eh.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libgcc_s.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libgcc_s_asneeded.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libgomp.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libgomp.so
%if %{build_libquadmath}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libquadmath.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libquadmath.so
%endif
%if %{build_libitm}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libitm.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libitm.so
%endif
%if %{build_libatomic}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libatomic.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libatomic.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libatomic_asneeded.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libatomic_asneeded.so
%endif
%if %{build_libasan}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libasan.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libasan.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libasan_preinit.o
%endif
%if %{build_libubsan}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libubsan.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libubsan.so
%endif
%endif
%ifarch %{multilib_64_archs}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/crt*.o
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libgcc.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libgcov.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libgcc_eh.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libgcc_s.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libgcc_s_asneeded.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libgomp.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libgomp.so
%if %{build_libquadmath}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libquadmath.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libquadmath.so
%endif
%if %{build_libitm}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libitm.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libitm.so
%endif
%if %{build_libatomic}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libatomic.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libatomic.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libatomic_asneeded.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libatomic_asneeded.so
%endif
%if %{build_libasan}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libasan.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libasan.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libasan_preinit.o
%endif
%if %{build_libubsan}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libubsan.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libubsan.so
%endif
%endif
%ifarch sparcv9 sparc64 ppc ppc64 ppc64p7
%if %{build_libquadmath}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libquadmath.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libquadmath.so
%endif
%if %{build_libitm}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libitm.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libitm.so
%endif
%if %{build_libatomic}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libatomic.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libatomic.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libatomic_asneeded.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libatomic_asneeded.so
%endif
%if %{build_libasan}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libasan.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libasan.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libasan_preinit.o
%endif
%if %{build_libubsan}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libubsan.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libubsan.so
%endif
%else
%if %{build_libatomic}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libatomic.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libatomic.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libatomic_asneeded.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libatomic_asneeded.so
%endif
%if %{build_libasan}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libasan.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libasan_preinit.o
%endif
%if %{build_libubsan}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libubsan.so
%endif
%endif
%if %{build_libtsan}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libtsan.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libtsan_preinit.o
%endif
%if %{build_libhwasan}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libhwasan.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libhwasan_preinit.o
%endif
%if %{build_liblsan}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/liblsan.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/liblsan_preinit.o
%endif
%{_prefix}/libexec/getconf/default
%doc gcc/README* rpm.doc/changelogs/gcc/ChangeLog*
%{!?_licensedir:%global license %%doc}
%license gcc/COPYING* COPYING.RUNTIME

%files -n cpp -f cpplib.lang
%{_prefix}/lib/cpp
%{_prefix}/bin/cpp
%{_mandir}/man1/cpp.1*
%{_infodir}/cpp*
%dir %{_prefix}/libexec/gcc
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}
%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/cc1

%files -n libgcc
/%{_lib}/libgcc_s-%{gcc_major}-%{DATE}.so.1
/%{_lib}/libgcc_s.so.1
%{!?_licensedir:%global license %%doc}
%license gcc/COPYING* COPYING.RUNTIME

%files c++
%{_prefix}/bin/%{gcc_target_platform}-*++
%{_prefix}/bin/g++
%{_prefix}/bin/c++
%{_mandir}/man1/g++.1*
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%dir %{_prefix}/libexec/gcc
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}
%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/cc1plus
%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/g++-mapper-server
%ifarch sparcv9 ppc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libstdc++.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libstdc++.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libstdc++fs.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libstdc++exp.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libsupc++.a
%endif
%ifarch %{multilib_64_archs}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libstdc++.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libstdc++.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libstdc++fs.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libstdc++exp.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libsupc++.a
%endif
%ifarch sparcv9 ppc %{multilib_64_archs}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libstdc++.so
%endif
%ifarch sparcv9 sparc64 ppc ppc64 ppc64p7
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libstdc++.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libstdc++fs.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libstdc++exp.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libsupc++.a
%endif
%doc rpm.doc/changelogs/gcc/cp/ChangeLog*

%files -n libstdc++
%{_prefix}/%{_lib}/libstdc++.so.6*
%dir %{_datadir}/gdb
%dir %{_datadir}/gdb/auto-load
%dir %{_datadir}/gdb/auto-load/%{_prefix}
%dir %{_datadir}/gdb/auto-load/%{_prefix}/%{_lib}/
# Package symlink to keep compatibility
%ifarch riscv64
%{_datadir}/gdb/auto-load/%{_prefix}/%{_lib}/lp64d
%endif
%{_datadir}/gdb/auto-load/%{_prefix}/%{_lib}/libstdc*gdb.py*
%{_datadir}/gdb/auto-load/%{_prefix}/%{_lib}/__pycache__
%dir %{_prefix}/share/gcc-%{gcc_major}
%dir %{_prefix}/share/gcc-%{gcc_major}/python
%{_prefix}/share/gcc-%{gcc_major}/python/libstdcxx

%files -n libstdc++-devel
%dir %{_prefix}/include/c++
%{_prefix}/include/c++/%{gcc_major}
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%ifnarch sparcv9 ppc %{multilib_64_archs}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libstdc++.so
%endif
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libstdc++.modules.json
%ifarch sparcv9 ppc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32/libstdc++fs.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32/libstdc++exp.a
%endif
%ifarch sparc64 ppc64 ppc64p7
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64/libstdc++fs.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64/libstdc++exp.a
%endif
%ifnarch sparcv9 sparc64 ppc ppc64 ppc64p7
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libstdc++fs.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libstdc++exp.a
%endif
%doc rpm.doc/changelogs/libstdc++-v3/ChangeLog* libstdc++-v3/README*

%files -n libstdc++-static
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%ifarch sparcv9 ppc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32/libstdc++.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32/libsupc++.a
%endif
%ifarch sparc64 ppc64 ppc64p7
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64/libstdc++.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64/libsupc++.a
%endif
%ifnarch sparcv9 sparc64 ppc ppc64 ppc64p7
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libstdc++.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libsupc++.a
%endif

%if %{build_libstdcxx_docs}
%files -n libstdc++-docs
%{_mandir}/man3/*
%doc rpm.doc/libstdc++-v3/html
%endif

%if %{build_objc}
%files objc
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%dir %{_prefix}/libexec/gcc
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/objc
%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/cc1obj
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libobjc.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libobjc.so
%ifarch sparcv9 ppc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libobjc.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libobjc.so
%endif
%ifarch %{multilib_64_archs}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libobjc.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libobjc.so
%endif
%doc rpm.doc/objc/*
%doc libobjc/THREADS* rpm.doc/changelogs/libobjc/ChangeLog*

%files objc++
%dir %{_prefix}/libexec/gcc
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}
%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/cc1objplus

%files -n libobjc
%{_prefix}/%{_lib}/libobjc.so.4*
%endif

%files gfortran
%{_prefix}/bin/gfortran
%{_prefix}/bin/f95
%{_mandir}/man1/gfortran.1*
%{_infodir}/gfortran*
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%dir %{_prefix}/libexec/gcc
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/finclude
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/ISO_Fortran_binding.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/finclude/omp_lib.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/finclude/omp_lib.f90
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/finclude/omp_lib.mod
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/finclude/omp_lib_kinds.mod
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/finclude/openacc.f90
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/finclude/openacc.mod
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/finclude/openacc_kinds.mod
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/finclude/openacc_lib.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/finclude/ieee_arithmetic.mod
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/finclude/ieee_exceptions.mod
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/finclude/ieee_features.mod
%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/f951
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgfortran.spec
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libcaf_single.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libcaf_shmem.a
%ifarch sparcv9 sparc64 ppc ppc64 ppc64p7
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgfortran.a
%endif
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgfortran.so
%ifarch sparcv9 ppc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libcaf_single.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libcaf_shmem.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libgfortran.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libgfortran.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/finclude
%endif
%ifarch %{multilib_64_archs}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libcaf_single.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libcaf_shmem.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libgfortran.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libgfortran.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/finclude
%endif
%dir %{_fmoddir}
%doc rpm.doc/gfortran/*

%files -n libgfortran
%{_prefix}/%{_lib}/libgfortran.so.5*

%files -n libgfortran-static
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%ifarch sparcv9 ppc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32/libgfortran.a
%endif
%ifarch sparc64 ppc64 ppc64p7
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64/libgfortran.a
%endif
%ifnarch sparcv9 sparc64 ppc ppc64 ppc64p7
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgfortran.a
%endif

%if %{build_d}
%files gdc
%{_prefix}/bin/gdc
%{_mandir}/man1/gdc.1*
%{_infodir}/gdc*
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%dir %{_prefix}/libexec/gcc
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/d
%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/d21
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgphobos.spec
%ifarch sparcv9 sparc64 ppc ppc64 ppc64p7
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgdruntime.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgphobos.a
%endif
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgdruntime.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgphobos.so
%ifarch sparcv9 ppc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libgdruntime.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libgphobos.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libgdruntime.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libgphobos.so
%endif
%ifarch %{multilib_64_archs}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libgdruntime.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libgphobos.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libgdruntime.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libgphobos.so
%endif
%doc rpm.doc/gdc/*

%files -n libgphobos
%{_prefix}/%{_lib}/libgdruntime.so.7*
%{_prefix}/%{_lib}/libgphobos.so.7*
%doc rpm.doc/libphobos/*

%files -n libgphobos-static
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%ifarch sparcv9 ppc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32/libgdruntime.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32/libgphobos.a
%endif
%ifarch sparc64 ppc64 ppc64p7
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64/libgdruntime.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64/libgphobos.a
%endif
%ifnarch sparcv9 sparc64 ppc ppc64 ppc64p7
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgdruntime.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgphobos.a
%endif
%endif

%if %{build_m2}
%files gm2
%{_prefix}/bin/gm2
%{_mandir}/man1/gm2.1*
%{_infodir}/m2*
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%dir %{_prefix}/libexec/gcc
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/plugin
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/m2
%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/cc1gm2
%ifarch sparcv9 sparc64 ppc ppc64 ppc64p7
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libm2*.a
%endif
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libm2*.so
%ifarch sparcv9 ppc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/m2
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libm2*.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libm2*.so
%endif
%ifarch %{multilib_64_archs}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/m2
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libm2*.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libm2*.so
%endif
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/plugin/m2rte.so
%doc rpm.doc/gm2/*

%files -n libgm2
%{_prefix}/%{_lib}/libm2*.so.21*
%doc rpm.doc/libgm2/*

%files -n libgm2-static
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%ifarch sparcv9 ppc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32/libm2*.a
%endif
%ifarch sparc64 ppc64 ppc64p7
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64/libm2*.a
%endif
%ifnarch sparcv9 sparc64 ppc ppc64 ppc64p7
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libm2*.a
%endif
%endif

%if %{build_cobol}
%files gcobol
%{_prefix}/bin/gcobol
%{_prefix}/bin/gcobc
%{_mandir}/man1/gcobol.1*
%{_mandir}/man3/gcobol-io.3*
%dir %{_prefix}/libexec/gcc
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}
%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/cobol1
%ifnarch loongarch64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgcobol.spec
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgcobol.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/cobol
%endif
%doc rpm.doc/gcobol/*

%files -n libgcobol
%ifnarch loongarch64
%{_prefix}/%{_lib}/libgcobol.so.2*
%doc rpm.doc/libgcobol/*
%endif

%files -n libgcobol-static
%ifnarch loongarch64
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgcobol.a
%endif
%endif

%if %{build_algol68}
%files algol68
%{_prefix}/bin/ga68
%{_mandir}/man1/ga68.1*
%dir %{_prefix}/libexec/gcc
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}
%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/a681
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libga68.spec
%ifarch sparcv9 sparc64 ppc ppc64 ppc64p7
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libga68.a
%endif
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libga68.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/ga68.m68
%ifarch sparcv9 ppc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libga68.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libga68.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/ga68.m68
%endif
%ifarch %{multilib_64_archs}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libga68.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libga68.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/ga68.m68
%endif
%{_infodir}/ga68*
%doc rpm.doc/algol68/*

%files -n libga68
%{_prefix}/%{_lib}/libga68.so.2*
%doc rpm.doc/libga68/*

%files -n libga68-static
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%ifarch sparcv9 ppc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32/libga68.a
%endif
%ifarch sparc64 ppc64 ppc64p7
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64/libga68.a
%endif
%ifnarch sparcv9 sparc64 ppc ppc64 ppc64p7
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libga68.a
%endif
%endif

%if %{build_ada}
%files gnat
%{_prefix}/bin/gnat
%{_prefix}/bin/gnat[^i]*
%{_infodir}/gnat*
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%dir %{_prefix}/libexec/gcc
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}
%ifarch sparcv9 ppc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/adainclude
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/adalib
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/ada_target_properties
%endif
%ifarch %{multilib_64_archs}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/adainclude
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/adalib
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/ada_target_properties
%endif
%ifarch sparcv9 sparc64 ppc ppc64 ppc64p7
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/adainclude
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/adalib
%endif
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/ada_target_properties
%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/gnat1
%doc rpm.doc/changelogs/gcc/ada/ChangeLog*

%files -n libgnat
%{_prefix}/%{_lib}/libgnat-*.so
%{_prefix}/%{_lib}/libgnarl-*.so

%files -n libgnat-devel
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%ifarch sparcv9 ppc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32/adainclude
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32/adalib
%exclude %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32/adalib/libgnat.a
%exclude %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32/adalib/libgnarl.a
%endif
%ifarch sparc64 ppc64 ppc64p7
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64/adainclude
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64/adalib
%exclude %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64/adalib/libgnat.a
%exclude %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64/adalib/libgnarl.a
%endif
%ifnarch sparcv9 sparc64 ppc ppc64 ppc64p7
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/adainclude
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/adalib
%exclude %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/adalib/libgnat.a
%exclude %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/adalib/libgnarl.a
%endif

%files -n libgnat-static
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%ifarch sparcv9 ppc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32/adalib
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32/adalib/libgnat.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32/adalib/libgnarl.a
%endif
%ifarch sparc64 ppc64 ppc64p7
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64/adalib
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64/adalib/libgnat.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64/adalib/libgnarl.a
%endif
%ifnarch sparcv9 sparc64 ppc ppc64 ppc64p7
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/adalib
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/adalib/libgnat.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/adalib/libgnarl.a
%endif
%endif

%files -n libgomp
%{_prefix}/%{_lib}/libgomp.so.1*
%{_infodir}/libgomp.info*
%doc rpm.doc/changelogs/libgomp/ChangeLog*

%if %{build_libquadmath}
%files -n libquadmath
%{_prefix}/%{_lib}/libquadmath.so.0*
%{_infodir}/libquadmath.info*
%{!?_licensedir:%global license %%doc}
%license rpm.doc/libquadmath/COPYING*

%files -n libquadmath-devel
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/quadmath.h
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include/quadmath_weak.h
%ifnarch sparcv9 sparc64 ppc ppc64 ppc64p7
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libquadmath.so
%endif
%doc rpm.doc/libquadmath/ChangeLog*

%files -n libquadmath-static
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%ifarch sparcv9 ppc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32/libquadmath.a
%endif
%ifarch sparc64 ppc64 ppc64p7
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64/libquadmath.a
%endif
%ifnarch sparcv9 sparc64 ppc ppc64 ppc64p7
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libquadmath.a
%endif
%endif

%if %{build_libitm}
%files -n libitm
%{_prefix}/%{_lib}/libitm.so.1*
%{_infodir}/libitm.info*

%files -n libitm-devel
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/include
#%%{_prefix}/lib/gcc/%%{gcc_target_platform}/%%{gcc_major}/include/itm.h
#%%{_prefix}/lib/gcc/%%{gcc_target_platform}/%%{gcc_major}/include/itm_weak.h
%ifnarch sparcv9 sparc64 ppc ppc64 ppc64p7
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libitm.so
%endif
%doc rpm.doc/libitm/ChangeLog*

%files -n libitm-static
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%ifarch sparcv9 ppc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32/libitm.a
%endif
%ifarch sparc64 ppc64 ppc64p7
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64/libitm.a
%endif
%ifnarch sparcv9 sparc64 ppc ppc64 ppc64p7
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libitm.a
%endif
%endif

%if %{build_libatomic}
%files -n libatomic
%{_prefix}/%{_lib}/libatomic.so.1*
%doc rpm.doc/changelogs/libatomic/ChangeLog*
%endif

%if %{build_libasan}
%files -n libasan
%{_prefix}/%{_lib}/libasan.so.8*

%files -n libasan-static
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%ifarch sparcv9 ppc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32/libasan.a
%endif
%ifarch sparc64 ppc64 ppc64p7
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64/libasan.a
%endif
%ifnarch sparcv9 sparc64 ppc ppc64 ppc64p7
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libasan.a
%endif
%doc rpm.doc/changelogs/libsanitizer/ChangeLog*
%{!?_licensedir:%global license %%doc}
%license libsanitizer/LICENSE.TXT
%endif

%if %{build_libubsan}
%files -n libubsan
%{_prefix}/%{_lib}/libubsan.so.1*

%files -n libubsan-static
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%ifarch sparcv9 ppc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32/libubsan.a
%endif
%ifarch sparc64 ppc64 ppc64p7
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64/libubsan.a
%endif
%ifnarch sparcv9 sparc64 ppc ppc64 ppc64p7
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libubsan.a
%endif
%doc rpm.doc/changelogs/libsanitizer/ChangeLog*
%{!?_licensedir:%global license %%doc}
%license libsanitizer/LICENSE.TXT
%endif

%if %{build_libtsan}
%files -n libtsan
%{_prefix}/%{_lib}/libtsan.so.2*

%files -n libtsan-static
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libtsan.a
%doc rpm.doc/changelogs/libsanitizer/ChangeLog*
%{!?_licensedir:%global license %%doc}
%license libsanitizer/LICENSE.TXT
%endif

%if %{build_libhwasan}
%files -n libhwasan
%{_prefix}/%{_lib}/libhwasan.so.0*

%files -n libhwasan-static
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libhwasan.a
%doc rpm.doc/changelogs/libsanitizer/ChangeLog*
%{!?_licensedir:%global license %%doc}
%license libsanitizer/LICENSE.TXT
%endif

%if %{build_liblsan}
%files -n liblsan
%{_prefix}/%{_lib}/liblsan.so.0*

%files -n liblsan-static
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/liblsan.a
%doc rpm.doc/changelogs/libsanitizer/ChangeLog*
%{!?_licensedir:%global license %%doc}
%license libsanitizer/LICENSE.TXT
%endif

%if %{build_go}
%files go
%ghost %{_prefix}/bin/go
%attr(755,root,root) %{_prefix}/bin/go.gcc
%{_prefix}/bin/gccgo
%ghost %{_prefix}/bin/gofmt
%attr(755,root,root) %{_prefix}/bin/gofmt.gcc
%{_mandir}/man1/gccgo.1*
%{_mandir}/man1/go.1*
%{_mandir}/man1/gofmt.1*
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%dir %{_prefix}/libexec/gcc
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}
%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/go1
%attr(755,root,root) %{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/cgo
%attr(755,root,root) %{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/buildid
%attr(755,root,root) %{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/test2json
%attr(755,root,root) %{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/vet
%ifarch sparcv9 ppc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libgo.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libgo.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libgobegin.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/64/libgolibbegin.a
%endif
%ifarch %{multilib_64_archs}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libgo.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libgo.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libgobegin.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/32/libgolibbegin.a
%endif
%ifarch sparcv9 ppc %{multilib_64_archs}
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgo.so
%endif
%ifarch sparcv9 sparc64 ppc ppc64 ppc64p7
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgo.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgobegin.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgolibbegin.a
%endif
%doc rpm.doc/go/*

%files -n libgo
%{_prefix}/%{_lib}/libgo.so.25
%attr(755,root,root) %{_prefix}/%{_lib}/libgo.so.25.*
%doc rpm.doc/libgo/*

%files -n libgo-devel
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%dir %{_prefix}/%{_lib}/go
%dir %{_prefix}/%{_lib}/go/%{gcc_major}
%{_prefix}/%{_lib}/go/%{gcc_major}/%{gcc_target_platform}
%ifarch %{multilib_64_archs}
%ifnarch sparc64 ppc64 ppc64p7
%dir %{_prefix}/lib/go
%dir %{_prefix}/lib/go/%{gcc_major}
%{_prefix}/lib/go/%{gcc_major}/%{gcc_target_platform}
%endif
%endif
%ifarch sparcv9 ppc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32/libgobegin.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32/libgolibbegin.a
%endif
%ifarch sparc64 ppc64 ppc64p7
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64/libgobegin.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64/libgolibbegin.a
%endif
%ifnarch sparcv9 sparc64 ppc ppc64 ppc64p7
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgobegin.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgolibbegin.a
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgo.so
%endif

%files -n libgo-static
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%ifarch sparcv9 ppc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib32/libgo.a
%endif
%ifarch sparc64 ppc64 ppc64p7
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/lib64/libgo.a
%endif
%ifnarch sparcv9 sparc64 ppc ppc64 ppc64p7
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libgo.a
%endif
%endif

%files -n libgccjit
%{_prefix}/%{_lib}/libgccjit.so.*
%doc rpm.doc/changelogs/gcc/jit/ChangeLog*

%files -n libgccjit-devel
%{_prefix}/%{_lib}/libgccjit.so
%{_prefix}/include/libgccjit*.h
%{_infodir}/libgccjit.info*
%doc rpm.doc/libgccjit-devel/*
%doc gcc/jit/docs/examples

%files -n libgdiagnostics
%{_prefix}/bin/sarif-replay
%{_prefix}/%{_lib}/libgdiagnostics.so.*

%files -n libgdiagnostics-devel
%{_prefix}/%{_lib}/libgdiagnostics.so
%{_prefix}/include/libgdiagnostics*.h
%doc rpm.doc/libgdiagnostics-devel/*

%files plugin-devel
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/plugin
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/plugin/gtype.state
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/plugin/include
%dir %{_prefix}/libexec/gcc
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}
%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/plugin

%files gdb-plugin
%{_prefix}/%{_lib}/libcc1.so*
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/plugin
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/plugin/libcc1plugin.so*
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/plugin/libcp1plugin.so*
%doc rpm.doc/changelogs/libcc1/ChangeLog*

%if %{build_offload_nvptx}
%files offload-nvptx
%{_prefix}/bin/nvptx-none-*
%{_prefix}/bin/%{gcc_target_platform}-accel-nvptx-none-gcc
%{_prefix}/bin/%{gcc_target_platform}-accel-nvptx-none-lto-dump
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/accel
%dir %{_prefix}/libexec/gcc
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/accel
%{_prefix}/lib/gcc/nvptx-none
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/accel/nvptx-none
%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/accel/nvptx-none
%dir %{_prefix}/nvptx-none
%{_prefix}/nvptx-none/bin
%{_prefix}/nvptx-none/include

%files -n libgomp-offload-nvptx
%ifnarch loongarch64
%{_prefix}/%{_lib}/libgomp-plugin-nvptx.so.*
%endif
%endif

%if %{build_offload_amdgcn}
%files offload-amdgcn
%{_prefix}/bin/amdgcn-amdhsa-*
%{_prefix}/bin/%{gcc_target_platform}-accel-amdgcn-amdhsa-gcc
%{_prefix}/bin/%{gcc_target_platform}-accel-amdgcn-amdhsa-lto-dump
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/accel
%dir %{_prefix}/libexec/gcc
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}
%dir %{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/accel
%{_prefix}/lib/gcc/amdgcn-amdhsa
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/accel/amdgcn-amdhsa
%{_prefix}/libexec/gcc/%{gcc_target_platform}/%{gcc_major}/accel/amdgcn-amdhsa
%dir %{_prefix}/amdgcn-amdhsa
%{_prefix}/amdgcn-amdhsa/bin
%{_prefix}/amdgcn-amdhsa/include

%files -n libgomp-offload-amdgcn
%ifnarch loongarch64
%{_prefix}/%{_lib}/libgomp-plugin-gcn.so.*
%endif
%endif

%if %{build_annobin_plugin}
%files plugin-annobin
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}
%dir %{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/plugin
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/plugin/gcc-annobin.so
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/plugin/gcc-annobin.so.0
%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/plugin/gcc-annobin.so.0.0.0
%endif

%if %{build_cross}
%ifnarch aarch64
%files -n cross-gcc-aarch64
%{_prefix}/bin/aarch64-redhat-linux-cpp
%{_prefix}/bin/aarch64-redhat-linux-gcc
%{_prefix}/bin/aarch64-redhat-linux-gcc-%{gcc_major}
%{_prefix}/bin/aarch64-redhat-linux-gcc-ar
%{_prefix}/bin/aarch64-redhat-linux-gcc-nm
%{_prefix}/bin/aarch64-redhat-linux-gcc-ranlib
%{_prefix}/bin/aarch64-redhat-linux-gcov*
%{_prefix}/bin/aarch64-redhat-linux-lto-dump
%{_prefix}/libexec/gcc/aarch64-redhat-linux/%{gcc_major}/cc1
%{_prefix}/libexec/gcc/aarch64-redhat-linux/%{gcc_major}/collect2
%{_prefix}/libexec/gcc/aarch64-redhat-linux/%{gcc_major}/lto1
%{_prefix}/libexec/gcc/aarch64-redhat-linux/%{gcc_major}/lto-wrapper
%{_prefix}/libexec/gcc/aarch64-redhat-linux/%{gcc_major}/liblto_plugin.so
%if 0%{?fedora:1}%{?eln:1}
%{_prefix}/libexec/gcc/aarch64-redhat-linux/%{gcc_major}/as
%{_prefix}/libexec/gcc/aarch64-redhat-linux/%{gcc_major}/ld
%{_prefix}/libexec/gcc/aarch64-redhat-linux/%{gcc_major}/ld.bfd
%{_prefix}/libexec/gcc/aarch64-redhat-linux/%{gcc_major}/nm
%{_prefix}/libexec/gcc/aarch64-redhat-linux/%{gcc_major}/strip
%endif
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/aarch64-redhat-linux
%dir %{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}
%dir %{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/include
%dir %{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/include/sanitizer
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/crt*.o
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/libgcc.a
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/libgcc_eh.a
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/libgcov.a
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/include/*.h
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/include/sanitizer/*.h
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/rpmver
# These are here for ld(1) purposes only.
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/libgcc_s.so
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/libgcc_s_asneeded.so
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/libgomp.so
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/libgomp.spec
%if %{build_libatomic}
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/libatomic.so
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/libatomic_asneeded.so
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/libatomic.a
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/libatomic_asneeded.a
%endif
%if %{build_libitm}
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/libitm.so
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/libitm.a
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/libitm.spec
%endif
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/libasan.so
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/libasan_preinit.o
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/libhwasan.so
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/libhwasan_preinit.o
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/libtsan.so
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/libtsan_preinit.o
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/liblsan.so
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/liblsan_preinit.o
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/libubsan.so

%files -n cross-gcc-c++-aarch64
%{_prefix}/bin/aarch64-redhat-linux-c++
%{_prefix}/bin/aarch64-redhat-linux-g++
%{_prefix}/libexec/gcc/aarch64-redhat-linux/%{gcc_major}/cc1plus
%{_prefix}/libexec/gcc/aarch64-redhat-linux/%{gcc_major}/g++-mapper-server
# For ld(1) purposes only.
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/libstdc++.so
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/libstdc++.a
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/libstdc++fs.a
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/libstdc++exp.a
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/libsupc++.a

%files -n cross-gcc-plugin-aarch64
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/aarch64-redhat-linux
%dir %{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}
%dir %{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/plugin
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/plugin/gtype.state
%{_prefix}/lib/gcc/aarch64-redhat-linux/%{gcc_major}/plugin/include
%dir %{_prefix}/libexec/gcc
%dir %{_prefix}/libexec/gcc/aarch64-redhat-linux
%dir %{_prefix}/libexec/gcc/aarch64-redhat-linux/%{gcc_major}
%{_prefix}/libexec/gcc/aarch64-redhat-linux/%{gcc_major}/plugin
%endif

%ifnarch ppc64le
%files -n cross-gcc-ppc64le
%{_prefix}/bin/ppc64le-redhat-linux-cpp
%{_prefix}/bin/ppc64le-redhat-linux-gcc
%{_prefix}/bin/ppc64le-redhat-linux-gcc-%{gcc_major}
%{_prefix}/bin/ppc64le-redhat-linux-gcc-ar
%{_prefix}/bin/ppc64le-redhat-linux-gcc-nm
%{_prefix}/bin/ppc64le-redhat-linux-gcc-ranlib
%{_prefix}/bin/ppc64le-redhat-linux-gcov*
%{_prefix}/bin/ppc64le-redhat-linux-lto-dump
%{_prefix}/libexec/gcc/ppc64le-redhat-linux/%{gcc_major}/cc1
%{_prefix}/libexec/gcc/ppc64le-redhat-linux/%{gcc_major}/collect2
%{_prefix}/libexec/gcc/ppc64le-redhat-linux/%{gcc_major}/lto1
%{_prefix}/libexec/gcc/ppc64le-redhat-linux/%{gcc_major}/lto-wrapper
%{_prefix}/libexec/gcc/ppc64le-redhat-linux/%{gcc_major}/liblto_plugin.so
%if 0%{?fedora:1}%{?eln:1}
%{_prefix}/libexec/gcc/ppc64le-redhat-linux/%{gcc_major}/as
%{_prefix}/libexec/gcc/ppc64le-redhat-linux/%{gcc_major}/ld
%{_prefix}/libexec/gcc/ppc64le-redhat-linux/%{gcc_major}/ld.bfd
%{_prefix}/libexec/gcc/ppc64le-redhat-linux/%{gcc_major}/nm
%{_prefix}/libexec/gcc/ppc64le-redhat-linux/%{gcc_major}/strip
%endif
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/ppc64le-redhat-linux
%dir %{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}
%dir %{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/include
%dir %{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/include/sanitizer
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/crt*.o
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/libgcc.a
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/libgcc_eh.a
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/libgcov.a
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/include/*.h
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/include/sanitizer/*.h
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/rpmver
# These are here for ld(1) purposes only.
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/libgcc_s.so
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/libgcc_s_asneeded.so
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/libgomp.so
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/libgomp.spec
%if %{build_libatomic}
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/libatomic.so
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/libatomic_asneeded.so
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/libatomic.a
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/libatomic_asneeded.a
%endif
%if %{build_libitm}
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/libitm.so
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/libitm.a
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/libitm.spec
%endif
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/libasan.so
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/libasan_preinit.o
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/libtsan.so
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/libtsan_preinit.o
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/liblsan.so
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/liblsan_preinit.o
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/libubsan.so

%files -n cross-gcc-c++-ppc64le
%{_prefix}/bin/ppc64le-redhat-linux-c++
%{_prefix}/bin/ppc64le-redhat-linux-g++
%{_prefix}/libexec/gcc/ppc64le-redhat-linux/%{gcc_major}/cc1plus
%{_prefix}/libexec/gcc/ppc64le-redhat-linux/%{gcc_major}/g++-mapper-server
# For ld(1) purposes only.
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/libstdc++.so
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/libstdc++.a
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/libstdc++fs.a
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/libstdc++exp.a
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/libsupc++.a

%files -n cross-gcc-plugin-ppc64le
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/ppc64le-redhat-linux
%dir %{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}
%dir %{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/plugin
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/plugin/gtype.state
%{_prefix}/lib/gcc/ppc64le-redhat-linux/%{gcc_major}/plugin/include
%dir %{_prefix}/libexec/gcc
%dir %{_prefix}/libexec/gcc/ppc64le-redhat-linux
%dir %{_prefix}/libexec/gcc/ppc64le-redhat-linux/%{gcc_major}
%{_prefix}/libexec/gcc/ppc64le-redhat-linux/%{gcc_major}/plugin
%endif

%ifnarch s390x
%files -n cross-gcc-s390x
%{_prefix}/bin/s390x-redhat-linux-cpp
%{_prefix}/bin/s390x-redhat-linux-gcc
%{_prefix}/bin/s390x-redhat-linux-gcc-%{gcc_major}
%{_prefix}/bin/s390x-redhat-linux-gcc-ar
%{_prefix}/bin/s390x-redhat-linux-gcc-nm
%{_prefix}/bin/s390x-redhat-linux-gcc-ranlib
%{_prefix}/bin/s390x-redhat-linux-gcov*
%{_prefix}/bin/s390x-redhat-linux-lto-dump
%{_prefix}/libexec/gcc/s390x-redhat-linux/%{gcc_major}/cc1
%{_prefix}/libexec/gcc/s390x-redhat-linux/%{gcc_major}/collect2
%{_prefix}/libexec/gcc/s390x-redhat-linux/%{gcc_major}/lto1
%{_prefix}/libexec/gcc/s390x-redhat-linux/%{gcc_major}/lto-wrapper
%{_prefix}/libexec/gcc/s390x-redhat-linux/%{gcc_major}/liblto_plugin.so
%if 0%{?fedora:1}%{?eln:1}
%{_prefix}/libexec/gcc/s390x-redhat-linux/%{gcc_major}/as
%{_prefix}/libexec/gcc/s390x-redhat-linux/%{gcc_major}/ld
%{_prefix}/libexec/gcc/s390x-redhat-linux/%{gcc_major}/ld.bfd
%{_prefix}/libexec/gcc/s390x-redhat-linux/%{gcc_major}/nm
%{_prefix}/libexec/gcc/s390x-redhat-linux/%{gcc_major}/strip
%endif
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/s390x-redhat-linux
%dir %{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}
%dir %{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/include
%dir %{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/include/sanitizer
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/crt*.o
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/libgcc.a
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/libgcc_eh.a
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/libgcov.a
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/include/*.h
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/include/sanitizer/*.h
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/rpmver
# These are here for ld(1) purposes only.
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/libgcc_s.so
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/libgcc_s_asneeded.so
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/libgomp.so
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/libgomp.spec
%if %{build_libatomic}
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/libatomic.so
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/libatomic_asneeded.so
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/libatomic.a
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/libatomic_asneeded.a
%endif
%if %{build_libitm}
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/libitm.so
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/libitm.a
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/libitm.spec
%endif
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/libasan.so
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/libasan_preinit.o
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/libtsan.so
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/libtsan_preinit.o
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/liblsan.so
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/liblsan_preinit.o
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/libubsan.so

%files -n cross-gcc-c++-s390x
%{_prefix}/bin/s390x-redhat-linux-c++
%{_prefix}/bin/s390x-redhat-linux-g++
%{_prefix}/libexec/gcc/s390x-redhat-linux/%{gcc_major}/cc1plus
%{_prefix}/libexec/gcc/s390x-redhat-linux/%{gcc_major}/g++-mapper-server
# For ld(1) purposes only.
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/libstdc++.so
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/libstdc++.a
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/libstdc++fs.a
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/libstdc++exp.a
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/libsupc++.a

%files -n cross-gcc-plugin-s390x
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/s390x-redhat-linux
%dir %{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}
%dir %{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/plugin
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/plugin/gtype.state
%{_prefix}/lib/gcc/s390x-redhat-linux/%{gcc_major}/plugin/include
%dir %{_prefix}/libexec/gcc
%dir %{_prefix}/libexec/gcc/s390x-redhat-linux
%dir %{_prefix}/libexec/gcc/s390x-redhat-linux/%{gcc_major}
%{_prefix}/libexec/gcc/s390x-redhat-linux/%{gcc_major}/plugin
%endif

%ifnarch x86_64
%files -n cross-gcc-x86_64
%{_prefix}/bin/x86_64-redhat-linux-cpp
%{_prefix}/bin/x86_64-redhat-linux-gcc
%{_prefix}/bin/x86_64-redhat-linux-gcc-%{gcc_major}
%{_prefix}/bin/x86_64-redhat-linux-gcc-ar
%{_prefix}/bin/x86_64-redhat-linux-gcc-nm
%{_prefix}/bin/x86_64-redhat-linux-gcc-ranlib
%{_prefix}/bin/x86_64-redhat-linux-gcov*
%{_prefix}/bin/x86_64-redhat-linux-lto-dump
%{_prefix}/libexec/gcc/x86_64-redhat-linux/%{gcc_major}/cc1
%{_prefix}/libexec/gcc/x86_64-redhat-linux/%{gcc_major}/collect2
%{_prefix}/libexec/gcc/x86_64-redhat-linux/%{gcc_major}/lto1
%{_prefix}/libexec/gcc/x86_64-redhat-linux/%{gcc_major}/lto-wrapper
%{_prefix}/libexec/gcc/x86_64-redhat-linux/%{gcc_major}/liblto_plugin.so
%if 0%{?fedora:1}%{?eln:1}
%{_prefix}/libexec/gcc/x86_64-redhat-linux/%{gcc_major}/as
%{_prefix}/libexec/gcc/x86_64-redhat-linux/%{gcc_major}/ld
%{_prefix}/libexec/gcc/x86_64-redhat-linux/%{gcc_major}/ld.bfd
%{_prefix}/libexec/gcc/x86_64-redhat-linux/%{gcc_major}/nm
%{_prefix}/libexec/gcc/x86_64-redhat-linux/%{gcc_major}/strip
%endif
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/x86_64-redhat-linux
%dir %{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}
%dir %{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/include
%dir %{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/include/sanitizer
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/crt*.o
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/libgcc.a
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/libgcc_eh.a
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/libgcov.a
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/include/*.h
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/include/sanitizer/*.h
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/rpmver
# These are here for ld(1) purposes only.
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/libgcc_s.so
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/libgcc_s_asneeded.so
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/libgomp.so
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/libgomp.spec
%if %{build_libatomic}
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/libatomic.so
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/libatomic_asneeded.so
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/libatomic.a
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/libatomic_asneeded.a
%endif
%if %{build_libitm}
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/libitm.so
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/libitm.a
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/libitm.spec
%endif
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/libasan.so
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/libasan_preinit.o
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/libtsan.so
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/libtsan_preinit.o
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/liblsan.so
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/liblsan_preinit.o
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/libubsan.so

%files -n cross-gcc-c++-x86_64
%{_prefix}/bin/x86_64-redhat-linux-c++
%{_prefix}/bin/x86_64-redhat-linux-g++
%{_prefix}/libexec/gcc/x86_64-redhat-linux/%{gcc_major}/cc1plus
%{_prefix}/libexec/gcc/x86_64-redhat-linux/%{gcc_major}/g++-mapper-server
# For ld(1) purposes only.
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/libstdc++.so
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/libstdc++.a
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/libstdc++fs.a
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/libstdc++exp.a
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/libsupc++.a

%files -n cross-gcc-plugin-x86_64
%dir %{_prefix}/lib/gcc
%dir %{_prefix}/lib/gcc/x86_64-redhat-linux
%dir %{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}
%dir %{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/plugin
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/plugin/gtype.state
%{_prefix}/lib/gcc/x86_64-redhat-linux/%{gcc_major}/plugin/include
%dir %{_prefix}/libexec/gcc
%dir %{_prefix}/libexec/gcc/x86_64-redhat-linux
%dir %{_prefix}/libexec/gcc/x86_64-redhat-linux/%{gcc_major}
%{_prefix}/libexec/gcc/x86_64-redhat-linux/%{gcc_major}/plugin
%endif

%dnl build_cross
%endif

%if %{build_sysroot}
%files -n %{sysroot_package_arch}-libgcc
# Package the symlinks into usr/ here.
%{sysroot_prefix}/lib
%{sysroot_prefix}/lib64
%{sysroot_prefix}%{_prefix}/%{_lib}/libgcc_s.so.1

%files -n %{sysroot_package_arch}-libgomp
%{sysroot_prefix}%{_prefix}/%{_lib}/libgomp.so.1

%files -n %{sysroot_package_arch}-libstdc++
%{sysroot_prefix}%{_prefix}/include/c++
%{sysroot_prefix}%{_prefix}/%{_lib}/libstdc++.so.6
%{sysroot_prefix}%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libstdc++.a
%{sysroot_prefix}%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libstdc++fs.a
%{sysroot_prefix}%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libstdc++exp.a
%{sysroot_prefix}%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libsupc++.a

%if %{build_libatomic}
%files -n %{sysroot_package_arch}-libatomic
%{sysroot_prefix}%{_prefix}/%{_lib}/libatomic.so.1
%{sysroot_prefix}%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libatomic.a
%endif

%if %{build_libitm}
%files -n %{sysroot_package_arch}-libitm
%{sysroot_prefix}%{_prefix}/%{_lib}/libitm.so.1
%{sysroot_prefix}%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libitm.a
%endif

%files -n %{sysroot_package_arch}-libsanitizer
%if %{build_libasan}
%{sysroot_prefix}%{_prefix}/%{_lib}/libasan.so.8
%{sysroot_prefix}%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libasan_preinit.o
%endif
%if %{build_libhwasan}
%{sysroot_prefix}%{_prefix}/%{_lib}/libhwasan.so.0
%{sysroot_prefix}%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libhwasan_preinit.o
%endif
%if %{build_libtsan}
%{sysroot_prefix}%{_prefix}/%{_lib}/libtsan.so.2
%{sysroot_prefix}%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/libtsan_preinit.o
%endif
%if %{build_liblsan}
%{sysroot_prefix}%{_prefix}/%{_lib}/liblsan.so.0
%{sysroot_prefix}%{_prefix}/lib/gcc/%{gcc_target_platform}/%{gcc_major}/liblsan_preinit.o
%endif
%if %{build_libubsan}
%{sysroot_prefix}%{_prefix}/%{_lib}/libubsan.so.1
%endif

%files -n %{sysroot_package_arch}-test-support
# Package the symlinks into usr/ here.
%{sysroot_prefix}/test-support
%{sysroot_prefix}/test-support/auto-host.h

%dnl build_cross
%endif

%changelog
* Thu Oct 29 2026 Jakub Jelinek <jakub@redhat.com> 16.2.1-3
- update from releases/gcc-16 branch
  - PRs ada/114065, ada/120106, ada/125984, ada/126125, ada/126448,
	ada/126907, ada/126928, ada/127026, ada/127756, ada/127759,
	ada/127880, ada/127974, ada/127994, ada/128044, c/127383, c++/122774,
	c++/123495, c++/124811, c++/124888, c++/124983, c++/125536,
	c++/125642, c++/126335, c++/126472, c++/126546, c++/126654,
	c++/126680, c++/126794, c++/126860, c++/126922, c++/127046,
	c++/127109, c++/127207, c++/127232, c++/127276, c++/127493,
	c++/127643, c++/127672, c++/127707, c++/127749, c++/127766,
	debug/125421, fortran/88632, fortran/98573, fortran/104630,
	fortran/105594, fortran/110421, fortran/125324, fortran/127128,
	fortran/127187, fortran/127683, fortran/127845, fortran/127846,
	fortran/127881, fortran/128067, fortran/128124, ipa/126153,
	ipa/127023, ipa/127917, libstdc++/114400, libstdc++/115955,
	libstdc++/118665, libstdc++/122981, libstdc++/123409,
	libstdc++/123510, libstdc++/124121, libstdc++/124370,
	libstdc++/125785, libstdc++/126364, libstdc++/126731,
	libstdc++/126786, libstdc++/126800, libstdc++/126949,
	libstdc++/127006, libstdc++/127219, libstdc++/127220,
	libstdc++/127325, libstdc++/127430, libstdc++/127476,
	libstdc++/127656, libstdc++/127666, libstdc++/127675,
	libstdc++/127757, middle-end/126939, middle-end/127098,
	middle-end/127256, middle-end/127336, middle-end/127378,
	middle-end/127474, middle-end/127492, middle-end/127517,
	middle-end/127785, middle-end/127848, other/116547,
	preprocessor/121508, preprocessor/123339, rtl-optimization/125683,
	rtl-optimization/126426, rtl-optimization/127367,
	rtl-optimization/127852, target/99293, target/107549, target/117487,
	target/120528, target/120681, target/122535, target/124629,
	target/125060, target/126096, target/126196, target/126463,
	target/126513, target/126629, target/126787, target/126873,
	target/126932, target/127004, target/127024, target/127153,
	target/127188, target/127306, target/127318, target/127352,
	target/127393, target/127459, target/127461, target/127482,
	target/127498, target/127500, target/127553, target/127650,
	target/127692, target/127843, target/127851, target/127897,
	target/128015, target/128105, testsuite/126082, testsuite/127945,
	tree-optimization/126153, tree-optimization/126462,
	tree-optimization/126563, tree-optimization/126650,
	tree-optimization/126658, tree-optimization/126760,
	tree-optimization/126925, tree-optimization/126926,
	tree-optimization/127000, tree-optimization/127049,
	tree-optimization/127100, tree-optimization/127105,
	tree-optimization/127130, tree-optimization/127149,
	tree-optimization/127262, tree-optimization/127357,
	tree-optimization/127377, tree-optimization/127382,
	tree-optimization/127390, tree-optimization/127391,
	tree-optimization/127405, tree-optimization/127407,
	tree-optimization/127521, tree-optimization/127571,
	tree-optimization/127579, tree-optimization/127588,
	tree-optimization/127600, tree-optimization/127601,
	tree-optimization/127687, tree-optimization/127762,
	tree-optimization/127764, tree-optimization/127784,
	tree-optimization/127814, tree-optimization/127853,
	tree-optimization/127858, tree-optimization/127904,
	tree-optimization/127905, tree-optimization/127916,
	tree-optimization/127965, tree-optimization/128003

* Thu Sep 10 2026 Zbigniew Jędrzejewski-Szmek <zbyszek@in.waw.pl>
- rebuilt for libxml-2.5.4

* Tue Aug 25 2026 Sun Haiyong <sunhaiyong@zdbr.net>
- fix a typo

* Fri Aug 21 2026 Jakub Jelinek <jakub@redhat.com>
- add cross compiler support for Fedora arches, for the time being
  disabled through macros

* Wed Aug 19 2026 Jakub Jelinek <jakub@redhat.com> 16.2.1-2
- update from releases/gcc-16 branch
  - PRs c++/124794, c++/124806, c++/125069, c++/126093, c++/126483,
	c++/126752, c++/126754, c++/126783, c++/126867, c++/126918,
	fortran/104048, fortran/110626, fortran/125263, fortran/126205,
	fortran/126872, libstdc++/125981, libstdc++/126452, libstdc++/126849,
	target/125803, target/126334, target/126454, target/126529,
	target/126550, target/126676, tree-optimization/126534

* Fri Aug  7 2026 Jakub Jelinek <jakub@redhat.com> 16.2.1-1
- update from releases/gcc-16 branch
  - GCC 16.2.0 release
  - PRs ada/126379, ada/126482, ada/126553, algol68/126330, c/123569,
	c/125072, c/125604, c/125935, c++/91155, c++/119343, c++/121552,
	c++/125541, c++/125591, c++/125601, c++/125674, c++/125680,
	c++/125901, c++/126007, c++/126031, c++/126036, c++/126057,
	c++/126066, c++/126209, c++/126215, c++/126280, c++/126309,
	c++/126310, c++/126343, c++/126406, c++/126420, c++/126423,
	c++/126508, driver/124058, fortran/97592, fortran/125172,
	fortran/125866, fortran/125998, fortran/126127, fortran/126170,
	fortran/126210, fortran/126234, fortran/126303, fortran/126386,
	ipa/124128, ipa/125121, ipa/125207, libfortran/126116, libgcc/123976,
	libstdc++/122197, libstdc++/123165, libstdc++/124851,
	libstdc++/124852, libstdc++/124853, libstdc++/124854,
	libstdc++/125200, libstdc++/126111, lto/125257, middle-end/124637,
	middle-end/125875, middle-end/126084, middle-end/126341,
	middle-end/126405, middle-end/126410, middle-end/126447,
	middle-end/126497, preprocessor/125048, rtl-optimization/125209,
	rtl-optimization/126184, sanitizer/126307, target/67459, target/96446,
	target/96530, target/96808, target/97360, target/98872, target/100777,
	target/101849, target/102976, target/103127, target/104923,
	target/105116, target/106016, target/106017, target/106833,
	target/110411, target/119210, target/121957, target/122948,
	target/123625, target/124364, target/124948, target/126049,
	target/126054, target/126081, target/126098, target/126148,
	target/126320, target/126429, target/126438, target/126446,
	target/126450, target/126484, target/126581, testsuite/112728,
	testsuite/118407, testsuite/124043, testsuite/124112,
	testsuite/124361, testsuite/124726, testsuite/126261,
	tree-optimization/120201, tree-optimization/124663,
	tree-optimization/125040, tree-optimization/125290,
	tree-optimization/125296, tree-optimization/125396,
	tree-optimization/125597, tree-optimization/125668,
	tree-optimization/125730, tree-optimization/125786,
	tree-optimization/125953, tree-optimization/126008,
	tree-optimization/126150, tree-optimization/126171,
	tree-optimization/126194, tree-optimization/126225,
	tree-optimization/126257, tree-optimization/126262,
	tree-optimization/126404, tree-optimization/126457,
	tree-optimization/126464, tree-optimization/126471,
	tree-optimization/126476, tree-optimization/126490,
	tree-optimization/126503, tree-optimization/126504,
	tree-optimization/126547, tree-optimization/126549,
	tree-optimization/126564, tree-optimization/126576,
	tree-optimization/126601
   - fix up s390x ICE on botan (PR target/126667)

* Fri Jul  3 2026 Jakub Jelinek <jakub@redhat.com> 16.1.1-4
- update from releases/gcc-16 branch
  - PRs ada/18205, ada/125695, c/124303, c/124532, c/124985, c/125252,
	c++/65271, c++/113563, c++/115314, c++/117259, c++/121094, c++/123536,
	c++/124584, c++/124978, c++/125007, c++/125123, c++/125135,
	c++/125284, c++/125333, c++/125334, c++/125376, c++/125378,
	c++/125384, c++/125408, c++/125412, c++/125423, c++/125454,
	c++/125490, c++/125498, c++/125745, c++/125759, c++/125764,
	c++/125768, c++/125770, c++/125889, c++/125900, c++/125939,
	fortran/60576, fortran/105582, fortran/106546, fortran/115260,
	fortran/125021, fortran/125051, fortran/125391, fortran/125393,
	fortran/125416, fortran/125430, fortran/125481, fortran/125527,
	fortran/125528, fortran/125529, fortran/125530, fortran/125531,
	fortran/125534, fortran/125535, fortran/125606, fortran/125650,
	fortran/125669, fortran/125902, fortran/126018, ipa/125699,
	libstdc++/71301, libstdc++/78302, libstdc++/118158, libstdc++/125228,
	libstdc++/125312, libstdc++/125369, libstdc++/125374,
	libstdc++/125450, libstdc++/125890, libstdc++/125956,
	middle-end/125156, middle-end/125621, middle-end/125977, other/125348,
	rtl-optimization/125173, rtl-optimization/125375, target/106895,
	target/120144, target/120870, target/122665, target/122827,
	target/124870, target/124895, target/124908, target/125148,
	target/125215, target/125320, target/125351, target/125355,
	target/125362, target/125373, target/125409, target/125448,
	target/125469, target/125478, target/125611, target/125628,
	target/125670, target/125751, target/125752, target/125795,
	target/125818, target/125838, target/125883, target/125949,
	target/125972, target/125992, tree-optimization/124151,
	tree-optimization/125250, tree-optimization/125291,
	tree-optimization/125419, tree-optimization/125431,
	tree-optimization/125477, tree-optimization/125501,
	tree-optimization/125502, tree-optimization/125545,
	tree-optimization/125553, tree-optimization/125646,
	tree-optimization/125652, tree-optimization/125686,
	tree-optimization/125774, tree-optimization/125776

* Tue May 19 2026 Yaakov Selkowitz <yselkowi@redhat.com> 16.1.1-3
- increase s390x baselines for RHEL 11

* Fri May 15 2026 Jakub Jelinek <jakub@redhat.com> 16.1.1-2
- update from releases/gcc-16 branch
  - PRs ada/125168, ada/125240, c++/100903, c++/115181, c++/124628,
	c++/124770, c++/124957, c++/124979, c++/124991, c++/125043,
	c++/125111, c++/125115, c++/125179, c++/125184, c++/125206,
	c++/125208, c++/125280, c++/125315, d/125089, fortran/111952,
	fortran/125059, fortran/125192, fortran/125198, libfortran/125095,
	libstdc++/109965, libstdc++/121919, middle-end/125146,
	middle-end/125259, rtl-optimization/123967, target/53929,
	target/120587, target/124316, target/125049, target/125057,
	target/125155, target/125180, target/125194, target/125308,
	tree-optimization/120003, tree-optimization/125025,
	tree-optimization/125153, tree-optimization/125185
- create and include ga68.m68 files in gcc-algol68 package (#2463921)

* Fri May  1 2026 Jakub Jelinek <jakub@redhat.com> 16.1.1-1
- update from trunk and releases/gcc-16 branch
  - GCC 16.1.0 release
  - PRs ada/107391, ada/107392, ada/124918, ada/125044, c/84717, c++/120502,
	c++/123879, c++/124582, c++/124632, c++/124706, c++/124756,
	c++/124855, c++/124910, c++/124926, c++/124927, c++/124944,
	c++/124950, c++/124953, c++/124973, c++/124981, c++/124989,
	c++/125035, c++/125096, cobol/119818, d/123411, d/124157, d/124922,
	fortran/63858, fortran/93329, fortran/93463, fortran/108382,
	fortran/117077, fortran/120431, ipa/120098, libfortran/120431,
	libstdc++/112490, libstdc++/119714, libstdc++/124410,
	libstdc++/124540, libstdc++/124890, libstdc++/125024,
	libstdc++/125112, middle-end/95551, middle-end/122021,
	middle-end/124900, middle-end/124971, modula2/120189,
	preprocessor/124930, rtl-optimization/124643, sanitizer/124248,
	sanitizer/124969, target/103383, target/124133, target/124933,
	target/124959, target/124984, target/125117, testsuite/124682,
	testsuite/124939, tree-optimization/116463, tree-optimization/124909,
	tree-optimization/124941, tree-optimization/124988,
	tree-optimization/125019, tree-optimization/125039,
	tree-optimization/125079

* Thu Apr 16 2026 Jakub Jelinek <jakub@redhat.com> 16.0.1-0.11
- update from trunk
  - PRs ada/77535, ada/87170, ada/95452, ada/105212, ada/124596, ada/124606,
	ada/124607, ada/124836, c/61896, c/123234, c/123424, c/124635,
	c++/98930, c++/103901, c++/117133, c++/118630, c++/120338, c++/121643,
	c++/121961, c++/122632, c++/122884, c++/123087, c++/123237,
	c++/123346, c++/123529, c++/123566, c++/123613, c++/123700,
	c++/123726, c++/123783, c++/123975, c++/123998, c++/124120,
	c++/124177, c++/124198, c++/124246, c++/124457, c++/124477,
	c++/124487, c++/124488, c++/124531, c++/124544, c++/124573,
	c++/124614, c++/124617, c++/124645, c++/124646, c++/124648,
	c++/124689, c++/124735, c++/124755, c++/124768, c++/124771,
	c++/124773, c++/124781, c++/124785, c++/124790, c++/124792,
	c++/124824, c++/124831, c++/124835, c++/124842, c++/124844,
	c++/124850, c++/124862, d/88150, debug/94491, debug/124644,
	fortran/66973, fortran/79330, fortran/79524, fortran/84245,
	fortran/85352, fortran/93554, fortran/93715, fortran/93814,
	fortran/94978, fortran/95163, fortran/95879, fortran/96986,
	fortran/98203, fortran/100155, fortran/100194, fortran/101281,
	fortran/101760, fortran/102314, fortran/102430, fortran/102619,
	fortran/103367, fortran/104827, fortran/107425, fortran/109788,
	fortran/114021, fortran/115315, fortran/119273, fortran/120140,
	fortran/121185, fortran/124259, fortran/124512, fortran/124567,
	fortran/124598, fortran/124631, fortran/124652, fortran/124656,
	fortran/124661, fortran/124666, fortran/124739, fortran/124751,
	fortran/124780, fortran/124807, gcov-profile/121074, ipa/124700,
	ipa/124777, libfortran/124543, libgomp/123177, libgomp/124123,
	libstdc++/124722, lto/124828, middle-end/123635, middle-end/124634,
	middle-end/124671, middle-end/124697, middle-end/124827,
	middle-end/124877, modula2/105408, modula2/124081, modula2/124840,
	other/94182, other/124784, preprocessor/70917,
	rtl-optimization/124572, rtl-optimization/124649,
	rtl-optimization/124696, sanitizer/124170, target/69639,
	target/102309, target/105192, target/107337, target/109116,
	target/120839, target/122483, target/123102, target/123210,
	target/123238, target/123852, target/124597, target/124613,
	target/124670, target/124674, target/124684, target/124704,
	target/124705, target/124710, target/124712, target/124759,
	target/124789, target/124818, target/124876, target/124892,
	target/124897, testsuite/93080, testsuite/113276, testsuite/123135,
	testsuite/124326, testsuite/124548, testsuite/124849,
	tree-optimization/88576, tree-optimization/122976,
	tree-optimization/124597, tree-optimization/124599,
	tree-optimization/124627, tree-optimization/124677,
	tree-optimization/124692, tree-optimization/124742,
	tree-optimization/124743, tree-optimization/124746,
	tree-optimization/124754, tree-optimization/124802,
	tree-optimization/124809, tree-optimization/124810,
	tree-optimization/124826, tree-optimization/124868,
	tree-optimization/124875, tree-optimization/124891

* Sat Mar 21 2026 Jakub Jelinek <jakub@redhat.com> 16.0.1-0.10
- update from trunk
  - PRs ada/107475, ada/120669, ada/124369, ada/124376, algol68/124322,
	algol68/124372, analyzer/107646, analyzer/124375, analyzer/124433,
	analyzer/124451, bootstrap/124406, bootstrap/124547, c/97991,
	c/122866, c/123461, c/123856, c/124230, c++/39057, c++/109521,
	c++/115852, c++/118482, c++/120039, c++/120285, c++/122559,
	c++/122786, c++/123618, c++/123622, c++/124118, c++/124145,
	c++/124154, c++/124200, c++/124297, c++/124307, c++/124309,
	c++/124311, c++/124331, c++/124388, c++/124389, c++/124390,
	c++/124397, c++/124399, c++/124404, c++/124417, c++/124425,
	c++/124431, c++/124440, c++/124447, c++/124456, c++/124459,
	c++/124466, c++/124472, c++/124474, c++/124478, c++/124483,
	c++/124485, c++/124489, c++/124493, c++/124494, c++/124496,
	c++/124575, d/123202, d/124158, driver/69367, driver/69849,
	fortran/82721, fortran/84779, fortran/93832, fortran/95338,
	fortran/97818, fortran/102333, fortran/102459, fortran/102596,
	fortran/103139, fortran/105168, fortran/106946, fortran/110877,
	fortran/115316, fortran/120286, fortran/120723, fortran/121043,
	fortran/121743, fortran/122696, fortran/122902, fortran/124161,
	fortran/124450, fortran/124482, gcov-profile/123923,
	gcov-profile/124075, ipa/124291, ipa/124462, libfortran/124371,
	libstdc++/116110, libstdc++/118030, libstdc++/118341,
	libstdc++/119794, libstdc++/120527, libstdc++/121790,
	libstdc++/122300, libstdc++/122567, libstdc++/124268,
	libstdc++/124290, libstdc++/124443, libstdc++/124444,
	libstdc++/124463, libstdc++/124513, libstdc++/124568,
	middle-end/120030, middle-end/121159, middle-end/124435,
	middle-end/124491, middle-end/124552, objc/124260, other/124508,
	preprocessor/105412, rtl-optimization/121649, rtl-optimization/123094,
	rtl-optimization/123822, rtl-optimization/124078,
	rtl-optimization/124439, rtl-optimization/124452,
	rtl-optimization/124454, rtl-optimization/124476, target/117182,
	target/122000, target/122925, target/122953, target/123271,
	target/123749, target/124044, target/124126, target/124333,
	target/124403, target/124407, target/124409, target/124436,
	target/124461, target/124565, target/124566, testsuite/112520,
	testsuite/119930, testsuite/124066, testsuite/124484,
	translation/124422, tree-optimization/80006, tree-optimization/98064,
	tree-optimization/120987, tree-optimization/122380,
	tree-optimization/124037, tree-optimization/124135,
	tree-optimization/124358, tree-optimization/124528,
	tree-optimization/124555, tree-optimization/124578

* Thu Mar  5 2026 Jakub Jelinek <jakub@redhat.com> 16.0.1-0.9
- update from trunk
  - PRs c/122572, c++/123408, c++/123665, c++/123810, c++/124229, c++/124306,
	c++/124324, c++/124368, cobol/119456, fortran/124330, ipa/60674,
	libfortran/124330, libstdc++/117402, libstdc++/119197,
	libstdc++/122217, libstdc++/124363, middle-end/45273,
	rtl-optimization/123786, rtl-optimization/124041,
	rtl-optimization/124351, target/64835, target/124165, target/124315,
	target/124335, target/124336, target/124341, target/124349,
	target/124366, target/124367, testsuite/122961, testsuite/124320,
	testsuite/124359, tree-optimization/119568
  - fix -flto -g handling of aarch64 AEABI attributes
    (#2439677, PR target/124365)

* Mon Mar  2 2026 Jakub Jelinek <jakub@redhat.com> 16.0.1-0.8
- update from trunk
  - PRs ada/124016, ada/124054, ada/124106, ada/124179, ada/124192,
	ada/124201, ada/124224, ada/124226, ada/124282, ada/124285,
	algol68/124028, algol68/124049, algol68/124115, analyzer/108400,
	analyzer/111099, analyzer/113496, analyzer/117369, analyzer/121928,
	analyzer/123973, analyzer/123981, analyzer/124055, analyzer/124073,
	analyzer/124104, analyzer/124116, analyzer/124139, analyzer/124188,
	analyzer/124195, analyzer/124232, c/87591, c/105555, c/119651,
	c/123365, c/123472, c/123716, c++/98939, c++/101670, c++/102397,
	c++/119756, c++/120685, c++/120974, c++/121500, c++/121822,
	c++/122318, c++/122621, c++/123143, c++/123440, c++/123608,
	c++/123612, c++/123641, c++/123642, c++/123660, c++/123661,
	c++/123662, c++/123989, c++/124012, c++/124045, c++/124070,
	c++/124096, c++/124119, c++/124150, c++/124153, c++/124173,
	c++/124184, c++/124204, c++/124215, c++/124227, cobol/119455,
	cobol/121499, cobol/122839, cobol/123238, demangler/106641,
	diagnostics/122001, diagnostics/124014, fortran/78187, fortran/80012,
	fortran/88076, fortran/99250, fortran/108663, fortran/120505,
	fortran/121360, fortran/121429, fortran/122491, fortran/123943,
	fortran/123947, fortran/123949, fortran/124071, fortran/124080,
	fortran/124208, fortran/124235, fortran/124286, ipa/122856,
	ipa/123229, ipa/123629, libfortran/88076, libfortran/123366,
	libstdc++/105580, libstdc++/113450, libstdc++/119745,
	libstdc++/121402, libstdc++/121771, libstdc++/123176,
	libstdc++/123875, libstdc++/123908, libstdc++/123991,
	libstdc++/124015, libstdc++/124024, libstdc++/124124,
	middle-end/113436, middle-end/123386, middle-end/124056,
	middle-end/124250, middle-end/124280, other/88472,
	rtl-optimization/116053, rtl-optimization/116600,
	rtl-optimization/120169, rtl-optimization/121191,
	rtl-optimization/123048, rtl-optimization/123381,
	rtl-optimization/123994, rtl-optimization/124062,
	rtl-optimization/124079, target/57261, target/80881, target/112400,
	target/113453, target/115042, target/119979, target/120233,
	target/120234, target/120241, target/120888, target/122448,
	target/123137, target/123195, target/123285, target/123556,
	target/123624, target/124048, target/124094, target/124098,
	target/124134, target/124136, target/124138, target/124147,
	target/124162, target/124167, target/124194, target/124236,
	target/124294, testsuite/103515, testsuite/115827, testsuite/123191,
	testsuite/124064, translation/118988, tree-optimization/90036,
	tree-optimization/95825, tree-optimization/99959,
	tree-optimization/107690, tree-optimization/110091,
	tree-optimization/114375, tree-optimization/117935,
	tree-optimization/121103, tree-optimization/122297,
	tree-optimization/124038, tree-optimization/124068,
	tree-optimization/124086, tree-optimization/124099,
	tree-optimization/124108, tree-optimization/124130,
	tree-optimization/124132, tree-optimization/124142,
	tree-optimization/124288

* Mon Feb  9 2026 Jakub Jelinek <jakub@redhat.com> 16.0.1-0.7
- update from trunk
  - PRs ada/121576, ada/124025, c++/123616, c++/123640, c++/123823,
	c++/123889, c++/123984, d/123995, d/124026, fortran/85547,
	fortran/122949, fortran/123545, fortran/123673, fortran/123961,
	rtl-optimization/123796, target/123911, target/123926,
	testsuite/124036, tree-optimization/117217, tree-optimization/123225,
	tree-optimization/124034

* Sat Feb  7 2026 Jakub Jelinek <jakub@redhat.com> 16.0.1-0.6
- update from trunk
  - PRs ada/89159, ada/121316, ada/123580, ada/123832, ada/123857, ada/123861,
	ada/123867, ada/123902, algol68/123959, analyzer/98447,
	analyzer/116228, analyzer/116865, analyzer/117491, analyzer/122623,
	analyzer/123880, c/101312, c/102846, c/123500, c/123583, c/123882,
	c++/38612, c++/102613, c++/102846, c++/110871, c++/110872, c++/113968,
	c++/114450, c++/121832, c++/122169, c++/122785, c++/123557,
	c++/123611, c++/123614, c++/123659, c++/123695, c++/123738,
	c++/123752, c++/123790, c++/123818, c++/123825, c++/123837,
	c++/123845, c++/123866, c++/123871, c++/123913, c++/123918,
	c++/123920, c++/123934, c++/123964, c++/123977, c++/124002,
	cobol/119332, d/116975, d/120096, d/121477, d/122817, d/123046,
	d/123263, d/123264, d/123349, d/123407, d/123419, d/123422, d/123798,
	debug/110885, debug/123376, debug/123886, diagnostics/110522,
	fortran/117303, fortran/123868, fortran/123941, fortran/123952,
	gcov-profile/121084, gcov-profile/121123, gcov-profile/121409,
	gcov-profile/123855, ipa/106260, ipa/111036, ipa/116296, ipa/123226,
	ipa/123416, ipa/123619, libffi/117635, libgomp/113213, libgomp/121813,
	libitm/69018, libstdc++/86164, libstdc++/114865, libstdc++/117404,
	libstdc++/120567, libstdc++/123921, middle-end/49330,
	middle-end/97898, middle-end/118608, middle-end/121661,
	middle-end/122689, middle-end/123447, middle-end/123575,
	middle-end/123826, middle-end/123869, middle-end/123876,
	middle-end/123887, middle-end/123892, middle-end/123978, other/123841,
	rtl-optimization/106859, rtl-optimization/119982,
	rtl-optimization/122170, rtl-optimization/123294,
	rtl-optimization/123322, rtl-optimization/123833,
	rtl-optimization/123922, target/36503, target/117048, target/121571,
	target/122097, target/122343, target/123016, target/123206,
	target/123245, target/123548, target/123604, target/123766,
	target/123779, target/123806, target/123807, target/123824,
	target/123870, target/123910, target/123969, target/123971,
	testsuite/123559, testsuite/123936, translation/89915,
	tree-optimization/109410, tree-optimization/110043,
	tree-optimization/114274, tree-optimization/114969,
	tree-optimization/116747, tree-optimization/121104,
	tree-optimization/121726, tree-optimization/122197,
	tree-optimization/122537, tree-optimization/123537,
	tree-optimization/123596, tree-optimization/123672,
	tree-optimization/123849, tree-optimization/123864,
	tree-optimization/123897, tree-optimization/123898,
	tree-optimization/123925, tree-optimization/123940,
	tree-optimization/123958, tree-optimization/123983,
	tree-optimization/123986

* Tue Jan 27 2026 Jakub Jelinek <jakub@redhat.com> 16.0.1-0.5
- update from trunk
  - PRs algol68/123733, algol68/123785, c++/101140, c++/122494, c++/122609,
	c++/123354, c++/123404, c++/123578, c++/123597, c++/123620,
	c++/123663, c++/123667, c++/123676, c++/123684, c++/123737,
	c++/123814, d/122800, fortran/118955, fortran/123772,
	libstdc++/123758, middle-end/122348, middle-end/123703,
	middle-end/123709, middle-end/123775, other/67300,
	rtl-optimization/80357, rtl-optimization/94014,
	rtl-optimization/123144, target/123780, target/123791, target/123792,
	tree-optimization/106883, tree-optimization/120258,
	tree-optimization/121347, tree-optimization/122474,
	tree-optimization/122749, tree-optimization/123628,
	tree-optimization/123657, tree-optimization/123767,
	tree-optimization/123771, tree-optimization/123776,
	tree-optimization/123778, tree-optimization/123794,
	tree-optimization/123799, tree-optimization/123803,
	tree-optimization/123820

* Thu Jan 22 2026 Jakub Jelinek <jakub@redhat.com> 16.0.1-0.4
- update from trunk
  - PRs ada/68179, ada/123589, algol68/123007, algol68/123653, algol68/123734,
	analyzer/123145, analyzer/123540, c/123437, c++/122391, c++/123601,
	c++/123627, c++/123639, c++/123677, c++/123692, c++/123694,
	diagnostics/122622, fortran/94377, fortran/109512, fortran/123375,
	ipa/123412, libgcc/123650, libgomp/88707, libgomp/122314,
	libgomp/122356, libstdc++/114153, middle-end/123697,
	middle-end/123744, modula2/123739, pch/110746,
	rtl-optimization/121787, rtl-optimization/122215,
	rtl-optimization/123380, rtl-optimization/123585, sarif-replay/123056,
	target/71340, target/113666, target/117575, target/122781,
	target/122869, target/123279, target/123460, target/123521,
	target/123584, target/123603, target/123607, target/123626,
	target/123631, target/123724, target/123742, testsuite/123175,
	testsuite/123751, tree-optimization/113524, tree-optimization/123061,
	tree-optimization/123314, tree-optimization/123513,
	tree-optimization/123602, tree-optimization/123636,
	tree-optimization/123645, tree-optimization/123656,
	tree-optimization/123729, tree-optimization/123731,
	tree-optimization/123736, tree-optimization/123741,
	tree-optimization/123745, tree-optimization/123753,
	tree-optimization/123755, tree-optimization/123756

* Thu Jan 15 2026 Jakub Jelinek <jakub@redhat.com> 16.0.1-0.3
- update from trunk
  - PRs c/123309, c++/120775, c++/122634, c++/123081, c++/123551,
	debug/121045, driver/108865, driver/123504, ipa/122852, ipa/123542,
	middle-end/123115, middle-end/123392, middle-end/123573,
	rtl-optimization/123312, rtl-optimization/123544, target/38118,
	target/114528, target/120250, target/121240, target/123092,
	testsuite/122522, tree-optimization/119402, tree-optimization/120322,
	tree-optimization/123109, tree-optimization/123190,
	tree-optimization/123530

* Tue Jan 13 2026 Jakub Jelinek <jakub@redhat.com> 16.0.1-0.2
- update from trunk
  - PRs fortran/91960, fortran/112460, libstdc++/123396,
	rtl-optimization/123444, rtl-optimization/123501, target/117581,
	target/123484, testsuite/123098, tree-optimization/122843,
	tree-optimization/122845, tree-optimization/123301,
	tree-optimization/123525, tree-optimization/123539

* Mon Jan 12 2026 Jakub Jelinek <jakub@redhat.com> 16.0.1-0.1
- update from trunk
  - PRs c++/81337, c++/115163, c++/123526, fortran/77415, ipa/122458,
	ipa/123543, libfortran/123012, middle-end/123175,
	rtl-optimization/123523, target/123415, testsuite/121752,
	testsuite/123129, tree-optimization/122824, tree-optimization/122830,
	tree-optimization/123417, tree-optimization/123528

* Sat Jan 10 2026 Jakub Jelinek <jakub@redhat.com> 16.0.0-0.5
- update from trunk
  - PRs ada/123003, ada/123371, ada/123490, c/117687, c/121081, c/121507,
	c/123212, c/123435, c/123463, c/123475, c++/123331, c++/123347,
	c++/123393, debug/123259, fortran/90218, fortran/123012,
	fortran/123029, fortran/123071, fortran/123321, fortran/123352,
	fortran/123483, gcov-profile/123019, ipa/123383, libstdc++/122878,
	libstdc++/123100, libstdc++/123183, libstdc++/123326,
	libstdc++/123378, libstdc++/123406, middle-end/111817,
	middle-end/123107, rtl-optimization/119291, rtl-optimization/121675,
	rtl-optimization/121773, rtl-optimization/123121,
	rtl-optimization/123491, target/119430, target/121192, target/121290,
	target/121535, target/121778, target/122846, target/123010,
	target/123017, target/123268, target/123269, target/123317,
	target/123320, target/123390, target/123403, target/123457,
	target/123489, target/123492, testsuite/123353, testsuite/123377,
	tree-optimization/42196, tree-optimization/102486,
	tree-optimization/102954, tree-optimization/122103,
	tree-optimization/122608, tree-optimization/122793,
	tree-optimization/123197, tree-optimization/123200,
	tree-optimization/123221, tree-optimization/123298,
	tree-optimization/123300, tree-optimization/123310,
	tree-optimization/123315, tree-optimization/123316,
	tree-optimization/123319, tree-optimization/123351,
	tree-optimization/123372, tree-optimization/123374,
	tree-optimization/123382, tree-optimization/123414,
	tree-optimization/123431
- fix ICE on friend with noexcept (PR c++/123189)
- fix -E -fdirectives-only comment handling (PR preprocessor/123273)
- provide libatomic-static from gcc subpackage

* Sat Jan  3 2026 Jakub Jelinek <jakub@redhat.com> 16.0.0-0.4
- update from trunk
  - PRs ada/123060, ada/123088, ada/123185, ada/123289, ada/123302,
	ada/123306, ada/15605, c++/117518, c++/119097, c++/120005, c++/121864,
	c++/122550, c++/122690, c++/122712, c++/122819, c++/122958,
	c++/122994, c++/123080, c++/123261, c++/123277, fortran/101399,
	fortran/121472, fortran/121475, fortran/122957, fortran/123201,
	fortran/123253, libfortran/119136, middle-end/123067,
	middle-end/123222, other/122243, rtl-optimization/123114,
	rtl-optimization/123267, rtl-optimization/123276,
	rtl-optimization/123295, rtl-optimization/123308, target/121485,
	target/122769, target/123216, target/123217, target/123274,
	target/123278, target/123283, target/123318, testsuite/123299,
	testsuite/123334, tree-optimization/123089
- require libatomic package from gcc package as -latomic is now linked
  as-needed by default
- remove libatomic-static package, move libatomic.a into gcc package

* Sat Dec 20 2025 Jakub Jelinek <jakub@redhat.com> 16.0.0-0.3
- update from trunk
  - PRs bootstrap/12407, c/123156, c++/91388, c++/117034, c++/122070,
	c++/122509, c++/122690, c++/122712, c++/122772, c++/122834,
	c++/122922, c++/122995, c++/123030, c++/123044, c++/123186,
	debug/122968, fortran/71565, fortran/92613, libstdc++/112591,
	libstdc++/123147, libstdc++/123180, rtl-optimization/123223,
	target/55212, target/122970, target/123171, target/123216,
	target/123217, tree-optimization/122734, tree-optimization/123097,
	tree-optimization/123117, tree-optimization/123118,
	tree-optimization/123152, tree-optimization/123153,
	tree-optimization/123192, tree-optimization/123205

* Thu Dec 18 2025 Jakub Jelinek <jakub@redhat.com> 16.0.0-0.2
- new package
