%define major 0
%define libname %mklibname px %{major}
%define devname %mklibname -d px

Summary:	A library to read Paradox DB files
Name:		pxlib
Version:	0.6.8
Release:	2
License:	GPLv2
Group:		System/Libraries
Url:		https://pxlib.sourceforge.net/
Source0:	http://prdownloads.sourceforge.net/pxlib/%{name}-%{version}.tar.gz
Patch0:		pxlib-0.6.8-ssize_t.patch
BuildRequires:	autoconf
BuildRequires:	automake
BuildRequires:	libtool-base
BuildRequires:	slibtool
BuildRequires:	make
BuildRequires:	docbook-to-man
BuildRequires:	docbook-utils
BuildRequires:	intltool
BuildRequires:	pkgconfig(glib-2.0)
BuildRequires:	pkgconfig(libgsf-1)
# Non needed now.
#BuildRequires:	pkgconfig(sqlite)

%description
pxlib is a simply and still small C library to read Paradox DB files. It
supports all versions starting from 3.0. It currently has a very limited set of
functions like to open a DB file, read its header and read every single record.

%package -n %{libname}
Group:		System/Libraries
Summary:	A library to read Paradox DB files
Requires:	%{name} >= %{version}

%description -n %{libname}
pxlib is a simply and still small C library to read Paradox DB files. It
supports all versions starting from 3.0. It currently has a very limited set of
functions like to open a DB file, read its header and read every single record.

%package -n %{devname}
Summary:	A library to read Paradox DB files (Development)
Group:		Development/C
Requires:	%{libname} = %{version}-%{release}
Provides:	libpx-devel = %{version}-%{release}

%description -n %{devname}
pxlib is a simply and still small C library to read Paradox DB files. It
supports all versions starting from 3.0. It currently has a very limited set of
functions like to open a DB file, read its header and read every single record.

%prep
%setup -q
%autopatch -p1
# The build chroot iconv has no ISO-8859-1, so msgfmt cannot read these catalogs.
perl -MEncode -e 'for my $f (qw(po/de.po po/es.po)) { open my $in, "<:raw", $f or die $!; my $s = decode("ISO-8859-1", do { local $/; <$in> }); close $in; $s =~ s/charset=ISO-8859-1/charset=UTF-8/; open my $out, ">:raw", $f or die $!; print $out encode("UTF-8", $s); }'

%build
export CPPFLAGS=`pkg-config --cflags glib-2.0`
%configure2_5x \
	--disable-static \
	--with-sqlite \
	--with-gsf

%make LIBS=-lm

%install
%makeinstall_std
%find_lang %{name}

%files -f %{name}.lang
%doc README AUTHORS ChangeLog

%files -n %{libname}
%{_libdir}/libpx.so.%{major}*

%files -n %{devname}
%{_libdir}/lib*.so
%{_libdir}/pkgconfig/*
%{_includedir}/*
%{_mandir}/man3/*

