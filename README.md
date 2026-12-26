# Pigmo-Website

Hilfe, Datenschutz und Impressum für die App Pigmo auf Deutsch und Englisch. Statische Seiten ohne Cookies, externe
Schriften oder Analyse. Adresse: `https://lc-education.github.io/pigmo/`

```bash
python3 build.py --preview   # baut nach _site, fehlende Angaben sind gelb markiert
```

## Veröffentlichen

1. Unter *Settings → Secrets and variables → Actions* anlegen: `STREET`, `CITY`, `PHONE`, `EMAIL`, `MAIL_PROVIDER` (Name
   und Anschrift der EU-Vertreterin von Proton). `VAT_ID` nur, falls vorhanden. So stehen die Angaben nicht im Git-Verlauf, auf der
   fertigen Seite sind sie aber öffentlich.
2. Repo öffentlich schalten.
3. Unter *Settings → Pages* als Quelle *GitHub Actions* wählen.
4. Unter *Actions* den Workflow *Website* starten. Fehlt eine Pflichtangabe, bricht er ab. Danach veröffentlicht er jede
   Änderung auf `main` von selbst.

Solange das Repo privat ist, überspringt der Workflow alles.

## Suchmaschinen

Jede Seite trägt `noindex, noarchive`, damit die Anschrift nicht in Suchergebnissen auftaucht. Google, Bing und andere
seriöse Suchmaschinen halten sich daran, fremde Sammelprogramme müssen es nicht.

## Texte ändern

Die Texte liegen in `content/de` und `content/en`. Ändert sich die Datenschutzerklärung, auch `POLICY_DATE` in `build.py`
anpassen. Kommen Game Center, Werbung oder Statistiken in die App, muss sie vorher überarbeitet werden.

Zieht die Seite um, muss `AppLinks.website` in der App angepasst werden.
