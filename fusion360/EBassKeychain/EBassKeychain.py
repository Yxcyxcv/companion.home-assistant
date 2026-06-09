# EBassKeychain.py
# Fusion 360 Script: Mini E-Bass (4-Saiter) als Schluesselanhaenger
#
# Ausfuehren:
#   Fusion 360 -> Utilities -> ADD-INS -> Scripts and Add-Ins (Shift+S)
#   -> Reiter "Scripts" -> "+" -> diesen Ordner waehlen -> EBassKeychain -> Run
#
# Das Skript erzeugt ein parametrisches Modell. Masse stehen oben als
# Konstanten (in mm) und koennen vor dem Ausfuehren angepasst werden.

import adsk.core
import adsk.fusion
import adsk.cam
import traceback
import math

# ---------------------------------------------------------------------------
# Parameter (mm) -- hier anpassen
# ---------------------------------------------------------------------------
P = {
    'total_height_hint': 70.0,   # nur als Orientierung
    'body_length':      30.0,    # Korpus-Laenge (entlang Y)
    'body_width':       22.0,    # Korpus-Breite (entlang X)
    'body_thickness':    4.0,    # Dicke Korpus
    'horn_offset':       6.0,    # Tiefe der oberen Cutaways

    'neck_length':      30.0,    # Hals-Laenge
    'neck_width':        6.5,    # Hals-Breite oben (am Sattel)
    'neck_width_heel':   8.5,    # Hals-Breite unten (am Korpus)
    'neck_thickness':    3.0,    # Dicke Hals/Griffbrett

    'head_length':      11.0,    # Kopfplatte Laenge
    'head_width':        9.0,    # Kopfplatte Breite
    'head_thickness':    3.5,

    'fret_count':       12,      # Anzahl Buende
    'string_count':      4,      # 4-Saiter Bass

    'ring_hole_dia':     4.0,    # Loch fuer Schluesselring
    'ring_edge_gap':     3.0,    # Abstand Loch zur Kopfplatten-Oberkante

    'pickup_w':          9.0,
    'pickup_h':          3.0,
    'pickup_t':          1.2,    # Erhebung Pickup ueber Korpus
    'bridge_w':          9.0,
    'bridge_h':          4.0,
    'bridge_t':          1.0,
}

MM = 0.1  # Fusion-interne Einheit ist cm -> mm * 0.1


def mm(v):
    return v * MM


def run(context):
    ui = None
    try:
        app = adsk.core.Application.get()
        ui = app.userInterface
        design = adsk.fusion.Design.cast(app.activeProduct)
        if not design:
            ui.messageBox('Kein aktives Fusion-Design. Bitte ein neues Design oeffnen.')
            return
        design.designType = adsk.fusion.DesignTypes.ParametricDesignType

        root = design.rootComponent

        # Hauptkomponente fuer Sauberkeit
        occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
        comp = occ.component
        comp.name = 'Mini E-Bass Keychain'

        xy = comp.xYConstructionPlane

        # Geometrie-Layout entlang Y (von y=0 unten am Korpusende nach oben):
        #   Korpus  -> Hals -> Kopfplatte
        body_len = P['body_length']
        neck_len = P['neck_length']
        head_len = P['head_length']

        y_body0 = 0.0
        y_body1 = body_len
        y_neck0 = y_body1
        y_neck1 = y_body1 + neck_len
        y_head0 = y_neck1
        y_head1 = y_neck1 + head_len

        # --- Korpus ---
        body_body = _build_body(comp, xy, y_body0, y_body1)
        # --- Hals (inkl. Griffbrett) ---
        _build_neck(comp, xy, y_neck0, y_neck1)
        # --- Kopfplatte ---
        _build_head(comp, xy, y_head0, y_head1)

        # --- Schluesselring-Loch in Kopfplatte ---
        _build_ring_hole(comp, xy, y_head1)

        # --- Buende (eingeritzte Linien als duenne Erhebungen) ---
        _build_frets(comp, xy, y_neck0, y_neck1)

        # --- Pickups + Bridge als Erhebungen auf dem Korpus ---
        _build_hardware(comp, xy, y_body0, y_body1)

        # --- Mechaniken (Tuner) als kleine Zylinder auf der Kopfplatte ---
        _build_tuners(comp, y_head0, y_head1)

        # Farben/Optik (Sunburst-Anmutung) -- best effort
        _apply_appearances(app, design, comp, body_body)

        # Kamera anpassen
        app.activeViewport.fit()

        ui.messageBox('Mini E-Bass Schluesselanhaenger wurde erstellt.')

    except:
        if ui:
            ui.messageBox('Fehler:\n{}'.format(traceback.format_exc()))


