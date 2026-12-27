# Anleitung

Diese Anleitung erklärt jeden Bereich der Seitenleiste, das Kalibrieren und die wichtigsten Begriffe aus dem 3D-Druck.
Die Seitenleiste ist von oben nach unten so angeordnet, wie du sie meistens brauchst.

## Inhalt

- [Drucker und Filament](#drucker-und-filament)
- [Modell laden und platzieren](#modell-laden-und-platzieren)
- [Qualität](#qualität)
- [Geschwindigkeit und Kühlung](#geschwindigkeit-und-kühlung)
- [Wände und Füllung](#wände-und-füllung)
- [Haftung](#haftung)
- [Stützen](#stützen)
- [Kalibrieren](#kalibrieren)
- [Slicen und Druckprüfung](#slicen-und-druckprüfung)
- [Vorschau lesen](#vorschau-lesen)
- [G-Code speichern und drucken](#g-code-speichern-und-drucken)
- [Begriffe von A bis Z](#begriffe-von-a-bis-z)
- [Häufige Probleme](#häufige-probleme)

## Drucker und Filament

**Drucker:** Wähle dein Gerät. Das Profil legt Bauraum, G-Code-Dialekt, Leerfahrt-Tempo,
höchste Beschleunigung und den höchsten Volumenstrom fest.

| Drucker | Bauraum (mm) | G-Code |
|---|---|---|
| Sovol SV08 | 350 × 350 × 345 | Klipper (`START_PRINT`, `END_PRINT`) |
| Bambu Lab A1 | 256 × 256 × 256 | Bambu (einfacher Ersatz-Start-Code) |
| Bambu Lab P2S | 256 × 256 × 256 | Bambu (einfacher Ersatz-Start-Code) |
| Bambu Lab H2C | 305 × 320 × 325 | Bambu (einfacher Ersatz-Start-Code) |
| Andere 180 / 220 / 256 / 300 | wie angegeben | Marlin |

**Filament:** PLA, PETG, ABS, TPU oder ein selbst gespeichertes Filament. Beim Wechsel werden Startwerte
eingetragen. Hast du für diese Kombination aus Drucker und Filament schon kalibriert, werden deine Werte geladen.
Darunter steht, ob gerade Startwerte oder eigene Werte gelten.

| Material | Düse | 1. Schicht | Bett | Lüfter | Volumenstrom | Hinweis |
|---|---|---|---|---|---|---|
| PLA | 215 °C | 220 °C | 60 °C | 100 % | 15 mm³/s | Einfach zu drucken |
| PETG | 240 °C | 245 °C | 75 °C | 40 % | 10 mm³/s | Zäh, neigt zu Fäden |
| ABS | 250 °C | 255 °C | 100 °C | 15 % | 13 mm³/s | Geschlossener Bauraum und Brim empfohlen |
| TPU | 225 °C | 230 °C | 45 °C | 60 % | 3 mm³/s | Flexibel, sehr langsam |

Der Volumenstrom wird außerdem auf das begrenzt, was der gewählte Drucker schafft.

### Temperatur, Fluss und Rückzug

| Einstellung | Bedeutung |
|---|---|
| Düse / Düse 1. Schicht | Temperatur beim Drucken; die erste Schicht meist 5 °C heißer für bessere Haftung |
| Bett | Temperatur des Druckbetts |
| Lüfter | Bauteillüfter in Prozent. Er startet ab der zweiten Schicht mit halber und ab der dritten mit voller Stärke |
| Fluss | Feinkorrektur der Filamentmenge. Wird mit dem Fluss-Test bestimmt |
| Pressure Advance | Gleicht den Druck in der Düse beim Beschleunigen aus, für scharfe Ecken. **0 heißt: Der Wert im Drucker bleibt unverändert** |
| Max. Volumenstrom | Wie viel Kunststoff pro Sekunde höchstens geschmolzen werden kann. Der Slicer bremst automatisch, wenn eine Linie mehr bräuchte |
| Rückzug | Filament wird vor Leerfahrten über 2 mm zurückgezogen. Direktextruder 0,5–1 mm, Bowden 4–6 mm |
| Z-Hub | Die Düse hebt sich bei längeren Leerfahrten an, damit sie nicht über den Druck kratzt |
| Filament-Ø | Fast immer 1,75 mm |

### Eigenes Filament speichern

- **Mit Namen** (zum Beispiel „PLA Matt Schwarz“): Die aktuellen Werte werden als neues Filament gespeichert
  und erscheinen in der Filament-Liste. Es übernimmt Dichte und Grundtempo vom gerade gewählten Material.
- **Ohne Namen:** Die aktuellen Werte werden für das gewählte Filament und diesen Drucker gespeichert.
- **Zurücksetzen / löschen:** Bei PLA, PETG, ABS und TPU gelten wieder die Startwerte; ein eigenes Filament wird gelöscht.

Gespeichert wird nur in diesem Browser.

### Start- und End-G-Code

Hier steht der Code, der vor und nach dem Druck ausgeführt wird. Du kannst ihn direkt ändern; er wird
**pro Drucker** in diesem Browser gespeichert. `{bett}` und `{duese}` werden beim Slicen durch die eingestellten
Temperaturen ersetzt (`{duese}` ist die Temperatur der ersten Schicht). Mehr dazu in [G-Code anpassen](GCODE.md).

## Modell laden und platzieren

- **Modell öffnen:** lädt eine `.stl`-, `.3mf`- oder `.obj`-Datei. Du kannst die Datei auch auf die 3D-Ansicht ziehen.
  Bei 3MF werden alle Teile mit ihrer Lage übernommen, die Einheit wird umgerechnet.
- **Beispiel laden:** vier eingebaute Modelle zum Ausprobieren.
- **Skalierung (%):** 100 % ist die Originalgröße. Wirkt ein Modell winzig, wurde es vermutlich in Zentimetern
  oder Zoll exportiert: 1000 % beziehungsweise 2540 % versuchen.
- **Drehen X/Y/Z 90°:** Lege das Modell möglichst mit einer großen, flachen Seite nach unten.
- **Zurücksetzen:** hebt Drehung und Skalierung auf.

Das Modell wird automatisch in die Bettmitte gesetzt und auf das Bett gelegt. Passt es nicht, erscheint eine rote Warnung.

**3D-Ansicht:** Mit der Maus ziehen dreht, das Mausrad zoomt, mit der rechten Maustaste verschieben.
Auf dem Handy: ein Finger dreht, zwei Finger zoomen.

## Qualität

| Einstellung | Bedeutung |
|---|---|
| Ziel | **Sehr fein 0,12**, **Sehr gut 0,16** (Standard), **Ausgewogen 0,20** oder **Schnell 0,28**. Setzt Schichthöhe, Wände, Boden, Deckel, Geschwindigkeiten und Beschleunigungen passend zu Drucker und Filament |
| Schichthöhe | Höchste Schichthöhe. Faustregel: höchstens 75 % der Linienbreite |
| Adaptive Schichthöhe | Flache Schrägen und Rundungen werden automatisch feiner geschnitten (bis 0,08 mm), senkrechte Wände in voller Höhe. Spart Zeit bei glatter Oberfläche |
| Erste Schicht | Etwas dicker als die übrigen, damit sie Unebenheiten im Bett ausgleicht |
| Linienbreite | Etwa Düsendurchmesser plus 5 % (0,4-mm-Düse → 0,42 mm) |
| Naht | Wo jede Außenwand beginnt und endet. **In Ecken:** die Naht versteckt sich in Kanten. **Hinten:** an der Rückseite. **Kurzer Weg:** dort, wo die Düse gerade ist; schnell, aber die Naht ist überall verteilt |
| Schräge Naht (Test) | Die Außenwand beginnt mit einer flachen Rampe und läuft am Ende darüber aus. Macht die Naht bei runden Teilen fast unsichtbar. Noch im Testzustand |
| Oberseite glätten | Die Düse fährt nach der obersten Schicht mit sehr wenig Material noch einmal eng über die Fläche. Glänzende, glatte Oberseite, kostet Zeit |

## Geschwindigkeit und Kühlung

Diese Werte setzt das **Ziel** automatisch. Du kannst sie danach einzeln ändern.

| Einstellung | Bedeutung |
|---|---|
| Außenwand | Sichtbare Oberfläche, deshalb langsamer |
| Innenwand, Füllung, Massiv | Nicht sichtbar, deshalb schneller |
| Deckfläche | Oberste sichtbare Fläche |
| Erste Schicht | Langsam für gute Haftung |
| Überhang | Wandstücke, die über die Schicht darunter ragen, werden mit diesem Tempo gedruckt, stark überhängende noch langsamer |
| Beschleunigung außen / innen | Niedrig außen für saubere Kanten, höher innen für Tempo. Die erste Schicht nutzt höchstens 1000 mm/s² |
| Mindestzeit je Schicht | Kleine Schichten werden so weit gebremst, dass sie mindestens so lange dauern. Sie können dann abkühlen, bevor die nächste kommt |

Zusätzlich gilt immer der **maximale Volumenstrom**: Eine Linie wird nie schneller gedruckt, als die Düse schmelzen kann.
Die Druckprüfung sagt dir, wo das gebremst hat.

## Wände und Füllung

| Einstellung | Standard | Bedeutung |
|---|---|---|
| Wandlinien | 3 | Anzahl der Umrisslinien. 2 für Deko, 3–4 für belastete Teile |
| Deckschichten | 6 | Massive Schichten oben. Gemessen wird die Dicke, auch bei adaptiver Schichthöhe |
| Bodenschichten | 5 | Massive Schichten unten |
| Fülldichte | 15 % | 10–20 % für Deko, 30–50 % für Funktionsteile |
| Füllmuster | Gitter | **Gitter:** zwei Richtungen, stabil und schnell. **Linien:** am schnellsten. **Dreiecke:** in alle Richtungen gleich fest |

Die oberste Schicht jeder Deckfläche wird als eigene Linienart **Deckfläche** gedruckt, mit dem Tempo und der Beschleunigung der Außenwand.

## Haftung

| Einstellung | Bedeutung |
|---|---|
| Skirt | Linien mit 3 mm Abstand ums Modell. Spült die Düse vor, hält das Modell **nicht** fest |
| Brim | Krempe, die in der ersten Schicht direkt am Modell anliegt und es am Bett festhält. Hilft gegen Ablösen und Warping, wird nach dem Druck abgebrochen |
| Keine | Kein zusätzlicher Rand |

Ein Brim ist sinnvoll bei ABS, PETG und ASA, bei hohen, schmalen Teilen und bei kleiner Standfläche.
Die Druckprüfung schlägt ihn vor, wenn die Standfläche im Verhältnis zur Höhe klein ist.

## Stützen

| Einstellung | Standard | Bedeutung |
|---|---|---|
| Stützstruktur | Nur vom Bett | **Aus**, **Nur vom Bett** (stehen nur auf dem Druckbett) oder **Überall** (dürfen auch auf dem Modell stehen) |
| Überhangwinkel | 50° | Von der Senkrechten gemessen. Flachere Überhänge werden gestützt |
| Stützdichte | 15 % | Mehr Dichte trägt besser, lässt sich aber schwerer entfernen |
| Z-Abstand | 0,2 mm | Luft zwischen Stütze und Modellunterseite |
| XY-Abstand | 0,7 mm | Seitlicher Abstand zur Modellwand |
| Stützdach | Ja | Die obersten Stützschichten werden dicht und quer gedruckt, für eine glattere Unterseite |

## Kalibrieren

Mit vier kurzen Testdrucken stellst du den Slicer auf deinen Drucker und dein Filament ein.
Das ist der größte Hebel für gute Drucke. Halte die Reihenfolge ein, weil jeder Test auf dem vorigen aufbaut.

**So geht es bei jedem Test:**
1. Drucker und Filament oben wählen.
2. Unter **Kalibrieren** den Test wählen und **„Testdruck erzeugen“** klicken.
   Der Slicer lädt das Testmodell, setzt die nötigen Einstellungen und sliced sofort.
3. G-Code speichern und drucken.
4. Den Druck nach der Beschreibung ansehen oder messen, den Wert ins Feld eintragen.
5. **„Übernehmen und speichern“**: Der Wert wird für diesen Drucker und dieses Filament gespeichert.

| Test | Was gedruckt wird | Was du einträgst |
|---|---|---|
| 1 · Temperatur | Zwei Säulen mit Überhängen, alle 8 mm 5 °C kühler. Eine Tabelle zeigt, welche Höhe welche Temperatur hat | Die Temperatur der Stufe mit sauberem Überhang und den wenigsten Fäden |
| 2 · Volumenstrom | Hohle Form mit einer Wand, die nach oben immer schneller gedruckt wird | Die Höhe in mm, ab der die Wand matt, rau oder löchrig wird. Der Slicer rechnet den Volumenstrom aus und zieht 10 % Reserve ab |
| 3 · Pressure Advance | Quadratischer Turm, der Wert steigt nach oben | Die Höhe in mm, in der die Ecken am schärfsten sind, ohne Wulst und ohne Lücke |
| 4 · Fluss | Hohler Würfel mit genau einer Wand | Die mit dem Messschieber gemessene Wanddicke (Mittelwert aller vier Seiten) |

Nach dem Speichern steht unter dem Filament „Eigene Werte für diesen Drucker geladen.“

## Slicen und Druckprüfung

Nach dem Klick auf **„Slicen“** zeigt ein Balken den Fortschritt. Änderst du währenddessen eine Einstellung,
bricht das Slicen ab; klicke dann noch einmal. Danach erscheint unter dem Knopf die **Druckprüfung**:

- 🔴 **Rot:** Warnung, die du vor dem Drucken lösen solltest, zum Beispiel offene Kanten im Netz, eine zu kleine
  Standfläche, Überhänge ohne Stützen, Stellen dünner als eine Linie oder eine zu große Schichthöhe.
- 🔵 **Blau:** Hinweis, was der Slicer automatisch angepasst hat, zum Beispiel gebremste Schichten oder Linien,
  die wegen des Volumenstroms langsamer laufen.
- 🟢 **Grün:** alles in Ordnung, etwa „Netz ist geschlossen“.

## Vorschau lesen

Mit dem **Schieberegler** oder den Pfeiltasten **↑ ↓** gehst du Schicht für Schicht durch.
Über dem Regler stehen Nummer, Höhe Z und Dicke der aktuellen Schicht.

| Farbe | Linienart |
|---|---|
| Grau | Skirt/Brim |
| Orange | Außenwand |
| Gelb | Innenwand |
| Rot | Massiv (Boden und Deckel) |
| Türkis | Füllung |
| Blau | Stütze |
| Hellblau | Stützdach |
| Rosa | Deckfläche |
| Weiß | Glätten |

Ein Klick auf eine Farbe blendet die Linienart aus oder wieder ein.
Oben rechts stehen die geschätzte **Druckzeit**, die **Filamentlänge**, das **Gewicht** und die **Schichtanzahl**.

## G-Code speichern und drucken

1. **„G-Code speichern“** lädt eine `.gcode`-Datei herunter. **„G-Code kopieren“** legt den Text in die Zwischenablage.
2. Datei auf SD-Karte oder USB-Stick kopieren oder über die Weboberfläche des Druckers hochladen
   (Sovol SV08: Mainsail oder Fluidd).
3. Beim ersten Druck den Drucker beobachten, vor allem die erste Schicht.

## Begriffe von A bis Z

- **Adaptive Schichthöhe:** Schichthöhe passt sich der Form an, fein an Schrägen, grob an senkrechten Wänden.
- **Beschleunigung:** Wie schnell der Druckkopf sein Tempo ändert, in mm/s².
- **Bowden-Extruder:** Motor am Rahmen schiebt das Filament durch einen Schlauch zur Düse. Braucht mehr Rückzug.
- **Brim:** Krempe am Modellfuß für bessere Haftung.
- **Direktextruder:** Motor sitzt direkt über der Düse. Braucht wenig Rückzug.
- **Fluss:** Korrekturfaktor für die geförderte Filamentmenge.
- **Füllung (Infill):** Innenstruktur eines Modells.
- **G-Code:** Befehlssprache des Druckers.
- **Glätten (Ironing):** Nochmaliges Überfahren der Oberseite mit wenig Material für eine glatte Fläche.
- **Klipper:** Drucker-Firmware, zum Beispiel auf dem Sovol SV08.
- **Marlin:** Weit verbreitete Drucker-Firmware.
- **Naht:** Stelle, an der eine Außenwand beginnt und endet.
- **Pressure Advance:** Ausgleich des Düsendrucks beim Beschleunigen und Bremsen.
- **Rückzug (Retraction):** Filament wird vor Leerfahrten zurückgezogen, damit es nicht tropft.
- **Skirt:** Linie mit Abstand ums Modell zum Vorspülen.
- **Stütze (Support):** Hilfsstruktur unter Überhängen, wird nach dem Druck entfernt.
- **Überhang:** Teil des Modells, der über die Schicht darunter hinausragt.
- **Volumenstrom:** Wie viel Kunststoff pro Sekunde durch die Düse geht, in mm³/s.
- **Warping:** Ecken lösen sich beim Abkühlen vom Bett.
- **Z-Hub:** Anheben der Düse bei Leerfahrten.

## Häufige Probleme

**Das Modell ist winzig oder riesig.**
Die Datei wurde in einer anderen Einheit exportiert. Skalierung anpassen. 3MF-Dateien werden automatisch umgerechnet.

**Die Druckprüfung meldet offene Kanten.**
Das Netz hat Löcher oder überlappende Teile. Vorschau genau ansehen; im Zweifel das Modell reparieren,
zum Beispiel mit Meshmixer oder der 3D-Print-Toolbox von Blender.

**Die Wand ist matt, rau oder hat Lücken.**
Der Volumenstrom ist zu hoch eingestellt. Test 2 · Volumenstrom machen.

**Ecken sind wulstig oder haben Lücken.**
Test 3 · Pressure Advance machen.

**Der Druck löst sich vom Bett.**
Brim einschalten, Bett reinigen (Isopropanol), Betttemperatur und erste Schicht prüfen.

**Es entstehen Fäden zwischen den Teilen.**
Test 1 · Temperatur machen, Rückzug erhöhen oder Z-Hub einschalten.

**Meine gespeicherten Werte sind weg.**
Sie liegen nur im Browser. Nach dem Löschen der Browserdaten oder in einem anderen Browser sind sie nicht da.

**Das Slicen dauert lange.**
Sehr feine Modelle oder adaptive Schichthöhe brauchen länger. Ein gröberes Ziel wählen oder das Modell vereinfachen.
