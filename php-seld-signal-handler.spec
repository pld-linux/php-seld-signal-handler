%define		pkgname	signal-handler
Summary:	Simple unix signal handler for cross-platform development
Name:		php-seld-%{pkgname}
Version:	2.0.2
Release:	1
License:	MIT
Group:		Development/Libraries
Source0:	https://github.com/Seldaek/signal-handler/archive/%{version}/%{pkgname}-%{version}.tar.gz
# Source0-md5:	c759619ac816b0144a7d2756729b4a3e
URL:		https://github.com/Seldaek/signal-handler
BuildRequires:	php(core) >= 7.2
Requires:	php(core) >= 7.2.0
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Simple unix signal handler that silently fails where signals are not
supported for easy cross-platform development.

%prep
%setup -q -n %{pkgname}-%{version}

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{php_data_dir}/Seld/Signal
cp -a src/* $RPM_BUILD_ROOT%{php_data_dir}/Seld/Signal

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc LICENSE
%dir %{php_data_dir}/Seld
%{php_data_dir}/Seld/Signal
