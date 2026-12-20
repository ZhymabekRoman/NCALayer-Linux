Name:           ncalayer
Version:        1.0.0
Release:        1%{?dist}
Summary:        NCALayer digital signature application

%global debug_package %{nil}

License:        MIT
URL:            https://github.com/ZhymabekRoman/NCALayer-Linux
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz

BuildRequires:  make
BuildRequires:  wget
BuildRequires:  unzip
Requires:       nss-tools
Recommends:     pcsc-lite
ExclusiveArch:  x86_64

# AutoReqProv: no prevents automatic dependency detection for bundled JRE
AutoReqProv:    no

%description
NCALayer is the official digital signature application for Kazakhstan's
National Certification Authority (NCA) PKI infrastructure.

This package provides the core application for working with electronic
digital signatures, smart cards, and NCA certificates.

This package includes a bundled Java 8 Runtime Environment for maximum
compatibility and portability.

%prep
%autosetup

%build
# Download and extract during build
make download
make verify
make extract
make extract-jar
make install-certs.sh

%install
# Install JAR
install -Dm644 ncalayer.jar %{buildroot}%{_datadir}/%{name}/ncalayer.jar

# Install bundled JRE
mkdir -p %{buildroot}%{_datadir}/%{name}/
cp -r additions/jre8_ncalayer %{buildroot}%{_datadir}/%{name}/

# Install certificates
install -Dm644 additions/cert/root_rsa.cer %{buildroot}%{_datadir}/%{name}/cert/root_rsa.cer
install -Dm644 additions/cert/nca_rsa.cer %{buildroot}%{_datadir}/%{name}/cert/nca_rsa.cer

# Install certificate installer
install -Dm755 install-certs.sh %{buildroot}%{_bindir}/%{name}-install-certs

# Install launcher (use RPM-specific launcher with bundled JRE)
install -Dm755 pkg/launcher-rpm.sh %{buildroot}%{_bindir}/%{name}

# Install desktop entry
sed 's/Exec=ncalayer/Exec=\/usr\/bin\/ncalayer/' ncalayer.desktop.template > ncalayer.desktop
install -Dm644 ncalayer.desktop %{buildroot}%{_datadir}/applications/%{name}.desktop

# Install icon
install -Dm644 additions/ncalayer.png %{buildroot}%{_datadir}/icons/hicolor/256x256/apps/%{name}.png

# Install documentation
install -Dm644 README.md %{buildroot}%{_docdir}/%{name}/README.md

%files
%doc README.md
%{_bindir}/%{name}
%{_bindir}/%{name}-install-certs
%{_datadir}/%{name}/ncalayer.jar
%{_datadir}/%{name}/jre8_ncalayer/
%{_datadir}/%{name}/cert/root_rsa.cer
%{_datadir}/%{name}/cert/nca_rsa.cer
%{_datadir}/applications/%{name}.desktop
%{_datadir}/icons/hicolor/256x256/apps/%{name}.png
%{_docdir}/%{name}/README.md

%post
echo ""
echo "========================================"
echo "NCALayer installed successfully!"
echo "========================================"
echo ""

echo "NCA certificates are not installed automatically any more."
echo "Start ncalayer, then run as your user:"
echo "  ncalayer-install-certs           # trust only NCALayer's 127.0.0.1 certificate"
echo "  ncalayer-install-certs --roots   # old behaviour: trust NCA roots for all sites"

echo ""
echo "To start NCALayer:"
echo "  ncalayer"
echo ""
echo "If you need to reinstall certificates later, run:"
echo "  ncalayer-install-certs"
echo ""

%changelog
* Thu Dec 26 2024 ZhymabekRoman <robanokssamit@yandex.kz> - 1.0.0-1
- Initial package release
- Digital signature application for Kazakhstan NCA PKI
- Bundled Java 8 JRE for maximum compatibility
- Automatic certificate installation for all users
