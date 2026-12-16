#!/bin/sh
# Run only on a dedicated, preconfigured Linux VM; credentials stay in upstream interactive setup.
set -eu
[ "$(id -u)" -eq 0 ] || { echo "Als root starten."; exit 1; }
[ "$#" -eq 1 ] && [ "$1" = "--dedicated-vm" ] || { echo "Verwendung: $0 --dedicated-vm"; exit 2; }
. /etc/os-release
name=$(hostname -f)
case "$name" in *.*) ;; *) echo "Statischer FQDN und funktionierendes DNS erforderlich."; exit 1;; esac
getent ahosts "$name" >/dev/null || { echo "FQDN nicht auflösbar."; exit 1; }
[ ! -e /etc/ipa/default.conf ] || { echo "IPA-Knoten bereits konfiguriert, Abbruch."; exit 1; }
case "$ID" in
fedora) dnf install freeipa-server freeipa-server-dns ;;
rhel|rocky|almalinux) dnf install ipa-server ipa-server-dns ;;
*) echo "FreeIPA-Server benötigt eine dafür geeignete DNF-Distribution; Debian bleibt Client."; exit 1 ;;
esac
ipa-server-install
echo "Identity-Server installiert. Firewall, Zeit, DNS und TLS prüfen; keine Dienste direkt ins Internet freigeben."
