# Kalorien

Persönlicher Kalorien- und Makro-Tracker als Web-App (PWA) fürs iPhone. Ohne Werbung, ohne Konto, ohne Server.

- Eigene Lebensmittelliste mit Werten pro 100 g/ml und Portionsgrößen, Startliste mit Richtwerten
- Tagesansicht mit Kalorienring und Makros, Woche, Gewicht, Zielrechner (Mifflin-St-Jeor)
- Daten liegen nur lokal auf dem Gerät (localStorage), Backup als JSON-Datei
- Offline-fähig über Service Worker

## Installation (iPhone)
Seite in Safari öffnen → Teilen → „Zum Home-Bildschirm“.

## Dateien
- `index.html` – komplette App
- `sw.js` – Offline-Cache (Netz zuerst, dann Cache)
- `manifest.webmanifest`, `icon-*.png`, `apple-touch-icon.png` – App-Icon und Metadaten
