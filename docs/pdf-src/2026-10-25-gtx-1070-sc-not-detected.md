# Case study: EVGA GTX 1070 SC Black — "not detected, no fans"

_Finalized report, 2026-11-24. My working log, with every checklist and raw note, is `case-studies/2026-10-25-gtx-1070-sc-not-detected.md` in the bench-lab repo._

| | |
|---|---|
| **Device** | EVGA GeForce GTX 1070 SC Black, 8 GB GDDR5 (P/N 08G-P4-5173-KR), NVIDIA reference-layout PCB |
| **Bought as** | "For parts / not working", final sale, $29.97 shipped |
| **Reported fault** | No display, not present in Device Manager, fans don't spin |
| **Worked on** | 2026-11-06 to 2026-11-23, five bench sessions |
| **Outcome** | **Not economical to repair. I kept it as a rework practice board.** |
| **Root cause** | The memory supply's switching MOSFET (Q13) failed short and connected slot 12 V to the 1.35–1.5 V memory rail. The rail is now shorted with no single faulty part, which points to the GPU and/or several memory chips. |
| **Parts ordered** | None |

## Result in brief

1. PCIe slot 12 V passes through four ferrite beads (**LB12–LB15**) to a filtered 12 V net. I found the beads burnt to balls of metal; they had acted as fuses.
2. That net feeds **Q13**, the dual MOSFET of the **memory supply**. Its high-side switch was shorted, tying 12 V straight to inductor **L3**.
3. L3 feeds the **memory rail**, which supplies the eight GDDR5 chips and the GPU's memory interface. The rail reads about 0.07 Ω to ground even with Q13 removed.
4. When I pushed 5 A (about 1.8 W) into the rail, nothing warmed up, so the short is not one capacitor or one chip.

![Bare PCB, front. Memory supply (dark inductor L3) at the top, right of the GPU; burnt bead corner at the bottom right](../img/2026-10-25-gtx-1070-sc-P35.jpg)

**Method.** I never powered the card from a PC. Every test was either unpowered (resistance, continuity, diode mode) or done with a bench supply set to 1.0 V or less with a current limit. For each step below I state what I did, what I measured, and what it meant.

**Safety.** I wore an ESD strap throughout. On the bench supply I set voltage and current limit before connecting, and never went above the rail's normal voltage. For hot air and the preheater I ventilated, shielded nearby parts and let the board cool before handling it.

**Tools.** KAIWEETS HT118A multimeter, TOMLOV DM9 microscope, Jesverty SPS-3010 bench supply, Plusivo soldering iron, WEP 8858 hot-air station, flat-plate PCB preheater, 99 % IPA.

---

## Investigation

### Step 1. Intake and exterior inspection (2026-11-06)

**What I did:** I photographed the card as received, then inspected the fingers, the power connector and the back of the PCB under the microscope.

**What I found**

- The "warranty void" sticker was torn, so the cooler had probably been off before.
- PCIe fingers and 8-pin connector were clean. Two shorter fingers are the presence-detect pins, normal by design.
- **One burnt small transistor on the back, Q521**, cracked and charred with a soot trail.

**What it meant:** a visible burn, but on a small signal part, not a power part. I needed measurements before drawing any conclusion.

### Step 2. 12 V input at the 8-pin connector (2026-11-06)

**What I did:** I measured resistance from each of the eight pins to ground (the bracket), in both probe directions, with the cooler still fitted.

| Pin group | Reading to ground | Verdict |
|---|---|---|
| 3 × ground | 0.1–0.2 Ω | ground |
| 2 × sense | 34–55 kΩ | cable-detect inputs, normal |
| 3 × +12 V | kΩ range and climbing (first readings 2–109 kΩ, settling at 4–50 kΩ) | **no short** |
| +12 V pins to each other | ≈ 0 Ω | one net, joints fine |

**What it meant:** the 8-pin input is healthy. The differing 12 V values were the input capacitors charging through my meter, not a fault. This reading alone could not show the real problem, which sits on the slot-fed side of the board (see Lessons).

### Step 3. The burnt transistor Q521 (2026-11-06 and 11-20)

**What I did:** I cleaned the soot with IPA, numbered the pads, and measured each pad of Q521 and of its neighbour Q522 to ground, pad to pad, and across the resistor R618 beside it.

