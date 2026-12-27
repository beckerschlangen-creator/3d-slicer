# Mein 3D-Slicer

**Ein 3D-Druck-Slicer, der komplett im Browser läuft.** Ohne Installation, ohne Konto, ohne Server:
Modell laden, Drucker und Filament wählen, slicen und G-Code speichern.

**➜ Direkt benutzen: <https://beckerschlangen-creator.github.io/3d-slicer/>**

![Vorschau einer gesliceten Vase mit farbigen Linienarten](docs/screenshot.png)

## Schnellstart

1. <https://beckerschlangen-creator.github.io/3d-slicer/> öffnen (Chrome, Edge, Firefox oder Safari, auch auf dem Handy).
2. Oben links unter **Drucker & Filament** deinen Drucker und dein Filament wählen.
3. Über **„Modell öffnen“** eine STL-, 3MF- oder OBJ-Datei laden, oder sie auf die 3D-Ansicht ziehen.
4. Ein **Ziel** für die Qualität wählen und auf **„Slicen“** klicken.
5. Die **Druckprüfung** unter dem Slicen-Knopf lesen und in der Vorschau die Schichten durchgehen.
6. **„G-Code speichern“** und die Datei auf den Drucker übertragen.

Zum Ausprobieren ohne eigene Datei gibt es vier Beispielmodelle: gedrehte Vase, Kalibrierwürfel, Torus
und einen Überhang-Test für Stützen.

> **Vor dem ersten Druck:** Die Start- und End-G-Codes sind vereinfacht und nicht an jedem Drucker getestet.
> Bei Bambu-Lab-Druckern fehlen Düsenreinigung und Bettvermessung. Bitte lies [G-Code anpassen](docs/GCODE.md).

## Funktionen

| Bereich | Was geht |
|---|---|
| Modelle | STL (binär und ASCII), 3MF (auch mit mehreren Teilen) und OBJ, per Button oder Drag & Drop |
| Drucker | Profile für Sovol SV08, Bambu Lab A1, P2S und H2C sowie allgemeine Marlin-Drucker mit 180, 220, 256 oder 300 mm |
| Filament | PLA, PETG, ABS und TPU mit Startwerten, eigene Filamente speichern |
| Kalibrieren | Eingebaute Testdrucke für Temperatur, Volumenstrom, Pressure Advance und Fluss; Ergebnisse werden je Drucker und Filament gespeichert |
| Qualität | Vier Ziele von „Sehr fein 0,12“ bis „Schnell 0,28“, adaptive Schichthöhe, eigene Höhe für die erste Schicht |
| Oberfläche | Naht in Ecken, hinten oder auf kürzestem Weg, schräge Naht (Test), Glätten der Oberseite |
| Geschwindigkeit | Getrennt für Außenwand, Innenwand, Füllung, Massiv, Deckfläche, erste Schicht und Überhänge; Beschleunigungen; Mindestzeit je Schicht |
| Automatik | Tempo wird an den Volumenstrom angepasst, Überhänge werden langsamer gedruckt, kleine Schichten gebremst |
| Wände und Füllung | Wandlinien, Boden und Deckel nach Dicke, Füllung als Gitter, Linien oder Dreiecke |
| Stützen | „Nur vom Bett“ oder „Überall“, Überhangwinkel, Dichte, Z- und XY-Abstand, Stützdach |
| Betthaftung | Skirt, Brim mit einstellbarer Breite oder keine |
| Druckprüfung | Warnt vor offenen Netzen, kleiner Standfläche, Überhängen ohne Stützen, zu dünnen Stellen und unpassender Schichthöhe |
| Vorschau | Jede Schicht einzeln mit Höhe, neun Linienarten farbig und einzeln ausblendbar |
| Statistik | Druckzeit mit Beschleunigung, Filamentlänge, Gewicht, Schichtanzahl |
| G-Code | Marlin, Klipper oder Bambu; Start- und End-Code in der Oberfläche änderbar; Rückzug, Z-Hub, Pressure Advance |

![Überhang-Test mit Stützen (blau) und Brim](docs/stuetzen.png)

## Bewerten

Gefällt dir der Slicer? Klicke oben rechts auf **„Bewerten“**, wähle 1 bis 5 Sterne und schreib auf Wunsch,
was gut ist und was fehlt. Die Bewertung landet als öffentliches [Issue](../../issues?q=%22Bewertung%3A%22)
in diesem Repository. Dafür brauchst du ein GitHub-Konto.

