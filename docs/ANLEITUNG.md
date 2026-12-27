# Anleitung

Diese Anleitung erklärt jeden Bereich der Seitenleiste und die wichtigsten Begriffe aus dem 3D-Druck.

## Inhalt

- [Modell laden und platzieren](#modell-laden-und-platzieren)
- [Qualität](#qualität)
- [Wände und Füllung](#wände-und-füllung)
- [Haftung](#haftung)
- [Stützen](#stützen)
- [Material](#material)
- [Drucker](#drucker)
- [Vorschau lesen](#vorschau-lesen)
- [G-Code speichern und drucken](#g-code-speichern-und-drucken)
- [Begriffe von A bis Z](#begriffe-von-a-bis-z)
- [Häufige Probleme](#häufige-probleme)

## Modell laden und platzieren

- **Modell öffnen:** lädt eine `.stl`- oder `.obj`-Datei. Du kannst die Datei auch auf die 3D-Ansicht ziehen.
- **Beispiel laden:** vier eingebaute Modelle zum Ausprobieren.
- **Skalierung (%):** 100 % ist die Originalgröße. Viele STL-Dateien sind in Millimetern angelegt.
  Wirkt dein Modell winzig, wurde es vermutlich in Zentimetern oder Zoll exportiert:
  dann 1000 % beziehungsweise 2540 % versuchen.
- **Drehen X/Y/Z 90°:** dreht das Modell um die jeweilige Achse. Lege es möglichst mit einer großen,
  flachen Seite nach unten. Das spart Stützen und hält besser.
- **Zurücksetzen:** hebt Drehung und Skalierung auf.

Das Modell wird automatisch in die Bettmitte gesetzt und auf das Bett gelegt.
Passt es nicht, erscheint eine rote Warnung.

**Bedienung der 3D-Ansicht:** Mit gedrückter linker Maustaste drehen, mit dem Mausrad zoomen,
mit gedrückter rechter Maustaste verschieben. Auf dem Handy: ein Finger dreht, zwei Finger zoomen.

## Qualität

| Einstellung | Standard | Bedeutung |
|---|---|---|
| Profil | Standard 0,20 | Setzt die Schichthöhe: Fein 0,12 mm, Standard 0,20 mm, Schnell 0,28 mm |
| Schichthöhe | 0,2 mm | Dicke jeder Schicht. Kleiner heißt feinere Oberfläche, aber längere Druckzeit. Faustregel: höchstens 75 % des Düsendurchmessers |
| Linienbreite | 0,42 mm | Breite einer gedruckten Linie. Meist etwa Düsendurchmesser plus 5 % (0,4-mm-Düse → 0,42 mm) |
| Geschwindigkeit | 60 mm/s | Grundgeschwindigkeit. Die Außenwand läuft mit halber Geschwindigkeit, die Füllung etwas schneller, die erste Schicht mit höchstens 20 mm/s |

## Wände und Füllung

| Einstellung | Standard | Bedeutung |
|---|---|---|
| Wandlinien | 2 | Anzahl der Umrisslinien. 2 reicht für Deko, 3–4 für belastete Teile |
| Deckschichten | 4 | Massive Schichten oben. Bei 0,2 mm sind 4 Schichten 0,8 mm Deckel |
| Bodenschichten | 4 | Massive Schichten unten |
| Fülldichte | 20 % | Wie viel vom Inneren gefüllt wird. 10–20 % für Deko, 30–50 % für Funktionsteile |
| Füllmuster | Gitter | **Gitter:** zwei Richtungen pro Schicht, stabil und schnell. **Linien:** wechselnde Richtung, am schnellsten. **Dreiecke:** drei Richtungen, gleichmäßig fest in alle Richtungen |

## Haftung

| Einstellung | Bedeutung |
|---|---|
| Skirt | Eine oder mehrere Linien mit 3 mm Abstand ums Modell. Spült die Düse vor und zeigt, ob das Bett richtig eingestellt ist. Hält das Modell **nicht** fest |
| Brim | Eine Krempe, die in der ersten Schicht direkt am Modell anliegt und es am Bett festhält. Hilft gegen Ablösen und Warping. Wird nach dem Druck abgebrochen |
| Keine | Kein zusätzlicher Rand |

**Wann ein Brim sinnvoll ist:** bei ABS, PETG und ASA, bei hohen, schmalen Teilen, bei kleiner
Standfläche und bei spitzen Ecken. Bei PLA mit großer Standfläche reicht meist der Skirt.
Eine Brim-Breite von 5–10 mm passt für die meisten Fälle.

## Stützen

Ein 3D-Drucker kann nicht in die Luft drucken. Ragt ein Teil zu weit über die Schicht darunter hinaus,
braucht es eine Stütze, die nach dem Druck entfernt wird.

| Einstellung | Standard | Bedeutung |
|---|---|---|
| Stützstruktur | Nur vom Bett | **Aus:** keine Stützen. **Nur vom Bett:** Stützen stehen nur auf dem Druckbett, nie auf dem Modell; das schont die Oberfläche. **Überall:** Stützen dürfen auch auf dem Modell stehen, etwa im Inneren eines Rings |
| Überhangwinkel | 50° | Gemessen von der Senkrechten. Flächen, die flacher als dieser Winkel überhängen, werden gestützt. Kleinerer Wert = mehr Stützen |
| Stützdichte | 15 % | Abstand der Stützlinien. Mehr Dichte trägt besser, lässt sich aber schwerer entfernen |
| Z-Abstand | 0,2 mm | Luft zwischen Stütze und Modellunterseite. Größer = leichter abzulösen, aber rauere Unterseite |
| XY-Abstand | 0,7 mm | Seitlicher Abstand zwischen Stütze und Modellwand |
| Stützdach | Ja | Die obersten zwei Stützschichten werden dicht und quer gedruckt, damit die Unterseite des Überhangs glatter wird |

**Tipp:** Bis etwa 45° druckt fast jeder Drucker ohne Stützen. Brücken, also waagerechte Strecken
zwischen zwei Pfeilern, schafft ein gut eingestellter Drucker oft bis 20–30 mm ohne Stütze.

## Material

| Material | Düse | Bett | Lüfter | Hinweis |
|---|---|---|---|---|
| PLA | 210 °C | 60 °C | 100 % | Einfach zu drucken, gut für den Einstieg |
| PETG | 240 °C | 80 °C | 40 % | Zäh und wetterfester, neigt zu Fäden |
| ABS | 245 °C | 100 °C | 0 % | Hitzebeständig, braucht geschlossenen Bauraum, Brim empfohlen |
| TPU | 225 °C | 50 °C | 60 % | Flexibel, langsam drucken (20–30 mm/s), Rückzug klein halten |

Die Werte werden beim Wechsel des Materials eingetragen und lassen sich danach frei ändern.
Richte dich im Zweifel nach den Angaben auf der Filamentrolle.

- **Rückzug (mm):** Wie weit das Filament vor einer Leerfahrt zurückgezogen wird, damit keine Fäden entstehen.
  Für Direktextruder 0,5–1 mm, für Bowden-Extruder 4–6 mm.
- **Filament-Ø:** fast immer 1,75 mm. 2,85 mm nur bei älteren oder bestimmten Druckern.

## Drucker

Wähle die Größe deines Druckbetts. Der Bauraum wird in der 3D-Ansicht als Rahmen angezeigt.
Typische Größen: 220 × 220 mm für viele Einsteigerdrucker, 256 × 256 mm für einige CoreXY-Drucker.

## Vorschau lesen

Nach dem Slicen wechselt die Ansicht automatisch in die **Vorschau**.

- Mit dem **Schieberegler** oder den Pfeiltasten **↑ ↓** gehst du Schicht für Schicht durch.
  Die aktuelle Schicht ist hell, die darunter etwas dunkler.
- Mit den Farbschaltern blendest du Linienarten ein und aus:

| Farbe | Linienart |
|---|---|
| Hellgrau | Skirt/Brim |
| Orange | Außenwand |
| Gelb | Innenwand |
| Rot | Massiv (Boden und Deckel) |
| Türkis | Füllung |
| Blau | Stütze |
| Hellblau | Stützdach |

Oben rechts stehen die geschätzte **Druckzeit**, die **Filamentlänge**, das **Gewicht** und die **Schichtanzahl**.

## G-Code speichern und drucken

1. **G-Code speichern** lädt eine `.gcode`-Datei herunter, **G-Code kopieren** legt den Text in die Zwischenablage.
2. Die Datei auf eine SD-Karte oder einen USB-Stick kopieren oder über OctoPrint, Klipper oder Mainsail hochladen.
3. Beim ersten Druck den Drucker beobachten, vor allem die erste Schicht.

## Begriffe von A bis Z

- **Bowden-Extruder:** Der Motor sitzt am Rahmen und schiebt das Filament durch einen Schlauch zur Düse. Braucht mehr Rückzug.
- **Brim:** Krempe am Modellfuß für bessere Haftung. Siehe [Haftung](#haftung).
- **Brücke:** waagerechte Strecke zwischen zwei Stützpunkten, die ohne Stütze in die Luft gedruckt wird.
- **Direktextruder:** Der Motor sitzt direkt über der Düse. Braucht wenig Rückzug.
- **Extrusion (E):** die Menge Filament, die der Drucker fördert. Im G-Code der Wert hinter `E`.
- **Füllung (Infill):** die Innenstruktur eines Modells. Spart Material, gibt Stabilität.
- **G-Code:** die Befehlssprache des Druckers, etwa `G1 X10 Y20 E0.5` = „fahre nach X10 Y20 und fördere dabei 0,5 mm Filament“.
- **Linienbreite:** Breite einer gedruckten Linie.
- **Marlin:** weit verbreitete Drucker-Firmware. Klipper versteht denselben G-Code.
- **Perimeter:** anderes Wort für Wandlinie.
- **Rückzug (Retraction):** Filament wird vor einer Leerfahrt kurz zurückgezogen, damit es nicht nachtropft.
- **Schichthöhe:** Dicke einer Schicht.
- **Skirt:** Linie mit Abstand ums Modell zum Vorspülen. Siehe [Haftung](#haftung).
- **Slicer:** Programm, das ein 3D-Modell in Schichten zerlegt und daraus G-Code macht.
- **STL:** häufigstes Dateiformat für 3D-Druck. Beschreibt die Oberfläche als Dreiecke.
- **Stütze (Support):** Hilfsstruktur unter Überhängen, die nach dem Druck entfernt wird.
- **Überhang:** Teil des Modells, der über die Schicht darunter hinausragt.
- **Warping:** Ecken lösen sich beim Abkühlen vom Bett und biegen sich hoch.
- **Z-Abstand:** Luftspalt zwischen Stütze und Modell.

## Häufige Probleme

**Das Modell ist winzig oder riesig.**
Die Datei wurde in einer anderen Einheit exportiert. Skalierung anpassen (siehe oben).

**Nach dem Slicen fehlen Teile des Modells oder es gibt Löcher.**
Die Datei ist vermutlich nicht geschlossen („nicht wasserdicht“) oder besteht aus mehreren
sich überschneidenden Körpern. Repariere sie vorher, zum Beispiel mit Meshmixer, PrusaSlicer
(„Mit Netfabb reparieren“) oder Blender (3D-Print-Toolbox).

**Das Slicen dauert sehr lange.**
Sehr feine Modelle mit Hunderttausenden Dreiecken brauchen länger. Größere Schichthöhe wählen
oder das Modell vorher vereinfachen.

**Der Druck löst sich vom Bett.**
Brim einschalten, Bett reinigen (Isopropanol), Betttemperatur prüfen und die erste Schicht nachjustieren.

**Es entstehen Fäden zwischen den Teilen.**
Rückzug erhöhen oder Düsentemperatur um 5–10 °C senken.

**Die Druckzeit stimmt nicht genau.**
Die Zeit ist eine Schätzung ohne Beschleunigungen. Der echte Druck dauert je nach Drucker etwas länger oder kürzer.