| Point | Ω to ground | Diode (red on ground) | Note |
|---|---|---|---|
| Q521 pad 1 | 2 kΩ | 0.7 V | |
| Q521 pad 2 | 0 Ω | 0 V | hard ground |
| Q521 pad 3 | 2 kΩ | 0.7 V | connects to R618 |
| **Q521 pad 1 ↔ pad 3** | **0 Ω** | | **internal short: the part is dead** |
| R618 end to end | 100 Ω | | matches its "101" marking, survived |
| R618 far end ("node B") | 2.1 kΩ | 0.6 V | not on 8-pin 12 V, slot 12 V or slot 3.3 V |
| Q515 pad 1 ↔ pad 3 (healthy reference) | 97 kΩ | 2.85 V | |

| Q521 burnt, with neighbours | Close-up; Q522 is marked S72 | Pad numbering I used |
|---|---|---|
| ![](../img/2026-10-25-gtx-1070-sc-P30.jpg) | ![](../img/2026-10-25-gtx-1070-sc-P31.jpg) | ![](../img/2026-10-25-gtx-1070-sc-P32.jpg) |

**What it meant:** Q521 is a small low-side switch (pad 2 grounded) that failed short. I never settled its type: Q522 is marked S72 (a 2N7002 MOSFET), Q515 looks like an NPN marking, and neither is a proven twin. Its role in the circuit also stayed unknown.

### Step 4. A second damaged part: Q501 (2026-11-20)

**What I did:** going back over my photos, I spotted a transistor twisted off its footprint on the back, next to a cooler screw. I photographed it, lifted it with the soldering iron and measured its bare pads.

| Q501 pad | Ω to ground | Diode |
|---|---|---|
| 1 | 0 Ω | 0 V |
| 2 | 14 kΩ | 0.43 V |
| 3 | 27 kΩ | ≈ open |

| Q501 knocked off its pads | After removal, pads intact |
|---|---|
| ![](../img/2026-10-25-gtx-1070-sc-P33.jpg) | ![](../img/2026-10-25-gtx-1070-sc-P34.jpg) |

**What it meant:** mechanical damage (knocked, not burnt). Removing it changed nothing else on the board, so it was not the cause of the dead card. It was my first surface-mount removal with the iron, and the pads came through undamaged.

### Step 5. A wrong turn: the "missing" resistor R1035 (2026-11-20)

**What I did:** next to Q501, footprint R1035 was empty. One pad connected to the 8-pin 12 V; the other pad and both ends of capacitor C503 read **0 Ω to ground**. A parts list for the sibling GTX 1080 shows a 0.05 Ω resistor fitted there.

**My first conclusion (wrong):** R1035 had been knocked off or had blown like a fuse, with a dead short hiding behind it.

**The check that corrected it:** I compared against a high-resolution photo of an intact reference GTX 1070, which shows **R1035 empty by design**. I withdrew the theory the same evening.

**What it meant:** the 0 Ω on C503 was real and turned out to matter (Step 8), but my explanation was wrong because it rested on a different board's parts list. From here on, I compared anything that looked missing with a reference photo of the same model first.

### Step 6. Cooler off: burn damage on the front (2026-11-21 and 11-22)

**What I did:** I removed the cooler and midplate and photographed the bare board. At the rear, finger-side end I found a burnt corner: four dark blobs in a row between two copper strips, with the solder mask burnt away. I cleaned it and measured it.

![Disassembled: cooler (left), midplate (centre) and the bare board (right)](../img/2026-10-25-gtx-1070-sc-P46.jpg)

| Point | Ω to ground | Connects to slot 12 V? |
|---|---|---|
| Left strip and its pads (L1, L2, Cu1, Cu2) | 2–4.5 MΩ | **yes** |
| Centre strip under the four blobs (A–D) | **0 Ω** | no |
| Pads on the right (R1, R2) | **0 Ω** | no |
| Left strip ↔ centre strip | no continuity | |
| Shunt resistor RS2 beside it | intact | |

| As found | After cleaning | My label map for the readings |
|---|---|---|
| ![](../img/2026-10-25-gtx-1070-sc-P36.jpg) | ![](../img/2026-10-25-gtx-1070-sc-P37.jpg) | ![](../img/2026-10-25-gtx-1070-sc-P38.jpg) |

**What it meant:** the left strip is healthy slot 12 V. The centre strip is either ground or a net shorted to ground. My multimeter could not tell those two apart, because both read 0 Ω.

### Step 7. Reference photo: the blobs are ferrite beads (2026-11-22)

**What I did:** I compared the corner with the reference GTX 1070 front photo.

**What I found:** an intact board has **four ferrite beads, LB12–LB15**, exactly where my card has four balls of melted metal. They sit in parallel between slot 12 V and the centre strip.

**What it meant:** the centre strip is not ground. It is a separate **filtered 12 V net that is shorted to ground**, and the beads burnt open carrying the slot's current into that short. The 0 Ω at C503 from Step 5 belonged to the same net.

