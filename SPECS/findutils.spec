Name:           findutils
Version:        4.10.0
Release:        1%{?dist}
Summary:        Utilities for searching files
Summary(ru):    Набор утилит для поиска файлов
License:        GPL-3.0-or-later AND GFDL-1.3-or-later
URL:            https://www.gnu.org/software/findutils
Source0:        https://ftp.gnu.org/gnu/findutils/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Conflicts:      toybox < 0.8.2-2

Provides:       /bin/find
Provides:       bundled(gnulib)

%description
Findutils contains programs to find files and perform actions on them. It includes
find, xargs and locate, allowing searches by name, size, modification time and other
attributes and enabling efficient processing of the results.

%description -l ru
Findutils содержит программы для поиска файлов по различным критериям и выполнения
операций над ними. Включает утилиты find, xargs и locate, позволяющие искать файлы по
имени, размеру, дате изменения и другим атрибутам и затем обрабатывать результаты.

%prep
%autosetup -p1

%build
%configure \
    --prefix=%{_prefix} \
    --exec-prefix=%{_exec_prefix} \
    --bindir=%{_bindir} \
    --sbindir=%{_sbindir} \
    --sysconfdir=%{_sysconfdir} \
    --datadir=%{_datadir} \
    --includedir=%{_includedir} \
    --libdir=%{_libdir} \
    --libexecdir=%{_libexecdir} \
    --sharedstatedir=%{_sharedstatedir} \
    --mandir=%{_mandir} \
    --infodir=%{_infodir} \
    --localstatedir=%{_sharedstatedir}/locate \
    --disable-silent-rules

%make_build

%install
%make_install %{?_smp_mflags}
sed -i 's/find:=${BINDIR}/find:=\/usr\/bin/' %{buildroot}%{_bindir}/updatedb
rm -rf %{buildroot}%{_infodir}

%if 0%{?with_check}
%check
make %{?_smp_mflags} check
%endif

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%defattr(-,root,root)
%{_bindir}/find
%{_bindir}/*
%{_libexecdir}/*
%{_mandir}/*/*
%{_datadir}/locale/*/LC_MESSAGES/*

%changelog
* Thu Jan 08 2026 NiceOS Team <niceos@ncsgp.ru> - 4.10.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
