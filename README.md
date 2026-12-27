# Mein 3D-Slicer

**Ein 3D-Druck-Slicer, der komplett im Browser läuft.** Ohne Installation, ohne Konto, ohne Server:
Modell laden, Einstellungen wählen, slicen und G-Code für den Drucker speichern.

![Vorschau einer gesliceten Vase mit farbigen Linienarten](docs/screenshot.png)

## Schnellstart

1. `index.html` im Browser öffnen (Chrome, Edge, Firefox oder Safari).
2. Über **„Modell öffnen“** eine STL- oder OBJ-Datei laden, oder sie einfach auf die 3D-Ansicht ziehen.
3. Einstellungen prüfen und auf **„Slicen“** klicken.
4. In der Vorschau die Schichten mit dem Schieberegler durchgehen.
5. **„G-Code kopieren“** oder **„G-Code speichern“** und die Datei auf den Drucker übertragen.

Zum Ausprobieren ohne eigene Datei gibt es vier Beispielmodelle: gedrehte Vase, Kalibrierwürfel, Torus
und einen Überhang-Test für Stützen.

> **Vor dem ersten Druck:** Start- und End-G-Code sind allgemein gehalten (Marlin-Firmware,
> Druckbett ca. 220 × 220 mm). Bitte lies [G-Code anpassen](docs/GCODE.md), bevor du druckst.

## Funktionen

| Bereich | Was geht |
|---|---|
| Modelle | STL (binär und ASCII) und OBJ, per Button oder Drag & Drop |
| Platzieren | Skalieren, um 90° drehen, automatisch mittig aufs Bett legen, Warnung bei Übergröße |
| Wände | Einstellbare Zahl an Wandlinien, Außenwand langsamer für saubere Oberflächen |
| Boden und Deckel | Massive Schichten werden automatisch erkannt, auch bei Überhängen und Absätzen |
| Füllung | Gitter, Linien oder Dreiecke mit 0–100 % Dichte |
| Stützen | „Nur vom Bett“ oder „Überall“, Überhangwinkel, Dichte, Z- und XY-Abstand, Stützdach |
| Betthaftung | Skirt, Brim mit einstellbarer Breite oder keine |
| Material | Voreinstellungen für PLA, PETG, ABS und TPU, Filament 1,75 oder 2,85 mm |
| Drucker | Bettgrößen 180, 220, 256 und 300 mm |
| Vorschau | Jede Schicht einzeln, Linienarten farbig und einzeln ausblendbar |
| Statistik | Druckzeit, Filamentlänge, Gewicht, Schichtanzahl |
| G-Code | Marlin-kompatibel, relative Extrusion, Rückzug bei Leerfahrten, Reinigungslinie, langsame erste Schicht |

![Überhang-Test mit Stützen (blau) und Brim](docs/stuetzen.png)

## Bewerten

Gefällt dir der Slicer? Klicke oben rechts auf **„Bewerten“**, wähle 1 bis 5 Sterne und schreib auf Wunsch,
was gut ist und was fehlt. Die Bewertung landet als öffentliches [Issue](../../issues?q=label%3Abewertung+OR+%22Bewertung%3A%22)
in diesem Repository. Dafür brauchst du ein GitHub-Konto.

## Dokumentation

- [Anleitung und Begriffe](docs/ANLEITUNG.md): alle Einstellungen erklärt, dazu ein kleines Lexikon (Skirt, Brim, Infill, Retraction …)
- [G-Code anpassen](docs/GCODE.md): Start- und End-Code für deinen Drucker einstellen
- [Änderungen](CHANGELOG.md)
- [Rückmeldungen](CONTRIBUTING.md)

## Online nutzen mit GitHub Pages

1. Im Repository auf **Settings → Pages** gehen.
2. Unter *Build and deployment* die Quelle **Deploy from a branch** wählen, Branch `main`, Ordner `/ (root)`.
3. Nach ein bis zwei Minuten läuft der Slicer unter <https://beckerschlangen-creator.github.io/3d-slicer/>.

## Als App aufs Handy

Sobald GitHub Pages läuft, lässt sich der Slicer wie eine App auf den Startbildschirm legen:

- **Android (Chrome):** Seite öffnen, Menü **⋮** → **„Zum Startbildschirm hinzufügen“** oder **„App installieren“**.
- **iPhone (Safari):** Seite öffnen, **Teilen** □↑ → **„Zum Home-Bildschirm“**.

## Wie er funktioniert

1. **Schneiden:** Jedes Dreieck des Modells wird mit einer waagerechten Ebene pro Schicht geschnitten.
   Die Schnittlinien werden zu geschlossenen Umrissen verbunden.
2. **Wände:** Die Umrisse werden um je eine Linienbreite nach innen versetzt (Polygon-Offset).
3. **Boden und Deckel:** Flächen, über oder unter denen in den nächsten Schichten kein Modell liegt, werden massiv gefüllt.
4. **Füllung:** Parallele Linien werden mit der Innenfläche beschnitten und in sinnvoller Reihenfolge verbunden.
5. **Stützen:** Teile einer Schicht, die stärker als der Überhangwinkel über die Schicht darunter ragen,
   werden nach unten bis zum Bett (oder bis zum Modell) gestützt.
6. **G-Code:** Aus allen Pfaden entstehen Fahrbefehle mit berechneter Extrusionsmenge:
   `Länge × Linienbreite × Schichthöhe ÷ Filamentquerschnitt`.

Technik: eine einzige HTML-Datei mit [three.js](https://threejs.org) r128 für die 3D-Ansicht
und [clipper-lib](https://www.npmjs.com/package/clipper-lib) 6.4.2 für Offsets und Boolesche Operationen.
Beide werden von einem CDN geladen, der Slicer braucht also eine Internetverbindung.

## Grenzen

- Keine Baumstützen. Stützen sind einfache Linien ohne eigene Außenwand.
- Mehrere sich überschneidende Körper in einer Datei werden nicht verschmolzen. An den Überschneidungen können Löcher entstehen.
- Nur ein Modell gleichzeitig auf dem Bett.
- Die Druckzeit ist eine Schätzung ohne Beschleunigungsplanung.
- Kein Raft, keine Ironing-, Vase- oder Mehrfarben-Modi.
- Start- und End-G-Code lassen sich bisher nur im Quelltext ändern.

## Ideen für später

- [ ] Eigener Start- und End-G-Code in der Oberfläche
- [ ] Baumstützen
- [ ] Mehrere Modelle auf dem Bett
- [ ] Vase-Modus (spiralisiert)
- [ ] Profile speichern und laden
- [ ] 3MF-Import

## Lizenz und Rechte

**© 2026 beckerschlangen-creator. Alle Rechte vorbehalten.**

Der Slicer darf im Browser benutzt werden, und der damit erzeugte G-Code gehört dir.
Der Quellcode darf aber **nicht kopiert, verändert oder weitergegeben** werden, auch nicht in Teilen.
Dass der Code hier sichtbar ist, gibt dafür keine Erlaubnis. Details stehen in der [LICENSE](LICENSE).

Verwendete Bibliotheken (eigene Lizenzen, zur Laufzeit geladen): three.js (MIT), clipper-lib (Boost Software License 1.0).

**Haftungsausschluss:** Nutzung auf eigene Gefahr. Prüfe den erzeugten G-Code und beaufsichtige deinen Drucker.
Für Schäden an Drucker, Druckbett oder Modell wird keine Haftung übernommen.