# ---------------------------------------------------------------------------
# Hilfsfunktionen
# ---------------------------------------------------------------------------

def _add_profile_extrude(comp, sketch, height_mm, name=None, operation=None):
    """Extrudiert das (einzige/erste) geschlossene Profil einer Skizze."""
    if sketch.profiles.count == 0:
        return None
    prof = sketch.profiles.item(0)
    # Falls mehrere Profile: alle zusammenfassen
    if sketch.profiles.count > 1:
        coll = adsk.core.ObjectCollection.create()
        for i in range(sketch.profiles.count):
            coll.add(sketch.profiles.item(i))
        prof = coll
    extrudes = comp.features.extrudeFeatures
    if operation is None:
        operation = adsk.fusion.FeatureOperations.NewBodyFeatureOperation
    dist = adsk.core.ValueInput.createByReal(mm(height_mm))
    ext = extrudes.addSimple(prof, dist, operation)
    if name:
        try:
            ext.bodies.item(0).name = name
        except:
            pass
    return ext


def _spline(sketch, pts):
    """Fitted Spline durch eine Liste von (x,y)-Punkten (mm)."""
    coll = adsk.core.ObjectCollection.create()
    for (x, y) in pts:
        coll.add(adsk.core.Point3D.create(mm(x), mm(y), 0))
    return sketch.sketchCurves.sketchFittedSplines.add(coll)


def _line(sketch, x1, y1, x2, y2):
    return sketch.sketchCurves.sketchLines.addByTwoPoints(
        adsk.core.Point3D.create(mm(x1), mm(y1), 0),
        adsk.core.Point3D.create(mm(x2), mm(y2), 0))


def _build_body(comp, plane, y0, y1):
    """Offset-/Doublecut-Korpus-Silhouette, symmetrisch um X=0."""
    sk = comp.sketches.add(plane)
    sk.name = 'Korpus'
    w = P['body_width'] / 2.0
    horn = P['horn_offset']
    ymid = (y0 + y1) / 2.0

    # Halbe Kontur (rechte Haelfte), von unten (y0) im Uhrzeigersinn nach oben.
    # Bauchige Form unten, Cutaway oben zum Hals hin.
    pts = [
        (0.0,        y0 + 0.5),          # unten mitte
        (w * 0.75,   y0 + 1.0),
        (w * 1.02,   y0 + body_h(0.30)), # breiteste Stelle unten
        (w * 1.05,   ymid - 1.0),
        (w * 0.95,   ymid + body_h(0.10)),
        (w * 1.00,   y1 - horn - 3.0),   # oberer Bauch
        (w * 0.85,   y1 - horn),         # oberes Horn aussen
        (w * 0.55,   y1 - horn + 1.5),   # Cutaway-Einzug
        (P['neck_width_heel'] / 2.0, y1 - 0.3),  # uebergang zum Hals
    ]
    # Rechte Haelfte
    _spline(sk, pts)
    # Mittellinie schliessen
    _line(sk, P['neck_width_heel'] / 2.0, y1 - 0.3, 0.0, y1 - 0.3)
    _line(sk, 0.0, y1 - 0.3, 0.0, y0 + 0.5)
    # Linke Haelfte spiegeln
    mirrored = [(-x, y) for (x, y) in reversed(pts)]
    _spline(sk, [(0.0, y0 + 0.5)] + mirrored + [(-P['neck_width_heel'] / 2.0, y1 - 0.3)])

    ext = _add_profile_extrude(comp, sk, P['body_thickness'], name='Korpus')
    return ext.bodies.item(0) if ext else None


def body_h(frac):
    return P['body_length'] * frac


