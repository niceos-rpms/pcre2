%bcond_with  32bit

Name:           pcre2
Version:        10.45
Release:        1%{?dist}
Summary:        The PCRE2 library for working with regular expressions
Summary(ru):    Библиотека PCRE2 для работы с регулярными выражениями

License:        BSD-3-Clause WITH PCRE2-exception
URL:            https://github.com/PCRE2Project/pcre2
Source0:        https://github.com/PCRE2Project/pcre2/releases/download/pcre2-%{version}/%{name}-%{version}.tar.bz2

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

%if %{with bootstrap}
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  (coreutils or coreutils-selinux)
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  readline-devel
BuildRequires:  bzip2-devel
BuildRequires:  glibc
%endif

Requires:       bzip2-libs
Requires:       libgcc
Requires:       libstdc++
Requires:       readline
Requires:       %{name}-libs = %{version}-%{release}

Provides:       pcre = %{version}-%{release}
Provides:       pcre2-tools = %{version}-%{release}
Provides:       pcre2-utf16 = %{version}-%{release}
Provides:       pcre2-utf32 = %{version}-%{release}

%description
PCRE2 is a library implementing Perl-compatible regular expressions. It
provides a rich API for pattern matching and text processing and is widely
used by programming languages and tools that need fast, featureful regex
support.

%description -l ru
PCRE2 — библиотека регулярных выражений, совместимых с Perl. Она предоставляет
полный набор функций для сопоставления по шаблону и обработки текста и широко
используется в языках программирования и инструментах, которым нужна быстрая и
функциональная поддержка регулярных выражений.

%package        devel
Summary:        Development files for the PCRE2 library
Summary(ru):    Файлы разработки для библиотеки PCRE2
Requires:       %{name} = %{version}-%{release}
Provides:       pcre-devel = %{version}-%{release}

%description devel
This subpackage contains header files, pkg-config files, documentation and the
linker symlinks needed to build applications that use PCRE2.

%description -l ru devel
Этот подпакет содержит заголовочные файлы, файлы pkg-config, документацию и
ссылки для линковщика, необходимые для сборки приложений, использующих PCRE2.

%package        libs
Summary:        PCRE2 runtime libraries
Summary(ru):    Библиотеки PCRE2 для выполнения

%description libs
This subpackage contains the PCRE2 shared runtime libraries.

%description -l ru libs
Этот подпакет содержит разделяемые runtime-библиотеки PCRE2.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -p1

%build
mkdir -p build64
pushd build64
%configure64 \
    --docdir=/usr/share/doc/pcre2-%{version} \
    --enable-unicode                         \
    --enable-jit                             \
    --enable-pcre2-16                        \
    --enable-pcre2-32                        \
    --enable-pcre2grep-libz                  \
    --enable-pcre2grep-libbz2                \
    --enable-pcre2test-libreadline           \
    --disable-static
%make_build
popd

%if %{with 32bit}
mkdir -p build32
pushd build32
CC="gcc -m32" CXX="g++ -m32"            \
PKG_CONFIG_PATH="/usr/lib32/pkgconfig"  \
../configure --prefix=/usr              \
            --libdir=/usr/lib32         \
            --host=i686-pc-linux-gnu    \
            --enable-unicode            \
            --enable-jit                \
            --enable-pcre2-16           \
            --enable-pcre2-32           \
            --enable-pcre2grep-libz     \
            --enable-pcre2grep-libbz2   \
            --enable-pcre2test-libreadline \
            --disable-static
%make_build
popd
%endif

%install
%make64_install

%if %{with 32bit}
%make32_install
%endif

%check
%make_build check

%post libs -p /sbin/ldconfig
%postun libs -p /sbin/ldconfig

%clean
rm -rf %{buildroot}/*

%files
%defattr(-,root,root)
%exclude %dir %{_libdir}/debug
%{_bindir}/pcre2grep
%{_bindir}/%{name}-config

%files devel
%defattr(-,root,root)
%{_docdir}/%{name}-%{version}/*
%{_mandir}/*/*
%{_libdir}/pkgconfig/*.pc
%{_includedir}/*
%{_bindir}/pcre2test
%{_libdir}/*.so

%files libs
%defattr(-,root,root)
%{_libdir}/*.so.*

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Tue Jan 07 2025 NiceOS Team <niceos@ncsgp.ru> - 10.45-1
- Initial build for NICE OS
  Первая сборка для НАЙС.ОС
