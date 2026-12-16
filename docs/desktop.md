# GrundSchule-2AB 0.1.0 – Desktop-Pilot

Ziel: Debian 13 / Xfce 4.20, deutsch orientierter hybrider Desktop.
Oben: Anwendungsmenü, laufende Programme, Systembereich, Uhr und Sitzungsaktionen.
Unten: kompakte Leiste mit Desktop, Dateien, Firefox, Texteditor, Anwendungsfinder und Einstellungen.
Originale Hintergrundgrafik, Adwaita-Design und -Icons.

## Installation auf DELLE

Die bisherige grafische Sitzung läuft laut loginctl als root. Keine Schulbenutzer
sollten eine privilegierte grafische Sitzung verwenden. Der Pilot soll nur auf
dem normalen Konto eaderhold eingerichtet werden. Vorher offene Arbeiten sichern.
Die Installation ändert weder Root-Login noch SSH, Netz, Boot, Datenträger oder
Benutzerdaten. Sie installiert ggf. fehlende Debian-Pakete.

Als root im Ordner der heruntergeladenen DEB:
    apt update
    apt -s install ./grundschule-2ab-desktop_0.1.0_all.deb
    apt install ./grundschule-2ab-desktop_0.1.0_all.deb

Nur solange eaderhold vollständig abgemeldet ist (keine Xfce-Sitzung):
    runuser -u eaderhold -- grundschule-2ab-profile apply

Grafische root-Sitzung regulär abmelden, anschließend als eaderhold anmelden.
Nicht mit startx als root ausführen. Evtl. im LightDM-Menü Xfce auswählen.
Falls der Hintergrund nicht automatisch gesetzt wird:
Desktop-Rechtsklick > Schreibtischeinstellungen > Hintergrund > Ordner
/usr/share/grundschule-2ab, wallpaper.jpg auswählen.
Alternativ in einem normalen Xfce-Terminal grundschule-2ab-wallpaper aufrufen.
Das Menü, Dock und die Fensterleiste bitte nach der Anmeldung visuell prüfen.

## Rücksicherung

Zielkonto zuerst vollständig aus Xfce abmelden. Dann als root in einer TTY oder
anderen Sitzung:
    runuser -u eaderhold -- grundschule-2ab-profile restore
Optional anschließend:
    apt remove grundschule-2ab-desktop

Das Backup umfasst die fünf konkret geänderten Xfce-/Autostart-Pfade.
Wiederherstellung ersetzt diese durch ihren Zustand unmittelbar vor apply;
spätere Änderungen an diesen Einstellungen werden dadurch ebenfalls verworfen.
Andere persönliche Dateien sind nicht betroffen. Neu installierte Abhängigkeiten
bleiben bei apt remove grundsätzlich erhalten; kein autoremove vorgesehen.

## Entwickeln

    ./build.sh
    ./test.sh

Paket liegt danach im übergeordneten Ordner.
Keine Maintainer-Skripte, keine globale Profiländerung, kein Netzwerkdienst.
Status: Pilotversion, nicht produktiv freigegeben.
Noch zu testen: echte Xfce-Anmeldung, Multi-Monitor, Hintergrund, Dock, Audio,
Standby, deutsche Lokalisierung, LightDM, 802.1X, AD/LDAP, PKI,
Secure Boot, Verschlüsselung, zentrale Verwaltung und spätere ISO.
Es wurden keine Einschränkungen für Schüler implementiert; das Desktopprofil
ist keine Sicherheitsgrenze. Bestehende Root-Anmeldung bleibt bewusst unverändert.
