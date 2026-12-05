# Case study: Centauri Carbon "Printhead anomaly" / ErrorCode 103

| | |
|---|---|
| **Date** | 2026-10-21 |
| **System** | ELEGOO Centauri Carbon (CoreXY, enclosed), bought used for parts-level price ($250) |
| **Outcome** | open — waiting on replacement printhead cable |
| **Time spent** | — |

## Symptom
- Printer freezes.
- Screen: "Printhead anomaly detected" (check the connection between mainboard and printhead board).
- ErrorCode 103: "The print head didn't heat up as expected."

## Context
- Arrived this way (used). Not opened by me before the first errors.
- Known model issue: the USB-C cable from the mainboard to the printhead flexes on every move with a tight bend radius, and strands fatigue over time. ELEGOO revised the cable from November 2025 (per a lower-tier source, Printer Hub).
- Reseller support (Jaycar) lists the printhead USB-C cable as the first cause of 103 and of "Printhead anomaly"; printhead board and mainboard come after.

## Hypotheses (in the order considered)
| # | Hypothesis | Test | Result |
|---|---|---|---|
| 1 | Internal break in the printhead USB-C cable | Inspected both connectors under the microscope; reseated both ends; wiggled the screwed-in head-end plug | Connectors clean; fault persists. Most likely; confirm by swapping the cable |
| 2 | Plug not seated / intermittent when heat-soaked | Reseated | Fault persists |
| 3 | Printhead (extruder communication) board | Swap if a new cable doesn't fix it | pending |
| 4 | Mainboard | Last resort (per Jaycar guide) | pending |

Note: ELEGOO's own check is to slide the whole head through its travel (especially to the front corner) with the printer on and watch whether the error tracks the movement. The break is usually along the cable, not at the plug.

## Plan
1. **Unplug the printer.** Tie string to the old cable's **mainboard-end** plug before pulling it out through the back-right channel; use the string to pull the new cable down.
2. Install the replacement cable (part 001767). Ask whether it's the **revised** cable; if not, request one from ELEGOO support.
3. Power on → heat the nozzle → run auto-levelling. 103 and "Printhead anomaly" should be gone.
4. Still failing → swap the printhead board (part 001768, also on hand).
5. Replace the stripped bottom-plate screw (2 mm hex; measure with caliper).
6. First print: a printhead USB cable strain relief (Printables, "Centauri Carbon Print Head USB Strain Relief"). **The designer says not PLA** (it sits in the hot zone) → PETG or ASA.

**No printing or firmware updates until the fix is confirmed.**

## Root cause
TBD (expected: fatigued strands in the printhead USB-C cable).

## Fix
TBD.

## Lessons
- Moving cables are wear items; a tight bend radius at a rigid plug is where they fail.
- Intermittent "comms" errors that track motion or heat → suspect the moving cable before the boards.

## Evidence
`docs/img/2026-10-21-centauri-carbon-printhead-fault-<n>.jpg` (connector close-ups, cable routing, error screens).
