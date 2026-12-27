# Änderungen

Alle wichtigen Änderungen an diesem Projekt. Das Format folgt [Keep a Changelog](https://keepachangelog.com/de/1.1.0/),
die Versionsnummern folgen [Semantic Versioning](https://semver.org/lang/de/).

## [1.2.0] – 2026-12-27

### Geändert

- Lizenz: statt MIT jetzt „Alle Rechte vorbehalten“. Kopieren, Verändern und Weitergeben des Codes ist nicht erlaubt.
- Keine Pull Requests mehr, Rückmeldungen über Issues

## [1.1.0] – 2026-12-27

### Neu

- Knopf „Bewerten“: 1 bis 5 Sterne und Kommentar, gespeichert als GitHub-Issue
- Issue-Vorlage „Bewertung“

## [1.0.0] – 2026-12-27

Erste veröffentlichte Version.

### Neu

- Slicer läuft komplett im Browser, als eine einzige HTML-Datei
- Import von STL (binär und ASCII) und OBJ, per Button oder Drag & Drop
- Vier Beispielmodelle: gedrehte Vase, Kalibrierwürfel, Torus, Überhang-Test
- Skalieren, Drehen in 90°-Schritten, automatisches Platzieren auf dem Bett, Warnung bei Übergröße
- Wände, automatisch erkannte Boden- und Deckschichten, Füllung als Gitter, Linien oder Dreiecke
- Stützstrukturen „Nur vom Bett“ oder „Überall“ mit Überhangwinkel, Dichte, Z- und XY-Abstand und Stützdach
- Betthaftung als Skirt oder Brim
- Materialvorgaben für PLA, PETG, ABS und TPU
- Bettgrößen 180, 220, 256 und 300 mm
- Schichtvorschau mit farbigen, einzeln ausblendbaren Linienarten
- Schätzung von Druckzeit, Filamentlänge und Gewicht
- Marlin-kompatibler G-Code mit relativer Extrusion, Rückzug, Reinigungslinie und langsamer erster Schicht
- G-Code kopieren oder speichern
