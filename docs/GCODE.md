# G-Code anpassen

Der Slicer erzeugt G-Code für die **Marlin-Firmware**. Klipper versteht ihn in der Regel ebenfalls.
Start- und End-Code sind bewusst allgemein gehalten. **Prüfe sie vor dem ersten Druck für deinen Drucker.**

## Was der Start-Code macht

```gcode
M140 S60        ; Bett auf 60 °C heizen (nicht warten)
M104 S210       ; Düse auf 210 °C heizen (nicht warten)
G28             ; alle Achsen referenzieren (Home)
M190 S60        ; warten, bis das Bett warm ist
M109 S210       ; warten, bis die Düse warm ist
G90             ; absolute Koordinaten für X, Y, Z
M83             ; relative Extrusion (jeder E-Wert ist die Menge für diese Bewegung)
G92 E0          ; Extruder-Position auf 0 setzen
M107            ; Bauteillüfter aus
G1 Z2 F3000     ; Düse anheben
G1 X5 Y20 Z0.3 F5000          ; zum Start der Reinigungslinie fahren
G1 X5 Y120 E10 F1500          ; erste Reinigungslinie
G1 X5.4 Y120 F5000
G1 X5.4 Y20 E10 F1500         ; zweite Reinigungslinie
G1 E-0.8 F2400                ; Rückzug
```

Die Temperaturen kommen aus den Einstellungen in der Seitenleiste.

## Was der End-Code macht

```gcode
G1 E-0.8 F2400  ; Rückzug
G0 Z… F600      ; Düse 10 mm über das Modell heben (höchstens bis zur Bauraumhöhe)
G0 X0 Y210 F6000 ; Bett nach vorne fahren, damit das Modell erreichbar ist
M104 S0         ; Düse aus
M140 S0         ; Bett aus
M107            ; Lüfter aus
M84             ; Motoren aus
```

## Häufige Anpassungen

| Situation | Was ändern |
|---|---|
| Drucker mit automatischem Bettabgleich (BLTouch, CR-Touch) | Nach `G28` die Zeile `G29` einfügen, oder `M420 S1`, um ein gespeichertes Netz zu laden |
| Klipper mit eigenem Makro | Den ganzen Start-Code durch `PRINT_START BED=60 EXTRUDER=210` ersetzen, den End-Code durch `PRINT_END` |
| Reinigungslinie liegt außerhalb des Betts oder auf einer Klammer | Koordinaten `X5 Y20` bis `Y120` an dein Bett anpassen |
| Bowden-Extruder | Rückzug in der Seitenleiste auf 4–6 mm stellen |
| Drucker hat Ursprung in der Bettmitte (z. B. Delta) | Der Slicer setzt das Modell in die Bettmitte bei X = Breite/2. Für Deltas ist eine Anpassung im Quelltext nötig |

## Wo im Quelltext

Start- und End-Code stehen in `index.html` in der Funktion `makeGcode`.
Suche nach `M140 S` für den Start und nach `'; Ende'` für das Ende.
Jeder Eintrag in Anführungszeichen ist eine Zeile G-Code.

Beispiel: automatischen Bettabgleich nach dem Referenzieren einfügen.

```js
// vorher
'G28','M190 S'+c.tb,
// nachher
'G28','G29','M190 S'+c.tb,
```

## Aufbau des restlichen G-Codes

- Jede Schicht beginnt mit `;LAYER:n` und einem Z-Befehl.
- Jeder Abschnitt hat einen Kommentar `;TYPE:…` (Außenwand, Innenwand, Massiv, Füllung, Stütze, Stützdach, Skirt/Brim).
  Programme wie OctoPrint oder Mainsail zeigen die Schichten daran an.
- Ab der zweiten Schicht wird der Bauteillüfter mit `M106` eingeschaltet.
- Leerfahrten über 2 mm lösen einen Rückzug aus.
- Die erste Schicht wird mit höchstens 20 mm/s gedruckt.

Die Extrusionsmenge pro Millimeter Weg ist
`Linienbreite × Schichthöhe ÷ (π × (Filamentdurchmesser ÷ 2)²)`.
Bei 0,42 mm Linienbreite, 0,2 mm Schichthöhe und 1,75 mm Filament sind das etwa 0,035 mm Filament pro Millimeter.
