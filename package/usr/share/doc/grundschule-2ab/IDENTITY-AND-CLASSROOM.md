# Identity, Lehrerrechte und Klassenverwaltung

## Voraussetzungen und Installation
Zwei Betriebsmodelle: lokale dedizierte Linux-VM oder gehostete Linux-VM mit
geschütztem VPN-Zugang vor der Anmeldung. Nicht direkt LDAP/Kerberos ins Internet
exponieren. DNS, NTP, FQDN, Backup, PKI und Firewall müssen vorab stehen. Die
Verwaltungsdomäne vgem.local und produktive Verwaltungskennungen bleiben getrennt.

Identity-VM: auf einer für FreeIPA geeigneten Linux-Distribution:
    sudo ./server/install-identity.sh --dedicated-vm

Der originale FreeIPA-Installer fragt alle Site-Daten und geheimen Werte
interaktiv ab. Zugangsdaten nicht in Git, CLI-Argumente, Logs oder Chat übernehmen.
Die native FreeIPA-Weboberfläche ist das Identity Management dieser Pilotfassung.
Der eigene Webmanager ist noch nicht implementiert.
Mit einem passenden Administrationskonto im Kerberos-Realm:
    kinit admin
    ./server/schoolctl.py bootstrap allstedt
    ./server/schoolctl.py class-add allstedt klasse-1a
    ./server/schoolctl.py member-add allstedt teachers beispielbenutzer
    ./server/schoolctl.py host-add allstedt gs-01.schule.example.invalid
Die letzten zwei Beispiele müssen mit realen zuvor angelegten Benutzern und
registrierten Hostnamen ersetzt werden. Anlegen von Benutzerkonten und
Klassenmitgliedern über die FreeIPA-Weboberfläche oder den nativen ipa-Befehl.
Bootstrap ist ein Provisionierungsschritt; Gruppen-/Regelzuordnungen bei einem
erneuten Lauf prüfen. Keine globalen Regeln werden entfernt.

Client in dedizierten Realm aufnehmen (interaktiver Enrollment-Benutzer):
    sudo grundschule-2ab-domain-defaults apply
    sudo grundschule-2ab-enroll schule.example.invalid SCHULE.EXAMPLE.INVALID ipa.schule.example.invalid enrollment
Die Hostnamen und Realms sind ausdrücklich Platzhalter.
Neue Home-Verzeichnisse erhalten das Profilskelett und den Lernstarter.
Bestehende Homes bleiben unverändert. Persönliche Verzeichnisse schützen,
Offline-Caches zeitlich und sicherheitstechnisch bewerten und Kontosperren testen.

## Lehrerrechte
Für die Schule erzeugt schoolctl eine Hostgruppe und eine Sudo-Regel für
die exakte Drucker-Neustartaktion. Keine pauschalen Root-Rechte, keine
NOPASSWD-Regel. Lehrer erhalten weitergehende pädagogische Rechte über geprüfte
Veyon-Regeln; IT-Administratorrechte separat und ausdrücklich freigeben.
Vor Produktivbetrieb HBAC-Regeln für LightDM, ggf. SSH und weitere erforderliche
Dienste pro Schule einrichten und testen, dann erst ggf. vorhandenes allow_all
im dedizierten Realm deaktivieren. Globales allow_all wird nicht vom Installer
verändert. Gruppenprüfung des Lernstarters ist nur UI, kein Zugriffsschutz.

## Standortdatei
    sudo install -d -m 0755 /etc/grundschule-2ab
    sudo install -m 0644 /usr/share/grundschule-2ab/examples/site.json /etc/grundschule-2ab/site.json
Standortdatei ausschließlich als root bearbeiten. teacher_group und it_group
müssen exakt den durch NSS/SSSD auflösbaren Gruppen entsprechen.
classroom_url ist eine leere Zeichenkette oder die HTTPS-Adresse eines privaten,
authentifizierten, klassenbezogenen Videoraums. Für Gerätewechsel/mehrere Klassen
wird eine durch die IT verwaltete Klassenraumzuordnung benötigt.
Keine öffentlichen Standardräume. Keine Passwörter oder Einladungs-Tokens in
der Standortdatei. Die Browserfreigabe wird explizit vom Schüler ausgelöst.
Die eigentliche Bildschirmfreigabe erfolgt im Browserdialog des Zielsystems,
z.B. eines selbst gehosteten Jitsi Meet. Jitsi-Serverprovisionierung über das optionale vorbereitete Upstream-Docker-Verfahren und ein
gemeinsames SSO dafür bedürfen der separaten geprüften Bereitstellung.

