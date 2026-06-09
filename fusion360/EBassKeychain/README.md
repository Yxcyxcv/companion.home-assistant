# Mini E-Bass Schlüsselanhänger – Fusion 360 Skript

Erzeugt parametrisch einen Schlüsselanhänger in Form eines 4-Saiter-E-Bass:
Korpus (Double-Cut-Silhouette), Hals mit Bünden, Kopfplatte mit 4 Mechaniken,
zwei Pickups, Bridge und ein Loch für den Schlüsselring an der Kopfplatte.

## Ausführen

1. Fusion 360 öffnen, ein **neues Design** anlegen.
2. Menü **Utilities → ADD-INS → Scripts and Add-Ins** (oder `Shift+S`).
3. Reiter **Scripts** → grünes **„+"** → diesen Ordner (`EBassKeychain`) auswählen.
4. `EBassKeychain` markieren → **Run**.

## Anpassen

Alle Maße stehen oben in `EBassKeychain.py` im Dictionary `P` (in mm).
Häufig geänderte Werte:

| Parameter | Bedeutung |
|-----------|-----------|
| `body_length` / `body_width` / `body_thickness` | Korpusmaße |
| `neck_length` / `neck_width` | Hals |
| `head_length` / `head_width` | Kopfplatte |
| `fret_count` | Anzahl Bünde |
| `string_count` | Anzahl Mechaniken (Saiten) |
| `ring_hole_dia` | Durchmesser Schlüsselring-Loch |

## Hinweise

- Das Skript baut ein **parametrisches** Modell – die Features bleiben im
  Timeline editierbar.
- Die Sunburst-/Metalloptik wird per Appearance „best effort" gesetzt
  (Walnut + Steel); fehlt eine Bibliothek, bleibt das Modell grau – das ist
  kein Fehler.
- Für 3D-Druck als Einzelanhänger: ggf. `body_thickness` erhöhen und die
  Hardware-Erhebungen reduzieren, damit nichts zu filigran wird.
