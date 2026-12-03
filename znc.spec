%define _disable_ld_no_undefined 1

Name:		znc
Version:	1.10.2
Release:	1
Summary:	An IRC bouncer with many advanced features
Group:		Networking/IRC
License:	GPLv2+
URL:		https://wiki.znc.in/ZNC
Source0:	https://znc.in/releases/%{name}-%{version}.tar.gz
# X509_get_subject_name() returns const in OpenSSL 4.
Patch0:		znc-1.10.2-openssl4-x509-name.patch
BuildRequires:	autoconf
BuildRequires:	automake
BuildRequires:	libtool-base
BuildRequires:	slibtool
BuildRequires:	cmake
BuildRequires:	make
BuildRequires:	python
BuildRequires:	pkgconfig(openssl)

%files
%{_bindir}/%{name}
%{_libdir}/%{name}/*.so
%{_datadir}/%{name}/modules/*/tmpl/*tmpl
%{_datadir}/%{name}/modules/*/files
%{_datadir}/%{name}/webskins/*/tmpl/*tmpl
%{_datadir}/%{name}/webskins/*/pub/*
%{_datadir}/%{name}/translations/*
%{_mandir}/man1/%{name}.1.*

#-------------------------------------------------------------------------------
%package	devel
Summary:	Development Files for znc
Group:		Networking/IRC
Requires:	%{name} = %{version}
Requires:	pkgconfig(openssl)

%description	devel
Development Files for ZNC - An IRC bouncer with many advanced features

%files devel
%{_bindir}/%{name}-buildmod
%{_includedir}/%{name}/*.h
%{_libdir}/pkgconfig/%{name}.pc
%{_datadir}/%{name}/cmake/*.cmake
%{_mandir}/man1/%{name}-buildmod.1.*

#-------------------------------------------------------------------------------

%description
ZNC is an IRC bouncer with many advanced features such as a built-in web
interface, persistent connection (detaching), multiple users, per channel
playback buffer, SSL, IPv6, transparent DCC bouncing, and C++ module support,
to name a few.

%prep
%setup -q
%patch 0 -p1

%build
%set_build_flags
# The configure script is a CMake wrapper and rejects rpm's extra
# autoconf options (--disable-static, --target, --exec-prefix, ...).
./configure \
	--prefix=%{_prefix} \
	--bindir=%{_bindir} \
	--sbindir=%{_sbindir} \
	--libdir=%{_libdir} \
	--includedir=%{_includedir} \
	--sysconfdir=%{_sysconfdir} \
	--datadir=%{_datadir} \
	--mandir=%{_mandir} \
	--disable-perl
%make_build

%install
%make_install
