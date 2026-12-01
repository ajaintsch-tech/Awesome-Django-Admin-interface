# DB InfraGO – Trassen- & Kabelnetz-Planer (Preview)

Lauffähige Preview-App für die Planung von Kabeltrassen, Schächten, Muffen und Muffenschränken.
Reines Frontend in einer Datei (`index.html`), ausgeliefert von einem kleinen Python-Server ohne Abhängigkeiten.

## Starten

Voraussetzung: Python 3.8 oder neuer. Keine Installation, kein Internet nötig.

```bash
python3 trassenplaner/server.py                  # http://127.0.0.1:8000/
python3 trassenplaner/server.py --port 9000      # anderer Port (oder Umgebungsvariable PORT)
python3 trassenplaner/server.py --open           # Browser automatisch öffnen
python3 trassenplaner/server.py --host 0.0.0.0   # im LAN erreichbar, z. B. zum Testen auf Handy oder Tablet
```

Windows (PowerShell 5):

```powershell
py trassenplaner\server.py --open
```

Beenden mit `Strg+C`.

## Responsives Layout

| Gerät | Breite | Navigation | Objekt-Inspektor | Tabellen |
|---|---|---|---|---|
| Handy | unter 600 px | Tab-Leiste unten | Bottom-Sheet (halb oder voll) | Kartenliste |
| Tablet | 600–1023 px | Icon-Leiste links, per Menü-Knopf ausklappbar | Panel von rechts | Tabelle, wichtige Spalten |
| Laptop / Desktop | ab 1024 px | feste Seitenleiste mit Beschriftung | dauerhaft rechts | Tabelle, alle Spalten |

Weitere Eigenschaften: Touch-Ziele mindestens 44 px, Karte mit Ziehen, Pinch- und Mausrad-Zoom, helles und dunkles Farbschema (folgt dem System, Umschalter oben rechts), Safe-Area-Abstände für Geräte mit Notch.

## Inhalte

- **Gleis- & Trassenplaner** – Kartenansicht mit Trassen, Schächten, Muffen und Muffenschrank; Antippen öffnet den Inspektor.
- **Kabelkatalog** (Fachdaten) – Kabel mit Gewerk, Kabeltyp, Verlauf und Freigabestatus.
- **Nachschlagewerte** (Lookups) – Gewerk, Objekttyp, Bauart, Kabeltyp, Freigabe- und Baustatus mit Beispieldaten. ADMIN kann Einträge anlegen (mit Prüfung auf Pflichtfelder und doppelte Codes); Einträge werden deaktiviert statt gelöscht.
- **Baufortschritt** – Fortschrittsbalken und Quittierung je Objekt (ADMIN, BAULEITER).
- **PlanPro / GIS-Export** – Platzhalter für PlanPro-XML und GeoJSON.

Stammdaten (`OBJ`), Fachdaten (`KABEL`) und Nachschlagetabellen (`LOOKUPS`) stehen als Demo-Daten im Skript von `index.html`. Änderungen werden nicht gespeichert.

Rollen lassen sich oben rechts umschalten (ADMIN, PLANER, BAULEITER, VIEWER); Menü und Aktionen passen sich an.

## Dateien

- `index.html` – die App (HTML, CSS, JavaScript in einer Datei)
- `server.py` – lokaler Server (nur Standardbibliothek)
- `vendor/lucide.min.js` – Icon-Bibliothek Lucide 0.460.0, lokal mitgeliefert (ISC-Lizenz, siehe `vendor/LICENSE-lucide.txt`)
- `screenshots/` – Ansichten in den drei Viewports

## Screenshots

| Handy (390 px) | Tablet (820 px) | Laptop (1440 px) |
|---|---|---|
| ![Handy](screenshots/handy-planer.png) | ![Tablet](screenshots/tablet-planer.png) | ![Laptop](screenshots/laptop-planer.png) |
| ![Handy Lookups](screenshots/handy-lookups.png) | ![Tablet Lookups](screenshots/tablet-lookups.png) | ![Laptop Lookups](screenshots/laptop-lookups.png) |
