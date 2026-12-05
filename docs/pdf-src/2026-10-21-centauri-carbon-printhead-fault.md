# Case study: Centauri Carbon 3D printer — "Printhead anomaly" and ErrorCode 103

_Finalized report, 2026-12-04. My working log is `case-studies/2026-10-21-centauri-carbon-printhead-fault.md` in the bench-lab repo._

| | |
|---|---|
| **Device** | ELEGOO Centauri Carbon (CoreXY, enclosed), bought used for $250 |
| **Reported fault** | Freezes, fails to boot, "Printhead anomaly detected", then ErrorCode 103 (printhead did not heat as expected) |
| **Worked on** | 2026-10-21 to 2026-11-11, most of it waiting for parts |
| **Outcome** | **Fixed.** The mainboard had failed. A known-good board from a donor unit cured it |
| **The twist** | The part everyone blames for these errors, the printhead cable, was fine |

## Result in brief

The printer's reputation and the retailer's guides both point at one cable for these two errors, and I kept it as my lead suspect for three weeks. A swap test with a known-good mainboard proved the board was the fault, and a proper wire-by-wire test then cleared the cable.

**Safety.** The base holds the mains power supply and a mains-heated bed board. I unplugged at the wall before opening it or touching any connector.

---

## Investigation

### Step 1. What the printer did (2026-10-21)

**What I saw**

- At unboxing it would not power on until I reseated the printhead cable on top.
- It worked for about an hour, then failed.
- After that: often only the power light at boot, or a faint logo with the backlight stuck. After many power cycles it booted, but the screen was slow and froze.
- "Printhead anomaly detected", and later ErrorCode 103 at the start of automatic levelling.

**What it meant at the time:** the printhead talks to the mainboard over a single USB-C cable that also carries the heater's power. This model is known for that cable fatiguing where it flexes, and the retailer's guides list it first for both errors. So I suspected the cable.

### Step 2. Rule out what I could reach

| Suspect | What I did | Result |
|---|---|---|
| Dead mainboard | Looked closely at the screen | A faint logo meant it was booting, so I ruled it out. That was too early |
| Screen ribbon cable (nicked edge) | Disconnected the screen | No change |
| Printhead-end connector | Removed the clamp, inspected plug and socket under the microscope, reseated | Clean, fault persisted |
| Heater stuck on (nozzle read 98 °C, then 130 °C) | Compared actual with target temperature | False alarm: I had started a preheat from the screen |
| Mainboard-end connector | Opened the base with the seller's approval and reseated the plug | Fault persisted |

**What it meant:** both ends of the cable were clean and seated, and the fault stayed. That left a break inside the cable as the best fit, and I could not test for it with a multimeter alone: the plug's 24 contacts are too fine to probe.

**A test I rejected:** bypassing the cable with a USB-A lead and an adapter. It would carry only a few of the 24 wires, so a failure would prove nothing, and the adapter could put voltage on a signal line.

### Step 3. The parts that never came, and the donor that did (2026-11-10)

The seller agreed to send a cable and a printhead board. They never arrived. Instead a whole second printer turned up as a donor, with no lid and half its printhead missing.

**What I did:** I powered the donor on by itself.

**Result:** it booted to its screen and showed Error 104, which means it cannot read the nozzle's temperature sensor. With half the printhead missing, that is expected. The bed and chamber sensors read room temperature.

**What it meant:** the donor's mainboard was alive and reading sensors. I now had a known-good board to swap in.

### Step 4. Swap test (2026-11-10 and 11-11)

**What I did:** with both printers unplugged, I photographed and labelled every connector, then moved the donor's mainboard into my printer. I powered on first with the printhead cable unplugged.

**Result:** it booted straight to the screen and reported a printhead error, which is exactly what a healthy board should do with no printhead attached.

**What it meant:** my original mainboard was dead. The one part I had ruled out on the first day was the fault.

### Step 5. Clearing the cable properly

Before reconnecting the old cable to my only good board, I wanted to know it was safe.

**What I did:** I plugged a 24-pin USB-C breakout board onto each end, which gives every wire its own test pad. Then with the multimeter I checked continuity on each wire while flexing the cable, and checked for shorts between pins.

**Result:** every wire continuous, no shorts.

**What it meant:** the cable was fine all along. I reconnected it and it is still in service.

### Step 6. Verification (2026-11-11)

Input shaping, PID tuning and automatic levelling all passed, and I ran a first PLA print the same day. The printer has been in regular use since.

---

## Root cause

The original mainboard had failed. I have not examined it to find out what failed on it; it is bagged and labelled as dead, and may become repair practice.

A failing mainboard explains every symptom by itself: the boot failures, the frozen screen, the lost contact with the printhead and the heating error.

## What I learned

- **A "known issue" is a prior, not a diagnosis.** The model's reputation kept me on the cable while the symptoms that did not fit it, the boot failures and the stuck backlight, pointed at the board.
- **"It boots sometimes" does not clear a mainboard.** A failing board can still show a logo.
- **I test the suspect before replacing it.** Two cheap breakout boards made the cable measurable. Without them I would have replaced a good cable and still had a dead printer.
- **A swap with a known-good part is the cleanest proof.** One part changed and the fault went away.
- When several unrelated functions fail together (boot, display, heating, communication), I look at what they share: the main board or its power.
- I don't run a bypass test that changes the thing being tested.

## Sources

- Jaycar help pages for "Printhead anomaly detected", ErrorCode 103 and Error 104 (retailer guides).
- Printer Hub, Centauri Carbon known issues (third-party, lower-tier).
