import os
import shutil
import pcbnew

base = ".copperpilot/tmp/staging/unit2_placement/baseline"
cand = ".copperpilot/tmp/staging/unit2_placement/candidate"
os.makedirs(base, exist_ok=True)
os.makedirs(cand, exist_ok=True)
for f in [
    "esp32_home_automation.kicad_pro",
    "esp32_home_automation.kicad_sch",
    "esp32_home_automation.kicad_pcb",
    "esp32_home_automation.kicad_dru",
]:
    if os.path.exists(f):
        shutil.copy2(f, os.path.join(base, f))
        shutil.copy2(f, os.path.join(cand, f))

b = pcbnew.LoadBoard(os.path.join(cand, "esp32_home_automation.kicad_pcb"))
targets = {"U1", "PS1", "K1", "K2", "F1", "J1", "J2", "J3", "J4", "J5", "RV1", "U2", "Q1", "SW1"}
for fp in sorted(b.GetFootprints(), key=lambda x: x.GetReference()):
    if fp.GetReference() not in targets:
        continue
    bb = fp.GetBoundingBox(False, False)
    pos = fp.GetPosition()
    w = pcbnew.ToMM(bb.GetWidth())
    h = pcbnew.ToMM(bb.GetHeight())
    dx = pcbnew.ToMM(bb.GetCenter().x - pos.x)
    dy = pcbnew.ToMM(bb.GetCenter().y - pos.y)
    pads = [
        (
            p.GetName(),
            p.GetNetname(),
            round(pcbnew.ToMM(p.GetPosition().x - pos.x), 2),
            round(pcbnew.ToMM(p.GetPosition().y - pos.y), 2),
        )
        for p in fp.Pads()
    ]
    print(f"{fp.GetReference():4s} size=({w:.1f}x{h:.1f}) center_off=({dx:.1f},{dy:.1f}) pads={pads[:6]}")