### Step 8. Finding the short on the filtered 12 V net (2026-11-22)

**What I did:** I removed the bead remains, soldered a wire to the net, and injected current from the bench supply set to 1.0 V. I mapped the voltage at points around the board, first in volts and then on the millivolt range.

| Setting | Supply shows | At the board | Short resistance |
|---|---|---|---|
| 1 A limit | 0.14 V, 0.998 A | — | ≈ 0.14 Ω including leads |
| 3 A limit | 0.57 V | 0.267 V | ≈ 0.09 Ω, about 0.8 W |

| Point | mV at 3 A | On the shorted net? |
|---|---|---|
| Wire pad | 269.4 | yes |
| Fan header pin 3 | 268.8 | yes |
| C503 live end, R1035 far pad, R1034 (both ends), one U501 pin | 268.1 | yes |
| U19, D6, Q38, Q41, Q502, Q503 | 1.5–45 | no |

| Bead remains removed: 12 V strip and filtered-net strip | My injection wire on the net |
|---|---|
| ![](../img/2026-10-25-gtx-1070-sc-P39.jpg) | ![](../img/2026-10-25-gtx-1070-sc-P40.jpg) |

**What it meant:** injection showed me every member of the net, which resistance mode could not do. But all of them sat within about 1 mV of each other and nothing was warm, so the fault was not a small part on this net. The 0.8 W was going somewhere with more mass.

### Step 9. Following the current into the power stages (2026-11-22)

**What I did:** with 3 A still flowing, I measured both legs of every inductor on the board, then the capacitors beside each memory chip.

| Inductor | mV on its two legs |
|---|---|
| Four GPU core phases (R22) | 1.5 / 1.5 (background) |
| 1R0 and 2R2 (small rails) | 1.5 / 1.5 |
| **L3, heat-darkened, end of the row** | **216.5 / 214.5** |
| Capacitors beside L3, beside all eight memory chips, beside the GPU | 214.2–214.4 |

![Memory supply: heat-darkened inductor L3, dual MOSFET Q13 (marked ZF906) beside it, core-phase inductors above](../img/2026-10-25-gtx-1070-sc-P41.jpg)

**What it meant**

- My injected voltage was passing straight through one power stage: its **high-side switch was conducting when it should be off**. The drop across it, about 50 mV at 3 A, is roughly 17 mΩ, which is what a MOSFET stuck on looks like.
- That stage is the **memory supply**. Its inductor is L3 and its switch is **Q13**, marked ZF906 (Vishay SiZF906 family: a high-side and a low-side MOSFET in one package).
- The memory rail itself sat at 214 mV while taking 3 A: about **0.07 Ω to ground**. The map was flat across every chip, so I could not tell by probing whether that was Q13's own low-side switch or damage on the rail. Q13 had to come off.

### Step 10. Removing Q13 (2026-11-22)

**What I did**

- First attempt, hot air alone at maximum: the part would not release, and when I pushed on it the package broke apart. The board's heavy copper planes carry the heat away.
- Second attempt, flat-plate preheater under the board plus hot air from above: the remains lifted cleanly and I kept all the pads intact.

| Check, unpowered | Before | After |
|---|---|---|
| Filtered 12 V net → ground | ≈ 0 Ω | **a couple of MΩ** |
| Memory rail (L3 legs) → ground | 0 Ω | **still 0 Ω** |

| After my failed hot-air-only attempt | Removed with preheater + hot air |
|---|---|
| ![](../img/2026-10-25-gtx-1070-sc-P42.jpg) | ![](../img/2026-10-25-gtx-1070-sc-P43.jpg) |

**What it meant:** Q13 was the short on the 12 V net; everything else on that net (C503, U501, the fan header) is cleared. But **the memory rail is shorted on its own**, so something on the rail was damaged. This was the test that decided whether I would order parts, and it said no.

### Step 11. Injecting into the memory rail (2026-11-22 and 11-23)

**What I did:** I moved the wire to the live end of capacitor C172 beside L3 and injected into the rail directly, at 1 A and then 5 A. I checked for heat by fingertip and with IPA on all eight memory chips and the GPU.

| Run | Supply shows | Rail voltage | Power in the fault | Rail resistance |
|---|---|---|---|---|
| 1 A | 0.23 V, 1.000 A | 71.2 mV | 0.07 W | 71 mΩ |
| 5 A | 0.79 V, 4.997 A | 365 mV | **1.8 W** | 73 mΩ |

