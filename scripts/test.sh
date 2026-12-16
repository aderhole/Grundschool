#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
(cd tests && ./profile.sh)
python3 tests/branding.py
python3 - <<'PY'
import ast, pathlib, xml.etree.ElementTree as ET
for p in pathlib.Path("package/usr").rglob("*"):
    if p.is_file() and p.read_bytes().startswith(b"#!/usr/bin/python3"):
        ast.parse(p.read_text(),filename=str(p))
ET.parse("package/usr/share/grundschule-2ab/xfce4-panel.xml")
PY
for script in install.sh server/install-identity.sh package/DEBIAN/postinst package/DEBIAN/prerm package/usr/sbin/grundschule-2ab-enroll package/usr/sbin/grundschule-2ab-classroom package/usr/sbin/grundschule-2ab-teacherctl; do
    sh -n "$script"
done
test -s package/usr/share/keyrings/grundschule-2ab-archive-keyring.gpg
grep -q '^Signed-By: /usr/share/keyrings/grundschule-2ab-archive-keyring.gpg$' package/etc/apt/sources.list.d/grundschule-2ab.sources
grep -q '^ExecStart=.*/apt-get .*--only-upgrade install grundschule-2ab$' package/etc/systemd/system/grundschule-2ab-update.service
grep -q '^Persistent=true$' package/etc/systemd/system/grundschule-2ab-update.timer
test -s package/usr/share/icons/hicolor/scalable/apps/grundschule-2ab.svg
grep -q 'Icon=grundschule-2ab' package/usr/share/applications/grundschule-2ab-lernplatz.desktop
python3 - <<'PY'
import importlib.util
from pathlib import Path
spec=importlib.util.spec_from_file_location('site_config',Path('package/usr/lib/grundschule-2ab/site_config.py'))
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
assert m.valid_room('https://meet.example.invalid/class-a')
for bad in ('http://a.example/x','https://a.example/','https://user:pass@a.example/x','https://a.example/x?token=secret','javascript:alert(1)'):
    assert not m.valid_room(bad)
assert m.authorized({'teacher_group':'faculty'},{'faculty'})
assert not m.authorized({'teacher_group':'faculty'},{'students'})
PY
