# Änderungen

Alle wichtigen Änderungen an diesem Projekt. Das Format folgt [Keep a Changelog](https://keepachangelog.com/de/1.1.0/),
die Versionsnummern folgen [Semantic Versioning](https://semver.org/lang/de/).

## [2.0.0] – 2026-12-27

### Neu

- Druckerprofile: Sovol SV08 (Klipper), Bambu Lab A1, P2S, H2C und allgemeine Marlin-Drucker; Bauraum, Tempo und Beschleunigung passen sich an
- Start- und End-G-Code pro Drucker direkt in der Oberfläche änderbar, mit `{bett}` und `{duese}`
- G-Code-Dialekte Marlin, Klipper und Bambu, Pressure Advance, Z-Hub, Beschleunigungen (`M204`)
- Eigene Filamente und Werte speichern (nur im Browser)
- Kalibrieren: Testdrucke für Temperatur, Volumenstrom, Pressure Advance und Fluss mit automatischer Übernahme
- 3MF-Import, auch mit mehreren Teilen und Einheiten
- Qualitätsziele „Sehr fein 0,12“ bis „Schnell 0,28“, adaptive Schichthöhe, eigene Höhe der ersten Schicht
- Naht in Ecken, hinten oder auf kürzestem Weg, schräge Naht (Test), Glätten der Oberseite
- Einzelne Geschwindigkeiten je Linienart, langsamere Überhänge, Begrenzung auf den Volumenstrom, Mindestzeit je Schicht
- Druckprüfung mit Warnungen und Hinweisen nach dem Slicen
- Neue Linienarten in der Vorschau: Deckfläche und Glätten; Schichthöhe wird angezeigt

### Geändert

- Standardwerte: 3 Wände, 6 Deck- und 5 Bodenschichten, 15 % Füllung
- Druckzeit-Schätzung berücksichtigt die Beschleunigung
- Anleitung und G-Code-Hinweise komplett neu geschrieben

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
