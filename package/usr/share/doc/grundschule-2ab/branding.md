# GrundSchule-2AB Branding 0.1.0
Originaler Eulen-Maskottchen-Entwurf mit Buch. Login nutzt den echten LightDM GTK Greeter,
Boot den Debian Plymouth two-step Spinner (einschließlich der vorhandenen Passwortdialoge).
Das Paket aktiviert nichts automatisch. Vorschaubilder sind Entwürfe, keine echten Screenshots.
Für Debian 13 mit LightDM GTK Greeter, GRUB und initramfs-tools vorgesehen.
Das Paket aktiviert das Bootdesign automatisch. GRUB bleibt im Normalstart verborgen;
Esc blendet das Menü während des kurzen Zeitfensters für Wartungsfälle ein.

Als root in dem Ordner, in dem das DEB heruntergeladen wurde:
  apt update
  apt -s install ./grundschule-2ab-branding_0.1.0_all.deb
  apt install ./grundschule-2ab-branding_0.1.0_all.deb
  grundschule-2ab-branding apply-login

Arbeit speichern und regulär aus der Xfce-Sitzung abmelden; Login testen.
Erst danach (in root-Shell/TTY):
  grundschule-2ab-branding apply-boot
  reboot
Neustart erst nach erfolgreichem initramfs/GRUB-Lauf. Die Änderung betrifft GRUBs
Kernelparameter und die initramfs, nicht die Firmware oder den Bootloader selbst.
Das Firmware-/Dell-Logo kann weiterhin sichtbar sein. Bei Problemen mit dem
Splash lässt sich meist Escape drücken oder einmalig 'splash' im GRUB-Menü entfernen.
Nach Abschluss Boot und Login mit regulärem Testkonto prüfen.

Rücksicherung (als root, TTY erreichbar halten):
  grundschule-2ab-branding restore-login
  grundschule-2ab-branding restore-boot
Nur die zuvor aktivierten Komponenten zurücksetzen, dann Neustart.
Vor apt remove beide aktivierten Komponenten zurücksetzen.
Keine Änderung an PAM, Passwörtern, AD/LDAP, Benutzerlisten, Root-Login oder Autologin.
LightDM-Konfiguration wird gesichert; Wiederherstellung setzt auch spätere Änderungen
an dieser Datei zurück. Der GRUB-Drop-in wird nur angelegt, wenn keiner existiert.
Beim Boot wird das bisherige Plymouth-Theme gespeichert und später wieder ausgewählt.
Falls apply-boot scheitert, vor dem Neustart restore-boot ausführen.
Die Boot-/Login-Integration ist noch nicht auf echter Hardware getestet.
Plymouth-Passwortaufforderung insbesondere vor einer späteren LUKS2-Einführung testen.
Grafische Fehler z.B. per Ctrl+Alt+F3 in TTY untersuchen.
