# G-Code anpassen

Der Slicer kennt drei G-Code-Dialekte. Welcher genutzt wird, legt das Druckerprofil fest.

| Dialekt | Drucker | Pressure Advance wird gesetzt mit |
|---|---|---|
| Klipper | Sovol SV08 | `SET_PRESSURE_ADVANCE ADVANCE=…` |
| Bambu | Bambu Lab A1, P2S, H2C | `M900 K… L1000 M10` |
| Marlin | Andere 180 / 220 / 256 / 300 | `M900 K…` |

**Prüfe Start- und End-Code vor dem ersten Druck.** Sie sind vereinfacht und nicht an jedem Gerät getestet.

## Start- und End-Code ändern

In der Seitenleiste unter **Drucker & Filament → Start- und End-G-Code**. Änderungen werden **pro Drucker**
in diesem Browser gespeichert und beim nächsten Slicen benutzt.

Platzhalter, die beim Slicen ersetzt werden:

| Platzhalter | Wird ersetzt durch |
|---|---|
| `{bett}` | Betttemperatur |
| `{duese}` | Düsentemperatur der ersten Schicht |

Um zum ursprünglichen Code zurückzukehren, lösche den Text im Feld und kopiere den passenden Code unten wieder hinein.

## Mitgelieferter Code

### Sovol SV08 (Klipper)

```gcode
M140 S{bett}
START_PRINT EXTRUDER_TEMP={duese} BED_TEMP={bett}
G90
M83
M140 S{bett}
M104 S{duese}
M190 S{bett}
M109 S{duese}
G1 Z2 F600
G1 X20 Y5 F9000
G1 Z0.3 F600
G1 X120 Y5 E12 F1200      ; Reinigungslinie vorne
G1 X125 F9000
G92 E0
```

Ende: `END_PRINT`

`START_PRINT` und `END_PRINT` sind Makros der Sovol-Firmware. Sie heizen, referenzieren und vermessen das Bett.
Die Zeilen danach warten zur Sicherheit noch einmal auf die Temperaturen und drucken eine Reinigungslinie.
Hast du in deiner `printer.cfg` andere Makronamen, passe die Zeile an.

### Bambu Lab und andere Drucker (Marlin-Stil)

```gcode
M140 S{bett}              ; Bett heizen
M104 S{duese}             ; Düse heizen
G28                       ; Referenzfahrt
M190 S{bett}              ; warten aufs Bett
M109 S{duese}             ; warten auf die Düse
G90
M83                       ; relative Extrusion
G1 Z2 F600
G1 X20 Y5 F6000
G1 Z0.3 F600
G1 X120 Y5 E12 F1200      ; Reinigungslinie vorne
G1 X125 F6000
G92 E0
```

Ende:

```gcode
G1 E-2 F1800              ; Rückzug
G28 X                     ; Kopf zur Seite
M84                       ; Motoren aus
```

**Bambu Lab:** Das ist **nicht** der Original-Code aus Bambu Studio. Es fehlen unter anderem Düsenreinigung,
Bettvermessung und Kalibrierung. Für Bambu-Drucker ist es sicherer, den Start-Code aus Bambu Studio
(Druckereinstellungen → Maschinen-G-Code) in das Feld zu kopieren. Der Slicer schreibt einfachen G-Code ohne
Bambu-eigene Zusatzinformationen; ob ein Drucker ihn per SD-Karte oder Netzwerk annimmt, kann je nach Firmware verschieden sein.

## Häufige Anpassungen

| Situation | Was ändern |
|---|---|
| Marlin-Drucker mit Sensor zur Bettvermessung (BLTouch, CR-Touch) | Nach `G28` die Zeile `G29` einfügen oder `M420 S1`, um ein gespeichertes Netz zu laden |
| Eigenes Klipper-Makro | Start-Code durch `PRINT_START BED={bett} EXTRUDER={duese}` ersetzen, End-Code durch `PRINT_END` |
| Reinigungslinie liegt auf einer Klammer | Koordinaten `X20 Y5` bis `X120` anpassen |
| Bowden-Extruder | Rückzug unter „Temperatur, Fluss und Rückzug“ auf 4–6 mm stellen |

## Was der Slicer selbst schreibt

Vor deinem Start-Code stehen Kommentare mit Modell, Drucker, Schichthöhe und Material.
Nach dem Start-Code folgen `G90`, `M83`, `G92 E0`, `M107` und, falls eingestellt, der Pressure-Advance-Befehl.

Für jede Schicht:

- `;LAYER:n`, `;Z:…` und `;HEIGHT:…`, damit Mainsail, Fluidd oder OctoPrint die Schichten anzeigen
- `;TYPE:…` vor jedem Abschnitt (Außenwand, Innenwand, Massiv, Füllung, Stütze, Stützdach, Deckfläche, Glätten, Skirt/Brim)
- `M204 S…` für die Beschleunigung je Linienart
- Schicht 2: Düse von der Temperatur der ersten Schicht auf die normale Temperatur, Lüfter auf halbe Stärke
- Schicht 3: Lüfter auf volle Stärke
- Rückzug und Z-Hub vor Leerfahrten über 2 mm

Am Ende: Rückzug, Düse 10 mm anheben, Lüfter aus, dein End-Code, dann `M104 S0` und `M140 S0`.

Die Extrusionsmenge pro Millimeter Weg ist
`Linienbreite × Schichthöhe × Fluss ÷ (π × (Filamentdurchmesser ÷ 2)²)`.
