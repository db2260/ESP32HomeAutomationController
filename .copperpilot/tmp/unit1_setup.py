import json
import math
import pcbnew

pro_path = r".copperpilot/tmp/staging/unit1_board_setup/candidate/esp32_home_automation.kicad_pro"
with open(pro_path, "r", encoding="utf-8") as f:
    pro = json.load(f)

r = pro["board"]["design_settings"]["rules"]
r["min_through_hole_diameter"] = 0.2
r["min_clearance"] = 0.15
r["min_track_width"] = 0.15
r["min_via_diameter"] = 0.45
r["min_via_annular_width"] = 0.1
r["min_copper_edge_clearance"] = 0.5
r["min_hole_clearance"] = 0.25
r["min_hole_to_hole"] = 0.25

with open(pro_path, "w", encoding="utf-8") as f:
    json.dump(pro, f, indent=2)

pcb_path = r".copperpilot/tmp/staging/unit1_board_setup/candidate/esp32_home_automation.kicad_pcb"
b = pcbnew.LoadBoard(pcb_path)
b.SetCopperLayerCount(4)
b.SetLayerName(pcbnew.In1_Cu, "In1.Cu")
b.SetLayerName(pcbnew.In2_Cu, "In2.Cu")

for d in list(b.GetDrawings()):
    if d.GetLayer() == pcbnew.Edge_Cuts:
        b.Remove(d)

rad = 2.0
W, H = 115.0, 85.0

def mm(x, y):
    return pcbnew.VECTOR2I(pcbnew.FromMM(x), pcbnew.FromMM(y))

segs = [
    ((rad, 0), (W - rad, 0)),
    ((W, rad), (W, H - rad)),
    ((W - rad, H), (rad, H)),
    ((0, H - rad), (0, rad)),
]
for s, e in segs:
    sh = pcbnew.PCB_SHAPE(b)
    sh.SetShape(pcbnew.SHAPE_T_SEGMENT)
    sh.SetLayer(pcbnew.Edge_Cuts)
    sh.SetWidth(pcbnew.FromMM(0.1))
    sh.SetStart(mm(*s))
    sh.SetEnd(mm(*e))
    b.Add(sh)

d45 = rad / math.sqrt(2)
arcs = [
    ((0, rad), (rad - d45, rad - d45), (rad, 0)),
    ((W - rad, 0), (W - rad + d45, rad - d45), (W, rad)),
    ((W, H - rad), (W - rad + d45, H - rad + d45), (W - rad, H)),
    ((rad, H), (rad - d45, H - rad + d45), (0, H - rad)),
]
for s, m, e in arcs:
    sh = pcbnew.PCB_SHAPE(b)
    sh.SetShape(pcbnew.SHAPE_T_ARC)
    sh.SetLayer(pcbnew.Edge_Cuts)
    sh.SetWidth(pcbnew.FromMM(0.1))
    sh.SetArcGeometry(mm(*s), mm(*m), mm(*e))
    b.Add(sh)

pcbnew.SaveBoard(pcb_path, b)
print("UNIT1_SETUP_OK")
