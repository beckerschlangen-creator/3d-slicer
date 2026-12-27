# Mitmachen

Schön, dass du helfen willst. Jeder Beitrag zählt: Fehlermeldungen, Ideen, Übersetzungen, Code.

## Fehler melden

Öffne ein [Issue](../../issues/new/choose) mit der Vorlage **Fehlerbericht**. Hilfreich sind:

- Was du gemacht hast und was passiert ist
- Browser und Betriebssystem
- Die verwendeten Einstellungen
- Wenn möglich die STL-Datei (nur wenn du sie teilen darfst) und ein Screenshot der Vorschau

## Ideen vorschlagen

Öffne ein Issue mit der Vorlage **Funktionswunsch**. Schau vorher in die Liste „Ideen für später“ in der README.

## Code beitragen

Der ganze Slicer steckt in `index.html`. Es gibt keinen Build-Schritt.

1. Repository forken und einen Branch anlegen, zum Beispiel `feature/vase-modus`.
2. `index.html` im Browser öffnen und ändern. Nach jeder Änderung die Seite neu laden.
3. Mit allen vier Beispielmodellen testen, mit und ohne Stützen und Brim.
4. Einen Pull Request mit einer kurzen Beschreibung und, wenn sichtbar, einem Screenshot öffnen.

### Aufbau von `index.html`

| Abschnitt im Skript | Inhalt |
|---|---|
| Szene | three.js-Ansicht, Druckbett, Kamera |
| Modelle | STL- und OBJ-Import, Beispielmodelle, Platzieren |
| Clipper-Helfer | Offset, Vereinigung, Differenz, Schnittmenge |
| Slicen | Schichtschnitt, Wände, Füllung, Stützen, Brim |
| G-Code | `makeGcode` mit Start- und End-Code |
| Vorschau | Linien pro Schicht und Typ |
| Bedienung | Ereignisse der Seitenleiste |

### Stil

- Einfaches JavaScript ohne Build-Werkzeuge
- Oberfläche und Kommentare auf Deutsch
- Neue Bibliotheken nur, wenn sie echte Arbeit abnehmen, und mit fester Versionsnummer vom CDN

## Verhalten

Sei freundlich und respektvoll. Kritik bitte sachlich und an der Sache, nie an der Person.