## Veyon
    sudo grundschule-2ab-classroom stage
Der Dienst bleibt maskiert. Erst in einer isolierten Testumgebung (VLAN/Firewall)
eine passende Veyon-Konfiguration erzeugen. Lehrer per Login-Authentifizierung
und zustandsabhängigen Zugriffsregeln autorisieren, gleicher Klassenraum und
Lehrergruppe; studentische Freigabe über Zustimmungsdialog. Andere Zugriffe
verweigern, private Schlüssel nie an Schüler verteilen. Kein automatisches
Monitoring und keine Aufzeichnung. Veyon-Konfigurationsdaten ohne Geheimnisse
lokal exportieren und dann auf Ziel-Clients importieren:
    sudo grundschule-2ab-classroom import /root/approved-veyon.json
    sudo grundschule-2ab-classroom enable --access-policy-verified
Die Freigabeoption ist eine bewusste Bestätigung nach Prüfung, keine automatische
Sicherheitsprüfung. Negative Tests (Schüler, fremde Klasse, fremdes Netz,
gesperrtes Lehrer-Konto) sind vor Produktivbetrieb erforderlich. Danach in der
lokalen Standortdatei veyon_enabled=true setzen. Der Lernstarter zeigt den
Klassenraumknopf nur für die konfigurierten Lehrer/IT-Gruppen.
Zum sofortigen Stoppen:
    sudo grundschule-2ab-classroom disable

## Zentrale Softwareverteilung
Ein Linux-Adminrechner mit Ansible Core und SSH-Schlüsselzugang kann
management/install-clients.yml gegen eine angepasste inventory.ini starten.
Das Playbook installiert das Paket; site-spezifische Identity- und
Veyon-Konfigurationen werden erst nach Überprüfung provisioniert.

## Optionaler Linux-Meetingserver (Schüler initiiert Bildschirmfreigabe)
Für die Browserfreigabe kann eine geprüfte, versionsgebundene offizielle
docker-jitsi-meet-Release auf einer isolierten Linux-Instanz mit Docker Compose
verwendet werden. Upstream-Anleitung:
https://jitsi.github.io/handbook/docs/devops-guide/devops-guide-docker/
Die Release muss separat aus einer vertrauenswürdigen Quelle bezogen werden;
Docker, TLS/Reverse-Proxy und Medienports vorab bereitstellen. Die beigefügte
server/jitsi-ldap.env.example beschreibt die LDAP-Anbindung an FreeIPA.
Offizielle .env gemäß Upstream erzeugen, generierte Servicepasswörter beibehalten,
die Beispielwerte durch reale Werte ersetzen und die Datei auf chmod 600 setzen.
Private CA im dafür vorgesehenen Prosody custom-ca-Verzeichnis hinterlegen.
LDAP-Freigabefilter, Schul-/Klassentrennung, Räume/Lobby und Rollen nach Vorgabe
des Schulträgers prüfen; authentifizierte Benutzer allein sind kein Beleg für
korrekte Klassenzugriffskontrolle.
    ./server/check-meeting.py /srv/jitsi/.env
    ./server/start-meeting.sh /srv/jitsi --private-network-verified
Die Prüfung ist nur syntaktisch und setzt Docker und eine offizielle bereits
ausgepackte Jitsi-Release voraus. Sie ist kein Compliance-/Sicherheitsaudit.
Erst anschließend einen freigegebenen HTTPS-Raum in site.json hinterlegen.
Schüler wählen die Bildschirmfreigabe selbst im Browser. Keine Aufzeichnung
oder öffentliche Freigabe vorgesehen. Kein automatischer Zugriff auf andere
Schüler. Diese Jitsi/LDAP-Integration wurde noch nicht live getestet.

Beispiel für das entpackte Release-Archiv:
    ansible-playbook -i management/inventory.ini management/install-clients.yml
Beim direkten Arbeiten im Quellrepository kann der Paketpfad mit
`-e package_file=/absoluter/pfad/zur/gebauten.deb` gesetzt werden.