| Observation | Result |
|---|---|
| Capacitors beside L3 (1 A run) | 71.2 mV, equal to the entry point |
| Capacitors beside all eight memory chips (1 A run) | 70.9–71.0 mV, all equal |
| L3's two legs at 5 A | equal (−1.1 mV vs the wire pad) |
| Heat at 5 A | none: IPA dried evenly, GPU and every memory chip cold |

| My wire on C172's live pad | Supply during the 5 A run |
|---|---|
| ![](../img/2026-10-25-gtx-1070-sc-P44.jpg) | ![](../img/2026-10-25-gtx-1070-sc-P45.jpg) |

**What it meant**

- I got the same 71–73 mΩ at 1 A, 3 A and 5 A: this is the short's real size.
- Current flows away from the L3 corner toward the memory and GPU area, so the capacitors beside L3 are not the fault.
- L3's legs being equal means no current runs back toward Q13's pads, which rules out a solder bridge from my rework.
- 1.8 W in one small capacitor would make it too hot to touch, and in one memory chip clearly warm. Nothing warmed, so the power is spread over a large mass: **the GPU, or several chips at once**.

### Step 12. Verdict (2026-11-23)

I closed the case as a practice board. Two optional checks (a finer voltage map and a taped thermocouple) could have told "GPU" from "several memory chips", but they would not have changed my decision, so I did not run them.

---

## Root cause

**What I confirmed by measurement**

- Q13's high-side MOSFET was shorted. The filtered 12 V net read about 0.09 Ω with Q13 fitted and megohms with it removed.
- Ferrite beads LB12–LB15 burnt open between slot 12 V and that net.
- The memory rail is shorted independently of Q13, at 71–73 mΩ.
- No single part takes the current.

**What I think happened**

Q13's high-side switch failed short and put 12 V on a rail whose loads are rated for 1.35–1.5 V. The GPU's memory interface and/or several memory chips failed short, and the beads then burnt. I cannot exclude the reverse order (a load failed first and overloaded Q13) from these measurements; the result is the same either way.

**Why the card was "not detected"**

The memory rail cannot rise above a few millivolts and its supply stage had lost its 12 V input. Without that rail the GPU cannot complete power-up, so nothing answers on the PCIe bus. This is my inference from the measurements; I did not slot-test the card.

**What I could not explain**

- Q521 (burnt, shorted): I did not identify its type or role. A forum repair on a sibling board links that corner to the memory-voltage circuit.
- Q501 (knocked off): mechanical, probably unrelated.

## Repair decision and cost

| Item | Cost |
|---|---|
| Card | $29.97 |
| Parts | $0, none ordered |
| **Total** | **$29.97** |

A repair would need Q13, four ferrite beads, Q521, Q501 and solder-mask repair, **plus** a GPU and/or several BGA memory chips. A working card costs about $78–92 used. Removing Q13 and measuring the rail before buying anything is what kept my cost at the purchase price.

## What I learned

**Method**

- **I now compare with a known-good photo of the same model before proposing a fault theory.** I took an empty footprint for a missing part because a sibling board fits one there. The same reference photo later showed me that the "solder balls" were ferrite beads.
- **Resistance mode cannot tell ground from a net shorted to ground.** Both read 0 Ω. A low, current-limited voltage and a millivolt map can.
- **Next time I will measure every rail inductor to ground as soon as the cooler is off.** The memory rail would have shown about 0 Ω on the first day.
- **Parts near a supply input that look burnt may be beads or fuses that did their job.** I look downstream of them now.
- **Remove the suspect switch and measure what is behind it before ordering parts.**

**Voltage injection**

- I work out the power that reaches the board (board millivolts × amps), not the supply's watt reading. At 1 A into 0.07 Ω only 0.07 W arrives, so "nothing is warm" means nothing.
- Points at the same millivolts as the injection pad are at the source end; lower readings are toward the fault.
- About 2 W with no warm part and evenly drying IPA means the fault is not one small part.
- A thermocouple touching live metal reads false. I tape it to plastic or a chip top.

**Rework**

- Thick multi-layer boards need bottom preheat. Hot air alone did not release Q13.
- I never push a part that has not floated.

**Buying**

- "Not detected, fans don't spin" with a healthy 8-pin reading does not rule out a dead memory rail. The slot-fed side and the low-voltage rails are only visible with the cooler off.

## Sources

- TechPowerUp GTX 1070 review, high-resolution PCB photos (my reference for an intact board).
- repair.wiki, "VMem Rail on Pascal GPUs Explained" (what the memory rail feeds; IPA method).
- Micron MT51J256M32 GDDR5 data brief (1.5 V / 1.35 V supply). I did not verify that this card's chips, marked D9TCB, are this family.
- Forum threads on sibling reference boards (lower-tier; I used them as hints only).
