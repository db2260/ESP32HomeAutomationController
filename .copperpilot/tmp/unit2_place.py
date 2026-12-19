import pcbnew

pcb_path = r".copperpilot/tmp/staging/unit2_placement/candidate/esp32_home_automation.kicad_pcb"
b = pcbnew.LoadBoard(pcb_path)

placements = {
    # Mounting holes (4 corners, inset 4.5mm)
    "H1": (4.5, 4.5, 0),
    "H2": (110.5, 4.5, 0),
    "H3": (4.5, 80.5, 0),
    "H4": (110.5, 80.5, 0),

    # --- LOW VOLTAGE ZONE (X = 2 .. 58 mm) ---
    # ESP32-WROOM-32E-N4 at top-left, antenna pointing up, clear of H1 (X >= 8.95)
    "U1": (33.0, 32.0, 0),

    # ESP32 decoupling & EN/IO0 pull-ups (just below U1 courtyard Y >= 44.0)
    "C1": (12.0, 44.5, 0),
    "C2": (16.0, 44.5, 0),
    "C3": (20.0, 44.5, 0),
    "R1": (24.0, 44.5, 0),
    "R2": (28.0, 44.5, 0),

    # 3.3V LDO U2 & bulk caps below U1
    "U2": (24.0, 51.0, 0),
    "C4": (18.0, 51.0, 90),
    "C5": (29.5, 51.0, 90),

    # Prog header J1 on left edge
    "J1": (5.5, 48.0, 0),

    # BME280 header J3 & I2C pull-ups/cap
    "J3": (17.0, 62.0, 0),
    "R3": (31.5, 58.0, 0),
    "R4": (31.5, 61.5, 0),
    "C6": (31.5, 65.0, 0),

    # Tactile switches SW1..SW4 along bottom-left
    "SW1": (14.0, 78.0, 0),
    "SW2": (22.0, 78.0, 0),
    "SW3": (30.0, 78.0, 0),
    "SW4": (38.0, 78.0, 0),

    # Status LED D1 & R5
    "D1": (45.0, 78.0, 0),
    "R5": (45.0, 74.0, 0),

    # Relay 1 & 2 low-voltage MOSFET drivers (Q1, Q2, R6..R9)
    "Q1": (45.0, 47.0, 0),
    "R6": (40.0, 45.0, 0),
    "R7": (40.0, 49.0, 0),

    "Q2": (45.0, 56.0, 0),
    "R8": (40.0, 54.0, 0),
    "R9": (40.0, 58.0, 0),

    # Flyback diodes D2, D3 (near relay coils, LV side of barrier)
    "D2": (52.0, 47.0, 90),
    "D3": (52.0, 56.0, 90),

    # --- ISOLATION BRIDGE ---
    # HLK-5M05 AC-DC module: rot=180 puts DC pins (+5V, GND) at X~56.2 (LV), AC pins at X~89.8 (Mains)
    "PS1": (73.0, 71.5, 180),

    # --- MAINS & RELAY ZONE (X = 62 .. 113 mm) ---
    # Relays K1, K2
    "K1": (66.0, 14.0, 0),
    "K2": (66.0, 32.0, 0),

    # Load terminal blocks J4, J5 on right edge
    "J4": (106.0, 14.0, 270),
    "J5": (106.0, 32.0, 270),

    # Fuses F1 (1A), F2 (5A), F3 (5A)
    "F1": (60.0, 48.0, 0),
    "F2": (91.0, 4.0, 270),
    "F3": (91.0, 31.0, 270),

    # Varistor RV1 & Mains In terminal block J2
    "RV1": (96.5, 72.0, 90),
    "J2": (106.0, 62.0, 270),
}

for fp in b.GetFootprints():
    ref = fp.GetReference()
    if ref in placements:
        x, y, rot = placements[ref]
        fp.SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(x), pcbnew.FromMM(y)))
        fp.SetOrientationDegrees(rot)
    if ref in ("H1", "H2", "H3", "H4"):
        fp.SetBoardOnly(True)
        fp.Reference().SetVisible(False)
    if ref == "PS1":
        fp.Reference().SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(73.0), pcbnew.FromMM(71.5)))
    if ref == "F3":
        fp.Reference().SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(95.0), pcbnew.FromMM(42.0)))
    if ref == "RV1":
        fp.Reference().SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(96.5), pcbnew.FromMM(58.0)))

pcbnew.SaveBoard(pcb_path, b)
print("UNIT2_PLACE_V3_OK")
