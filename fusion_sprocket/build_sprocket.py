"""Erzeugt ein Kettenrad fuer eine 1/2" x 1/8" Fahrradkette als STEP und STL.

Geometrie identisch zum Fusion-Skript:
Scheibe (Kopfkreis) minus Rollentaschen auf dem Teilkreis, plus Mittelbohrung.
"""
import math
import cadquery as cq

# ---- Parameter (mm) ----
PITCH        = 12.7
ROLLER_DIA   = 7.75
NUM_TEETH    = 11
THICKNESS    = 2.4
BORE_DIA     = 5.0
ROLLER_CLEAR = 1.06
# ------------------------

z = NUM_TEETH
pd = PITCH / math.sin(math.pi / z)              # Teilkreisdurchmesser
pr = pd / 2.0
da = PITCH * (0.6 + 1.0 / math.tan(math.pi / z))  # Kopfkreisdurchmesser
outer_r = da / 2.0
seat_r = (ROLLER_DIA / 2.0) * ROLLER_CLEAR

# Grundscheibe
result = cq.Workplane("XY").circle(outer_r).extrude(THICKNESS)

# Rollentaschen ausschneiden
seats = []
for i in range(z):
    ang = 2.0 * math.pi * i / z
    seats.append((pr * math.cos(ang), pr * math.sin(ang)))

result = (
    cq.Workplane("XY")
    .pushPoints(seats)
    .circle(seat_r)
    .extrude(THICKNESS)
)
disk = cq.Workplane("XY").circle(outer_r).extrude(THICKNESS)
result = disk.cut(result)

# Mittelbohrung
if BORE_DIA > 0:
    result = result.faces(">Z").workplane().hole(BORE_DIA)

cq.exporters.export(result, "fusion_sprocket/sprocket.step")
cq.exporters.export(result, "fusion_sprocket/sprocket.stl")

print("z={}  Teilkreis-D={:.2f} mm  Kopfkreis-D={:.2f} mm".format(z, pd, da))
print("Exportiert: sprocket.step, sprocket.stl")
