# Fusion 360 Script: Kettenrad / Ritzel fuer Fahrradkette 1/2" x 1/8"
# Passend zur Fischer-Kette: Teilung 12,7 mm, Rolle 1/8" (Rollen-D ~7,75 mm)
#
# Verwendung in Fusion 360:
#   Utilities (Hilfsprogramme) -> Add-Ins -> Scripts and Add-Ins...
#   -> Reiter "Scripts" -> "+" / grünes Plus -> diesen Ordner auswählen
#   -> Skript auswählen -> "Run"
#
# Alle Werte oben anpassbar.

import adsk.core
import adsk.fusion
import traceback
import math

# ---------------- Parameter (in mm) ----------------
PITCH        = 12.7   # Kettenteilung p
ROLLER_DIA   = 7.75   # Rollendurchmesser dr (1/2" x 1/8" Fahrradkette)
NUM_TEETH    = 11     # Zaehnezahl z (klein zum Testen)
THICKNESS    = 2.4    # Zahnbreite (< 3,2 mm Innenweite der Kette)
BORE_DIA     = 5.0    # Mittelbohrung
ROLLER_CLEAR = 1.06   # Spiel an der Rollentasche (Faktor)
# ---------------------------------------------------


def run(context):
    ui = None
    try:
        app = adsk.core.Application.get()
        ui = app.userInterface
        design = adsk.fusion.Design.cast(app.activeProduct)
        if not design:
            ui.messageBox('Kein aktives Fusion-Design gefunden.')
            return

        root = design.rootComponent

        # Fusion-API rechnet in cm -> umrechnen
        mm = 0.1
        p   = PITCH * mm
        dr  = ROLLER_DIA * mm
        z   = NUM_TEETH
        th  = THICKNESS * mm
        bore= BORE_DIA * mm

        # Teilkreisdurchmesser:  PD = p / sin(180/z)
        pd = p / math.sin(math.pi / z)
        pr = pd / 2.0                       # Teilkreisradius

        # Kopfkreis (Zahnkopf):  Da = p * (0.6 + cot(180/z))
        da = p * (0.6 + 1.0 / math.tan(math.pi / z))
        outer_r = da / 2.0

        # Rollentaschen-Radius mit Spiel
        seat_r = (dr / 2.0) * ROLLER_CLEAR

        # 1) Grundscheibe (Kopfkreis) skizzieren
        sketches = root.sketches
        xy = root.xYConstructionPlane
        sk = sketches.add(xy)
        center = adsk.core.Point3D.create(0, 0, 0)
        sk.sketchCurves.sketchCircles.addByCenterRadius(center, outer_r)

        prof = sk.profiles.item(0)
        extrudes = root.features.extrudeFeatures
        ext_input = extrudes.createInput(
            prof, adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
        ext_input.setDistanceExtent(False, adsk.core.ValueInput.createByReal(th))
        disk = extrudes.add(ext_input)
        body = disk.bodies.item(0)

        # 2) Rollentaschen auf dem Teilkreis ausschneiden
        sk2 = sketches.add(xy)
        circles = sk2.sketchCurves.sketchCircles
        for i in range(z):
            ang = 2.0 * math.pi * i / z
            cx = pr * math.cos(ang)
            cy = pr * math.sin(ang)
            circles.addByCenterRadius(adsk.core.Point3D.create(cx, cy, 0), seat_r)

        cut_profs = adsk.core.ObjectCollection.create()
        for j in range(sk2.profiles.count):
            cut_profs.add(sk2.profiles.item(j))

        cut_input = extrudes.createInput(
            cut_profs, adsk.fusion.FeatureOperations.CutFeatureOperation)
        # durch das gesamte Bauteil schneiden (symmetrisch, sicher durch)
        cut_input.setSymmetricExtent(
            adsk.core.ValueInput.createByReal(th), True)
        extrudes.add(cut_input)

        # 3) Mittelbohrung
        if bore > 0:
            sk3 = sketches.add(xy)
            sk3.sketchCurves.sketchCircles.addByCenterRadius(center, bore / 2.0)
            bore_prof = sk3.profiles.item(0)
            bore_input = extrudes.createInput(
                bore_prof, adsk.fusion.FeatureOperations.CutFeatureOperation)
            bore_input.setSymmetricExtent(
                adsk.core.ValueInput.createByReal(th), True)
            extrudes.add(bore_input)

        ui.messageBox(
            'Kettenrad erstellt.\n'
            'Zaehne: {}\nTeilkreis-D: {:.2f} mm\nKopfkreis-D: {:.2f} mm'
            .format(z, pd / mm, da / mm))

    except:
        if ui:
            ui.messageBox('Fehler:\n{}'.format(traceback.format_exc()))
