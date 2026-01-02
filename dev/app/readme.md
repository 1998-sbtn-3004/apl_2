# Parkplatzerkennung

## Überblick Architektur

- Folgt klassischer Client-Server-Architektur
  - Backend: Python (Flask), OpenCV, PyTorch (Ultralytics YOLO/RTDETR), FFmpeg.
  - Frontend: Vanilla JS, CSS (Custom Properties), HTML5.
  - Kommunikation:
    - Video: MJPEG-Stream über HTTP (`multipart/x-mixed-replace`).
    - Daten: REST-API (`GET /api/stats`) mit Polling.

## Backend

### Einstieg + Konfig.

- App wird über `create_app` (Factory-Methode) in `app.py` initialisiert
- Konfiguration (Kamera-URL) über `config.py`
- Routen in Blueprints organisiert (`controller/...`)

### Detection Service

- `detection_service.py`
- Steuert die komplette Video-Pipeline (Kernmodul)
- Video-Input:
  - FFmpeg-Subprozess liest Raw-Bytes aus Pipe (`pipe:1`)
  - Robuster als OpenCV `VideoCapture` bei Streams
- KI-Inferenz:
  - Modell: aktuell RTDETR (rt_det_l.pt), Fallback auf YOLOv8n
  - Optimierung: Nur jeden 5. Frame oder alle 3 Sek. aktiv
- Rendering & Output:
  - Zeichnen von Overlays mittels OpenCV
  - Ausgabe als JPEG-Byte-Stream via Generator

### Model

- `parking_model.py`
- Zentraler Speicher: Klasse `ParkingData` hält globalen Status (`occupied`, `free`, `total`).
- Problem: Gleichzeitiger Zugriff durch Video-Loop (Producer) und Webserver (Consumer).
- Lösung: Zugriff mittels `threading.Lock` geschützt (`with self._lock:`).
- Effekt: Verhindert Race Conditions und Inkonsistenzen beim Lese-/Schreibzugriff.

## Frontend

### Video Stream

- Einbindung: Simpel über `<img>`-Tag (`src` verweist auf Route).
- Technik: Route `/video_feed` liefert Multipart-Response.
- Verhalten: Browser interpretiert dies automatisch als Endlos-Videostrom.

### Daten Aktualisierung

- `main.js`
- Polling: Metadaten werden getrennt vom Video geladen.
- Intervall: `setInterval` (1000ms) fragt Endpunkt `/api/stats` ab.
- DOM-Update: JSON-Antwort aktualisiert UI-Elemente via innerText.
- Feedback: Visueller "Heartbeat" signalisiert aktive Backend-Verbindung.

### Styling

- `style.css`
- Stack: Natives CSS ohne Frameworks.
- Theming: Nutzung von :root-Variablen für konsistentes Dark-Theme.
- Layout: Flexbox und CSS Grid (z.B. für KPI-Chips) sorgen für Responsivität.

## Summary

- Kern-Architektur: Das System basiert auf einem Flask-Backend, das Video-Verarbeitung und Webserver vereint.
- Video-Pipeline: Ein Detection-Service liest den Stream via FFmpeg-Pipe und führt eine performante KI-Erkennung (RTDETR/YOLO) nur auf jedem 5. Frame aus.
- Daten-Sicherheit: Zählerstände werden in einem Thread-safe Model (Lock) gespeichert, um Konflikte zwischen dem Schreibprozess (KI) und dem Leseprozess (API) zu verhindern.
- Frontend-Logik: Die UI zeigt den Live-Stream als MJPEG an, während ein JS-Polling-Skript die Statusdaten (frei/belegt) asynchron im Sekundentakt nachlädt.
