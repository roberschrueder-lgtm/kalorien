# Kalorien

Persönlicher Kalorien- und Makro-Tracker als Web-App (PWA) fürs iPhone. Ohne Werbung, ohne Konto, ohne Server.

- Eigene Lebensmittelliste mit Werten pro 100 g/ml und Portionsgrößen, Startliste mit Richtwerten
- Tagesansicht mit Kalorienring und Makros, Woche, Gewicht, Zielrechner (Mifflin-St-Jeor)
- Daten liegen nur lokal auf dem Gerät (localStorage), Backup als JSON-Datei
- Offline-fähig über Service Worker
- Suche in drei Quellen: eigene Liste, Lebensmittel-Datenbank (193 Grundnahrungsmittel, lokal) und Markenprodukte über Open Food Facts (online)

## Sync zwischen Geräten
Optional über ein **privates** GitHub-Repository (Datei `kalorien.json`), angesprochen direkt aus dem Browser über die GitHub-API mit einem Fine-grained Token (nur dieses Repository, Contents: Read and write). Zusammenführung pro Eintrag/Lebensmittel nach ID, neuere Änderung gewinnt, Löschungen als Grabsteine (90 Tage). Ein öffentliches Repository wird abgelehnt.

## Datenquellen
- `lebensmittel.json`: erzeugt mit `tools/build-lebensmittel.py` aus USDA FoodData Central, SR Legacy (gemeinfrei). Kohlenhydrate ohne Ballaststoffe (deutsche Kennzeichnung), Salz = Natrium × 2,5. Bei Brot und Backwaren ist die US-Anreicherung (Folsäure, Eisen, Calcium) auf deutsches Niveau zurückgesetzt.
- Markenprodukte: Open Food Facts (ODbL), abgefragt über search.openfoodfacts.org. Werte stammen von Nutzern der Datenbank und können Fehler enthalten.

## Installation (iPhone)
Seite in Safari öffnen → Teilen → „Zum Home-Bildschirm“.

## Dateien
- `index.html` – komplette App
- `sw.js` – Offline-Cache (Netz zuerst, dann Cache)
- `manifest.webmanifest`, `icon-*.png`, `apple-touch-icon.png` – App-Icon und Metadaten
