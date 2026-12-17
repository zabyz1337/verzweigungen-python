# Verzweigungen in Python – Serverüberwachung

Ein einfaches Python-Skript, das ein Überwachungstool für einen Server oder Router simuliert.

## Funktionen
- **CPU-Auslastung** (einseitige Verzweigung): Warnung bei mehr als 80 %
- **Ping-Antwortzeit** (zweiseitige Verzweigung): stabil bis 50 ms, sonst langsam/Timeout
- **Netzwerk-Traffic** (mehrseitige Verzweigung): Grüne, Gelbe oder Rote Phase

## Ausführen
python serverueberwachung.py