## Als App aufs Handy

- **Android (Chrome):** Seite öffnen, Menü **⋮** → **„App installieren“** oder **„Zum Startbildschirm hinzufügen“**.
- **iPhone (Safari):** Seite öffnen, **Teilen** □↑ → **„Zum Home-Bildschirm“**.

Der Slicer erscheint dann mit eigenem Symbol und öffnet sich im Vollbild.

## Dokumentation

- [Anleitung und Begriffe](docs/ANLEITUNG.md): alle Einstellungen, Kalibrieren Schritt für Schritt, Lexikon, häufige Probleme
- [G-Code anpassen](docs/GCODE.md): Start- und End-Code für deinen Drucker
- [Änderungen](CHANGELOG.md)
- [Rückmeldungen](CONTRIBUTING.md)

## Wo gespeichert wird

Eigene Filamente, Kalibrierwerte, geänderter Start- und End-Code und die zuletzt gewählten Einstellungen
werden **nur in deinem Browser** gespeichert (localStorage). Nichts davon wird hochgeladen.
Modelle und G-Code verlassen deinen Rechner ebenfalls nicht. Löschst du die Browserdaten, sind die Werte weg.

## Wie er funktioniert

1. **Schichten planen:** Mit adaptiver Schichthöhe werden flache Schrägen feiner geschnitten, senkrechte Wände in voller Höhe.
2. **Schneiden:** Jedes Dreieck wird mit einer waagerechten Ebene pro Schicht geschnitten, die Schnittlinien werden zu Umrissen verbunden.
3. **Wände:** Die Umrisse werden um je eine Linienbreite nach innen versetzt (Polygon-Offset).
4. **Boden und Deckel:** Flächen, über oder unter denen nicht genug Modell liegt, werden massiv gefüllt.
5. **Füllung und Stützen:** Parallele Linien werden mit der jeweiligen Fläche beschnitten und sinnvoll verbunden.
6. **G-Code:** Aus allen Pfaden entstehen Fahrbefehle. Die Extrusionsmenge ist
   `Länge × Linienbreite × Schichthöhe × Fluss ÷ Filamentquerschnitt`; das Tempo wird so begrenzt,
   dass der eingestellte Volumenstrom nicht überschritten wird.

Technik: eine einzige HTML-Datei mit [three.js](https://threejs.org) r128 für die 3D-Ansicht
und [clipper-lib](https://www.npmjs.com/package/clipper-lib) 6.4.2 für Offsets und Boolesche Operationen.
Beide werden von einem CDN geladen, der Slicer braucht also eine Internetverbindung.

## Grenzen

- Keine Baumstützen. Stützen sind einfache Linien ohne eigene Außenwand.
- Mehrere sich überschneidende Körper werden nicht verschmolzen. An den Überschneidungen können Löcher entstehen.
- Nur ein Modell gleichzeitig auf dem Bett, keine Mehrfarben- und Mehrdüsen-Drucke.
- Kein Raft und kein Vase-Modus.
- Der Bambu-Start-Code ist ein einfacher Ersatz, nicht der Original-Code aus Bambu Studio.
- Die Druckzeit ist eine Schätzung.

## Ideen für später

- [ ] Baumstützen
- [ ] Mehrere Modelle auf dem Bett
- [ ] Vase-Modus (spiralisiert)
- [ ] Profile als Datei exportieren und importieren

## Lizenz und Rechte

**© 2026 beckerschlangen-creator. Alle Rechte vorbehalten.**

Der Slicer darf im Browser benutzt werden, und der damit erzeugte G-Code gehört dir.
Der Quellcode darf aber **nicht kopiert, verändert oder weitergegeben** werden, auch nicht in Teilen.
Dass der Code hier sichtbar ist, gibt dafür keine Erlaubnis. Details stehen in der [LICENSE](LICENSE).

Verwendete Bibliotheken (eigene Lizenzen, zur Laufzeit geladen): three.js (MIT), clipper-lib (Boost Software License 1.0).

**Haftungsausschluss:** Nutzung auf eigene Gefahr. Prüfe den erzeugten G-Code und beaufsichtige deinen Drucker.
Für Schäden an Drucker, Druckbett oder Modell wird keine Haftung übernommen.
