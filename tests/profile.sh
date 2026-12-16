#!/bin/sh
set -eu
cd "$(dirname "$0")"
base=$(cd .. && pwd)
[ "$(id -u)" -ne 0 ] || { echo "Test als normaler Benutzer starten"; exit 1; }
d=$(mktemp -d)
trap 'rm -rf -- "$d"' EXIT
export XDG_CONFIG_HOME="$d/config" XDG_STATE_HOME="$d/state" GRUNDSCHULE_ASSET_DIR="$base/package/usr/share/grundschule-2ab"
p="$base/package/usr/bin/grundschule-2ab-profile"
mkdir -p "$XDG_CONFIG_HOME/xfce4/xfconf/xfce-perchannel-xml" "$XDG_CONFIG_HOME/xfce4/panel"
printf 'existing panel\n' > "$XDG_CONFIG_HOME/xfce4/panel/original.rc"
printf '<channel name="xsettings" version="1.0"><property name="Other" type="bool" value="true"/></channel>\n' > "$XDG_CONFIG_HOME/xfce4/xfconf/xfce-perchannel-xml/xsettings.xml"
cp -a "$XDG_CONFIG_HOME" "$d/original"
"$p" apply
"$p" status
test -f "$XDG_CONFIG_HOME/autostart/grundschule-2ab-first-login.desktop"
python3 - <<'PY'
import os,xml.etree.ElementTree as ET
from pathlib import Path
p=Path(os.environ['XDG_CONFIG_HOME'])/'xfce4/xfconf/xfce-perchannel-xml'
root=ET.parse(p/'xfce4-panel.xml').getroot()
ids={x.attrib['name'] for x in root.findall("./property[@name='plugins']/property")}
for panel in root.findall("./property[@name='panels']/property"):
    for v in panel.findall("./property[@name='plugin-ids']/value"):
        assert 'plugin-'+v.attrib['value'] in ids
assert ET.parse(p/'xsettings.xml').find("./property[@name='Other']") is not None
PY
if "$p" apply; then echo "Doppelte Anwendung nicht verhindert"; exit 1; fi
"$p" restore
diff -r "$d/original" "$XDG_CONFIG_HOME" --exclude=autostart
test ! -e "$XDG_CONFIG_HOME/autostart/grundschule-2ab-first-login.desktop"
test ! -e "$XDG_STATE_HOME/grundschule-2ab/backup"
echo "OK: XML, Installation, Doppelanwendungsschutz und Rücksicherung"
