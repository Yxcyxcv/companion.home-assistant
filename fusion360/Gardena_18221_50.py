# Fusion 360 Skript: GARDENA 18221-50 Hahnverbinder 26,5 mm (G 3/4")
#
# Erstellt ein parametrisches 3D-Modell des Gardena Hahnverbinders:
#   - Überwurf mit G 3/4"-Innengewinde (BSPP) zum Aufschrauben auf den Wasserhahn
#   - Gerändelte Griffzone am Überwurf
#   - Gardena-Stecknippel mit O-Ring-Nut und Rastnut für die Klick-Kupplung
#
# Verwendung in Fusion 360:
#   Dienstprogramme -> Add-Ins -> Skripte und Add-Ins -> "+" -> diesen Ordner
#   wählen -> Skript "Gardena_18221_50" ausführen.
#
# Alle Maße in Millimetern, an das Originalteil angenähert.

import adsk.core
import adsk.fusion
import traceback
import math

# ----------------------------- Parameter (mm) -----------------------------
GEWINDE_NENN_D   = 26.44   # G 3/4" Außendurchmesser des Innengewindes
UEBERWURF_AD     = 35.0    # Außendurchmesser der gerändelten Überwurfmutter
UEBERWURF_LAENGE = 20.0    # Länge des Gewindeteils
KONUS_LAENGE     = 6.0     # Übergangskonus zwischen Überwurf und Nippel

NIPPEL_D         = 18.7    # Durchmesser des Gardena-Stecknippels
NIPPEL_LAENGE    = 21.0    # Länge des Stecknippels
RASTNUT_D        = 15.8    # Grunddurchmesser der Rastnut (Klick-Kupplung)
RASTNUT_BREITE   = 3.2     # Breite der Rastnut
RASTNUT_ABSTAND  = 4.0     # Abstand der Rastnut vom Konusende

ORING_NUT_D      = 15.9    # Grunddurchmesser der O-Ring-Nut
ORING_NUT_BREITE = 2.7     # Breite der O-Ring-Nut
ORING_ABSTAND    = 3.0     # Abstand der O-Ring-Nut vom freien Nippelende
FASE_NIPPEL      = 1.5     # Fase am freien Nippelende

BOHRUNG_D        = 13.0    # Durchgangsbohrung (Wasserdurchlass)
RAENDEL_ANZAHL   = 40      # Anzahl der Rändelrillen
RAENDEL_TIEFE    = 0.6     # Tiefe der Rändelrillen
RAENDEL_RILLEN_D = 2.0     # Durchmesser der Rändelrillen (Halbrund)


def cm(mm: float) -> float:
    """Fusion-API rechnet intern in cm."""
    return mm / 10.0


