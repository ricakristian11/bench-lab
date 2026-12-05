# Case study: Centauri Carbon "Printhead anomaly" / ErrorCode 103

| | |
|---|---|
| **Date** | 2026-10-21 (closed 2026-11-11) |
| **System** | ELEGOO Centauri Carbon (CoreXY, enclosed), bought used for a parts-level price ($250) |
| **Outcome** | **fixed** — the original mainboard was the fault; a known-good mainboard from a donor unit cured it. The printhead cable, the first suspect, was fine |
| **Time spent** | not recorded (three weeks elapsed, most of it waiting for parts) |

> **Safety:** the base holds the mains power supply and a mains-heated bed board. Unplug at the wall before opening it or touching any connector.

## Symptom
- At unboxing the printer would not power on until the printhead cable on top was reseated.
- It then worked for about an hour and failed.
- Afterwards: often only the power light at boot, or a faint ELEGOO logo with the backlight stuck. After many power cycles it booted, but the screen was slow and froze.
- Screen: "Printhead anomaly detected. Please troubleshoot the connections between the mainboard and printhead board."
- Later, at the start of automatic levelling: ErrorCode 103, "The printhead didn't heat up as expected."

## Context
- Arrived this way (used). Not opened by me before the first errors.
- The printhead connects to the mainboard with one USB-C cable that carries both data and power, including the nozzle heater's.
- Known model issue: that cable flexes on every move with a tight bend radius, and strands fatigue over time (lower-tier source: Printer Hub). The retailer Jaycar's guides list this cable as the first cause of both "Printhead anomaly" and Error 103, with the printhead board and the mainboard after it.
- So the prior pointed firmly at the cable. That prior turned out to be wrong for this unit.

## Hypotheses (in the order considered)
| # | Hypothesis | Test | Result |
|---|---|---|---|
| 1 | Dead mainboard (no fans, no sound) | Looked closely at the screen | A faint logo was visible, so the board was booting. **Ruled out too early** (see Lessons) |
| 2 | Screen ribbon cable (a nick on its edge) | Disconnected the screen | No change. Unlikely |
| 3 | Printhead-end USB-C connector | Removed the cable clamp (2 × 1.5 mm hex), inspected plug and socket under the microscope, reseated | Contacts clean, no damage; fault persisted |
| 4 | Heater stuck on (nozzle read 98 °C, then 130 °C) | Compared actual against target temperature | False alarm: a preheat had been started by tapping the Extruder tab. It cooled normally once the target returned to 0 |
| 5 | Mainboard-end connector | With the seller's approval, opened the base (10 × 2 mm hex screws, one stripped) and reseated the right-angle USB-C plug on the mainboard | Fault persisted |
| 6 | Printhead cable broken internally (intermittent, worse when warm) | Could not be tested with what I had; matched the known issue and the heat-related Error 103 | Leading suspect for three weeks. **Wrong:** cleared later with breakout boards (row 8) |
| 7 | Mainboard failing | Swap test with a known-good mainboard from a donor unit (2026-11-10/11) | **Confirmed.** The donor's board boots and runs in this printer; the original board is dead |
| 8 | Cable, re-examined after the board was confirmed dead | Two 24-pin USB-C breakout boards, one on each end: continuity on every wire while flexing, no shorts between pins | **Cable is fine.** Kept in service |

**Test I rejected:** bypassing the cable with a USB-A cable and a C adapter. USB-A carries only a few of USB-C's 24 contacts, so missing signals would give a misleading result, and the adapter's built-in resistor could put voltage on a signal line.

## What happened with parts
- The seller agreed in October to send a replacement printhead cable, a printhead board and spare screws. They never arrived.
- Instead the seller sent a whole second printer as a donor (arrived 2026-11-10): no top lid, an incomplete printhead, and a note about a levelling error.
- The donor booted to its screen and showed Error 104 (it cannot read the nozzle temperature sensor), which is expected with half its printhead missing. Bed and chamber read room temperature. That was enough to call its mainboard good.

## Root cause
**The original mainboard had failed.** With the donor's mainboard fitted, every symptom went away. What failed on the board is unknown; it has not been examined. It is bagged and labelled as dead, and may become a board-repair practice piece.

A failing mainboard explains all of it on its own: the boot failures, the frozen screen, the "printhead anomaly" (the board losing contact with the printhead) and the heating error.

## Fix
1. Both printers unplugged at the wall; ESD strap on. Photographed and labelled every connector on both boards.
2. Moved the donor's mainboard into this printer.
3. First power-on with the printhead cable unplugged: it booted to the screen with a printhead error, which was the expected pass.
4. Tested the original cable with breakout boards (row 8), then reconnected it.
5. Calibration passed on 2026-11-11: input shaping, PID tuning and automatic levelling. First PLA print the same day.

Since then the printer has had a multi-material feeder and a printed enclosure added. The donor unit was later returned to working order with a new mainboard from ELEGOO.

## Lessons
- **A "known issue" is a prior, not a diagnosis.** The model's reputation for cable failures kept the cable as the lead suspect for three weeks, while the symptoms that did not fit it (boot failures, a stuck backlight, a slow screen) pointed at the board.
- **"It boots sometimes" does not clear a mainboard.** I ruled the board out on day one because a faint logo appeared. A failing board can still boot.
- **Test the suspect before replacing it.** Two cheap breakout boards made every wire in the cable measurable. Without them I would have replaced a good cable and still had a dead printer.
- **A swap with a known-good part is the cleanest proof.** One part changed, the fault went away.
- Symptoms that hit several unrelated functions at once (boot, display, heating, communication) point at what they share: the main board or its power.
- Don't run a bypass test that changes what is being tested. A partial cable would have produced a misleading result.
- Moving cables are still wear items. A printed strain relief for this cable is planned (PETG or ASA, not PLA, because it sits in the hot zone).

## Evidence
No photos were added to this repo for this case. Sources used: Jaycar help pages for "Printhead anomaly detected", ErrorCode 103 and Error 104 (retailer); Printer Hub's known-issues page (third-party, lower-tier).
