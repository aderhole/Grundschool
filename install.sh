#!/bin/sh
# Installer for an existing Debian 13 client. No remote script execution.
set -eu
[ "$(id -u)" -eq 0 ] || { echo "sudo $0 ..."; exit 1; }
usage() { echo "Aufruf: $0 --package DATEI --checksums DATEI [--user BENUTZER] [--boot] [--domain-defaults] [--classroom]"; exit 2; }
package= checksums= user= boot=false defaults=false classroom=false
while [ "$#" -gt 0 ]; do
  case "$1" in
    --package) [ "$#" -ge 2 ] || usage; package=$2; shift 2;;
    --checksums) [ "$#" -ge 2 ] || usage; checksums=$2; shift 2;;
    --user) [ "$#" -ge 2 ] || usage; user=$2; shift 2;;
    --boot) boot=true; shift;;
    --domain-defaults) defaults=true; shift;;
    --classroom) classroom=true; shift;;
    *) usage;;
  esac
done
[ -n "$package" ] && [ -n "$checksums" ] || usage
[ "$boot" = false ] || [ -n "$user" ] || usage
. /etc/os-release
[ "$ID" = debian ] && [ "${VERSION_ID%%.*}" = 13 ] || { echo "Debian 13 erforderlich."; exit 1; }
package=$(realpath "$package")
checksums=$(realpath "$checksums")
[ -f "$package" ] && [ -f "$checksums" ] || exit 1
filename=$(basename "$package")
digest=$(awk -v n="$filename" '$2==n {print $1}' "$checksums")
[ "${#digest}" -eq 64 ] || { echo "Prüfsumme fehlt oder ist nicht eindeutig."; exit 1; }
printf '%s  %s\n' "$digest" "$package" | sha256sum -c -
[ "$(dpkg-deb -f "$package" Package)" = "grundschule-2ab" ] || { echo "Falsches Paket."; exit 1; }
apt-get update
apt-get -s install "$package"
apt-get install "$package"
if "$defaults"; then grundschule-2ab-domain-defaults apply; fi
if [ -n "$user" ]; then
  if "$boot"; then grundschule-2ab-setup --user "$user" --with-boot
  else grundschule-2ab-setup --user "$user"; fi
fi
if "$classroom"; then grundschule-2ab-classroom stage; fi
printf '%s\n' "Installation abgeschlossen. Identity-Enrollment / Veyon-Freigabe erfordern die standortspezifische Konfiguration. Kein automatischer Neustart."
