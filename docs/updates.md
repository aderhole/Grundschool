# Automatische Aktualisierungen

Ab Version 0.3.2 richtet das Paket die signierte Paketquelle
`https://apt.2ab.it stable main` ein. Der öffentliche Schlüssel liegt unter
`/usr/share/keyrings/grundschule-2ab-archive-keyring.gpg`; APT akzeptiert aus
dieser Quelle ausschließlich mit dem zugehörigen Repository-Schlüssel
signierte Metadaten.

Der systemd-Timer `grundschule-2ab-update.timer` prüft täglich mit zufälliger
Verzögerung auf eine neue Version und aktualisiert ausschließlich das Paket
`grundschule-2ab`. Ein ausgelassener Lauf wird nach dem nächsten Start
nachgeholt.

Manuelle Kontrolle:

```sh
systemctl status grundschule-2ab-update.timer
sudo systemctl start grundschule-2ab-update.service
apt-cache policy grundschule-2ab
```
