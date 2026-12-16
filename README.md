# GrundSchule-2AB

Linux-basierter Lernarbeitsplatz für Grundschulen. Entwicklungsstand 0.3.1 (Alpha).
Debian 13 Trixie / Xfce 4.20; keine Produktivfreigabe.

## Gesamtinstallation

Lade unter Releases die zum jeweiligen Tag passende DEB-Datei und SHA256SUMS
herunter. Prüfe im Downloadverzeichnis:

    sha256sum -c SHA256SUMS
    sudo apt update
    sudo apt -s install ./grundschule-2ab_0.3.1_all.deb
    sudo apt install ./grundschule-2ab_0.3.1_all.deb

Das Debian-Paket enthält den gesamten aktuellen eigenen Client-Code und zieht
LibreOffice, Firefox ESR, Atril, GCompris, Tux Paint, VLC sowie die Desktop- und
Branding-Abhängigkeiten aus den Debian-Quellen nach. Internet oder ein lokaler
APT-Mirror wird für fehlende Abhängigkeiten benötigt; es ist keine Offline-ISO.
Der ANTON-Einstieg öffnet die echte Webanwendung; kein eigenes ANTON-SSO.

#Alternativ der gemeinsame Installer (Debian 13, Download von Paket, Installer
und SHA256SUMS aus demselben Release):
    sha256sum -c SHA256SUMS
    sudo sh ./install.sh --package ./grundschule-2ab_0.3.1_all.deb --checksums ./SHA256SUMS --user eaderhold --domain-defaults --classroom
Die Klassenraumkomponente bleibt deaktiviert, bis die Zugriffsregeln geprüft sind.
Für die optionale Boot-Aktivierung siehe unten.

## Profil und Branding aktivieren

Das Paket aktiviert beim Installieren oder Aktualisieren das Plymouth-Bootdesign,
ergänzt `quiet splash` und blendet das GRUB-Menü im Normalstart aus. Während des
kurzen versteckten GRUB-Zeitfensters kann es bei Bedarf mit Esc eingeblendet werden.

Ein vorhandenes normales Konto nutzen und dieses vollständig aus Xfce abmelden.
Falls bereits Version 0.1.0 aktiviert wurde, zunächst das jeweilige alte Profil
und/oder Branding zurücksetzen (siehe unten). Keine bestehende Sicherung überschreiben.

    sudo grundschule-2ab-setup --user eaderhold

Testweise regulär als eaderhold anmelden. Die Boot-Konfiguration erst nach dem
erfolgreichen Login-Test separat aktivieren:
    
    sudo grundschule-2ab-branding apply-boot

Alternativ auf einem frischen, geprüften Referenzclient in einem Schritt:

    sudo grundschule-2ab-setup --user eaderhold --with-boot

Nach erfolgreichem Plymouth-/GRUB-Lauf kann der Rechner neu starten. Der Installer
legt keine Benutzer an, ändert keine Passwörter, deaktiviert Root-Login nicht
automatisch und führt keinen Neustart aus. Bei Teilfehlern bleiben bereits
erfolgreich aktivierte Komponenten erhalten; siehe Rücksicherung und Fehlermeldung.

## Rücksicherung

Zielbenutzer abmelden, anschließend nur tatsächlich zuvor aktivierte
Komponenten zurücksetzen:

    sudo runuser -u eaderhold -- grundschule-2ab-profile restore
    sudo grundschule-2ab-branding restore-login
    sudo grundschule-2ab-branding restore-boot

Erst danach optional das Paket entfernen. Nicht automatisch autoremove ausführen.
Persönliche Dateien bleiben unverändert; die jeweiligen Konfigurationsdateien
werden auf den vor der Aktivierung gesicherten Stand zurückgesetzt.
Das Boot-Branding setzt GRUB und initramfs-tools voraus; bei einer anderen
Bootarchitektur wird es nicht aktiviert. Die echte Hardwareprüfung steht aus.

## Umfang

| Komponente | Stand |
| --- | --- |
| XFCE-Desktopprofil, Dock, Original-Wallpaper | Paketiert |
| Kindgerechter GTK3-Lernstarter | Paketiert, GUI-Test ausstehend |
| LibreOffice Writer, Calc, Impress, Firefox ESR, Atril, GCompris, Tux Paint, VLC | APT-Abhängigkeiten |
| ANTON | Browser-Launcher |
| Plymouth/LightDM | Paketiert, opt-in |
| Veyon | Staging, Konfig-Import und explizite Freigabe; Site-Policy noch erforderlich |
| Lehrer-/Schülerberechtigungen | FreeIPA-Gruppen und begrenzte Sudo-Regel; HBAC und Negativtests offen |
| Schülerinitiierte Bildschirmfreigabe | Launcher für konfigurierten privaten HTTPS-Raum; Server/SSO offen |
| FreeIPA/SSSD-Enrollment | Interaktiver Client- und Serverinstaller, neue Home-Profile |
| Managementserver und Webverwaltung | FreeIPA-Webverwaltung / Ansible-Rollout vorbereitet; eigener Manager offen |
| ISO, Offline-Mirror, Secure Boot/LUKS | Offen |

Der FreeIPA-Client ist enthalten, ohne automatische Domänenaufnahme. Veyon wird optional gestaged und erst nach Policy-Prüfung aktiviert. Siehe [Identity und Klassenraum](docs/IDENTITY-AND-CLASSROOM.md).
Das vorhandene Desktopprofil und der Starter sind keine Sicherheitsgrenze.

## Entwickeln und Releases

Auf Debian oder Ubuntu mit Git, Python 3 und dpkg-deb:
    
    ./scripts/test.sh
    ./scripts/build.sh

Das Ergebnis liegt in dist/. Tests verwenden temporäre Konfigurationen; die
Boot-Kommandos sind im Test gemockt. Die GitHub-Actions-Pipeline baut und prüft
bei Pushes bzw. Pull Requests. Ein passender Tag (z.B. v0.3.1) löst zusätzlich
einen GitHub-Prerelease mit Paket, Installer, Serverwerkzeugen und SHA256SUMS aus. Versionsnummer in VERSION
und package/DEBIAN/control gemeinsam fortschreiben.

Grafische Entwürfe: [Login](docs/GrundSchule-2AB-login-vorschau.jpg) und
[Boot](docs/GrundSchule-2AB-boot-vorschau.jpg). Dies sind keine echten Screenshots.

## Rechte und Verteilung

Quellcode- und Lizenzentscheidung für die eigenen Projektbestandteile wird vom
Projektinhaber getroffen. Repository zunächst privat halten, bis diese
Entscheidung vorliegt. Drittsoftware wird nicht mitgeliefert, sondern über
Debian bezogen und unterliegt ihren jeweiligen Lizenzen und Bedingungen.
Keine Kundendaten, Zugangsdaten, privaten Schlüssel oder Produktions-AD-Daten
ins Repository aufnehmen.