def _build_neck(comp, plane, y0, y1):
    sk = comp.sketches.add(plane)
    sk.name = 'Hals'
    w_top = P['neck_width'] / 2.0
    w_heel = P['neck_width_heel'] / 2.0
    # Trapez: unten (am Korpus) breiter als oben (am Sattel)
    _line(sk, -w_heel, y0, w_heel, y0)
    _line(sk, w_heel, y0, w_top, y1)
    _line(sk, w_top, y1, -w_top, y1)
    _line(sk, -w_top, y1, -w_heel, y0)
    _add_profile_extrude(comp, sk, P['neck_thickness'], name='Hals')


def _build_head(comp, plane, y0, y1):
    sk = comp.sketches.add(plane)
    sk.name = 'Kopfplatte'
    w = P['head_width'] / 2.0
    w_neck = P['neck_width'] / 2.0
    # leicht ausgestellte Kopfplatte
    _line(sk, -w_neck, y0, w_neck, y0)
    _line(sk, w_neck, y0, w, y0 + 2.0)
    _line(sk, w, y0 + 2.0, w * 0.9, y1)
    _line(sk, w * 0.9, y1, -w * 0.9, y1)
    _line(sk, -w * 0.9, y1, -w, y0 + 2.0)
    _line(sk, -w, y0 + 2.0, -w_neck, y0)
    _add_profile_extrude(comp, sk, P['head_thickness'], name='Kopfplatte')


def _build_ring_hole(comp, plane, y_head_top):
    sk = comp.sketches.add(plane)
    sk.name = 'Ringloch'
    cy = y_head_top - P['ring_edge_gap']
    r = P['ring_hole_dia'] / 2.0
    sk.sketchCurves.sketchCircles.addByCenterRadius(
        adsk.core.Point3D.create(0, mm(cy), 0), mm(r))
    # durch alle Bodies schneiden
    _add_profile_extrude(comp, sk, P['head_thickness'] + 1.0,
                         operation=adsk.fusion.FeatureOperations.CutFeatureOperation)


