Name:       msm-firmware-loader
Summary:    Loads firmware blobs from firmware partitions on qcom devices
Version:    1.5.0
Release:    1
License:    MIT
URL:        https://gitlab.com/postmarketOS/msm-firmware-loader
Source0:    %{name}-%{version}.tar.bz2
BuildArch:  noarch

Requires:   coreutils
Requires:   util-linux
Requires:   systemd

%description
Mounts Qualcomm firmware partitions at early boot and symlinks the firmware
blobs into /lib/firmware/msm-firmware-loader for the kernel firmware loader.

%prep
%setup -q -n %{name}-%{version}

%build

%install
rm -rf %{buildroot}

install -D -m 0755 upstream/msm-firmware-loader.sh %{buildroot}%{_sbindir}/msm-firmware-loader.sh
install -D -m 0755 upstream/msm-firmware-loader-unpack.sh %{buildroot}%{_sbindir}/msm-firmware-loader-unpack.sh

install -D -m 0644 upstream/msm-firmware-loader.service %{buildroot}%{_sysconfdir}/systemd/system/msm-firmware-loader.service
install -D -m 0644 upstream/msm-firmware-loader-unpack.service %{buildroot}%{_sysconfdir}/systemd/system/msm-firmware-loader-unpack.service

# Create BASEDIR expected by msm-firmware-loader.sh
install -d -m 0755 %{buildroot}/lib/firmware/msm-firmware-loader

install -d -m 0755 %{buildroot}%{_sysconfdir}/systemd/system/sysinit.target.wants
ln -sf ../msm-firmware-loader.service %{buildroot}%{_sysconfdir}/systemd/system/sysinit.target.wants/msm-firmware-loader.service

%post
systemctl daemon-reload >/dev/null 2>&1 || :

%preun
if [ "$1" -eq 0 ]; then
    systemctl stop msm-firmware-loader.service >/dev/null 2>&1 || :
fi

%postun
systemctl daemon-reload >/dev/null 2>&1 || :

%files
%defattr(-,root,root,-)
%license upstream/LICENSE
%{_sbindir}/msm-firmware-loader.sh
%{_sbindir}/msm-firmware-loader-unpack.sh
%{_sysconfdir}/systemd/system/msm-firmware-loader.service
%{_sysconfdir}/systemd/system/msm-firmware-loader-unpack.service
%{_sysconfdir}/systemd/system/sysinit.target.wants/msm-firmware-loader.service
%dir /lib/firmware/msm-firmware-loader
