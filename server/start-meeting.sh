#!/bin/sh
# Use a reviewed, version-pinned official docker-jitsi-meet release.
set -eu
[ "$#" -eq 2 ] && [ "$2" = "--private-network-verified" ] || { echo "Aufruf: $0 /pfad/zur/offiziellen-geprüften-jitsi-release --private-network-verified"; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
cd "$1"
[ -f docker-compose.yml ] && [ -f .env ] || { echo "Offizielle Docker-Release mit lokal konfigurierter .env erforderlich."; exit 1; }
python3 "$here/check-meeting.py" .env
docker compose config -q
docker compose up -d
