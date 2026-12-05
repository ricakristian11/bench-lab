# Bench tools

| Tool | Model | Notes |
|---|---|---|
| Multimeter | KAIWEETS HT118A | True-RMS, 6000-count, autoranging; Ω, continuity, diode, capacitance, frequency, NCV; thermocouple for board temp |
| LCR/ESR meter | MESR-100 | Capacitance, inductance, ESR (power-supply caps) |
| Bench DC supply | Jesverty SPS-3010 (0–30 V / 0–10 A) | Switching; CV/CC; short-circuit protection. Used for voltage injection |
| Hot air station | WEP 8858-V | Hot air only; PID temp + air volume |
| Soldering iron | Plusivo 1001A | Adjustable temp; ~330–350 °C for leaded solder |
| Microscope | TOMLOV DM9 (7") | Inspection and fine soldering |
| SPI programmer | CH341A + SOIC8 clip + 1.8 V adapter | GPU/board BIOS read/write; read twice and compare before writing |
| Dim bulb tester | Enclosed series-bulb tester with voltmeter and grounded outlet; 100 W incandescent bulb | First power-up of mains gear. The device goes in the device outlet; no bulb fitted = no power. Acceptance-check with the multimeter before first use |
| Capacitor discharger | 1000 V rated | Always confirm 0 V afterward |
| Screwdrivers / pry kit | Precision kit (Torx, security Torx, hex, Phillips, tri-wing, pentalobe) | Short 4 mm bits = low torque |
| ESD strap | — | Clip to bare frame metal |
| Heat gun | — | Heat shrink/adhesive only, not SMD work |
| PCB preheater | Flat-plate bottom heater (model to fill in) | Bottom preheat for hot-air work on thick boards. Hot air alone could not release the GTX 1070's power MOSFET; with the plate it lifted cleanly |
| Caliper | Digital | Thermal pad thickness, screw sizes, heatsink fin stacks |

## Consumables
Leaded solder, solder wick, no-clean flux paste, thermal paste, 99 % IPA, ESD-safe brush.

## Planned
- 48 V supply (Mean Well LRS-600-48) and a mains relay box, for the [V100 build](bench-pc/v100-sxm3-build.md)
- Low-melt solder, Kapton + aluminum foil tape
- SXM2-to-PCIe adapter board (test fixture for the two V100 16 GB modules in the queue)
- BGA tacky flux; GDDR5 BGA170 / GDDR6 BGA180 stencils + solder balls (only for reballing)
- Thermal pads (measure per card first)
- Thermal camera or freeze spray (optional)
