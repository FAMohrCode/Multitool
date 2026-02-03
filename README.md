# Multitool

- Entwickler: Felix Mohr / FAMohr
- Jahr: 2026
- Programmiersprachen: JS, Python

Ein kleines Desktop‑Tool mit Web‑UI. Es soll verschidende Dinge automatisieren und vereinfachen. es soll Helfen E-Mails tz verfassen oder einfach einen Würfel simulieren. von bis soll alles möglich sein.  
Backend in Python (PyWebView + Qt), Frontend in HTML/CSS/JS.

---
## Was es kann (aktuell)
- Startscreen mit Kategorien: Random Generators, Creativ Tools, Organization, Technology, Games
- Settings‑Seite mit:
  - Lautstärke (Range)
  - Animationen (Checkbox)
  - Dark Mode (Toggle)
  - Sprache (Select)
- Einstellungen werden als JSON gespeichert

---
## Projektstruktur
- `main.py`  
  Startet das Fenster und lädt die UI.
- `api.py`  
  Python‑API, die vom Frontend aufgerufen wird (z. B. `set_settings`, `exit`).
- `ui/`  
  Frontend (HTML, CSS, JS).
- `settings.json`  
  Gespeicherte Einstellungen.

---
## Setup & Start
```bash
# Create and load .venv 
python3 -m venv .venv
source .venv/bin/activate

# Upgrade your pip
pip install --upgrade pip

# Install webview
pip install pywebview[qt]

# Start Program
python main.py
```

## Bedienung
- Oben links: Exit
- Oben rechts: Settings
- In den Settings auf „Speichern“ klicken, damit die Werte in `settings.json` landen

## Hinweise
- Die UI lädt lokal aus `ui/index.html`.
- Änderungen am Frontend sind sofort sichtbar, sobald du das Programm neu startest.