def _build_frets(comp, plane, y0, y1):
    """Buende als duenne Erhebungen quer ueber den Hals (logarithmische Teilung)."""
    n = P['fret_count']
    scale_len = (y1 - y0)
    sk = comp.sketches.add(plane)
    sk.name = 'Buende'
    w_top = P['neck_width'] / 2.0
    for i in range(1, n + 1):
        # 12-TET Position
        pos = scale_len * (1 - (1 / (2 ** (i / 12.0))))
        y = y0 + pos
        if y >= y1 - 0.5:
            break
        frac = (y - y0) / (y1 - y0)
        half_w = (P['neck_width_heel'] / 2.0) * (1 - frac) + w_top * frac
        _line(sk, -half_w, y, half_w, y)
    # Linien selbst sind keine Profile -> als Praegung duenn extrudieren ueber
    # Offset-Rechtecke waere aufwaendig; stattdessen 0.3mm Erhebung via dünner
    # Rechtecke pro Fret:
    sk2 = comp.sketches.add(plane)
    sk2.name = 'Bundstaebchen'
    fret_t = 0.5  # Breite des Bundstaebchens in y
    for i in range(1, n + 1):
        pos = scale_len * (1 - (1 / (2 ** (i / 12.0))))
        y = y0 + pos
        if y >= y1 - 0.5:
            break
        frac = (y - y0) / (y1 - y0)
        half_w = (P['neck_width_heel'] / 2.0) * (1 - frac) + w_top * frac
        _line(sk2, -half_w, y, half_w, y)
        _line(sk2, half_w, y, half_w, y + fret_t)
        _line(sk2, half_w, y + fret_t, -half_w, y + fret_t)
        _line(sk2, -half_w, y + fret_t, -half_w, y)
    # auf Oberseite des Halses setzen
    ext = comp.features.extrudeFeatures
    if sk2.profiles.count:
        coll = adsk.core.ObjectCollection.create()
        for i in range(sk2.profiles.count):
            coll.add(sk2.profiles.item(i))
        inp = ext.createInput(coll, adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
        start = adsk.fusion.FromEntityStartDefinition.create(
            comp.xYConstructionPlane, adsk.core.ValueInput.createByReal(mm(P['neck_thickness'])))
        inp.startExtent = start
        inp.setDistanceExtent(False, adsk.core.ValueInput.createByReal(mm(0.4)))
        ext.add(inp)


def _build_hardware(comp, plane, y0, y1):
    """Pickups und Bridge als Quader-Erhebungen auf dem Korpus."""
    ymid = (y0 + y1) / 2.0
    # zwei Pickups (Hals- + Steg-Pickup) und eine Bridge Richtung Korpusende
    items = [
        ('PickupHals',  ymid + 2.0, P['pickup_w'], P['pickup_h'], P['pickup_t']),
        ('PickupSteg',  ymid - 4.0, P['pickup_w'], P['pickup_h'], P['pickup_t']),
        ('Bridge',      y0 + 5.0,   P['bridge_w'], P['bridge_h'], P['bridge_t']),
    ]
    for name, cy, w, h, t in items:
        sk = comp.sketches.add(plane)
        sk.name = name
        _line(sk, -w / 2.0, cy - h / 2.0, w / 2.0, cy - h / 2.0)
        _line(sk, w / 2.0, cy - h / 2.0, w / 2.0, cy + h / 2.0)
        _line(sk, w / 2.0, cy + h / 2.0, -w / 2.0, cy + h / 2.0)
        _line(sk, -w / 2.0, cy + h / 2.0, -w / 2.0, cy - h / 2.0)
        ext = comp.features.extrudeFeatures
        if sk.profiles.count:
            inp = ext.createInput(sk.profiles.item(0),
                                  adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
            start = adsk.fusion.FromEntityStartDefinition.create(
                comp.xYConstructionPlane,
                adsk.core.ValueInput.createByReal(mm(P['body_thickness'])))
            inp.startExtent = start
            inp.setDistanceExtent(False, adsk.core.ValueInput.createByReal(mm(t)))
            f = ext.add(inp)
            try:
                f.bodies.item(0).name = name
            except:
                pass


def _build_tuners(comp, y0, y1):
    """4 Mechaniken als kleine Zylinder seitlich auf der Kopfplatte."""
    n = P['string_count']
    sketches = comp.sketches
    plane = comp.xYConstructionPlane
    sk = sketches.add(plane)
    sk.name = 'Mechaniken'
    r = 1.0
    # 2 pro Seite (typisch beim 4-Saiter manchmal 4-in-line; hier 4 in line
    # auf einer Seite waere realistischer fuer einen Jazz/Precision -> 4 inline)
    span = (y1 - y0) - 3.0
    x_side = P['head_width'] / 2.0 - 1.5
    for i in range(n):
        cy = y0 + 1.5 + span * (i / max(1, (n - 1)))
        sk.sketchCurves.sketchCircles.addByCenterRadius(
            adsk.core.Point3D.create(mm(x_side), mm(cy), 0), mm(r))
    ext = comp.features.extrudeFeatures
    if sk.profiles.count:
        coll = adsk.core.ObjectCollection.create()
        for i in range(sk.profiles.count):
            coll.add(sk.profiles.item(i))
        inp = ext.createInput(coll, adsk.fusion.FeatureOperations.NewBodyFeatureOperation)
        start = adsk.fusion.FromEntityStartDefinition.create(
            plane, adsk.core.ValueInput.createByReal(mm(P['head_thickness'])))
        inp.startExtent = start
        inp.setDistanceExtent(False, adsk.core.ValueInput.createByReal(mm(1.5)))
        f = ext.add(inp)
        try:
            f.bodies.item(0).name = 'Mechaniken'
        except:
            pass


def _apply_appearances(app, design, comp, body_body):
    """Best-effort: Sunburst-/Holzoptik auf den Korpus, Metall auf Hardware."""
    try:
        libs = app.materialLibraries
        appearance_lib = libs.itemByName('Fusion Appearance Library')
        if not appearance_lib:
            return

        def find(name):
            ap = appearance_lib.appearances
            it = ap.itemByName(name)
            return it

        wood = find('Walnut') or find('Oak')
        metal = find('Steel - Satin') or find('Aluminum - Satin')

        if body_body and wood:
            body_body.appearance = wood.copyTo(design)
        if metal:
            for b in comp.bRepBodies:
                if b.name in ('PickupHals', 'PickupSteg', 'Bridge', 'Mechaniken'):
                    b.appearance = metal.copyTo(design)
    except:
        # Optik ist optional -- Fehler hier nicht fatal
        pass