def run(context):
    ui = None
    try:
        app = adsk.core.Application.get()
        ui = app.userInterface
        doc = app.documents.add(adsk.core.DocumentTypes.FusionDesignDocumentType)
        design = adsk.fusion.Design.cast(app.activeProduct)
        root = design.rootComponent
        root.name = 'Gardena 18221-50 Hahnverbinder'

        sketches = root.sketches
        xz = root.xZConstructionPlane

        # ---------------- Rotationsprofil (Halbschnitt) ----------------
        # Z-Achse = Rotationsachse. Profil von z=0 (Hahnseite) nach unten.
        sk = sketches.add(xz)
        lines = sk.sketchCurves.sketchLines
        p = adsk.core.Point3D.create

        r_bohr   = cm(BOHRUNG_D / 2)
        r_ueber  = cm(UEBERWURF_AD / 2)
        r_nippel = cm(NIPPEL_D / 2)
        z0 = 0.0
        z1 = -cm(UEBERWURF_LAENGE)
        z2 = z1 - cm(KONUS_LAENGE)
        z3 = z2 - cm(NIPPEL_LAENGE)

        pts = [
            p(r_bohr, z0, 0),               # innen oben
            p(r_ueber, z0, 0),              # außen oben
            p(r_ueber, z1, 0),              # Überwurf unten
            p(r_nippel, z2, 0),             # Konus -> Nippel
            p(r_nippel, z3 + cm(FASE_NIPPEL), 0),
            p(r_nippel - cm(FASE_NIPPEL), z3, 0),  # Fase am Nippelende
            p(r_bohr, z3, 0),               # innen unten
            p(r_bohr, z0, 0),               # zurück zur Achse-Parallel
        ]
        for i in range(len(pts) - 1):
            lines.addByTwoPoints(pts[i], pts[i + 1])

        prof = sk.profiles.item(0)
        axis = root.zConstructionAxis
        revs = root.features.revolveFeatures
        rev_in = revs.createInput(prof, axis, adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
        rev_in.setAngleExtent(False, adsk.core.ValueInput.createByReal(2 * math.pi))
        body = revs.add(rev_in).bodies.item(0)
        body.name = 'Hahnverbinder'

        # ---------------- Rast- und O-Ring-Nut am Nippel ----------------
        def nut(z_mitte_mm, breite_mm, grund_d_mm):
            s = sketches.add(xz)
            zc = -cm(z_mitte_mm)
            b2 = cm(breite_mm / 2)
            rg = cm(grund_d_mm / 2)
            ra = r_nippel + cm(0.5)
            ln = s.sketchCurves.sketchLines
            q = [p(rg, zc + b2, 0), p(ra, zc + b2, 0),
                 p(ra, zc - b2, 0), p(rg, zc - b2, 0), p(rg, zc + b2, 0)]
            for i in range(4):
                ln.addByTwoPoints(q[i], q[i + 1])
            cut = revs.createInput(s.profiles.item(0), axis,
                                   adsk.fusion.FeatureOperations.CutFeatureOperation)
            cut.setAngleExtent(False, adsk.core.ValueInput.createByReal(2 * math.pi))
            revs.add(cut)

        nippel_start = UEBERWURF_LAENGE + KONUS_LAENGE
        nut(nippel_start + RASTNUT_ABSTAND + RASTNUT_BREITE / 2,
            RASTNUT_BREITE, RASTNUT_D)                          # Rastnut
        nut(nippel_start + NIPPEL_LAENGE - ORING_ABSTAND - ORING_NUT_BREITE / 2,
            ORING_NUT_BREITE, ORING_NUT_D)                      # O-Ring-Nut

        # ---------------- Rändelung am Überwurf ----------------
        sk_r = sketches.add(root.xYConstructionPlane)
        circ = sk_r.sketchCurves.sketchCircles
        circ.addByCenterRadius(
            p(r_ueber + cm(RAENDEL_RILLEN_D / 2) - cm(RAENDEL_TIEFE), 0, 0),
            cm(RAENDEL_RILLEN_D / 2))
        ext = root.features.extrudeFeatures
        ext_in = ext.createInput(sk_r.profiles.item(0),
                                 adsk.fusion.FeatureOperations.CutFeatureOperation)
        ext_in.setDistanceExtent(False, adsk.core.ValueInput.createByReal(-cm(UEBERWURF_LAENGE)))
        groove = ext.add(ext_in)

        patterns = root.features.circularPatternFeatures
        feats = adsk.core.ObjectCollection.create()
        feats.add(groove)
        pat_in = patterns.createInput(feats, axis)
        pat_in.quantity = adsk.core.ValueInput.createByReal(RAENDEL_ANZAHL)
        pat_in.totalAngle = adsk.core.ValueInput.createByString('360 deg')
        patterns.add(pat_in)

        # ---------------- G 3/4" Innengewinde ----------------
        # Innere Zylinderfläche des Überwurfbereichs suchen und Gewinde anlegen.
        # Dazu zunächst die Bohrung im Überwurfbereich auf Kerndurchmesser aufweiten.
        s_g = sketches.add(xz)
        ln = s_g.sketchCurves.sketchLines
        r_gew = cm(GEWINDE_NENN_D / 2)
        q = [p(r_bohr, z0, 0), p(r_gew, z0, 0),
             p(r_gew, z1, 0), p(r_bohr, z1, 0), p(r_bohr, z0, 0)]
        for i in range(4):
            ln.addByTwoPoints(q[i], q[i + 1])
        cut = revs.createInput(s_g.profiles.item(0), axis,
                               adsk.fusion.FeatureOperations.CutFeatureOperation)
        cut.setAngleExtent(False, adsk.core.ValueInput.createByReal(2 * math.pi))
        revs.add(cut)

        # Body nach den Schnitt-Features neu holen (alte Referenz kann ungültig sein)
        body = root.bRepBodies.item(0)

        gewinde_flaeche = None
        for f in body.faces:
            g = f.geometry
            if isinstance(g, adsk.core.Cylinder) and abs(g.radius - r_gew) < 1e-4:
                gewinde_flaeche = f
                break

        if gewinde_flaeche:
            threads = root.features.threadFeatures
            try:
                info = threads.createThreadInfo(
                    True, 'Whitworth Pipe Thread BSPP', 'G3/4', '1')
                faces = adsk.core.ObjectCollection.create()
                faces.add(gewinde_flaeche)
                t_in = threads.createInput(faces, info)
                t_in.isModeled = True   # echtes Gewinde (für 3D-Druck); False = nur kosmetisch
                threads.add(t_in)
            except Exception:
                ui.messageBox('G 3/4"-Gewinde konnte nicht automatisch erzeugt werden.\n'
                              'Bitte manuell: Volumenkörper -> Erstellen -> Gewinde,\n'
                              'Typ "Whitworth Pipe Thread BSPP", Größe G 3/4.')

        # Kamera anpassen
        app.activeViewport.fit()
        ui.messageBox('Gardena 18221-50 Hahnverbinder wurde erstellt.')

    except Exception:
        if ui:
            ui.messageBox('Fehler:\n{}'.format(traceback.format_exc()))
