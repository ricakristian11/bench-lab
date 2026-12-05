# Case study: EVGA GTX 1070 SC Black — "not detected, no fans"

_Repo: `bench-lab/case-studies/2026-10-25-gtx-1070-sc-not-detected.md`. Adapt headings to `templates/case-study-template.md` if they differ._
_Status: **CLOSED 2026-11-23 — PRACTICE BOARD.** Root cause traced to the memory supply (shorted MOSFET Q13, burnt input beads, memory rail shorted at ≈ 0.07 Ω with no single faulty part). Not economical to repair; no parts ordered. Short version: section 1a. Photos: section 13._

> **Privacy (repo rule):** no seller names, order numbers or serial numbers in this file or its photos. Crop/blur the serial sticker before committing photos.

---

## 1. Summary
| Field | Value |
|---|---|
| Device | EVGA GeForce GTX 1070 SC Black, 8 GB GDDR5 (P/N 08G-P4-5173-KR) |
| Acquired | eBay, "for parts / not working", from a large refurbisher. Final sale |
| Cost | $29.97 shipped |
| Working value | ~$78–92 used (Oct 2026) |
| Arrived | 2026-10-25 |
| Started | 2026-10-25 |
| Finished | 2026-11-23 |
| Outcome | **PRACTICE BOARD** — memory rail shorted after slot 12 V reached it; GPU and/or memory chips damaged (most likely). Card never powered on the bench |

## 1a. Result in brief (written at close-out, 2026-11-23)
**Failure chain, in the order power flows**
1. PCIe slot 12 V → four ferrite beads **LB12–LB15** → "filtered slot 12 V" net. The beads were found burnt to balls of metal (they acted as fuses). 📷 P36, P37, P39
2. Filtered 12 V → **Q13** (dual MOSFET, marked ZF906 = Vishay SiZF906 family), the switch of the **memory supply**. Its high-side MOSFET was shorted, so the 12 V net was tied straight to inductor **L3**. 📷 P41
3. L3 → **memory rail** (1.35–1.5 V in normal use; feeds the eight GDDR5 chips and the GPU's memory interface). The rail measures ≈ 71–73 mΩ to ground, with Q13 removed. 📷 P43, P44
4. 5 A (≈ 1.8 W) injected into the rail warmed nothing: no single capacitor or chip is the short → the damage is in the GPU and/or spread over several memory chips. 📷 P45

**Also found (not part of the chain, or not explained):** Q521 on the back burnt and shorted pad 1 ↔ 3 (📷 P30–P32); Q501 on the back knocked off its pads, removed (📷 P33, P34).

![Bare PCB, front. Memory supply (L3, Q13) at the top, right of the GPU; burnt bead corner at the bottom right](../docs/img/2026-10-25-gtx-1070-sc-P35.jpg)

| Burnt bead corner (cleaned) | Memory supply: L3 (dark) and Q13 | Q13 removed, pads intact |
|---|---|---|
| ![](../docs/img/2026-10-25-gtx-1070-sc-P37.jpg) | ![](../docs/img/2026-10-25-gtx-1070-sc-P41.jpg) | ![](../docs/img/2026-10-25-gtx-1070-sc-P43.jpg) |

## 2. Reported symptoms (seller)
- No display from any port.
- **Not present in Device Manager.**
- Fans don't spin.
- Cause unknown.

**Note:** the ACX 3.0 cooler can stop its fans at low temperature, so "fans don't spin" alone proves nothing. "Not detected" is the real clue.

## 3. Hypotheses (ranked before testing)
1. **Short on a power rail** (12V input, GPU core, or memory), often a failed power MOSFET. Known weak area on this EVGA generation.
2. **Open fuse** on the 8-pin or PCIe-slot 12V input.
3. Dead GPU core or corrupted BIOS (harder; only after 1–2 are ruled out).

**Analogy:** this session is "reproduce and read the logs" before changing any code. Every measurement gets written down, even boring ones.

## 4. Tools
- KAIWEETS HT118A multimeter (Ω, continuity, diode modes)
- TOMLOV DM9 microscope
- ESD wrist strap
- Precision screwdriver kit + screw mat, phone camera
- Later sessions: Jesverty SPS-3010 bench supply, Plusivo iron, WEP 8858-V hot air
- 99% IPA + ESD brush (owned)
- **Not owned yet (needed later):** thermal pads (measure thickness first)

## 5. Safety
- **The card stays unpowered for this whole session.** No PSU, no bench supply.
- Resistance/continuity/diode modes only. Never use those modes on anything powered.
- ESD strap clipped to bare, unpainted metal (not the card itself).
- Work on a non-carpeted surface; keep screws on the mat.

---

## 6. Session 1 — Intake (unpowered, multimeter only)

### Step 1 — Document as received
- 📷 **P01** Card in packaging, as opened.
- 📷 **P02** Front (fan side).
- 📷 **P03** Back (backplate/PCB side), whole card.
- 📷 **P04** Bracket/ports end.
- 📷 **P05** Top edge with the power connector.
- 📷 **P06** PCIe gold fingers, close-up.
- 📷 **P07** Serial/model sticker (**keep private, don't commit**).
- Record: anything rattling when gently tilted? Any burnt smell?

### Step 2 — Exterior inspection (microscope)
Check and note each:
- [ ] **PCIe fingers:** burns, scorch, heavy scratches, missing gold. 📷 **P08** if anything found.
- [ ] **8-pin connector:** melted plastic, darkened pins, bent pins. 📷 **P09** close-up straight into the connector.
- [ ] **Back of PCB behind the power connector:** brown/black halos, bulged parts. 📷 **P10**.
- [ ] **Screws:** all present, heads not chewed (chewed = someone opened it before). 📷 **P11** if any are damaged or missing.

### Step 3 — 12V input resistance (cooler still on)
**Goal:** is the 12V input shorted? This is the first gate.

1. Multimeter to **continuity** mode. One probe on the **metal bracket** (ground).
2. Touch each of the **8 pins** inside the 8-pin connector.
   - **Should beep: 5 pins** (ground).
   - **Should NOT beep: 3 pins** (the 12V pins).
   - **All 8 beep** → the 12V input is shorted to ground. That's your first finding.
3. Switch to **Ω (resistance)**. Black probe on bracket, red probe on a **12V pin**. Wait ~5 s (the reading may climb as capacitors charge). Record the settled value.
4. **Swap the probes** (red on bracket, black on 12V pin). Record again.
5. 📷 **P12** Meter display + probes in place (one photo per reading is ideal).

| Measurement | Red→12V / Black→GND | Swapped | Notes |
|---|---|---|---|
| 8-pin 12V to ground | ___ Ω | ___ Ω | |

**How to read it:**
- **Near 0 Ω (under ~5 Ω):** short on the 12V input. Likely a shorted high-side MOSFET or input capacitor. Go to Session 2 (voltage injection).
- **Hundreds of Ω or more, often climbing:** no hard short on 12V. Continue to Step 4.

### Step 4 — Remove the cooler
- 📷 **P13** Backplate screws before removal (shows which screws go where).
- Remove the screws, sort them on the mat **in the same pattern** as they came out. 📷 **P14** Screw mat.
- Lift the cooler gently. Thermal pads may stick to either side; don't pull them hard.
- 📷 **P15** Cooler underside: **where every thermal pad sits** (you'll need this to reassemble).
- 📷 **P16** Front of bare PCB, whole board.

### Step 5 — Bare-board inspection (microscope)
- [ ] **Power section** (row of grey square chokes + small black MOSFETs next to them, near the power connector): cracked, burnt, or bulged parts. 📷 **P17** Wide shot of power section. 📷 **P18+** Close-up of anything suspicious.
- [ ] **Small fuses** near the 8-pin connector and near the PCIe fingers (tiny parts, often labeled with an "F" on the board). 📷 **P19**.
- [ ] **Around the GPU core:** missing tiny components, cracked core corners. 📷 **P20**.
- [ ] **Memory chips (8×):** read the markings (Samsung / Micron). 📷 **P21** one chip's marking.
- [ ] Old thermal paste: dry/crusty or OK. Note only.

### Step 6 — Fuse continuity
- Continuity across each fuse found in Step 5. **Beep = good. Silent = blown.**

| Fuse location | Beeps? |
|---|---|
| Near 8-pin | |
| Near PCIe slot | |

A blown fuse with **no short** behind it can be the whole fault. A blown fuse **with** a short behind it means the short blew it; fix the short first.

### Step 7 — Rail resistances (bare board)
**How to find a rail:** each grey choke (inductor) feeds one rail. The side of the choke **away from the MOSFETs** is the rail output. Ground = a mounting-hole ring or the bracket.

- Black probe on ground, red probe on the choke output. Record. Swap probes, record again.
- Also take a **diode-mode** reading (red on ground, black on rail). Healthy rails give a stable value (e.g., 0.2–0.5 V). **Near 0.000 = short.**
- 📷 **P22** One photo marking which choke you measured for each rail.

| Rail | Where measured | Ω (normal) | Ω (swapped) | Diode mode | Notes |
|---|---|---|---|---|---|
| GPU core (VDDC) | largest group of chokes | | | | |
| Memory (FBVDD) | 1–2 chokes near memory | | | | |
| Other small rails | small chokes | | | | |
| PCIe slot 12V | (ask me for finger positions first) | | | | |

**Important:** the GPU core rail normally reads **low** (a few ohms or less), so a low core number is **not automatically a short**. Exact healthy values for this card are **UNVERIFIED**; record your numbers and we'll compare against references before deciding.

### Step 8 — Decide the next session
| Finding | Next |
|---|---|
| 12V input shorted | Session 2: voltage injection on 12V (bench supply, low V, current-limited). Find the part that heats. |
| Core or memory rail near 0 Ω / 0.000 in diode | Session 2: voltage injection on that rail, **at or below its normal voltage** (~1 V for core). |
| Blown fuse, no short | Replace fuse (Plusivo iron), re-measure, then first power-up in the bench PC. |
| Nothing found | Reassemble, wait for the bench PC, test in the slot with the iGPU driving the display. |

**Stop here for Session 1.** No power of any kind until we've reviewed the numbers together.

---

## 6a. Session 1 results (2026-11-06, Steps 1–3)

### Step 1 — As received
- Arrived in a pink anti-static bag with a seller inventory tag (crop the tag before committing photos).
- P/N sticker confirms **08G-P4-5173-KR** (GTX 1070 SC Black, ACX 3.0). BIOS sticker: **86.04.50.40.74**. Serial / CN stickers → photos in `private/` only.
- "Warranty void if removed" sticker is torn → someone may have had the cooler off before.

### Step 2 — Exterior (microscope)
- **PCIe fingers:** clean, no burns. Two fingers look shorter than the rest: one at the bracket end of the short segment and the second-to-last at the far end of the long segment. Those positions match the PCIe **presence-detect pins (PRSNT1# / PRSNT2#)**, which are made shorter by design so they connect last. The ragged little tails at the finger tips are plating stubs from manufacturing. → **Normal, not damage** (spec text not opened; based on standard PCIe pinouts).
- **8-pin connector:** clean, no melting or dark pins.
- **⚠️ Back of PCB, near the BIOS sticker / J501:** one **burnt small component** (designator starts with **Q52_**, probably a small MOSFET or transistor). The package is cracked and charred, with a soot trail running down from it. Neighbors: Q518, Q520, Q522, Q523, R618, U502. Exact circuit (fan control? power sequencing? aux rail?) is **UNVERIFIED** (no schematic yet).
- Other dark smudges on the back between the core and the memory: probably thermal-pad oil or dirt; check under the microscope after IPA cleaning.

### Step 3 — 8-pin resistance (cooler on, unpowered)
Order measured: top row left→right, then bottom row right→left. The readings fit the standard 8-pin layout exactly (pin mapping inferred from the readings; UNVERIFIED against a schematic):

| Pos. | Inferred pin | Red→GND, black→pin | Swapped | Meaning |
|---|---|---|---|---|
| Top 1 | 8 GND | 0.2 Ω | 1.9 Ω | ground ✅ |
| Top 2 | 7 GND | 0.2 Ω | 2.5 Ω | ground ✅ |
| Top 3 | 6 Sense0 | 45.22 kΩ | 54.67 kΩ | cable-detect input (the cable grounds it; on the card it's a detection input, not a hard ground) ✅ |
| Top 4 | 5 GND | 0.1 Ω | 3.6 Ω | ground ✅ |
| Bottom 1 | 1 +12 V | 3.980 kΩ | 3.885 kΩ | no short ✅ (still climbing) |
| Bottom 2 | 2 +12 V | 109.3 kΩ | 104.8 kΩ | no short ✅ |
| Bottom 3 | 3 +12 V | 2.345 kΩ | 3.109 kΩ | no short ✅ (still climbing) |
| Bottom 4 | 4 Sense1 | 34.16 kΩ | 42.95 kΩ | cable-detect input ✅ |

- **Result: the 12 V input from the 8-pin is NOT shorted** (all three 12 V pins read kΩ, none near 0 Ω).
- The three 12 V pins are the same copper on the card, so they should read the same value. They differ only because the input capacitors were still charging (readings climbing) when each photo was taken.
- **Correction to Step 3:** "5 pins beep" is the cable-side expectation. On the card, expect **3 hard grounds (~0 Ω), 2 sense pins (tens of kΩ), 3 × 12 V (kΩ and climbing)**. A short chirp on a 12 V pin in beep mode is the capacitors charging, not a short.

### Follow-ups added before Step 4
- [X] **3b. Settled 12 V value:** pins 2 and 3 settled ~4–5 kΩ; pin 1 climbed to ~40–50 kΩ. Since 3c proves they're one net, the difference is measurement order/capacitor charge state and meter autoranging, not a fault. Conclusion: **12 V input healthy (kΩ range, no short)**.
- [X] **3c. 12 V pins to each other:** all ~0 Ω → one net, connector joints OK.
- [X] **3d-1. Designator:** burnt part is **Q521** (📷 P10b taken 2026-11-06 23:16).
- [X] **3d-2. Cleaned** with 99% IPA + brush (2026-11-06 23:28). 📷 P10c set (4 microscope shots + 1 phone close-up). Soot trail removed. Under the package the solder mask is burnt off (exposed copper/discolored laminate). Footprint looks like a **3-pad SOT-23-style part** (two pads on the Q520/Q523 side, one on the Q522 side): to be confirmed under the microscope. Neighbors: R618 (marked "101" = 100 Ω), a "0"-marked 0 Ω jumper, Q522 (SOT-23-style, marking starts "S"), Q520 (6-pin, marked "609 D:P"?).

#### 3d-3. Measurement session plan (next session, card UNPOWERED)
**Setup**
1. ESD strap on. Card back-side up under the microscope, stable (no rocking).
2. Black lead (COM) clipped or held on **ground**: the bracket, or the copper ring around a PCB screw hole. Use the finest probe tips you have; brace your wrist on the bench.
3. Number Q521's pads on P10c (e.g., pad 1 = top-left, pad 2 = top-right, pad 3 = bottom). Write the numbering on the photo so the readings stay traceable.

**A. Each Q521 pad to ground** (repeat for every pad)
- Ω: red on pad, black on ground, wait ~5 s, record. Swap probes, record again.
- Diode mode: **red on ground, black on pad** (GPU-repair convention). Record the value: 0.000 = short to ground; ~0.2–0.7 = normal semiconductor junction; OL = open/no path.

**B. Pad to pad** (1↔2, 2↔3, 1↔3), continuity mode. A beep between pads = the burnt package is shorted internally (common failure).

**C. Where does each pad go?** Continuity from each pad to:
- an 8-pin **12 V** pin (beep = this part switches 12 V);
- the two leads of **R618** (which pad is it wired to?);
- the PCIe **+3.3 V** fingers: back side, 9th and 10th finger counted from the bracket end (A9/A10; UNVERIFIED side assignment, see the presence-pin note in Step 2).

**D. R618 itself:** Ω across its two ends. Marked 101 = 100 Ω, so in-circuit expect ≤100 Ω. A reading of OL means it burned open too.

**E. Twin:** find the intact part with the **same body size and same pad layout** (Q522 is the first candidate). 📷 P10d of its marking code at max zoom. Repeat A and B on it, with pads numbered the same way.

**F. Neighbors:** inspect the small parts directly touching the burn (left side of Q521) for cracks or discoloration; tilt the microscope for a side view. Also measure Ω between pads that sit on the charred laminate (carbonized board can conduct).

| Q521 pad | Ω to GND (normal / swapped) | Diode (red GND, black pad) | Beeps to 8-pin 12 V? | Beeps to R618 end? | Twin Q___ same pad: Ω / diode |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |

| Check | Result |
|---|---|
| Pad 1↔2 / 2↔3 / 1↔3 continuity | |
| R618 Ω | |
| Twin designator + marking code | |

#### 3d-3 results (2026-11-20, card unpowered)
Pad numbering (📷 **P32**, `docs/img/2026-10-25-gtx-1070-sc-P32.jpg`): pads 1 and 2 are the pair on the side away from the "Q521" label (1 = top-left, 2 = bottom-left); pad 3 is the single pad next to the label. Q522 numbered the same way. R618 end A = the end nearest Q521; end B = the far end.

| Pad | Ω to GND | Diode (red on GND) | Notes |
|---|---|---|---|
| Q521 pad 1 | 2 kΩ | 0.7 V | |
| Q521 pad 2 | 0 Ω | 0 V | **hard ground** |
| Q521 pad 3 | 2 kΩ | 0.7 V | beeps to R618 end A |
| Q522 pad 1 | 2 kΩ | 0.7 V | |
| Q522 pad 2 | 8.8 kΩ | 0.5 V | not ground → Q522 is **not** a true twin |
| Q522 pad 3 | drifting 50 kΩ–2 MΩ | 0.5 V | |

| Check | Result |
|---|---|
| **Q521 pad 1 ↔ pad 3** | **0 Ω → internal short. Q521 is dead.** |
| R618 A ↔ B | 100 Ω (matches its "101" marking; R618 survived) |
| Q521 pad 3 ↔ R618 B | 100 Ω (through R618) |
| Any Q521 pad ↔ 8-pin 12 V | no beep |
| Q521 ↔ Q522, same-number pads | no beep |
| R618 end B → GND | 2.1 kΩ both ways; diode 1.2 V (black on GND), 0.6 V (red on GND) |
| R618 end B → 8-pin 12 V | 30 kΩ and climbing → **not** on the 8-pin 12 V net |
| R618 end B → J501 | no beep (J501 is an unpopulated 2-hole footprint) |

**Interpretation**
- Q521 = small 3-pin switch with pad 2 grounded (a "low-side" switch). On the standard SOT-23 pinout that makes pad 1 the control pin (gate/base) and pad 3 the switched pin (drain/collector): pinout **UNVERIFIED** until the part is identified.
- Its switched pin reaches "node B" through R618 (100 Ω). Node B's destination is still unknown.
- The 2.1 kΩ at node B is probably **not** node B's own value: 2.0 kΩ (pad 1's net) + 100 Ω (R618) = 2.1 kΩ, i.e. the meter is looking backwards through R618 and the shorted Q521. Q522 pad 1 also reads 2 kΩ / 0.7 V, which suggests that ~2 kΩ belongs to the control-pin circuit. Node B can only be measured honestly once Q521 is off the board.
- Working theory (**UNVERIFIED**): with control pin and switched pin welded together, whatever signal drives Q521 is now tied to node B through 100 Ω. If that signal is part of power sequencing, the card never starts → "not detected, no fans".

**Still to do (unpowered)**
- [ ] R618 end B → PCIe slot power fingers (back side = Side A: A2/A3 = +12 V, A9/A10 = +3.3 V; self-check A4 = GND first).
- [ ] Find a true twin: a 3-pad part of the same size whose pad 2 reads 0 Ω to ground (candidates Q515, Q518, Q523). 📷 its marking.
- [ ] Bare-board check (Step 4–5): what sits on the front side behind Q521?

#### 3e. Second damaged part found: Q501 (2026-11-20, owner spotted it)
- **Location:** back of PCB, next to a cooler screw, in the cluster Q501 / Q502 / Q503 / RS501 / C503 / R1035 / U501. 📷 phone close-ups + microscope shot.
- **Observation:** Q501's body is twisted off its footprint and tilted toward Q502; it appears to hang on one leg (left pad). Looks **mechanical** (knocked), not burnt: to be confirmed under the microscope. Q501 is visibly smaller than Q502.
- **R1035:** its two pads may be bare (no resistor body visible in the photos): **check**.
- **Part IDs from a forum reply about a GTX 1080 FE (lower-tier source, different card on the same reference-PCB family → UNVERIFIED for this board):** Q501 = RJU003N03 (N-MOSFET, SOT-323); Q502 = MMBT2222A (SOT-23; that is an NPN bipolar transistor); C503 = 22 µF 16 V; R1035 = 0.05 Ω 0805.
- **Rule:** do not bend Q501 back. Photos → pad measurements → lift it off with the iron → inspect pads → test the part off-board → re-solder flat or replace.
- [ ] 📷 Q501 straight down + tilted from two sides (legs, pads, marking code).
- [ ] Is R1035 fitted? 📷 + continuity across its two pads.
- [ ] Q501's three **pads** (not the legs): Ω and diode to ground. Same for Q502 and Q503.

#### 3f. Results + fill-in tables (2026-11-20 evening, card unpowered)
**Results so far**
- Finger self-checks passed (back side: finger 4 ↔ ground beeps; 2 ↔ 3 beep; 9 ↔ 10 beep).
- R618 end B and Q521 pad 1: **no beep to slot 12 V** (finger 2). Node B is on neither 12 V net.
- **R1035: no part fitted, no continuity between its two pads.** Pads look ragged/grainy under the microscope (torn-off look, not the smooth dome of a never-populated pad) → **probably knocked off** together with Q501. Confirm against a reference photo of an intact board.
- **Q501:** 📷 straight-down + tilted shots taken. Body is rotated and tipped on its edge; a copper-colored spot shows at the upper-right pad (snapped leg end or stripped pad: decide after removal).

**Pad numbering rule (works for every 3-pad part):** turn the view so the side with **two pads faces you** and the single pad points away. Pad 1 = left of the pair, pad 2 = right of the pair, pad 3 = the single pad. (This matches the Q521 pad map.)

**Table A — pad readings** (Ω: red on pad, black on ground. Diode: red on ground, black on pad.)

| Part / pad | Ω to GND | Diode | Beeps to 8-pin 12 V? | Notes / marking code |
|---|---|---|---|---|
| Q502 pad 1 | | | | marking: |
| Q502 pad 2 | | | | |
| Q502 pad 3 | | | | |
| Q503 pad 1 | | | | marking: |
| Q503 pad 2 | | | | |
| Q503 pad 3 | | | | |
| R1035 pad next to its label | | | | |
| R1035 other pad | | | | |
| C503 end nearest R1035 | | | | |
| C503 other end | | | | |
| Q501 pad 1 *(after removal)* | | | | marking: |
| Q501 pad 2 *(after removal)* | | | | |
| Q501 pad 3 *(after removal)* | | | | |

**Table B — what connects to what** (continuity mode: beep / no beep)

| From | To | Result |
|---|---|---|
| R1035 pad next to its label | 8-pin 12 V pin | |
| R1035 pad next to its label | slot 12 V (back finger 2) | |
| R1035 other pad | 8-pin 12 V pin | |
| R1035 other pad | slot 12 V (back finger 2) | |
| R1035 pad next to its label | each C503 end | |
| R1035 other pad | each C503 end | |
| R1035 each pad | Q502 pads 1 / 2 / 3 | |
| R618 end B | slot 3.3 V (back finger 9) | |
| Q521 pad 1 | slot 3.3 V (back finger 9) | |

**Table C — slot rails and twin search for Q521**

| Check | Value |
|---|---|
| Slot 12 V (back finger 2) → GND, Ω | |
| Slot 3.3 V (back finger 9) → GND, Ω | |
| Q515 pad 2 → GND, Ω (0 Ω = twin candidate) + marking | |
| Q518 pad 2 → GND, Ω + marking | |
| Q523 pad 2 → GND, Ω + marking | |

#### 3g. Table A–C results (2026-11-20 ~21:40) → **hard short found behind R1035**
| Point | Ω to GND | Diode | Notes |
|---|---|---|---|
| Q502 pad 1 | 900 Ω | 0.3 V | |
| Q502 pad 2 | 14 kΩ | 0.43 V | same as pad 3 → check pad 2 ↔ 3 directly |
| Q502 pad 3 | 14 kΩ | 0.43 V | |
| Q503 pad 1 | 0 Ω | 0.002 V | ground **or** the shorted node (cannot tell yet) |
| Q503 pad 2 | 1.5 MΩ, falling | 1.7 V | |
| Q503 pad 3 | 250 kΩ, rising | 0.6 V | |
| R1035 pad next to its label | 4 kΩ, rising (corrected 21:46; first reading of 1.5 MΩ was a probe slip onto C503) | 0.45 V | **beeps to 8-pin 12 V** → input side; value matches the 8-pin 12 V net (4–5 kΩ) |
| **R1035 other pad** | **0 Ω** | **0.002 V** | **shorted to ground** |
| **C503, both ends** | **0 Ω** | **0.002 V** | a capacitor must never read 0 Ω on both ends |

| Connection | Result |
|---|---|
| R1035 label pad → 8-pin 12 V | beep |
| R1035 label pad → slot 12 V / C503 | no |
| R1035 other pad → 8-pin 12 V / slot 12 V | no |
| R1035 other pad → C503 (both ends) | beep |
| R1035 pads → Q502 pads | no |
| R618 end B, Q521 pad 1 → slot 3.3 V | no |

| Check | Value |
|---|---|
| Slot 12 V → GND | 4 MΩ, falling (no short) |
| Slot 3.3 V → GND | 1 MΩ, falling (no short) |
| Q515 pad 2 → GND | 0 Ω → **twin candidate for Q521** (need its marking) |
| Q518 | 6-pin part, not a twin: dropped |
| Q523 pad 2 → GND | 8.8 kΩ; Q523 (also Q517, Q520) looks like an **empty footprint**: dropped |

**Interpretation**
- R1035 sat between the 8-pin 12 V input and a filtered node ("node X") that carries C503. **Node X is a dead short to ground.**
- With R1035 gone, the short is cut off from the 8-pin, which is why Step 3 found the 12 V input healthy.
- R1035 either burned open like a fuse or was removed. Either way: **do NOT fit a new R1035 and do NOT power the card until the short is found** (it would put 12 V straight into a short).
- Prime suspect: **C503** (ceramic capacitor right beside the knocked Q501; a cracked ceramic cap fails short). Other candidates: anything else on node X, including the fan/LED harness if node X feeds it (UNVERIFIED).
- Q522 marking looks like "S72" in the phone photo (to be confirmed under the microscope). Datasheets list S72 as a 2N7002 marking (60 V N-MOSFET, SOT-23).

**Follow-up checks (2026-11-20 ~22:00)**
- Re-check after the probe slip: R1035 other pad and both C503 ends **still 0 Ω** to ground → short confirmed.
- Q502 pad 2 ↔ pad 3: 2 MΩ, falling → **not shorted**.
- Q515 pad 1 ↔ pad 3: 97 kΩ, diode 2.85 V → not shorted (healthy reference; Q521 reads 0 Ω on the same test).
- C503 📷: no visible crack or chip (cracks are often hidden underneath, so this does not clear it).
- Q522 marking: **"S72" + one unreadable symbol** (S72 = 2N7002 per datasheets; the 4th character is typically a date/lot code).
- Q515 marking: only a **"P"** readable → inconclusive. "1P" is the MMBT2222A (NPN) code, so Q515 may be an NPN, not the same part as Q521. Re-shoot with side lighting.
- Idea to test at Q501 removal: the displaced Q501 body/legs may be **bridging node X to ground**. Re-measure node X immediately after lifting it.

**Next**
- [X] Q502 pad 2 ↔ pad 3, Ω directly.
- [X] 📷 C503 under the microscope: hairline cracks, chipped corners, discoloration.
- [ ] 📷 Q515 marking with side lighting; read Q521's marking on a reference photo of an intact board.
- [ ] Lift Q501 (iron) → **re-measure node X at once** → measure its pads, test the part.
- [ ] Cooler off, unplug fan/LED cables, re-measure node X (R1035 other pad → GND). Still 0 Ω → remove C503 and re-measure, or inject ≤1 V current-limited and find the warm part.

#### 3h. Q501 removed (2026-11-20 ~22:35)
- Q501 lifted with the iron; part kept on tape (labeled). 📷 bare pads, part, Q515/Q522 markings, Q521 close-up.
- **Node X (R1035 far pad) still 0 Ω after removal → Q501 was not the short.**
- Pads look intact in the photo (left single pad + two right pads; solder ball on the upper-right pad to be wicked off later).

| Q501 pad | Ω to GND | Diode | Note |
|---|---|---|---|
| 1 | 0 Ω | 0 V | ground or node X (cannot tell while the short exists) |
| 2 | 14 kΩ | 0.43 V | same values as Q502 pads 2 and 3 → probably the same net |
| 3 | 27 kΩ | 3 V (≈ open) | |

- Markings: Q502 = **"W1P"** (1P = MMBT2222A code → supports the forum ID for Q502). Q515 = "P" plus a stroke, probably also a "1P"-type NPN → **not** proof of Q521's type. Q522 = "S72" + small stacked characters (date/lot code) = 2N7002.
- Q521 type still open (2N7002 like Q522, or NPN). Settle it from a reference photo of an intact board.
- Pattern match (community wiki, different designators → UNVERIFIED for this board): on GTX 1070s a short on the 5 V converter can blow its 12 V input resistor open; symptoms dead card / no picture / no fan spin.

**Next: Step 4 (cooler off)** with two extra readings: node X → GND before and after unplugging the fan + LED cables. Then 📷 the front side behind the R1035/C503 corner and behind Q521. Still 0 Ω → remove C503 and re-measure; then current-limited injection.

#### 3i. Reference-photo check (2026-11-20 ~22:50) → **R1035 theory withdrawn**
- TechPowerUp's high-res back photo of a reference GTX 1070 shows **R1035 empty there too** → it is unpopulated **by design** on the 1070 (the forum part list was for a GTX 1080 FE, where it is fitted). Sections 3f/3g/3h called it "knocked off / blown fuse": **that was wrong.**
- Consequence: on this card the 8-pin 12 V was never connected to "node X" through R1035. The 0 Ω on R1035's far pad and on both ends of C503 is therefore **not** a short hiding behind a blown link. Status: **open question** (possibly how the 1070 build straps this unused circuit to ground, possibly a real short on a net nothing feeds). All three input rails read healthy, so it is parked, not chased.
- Region diff against the reference photo (same silkscreen and layout): empty on both = R1035, Q505, Q517, Q520, Q523, U502, R543; fitted on both = C503, R1034, U501, Q502, Q515, Q518, Q522, R618. **Real differences on this card: Q501 (knocked; removed 11/20) and Q521 (burnt, shorted).**
- Q515 marking under the microscope: "LP" + a tiny symbol (1 or 4?) → not decoded. Q521 too dark to read in the reference photo → type still open.
- Known from other owners (forum posts, no part IDs): the Q521/Q522/R618 corner gets knocked off on several GTX 1070/1080 cards.

**Next**
- [ ] Owner's own "spot the difference" pass of the whole back against the reference photo (zone by zone).
- [ ] Signature test for Q521's type: Q515 pad 1 → GND (Ω + diode), compare with Q522 pad 1 (2 kΩ / 0.7 V) and Q521 pad 1 (2 kΩ / 0.7 V).
- [ ] Step 4 (cooler off): front photos, PCB number, what sits behind Q521; then Step 7 rail resistances.
- [ ] Remove Q521, re-measure its bare pads and R618 end B.

#### Step 4 done — cooler off (2026-11-21 ~02:50)
- 📷 cooler, midplate, front of bare PCB (whole), cooler underside. Paste dry; board dusty. Brownish residue around the rear-end connectors (flux, liquid or soot: undetermined).
- R1035 far pad → GND with fan/LED unplugged: **still 0 Ω** → not caused by the fan/LED wiring. Stays parked.
- **New finding (owner): burn damage on the FRONT, rear end, finger-side corner.** A 4-position footprint (four dark, sooty solder joints in a line) flanked by footprints labelled **LB13** (one side) and **LB10 / L21 / LB8** (other side). Soot, solder mask burnt away with bare copper showing on the LB10/L21/LB8 side, parts there look missing or destroyed. Neighbours: RS2 (marked R005), C276 (47 µF 16 V can), C278, U19.
- Position: **same corner of the board as Q521/Q522/R618, on the opposite face** (Q521 sits above the BIOS sticker at the rear, finger-side). Whether it is directly behind Q521 is to be confirmed with the caliper.
- Hypothesis only (**UNVERIFIED, reference check first**): the footprint is a fan/LED-type header with ferrite beads (LB = bead) on its lines, and Q521 + R618 (100 Ω) drive one of its pins, so one overcurrent event burnt both faces.

**Next (unpowered)**
- [ ] Reference check: same corner on the high-res FRONT photo of a reference GTX 1070. What is fitted at the 4-position footprint and at LB8 / LB10 / L21 / LB13?
- [ ] Which cooler cable plugged in where? 📷 each plug and its wires (melted plastic, dark pins, pinched insulation).
- [ ] Caliper: distance of the burn and of Q521 from the rear edge and from the finger edge.
- [ ] Clean the soot (IPA + brush), 📷 under the microscope, then fill in the 4-pin table.
- [ ] PCB number printed on the board.

#### Step 5a. Burnt front corner, cleaned and measured (2026-11-22 ~01:00)
📷 **P38** (`docs/img/2026-10-25-gtx-1070-sc-P38.jpg`) (labels: A–D = four dark "joints", A nearest the board edge; L1/L2 = rough pads by LB14/L21; R1/R2 = smooth pads by LB13; Cu1/Cu2 = bare copper strips). 📷 back of the board behind the burn (near J501, about 4–5 cm from Q521: neighbours, **not** back-to-back).

| Point | Ω to GND | 8-pin 12 V | Slot 12 V (back finger 2) |
|---|---|---|---|
| A (ball snapped off at first touch) | 0 Ω at the base | no | no |
| B, C, D | 20 kΩ on top of the ball, **0 Ω at the base** | no | no |
| L1 | 4 MΩ | no | **beep** |
| L2 | 4.5 MΩ | no | **beep** |
| Cu1, Cu2 | 2 MΩ | no | **beep** |
| R1, R2 | 0 Ω | no | no |

| Check | Result |
|---|---|
| A–B, B–C, C–D (bases) | beep (one strip) |
| L1–L2, L1–Cu1, L2–Cu2 | beep (one strip) |
| R1–R2 | beep |
| L1 → A–D | **no beep** (no short between the two strips now) |
| R1 → A–D bases | beep |
| RS2 end to end | beep (shunt intact) |
| R618 end B / Q521 pad 3 → A–D bases, R1 | no beep, 2 kΩ (same as their value to ground) |
| R618 end B / Q521 pad 3 → L1 | no beep, 1–5 MΩ |

**What this shows**
- Left strip (Cu1, L1, L2, Cu2) = **slot 12 V**, healthy (MΩ to ground).
- Centre strip (under A–D) and R1/R2 = **0 Ω to ground**.
- A–D are not joints: they are **beads of once-molten metal** resting on the centre strip (one fell off; the tops read 20 kΩ through oxide/char). → slot 12 V arced or shorted to the 0 Ω strip at this spot.
- The two strips are **not** shorted to each other any more.
- Q521/R618 show no direct connection to either strip.
- Open question: is the centre strip real ground, or a separate net that is itself shorted to ground (possibly the same 0 Ω net as C503 / R1035's far pad)? A multimeter cannot tell these apart. Decide from the reference front photo (is a part fitted bridging left strip → centre at L21/LB14?), then by low-voltage current injection if needed.
- Stickers on the front near the fingers are serial barcodes, not the PCB number. (Keep those photos out of the repo or in `private/`.)

**Next**
- [ ] Reference front photo: what is fitted at L21 / LB14 / LB13 on an intact board?
- [ ] Lift off the remaining loose metal beads B–D before any power is applied.
- [ ] Step 7 rail resistances.

#### Step 5b. Reference photo of the burnt corner (2026-11-22 ~01:07) → **open question answered**
- TechPowerUp high-res front photo of an intact reference GTX 1070, same corner: **four small dark chip parts in a column, labelled LB12, LB13, LB14, LB15** (LB = ferrite bead), exactly where this card has the four molten beads A–D. The two large silver pads either side (this card's L1/L2 and R1/R2) are the **L21** footprint, left empty on the reference too.
- So A–D are the **melted remains of four ferrite beads**, not foreign metal (owner's call, confirmed by the photo; they are beads rather than capacitors going by the LB labels and dark bodies).
- The beads sit in parallel between the slot-12 V strip (left) and the net on the right (R1/R2 side). That right-hand net reads **0 Ω to ground** → it is a **separate net that is shorted to ground**: "filtered slot 12 V". The four beads carried the slot's current into that short and burnt like fuses.
- This makes the 0 Ω on C503 / R1035's far pad (found 11/20, parked 11/20) a live lead again: probably the same shorted net. (R1035 itself is still empty by design on the 1070.)
- Chain that fits all the evidence (**hypothesis**): impact at the back corner knocked Q501 off and may have cracked C503 → net shorted → card powered in a slot → beads LB12–LB15 burnt open. Q521's burn is not explained by this yet.

**Next**
- [ ] Remove the bead remains B–D and clean their pads (nothing may bridge the 12 V strip to the shorted net).
- [ ] Find the short on the filtered-12 V net: bench supply at **≤ 1.0 V, current-limited**, + on R1/R2, − on ground; look for the warm part (IPA film / fingertip) and map millivolts along the net (lowest reading = nearest the short). Suspects: C503, C276, C278, U19 area, U501 and its capacitors, fan header J12.
- [ ] Then replace: the shorted part, 4 × ferrite bead (LB12–LB15; size and rating to be identified), Q501, Q521; re-cover bare copper.

#### Step 5c. Voltage injection, run 1 (2026-11-22 ~02:00–02:35)
Setup: bead remains removed; wire soldered to the LB13 pads (R1/R2); supply set 1.0 V, + on the wire, − on the bracket.
- 1 A limit: supply shows **0.14 V, 0.998 A, C.C lit** → hard short confirmed (≈ 0.14 Ω including leads).
- 3 A limit: supply shows **0.57 V**; meter at the wire pad reads **0.267 V** to card ground → short ≈ **0.09 Ω**, about **0.8 W** on the board; the rest (≈ 0.1 Ω) is leads and the thin wire. Nothing felt clearly warm.

| Point | Reading at 3 A |
|---|---|
| Wire pad (R1/R2) | 0.267 V |
| Fan header J12 pins | 0 / 0 / **0.267** / 0 |
| C503 ends (back) | **0.267** / 0 |
| R1035 pad away from its label (back) | **0.267** |
| R1034 both ends (back) | **0.267 / 0.267** |
| U501 (back) | one pin at **0.267**, rest 0 |
| C276, C278, C263, C271, RS2, C514, C516 | 0 on both ends (not on this net) |

**What this shows**
- The shorted net = LB13 pads + fan header pin 3 (fan 12 V) + C503's live end + R1035's far pad + R1034 + one pin of U501. So the 0 Ω "node X" from 11/20 **is** this net.
- Every point on the net reads the same to 1 mV → the copper path drops almost nothing, and the 0.267 V sits across the faulty part itself. 1 mV resolution cannot rank the points.
- C503 has the full 0.267 V across it and no measurable drop in the path to it; R1034 shows no drop across it either (so little or no current runs through it toward U501). Neither is cleared yet, but neither is singled out.
- Unprobed places on the net remain, notably **U19** (the chip right beside the burnt beads) and its pins.

**Next**
- [ ] Repeat on the meter's **mV range** (one more decimal) and add points: U19's pins, D6, Q41/Q38, Q503 pad 1, Q501 pad 1, Q502 pads. Lowest = nearest the short.
- [ ] Temperature check with the meter's thermocouple at 3 A for 2 min: U19, U501, C503 vs a neutral spot.
- [ ] If still unclear: thicker wire and a short run at 5 A.

#### Step 5d. Voltage injection, run 2: mV-range map (2026-11-22 ~03:07)
Same setup, 3 A (supply shows ≈ 0.6 V / 1.8 W total; ≈ 0.27 V / 0.8 W of that at the board). No part found warmer than the rest.

| Point | mV | On the shorted net? |
|---|---|---|
| Wire pad (LB13 pads) | **269.4** | yes (injection point) |
| Fan header J12 pin 3 | **268.8** | yes |
| C503 live end | **268.1** | yes |
| R1035 far pad | **268.1** | yes |
| R1034, both ends | **268.1 / 268.1** | yes; no drop across it → no real current through it |
| U501 live pin | **268.1** | yes |
| Q501 pad 3 | 265.3 | no: neighbour node tied to the net through a resistor (read 27 kΩ to ground on 11/20) |
| U19 pins | 4 to 28.7 (others 1–2) | no |
| D6 (3 pads) | 1.7 | no |
| Q38 | 12–45 one side, 1–2 other | no |
| Q41 | 40 / 1.7 / 1.7 | no |
| Q503 | pad 1 = 1.7; pads 2, 3 = 37 | no (pad 1 is real ground) |
| Q501 pad 1 | 1.7 | no (real ground) |
| Q502 | ≈ 1.5 all pads | no |

**Reading it**
- Background of ≈ 1.7 mV = offset between the meter's ground point and local ground. Nodes at 20–45 mV are weakly coupled neighbours.
- Gradient on the net: 269.4 (wire) → 268.8 (fan pin) → 268.1 (back cluster). Current runs from the wire toward the back cluster; the fault is **at or beyond** that cluster, and it drops the remaining ≈ 268 mV by itself.
- U19 is **not** on this net (ruled out). U501 is unlikely (no drop across R1034, its pin equal to the rest). C503 sits at the tied-lowest value: still a candidate, but 0.8 W in a part that size should be obviously hot, and nothing is.
- 0.8 W with no hot spot → it is probably going into something with a lot of copper or mass (a power stage or beyond), not a small capacitor. To be tested, not assumed.

**Next**
- [ ] Injection running: mV on both legs of every inductor on the front and on the large pads of the MOSFETs beside them; note anything well above the ~2 mV background.
- [ ] Supply off: Ω to ground at each inductor (the Step 7 rail check).
- [ ] Thermocouple on C503 directly; if still ambiguous, lift C503 and re-test (cheap, reversible elimination).

#### Step 5e. Voltage injection, run 3: inductor survey (2026-11-22 ~03:22) → **faulty power stage found**
Injection at 3 A (≈ 268 mV on the shorted input net).

| Inductor | Leg 1 / Leg 2 (mV) |
|---|---|
| R22 #1–#4 (GPU core phases) | 1.5 / 1.5 each (background) |
| **Darker block at the end of the R22 row** | **216.5 / 218.4** |
| 1R0 near the 8-pin | 1.5 / 1.5 |
| 2R2 near the fan header | 1.5 / 1.5 |

Supply off: owner reports "0 Ω to ground" on every inductor leg → **to be re-measured with decimals and the leads zeroed** (a healthy core rail is naturally very low; the others should not all be 0).

**Reading it**
- The injected voltage passes straight through one power stage: its switch is conducting when it should be off → **the high-side switch of that stage is shorted** (or held on). Drop across it ≈ 268 − 218 = 50 mV at 3 A ≈ 17 mΩ, which is what a MOSFET that is stuck on looks like.
- 1.9 mV across the inductor → current really flows through it into that stage's output rail.
- That output rail sits at ≈ 216 mV while taking up to 3 A → roughly **0.07 Ω to ground**: the rail itself is shorted or badly loaded. About 0.65 W spreads across whatever is on that rail, which explains "nothing is hot".
- The four GPU core phases are clean (1.5 mV): the core rail is not involved in this path.
- Which rail it is: **not confirmed**. Position (single stage beside the core phases) suggests the memory supply. One forum repair on the same board family linked the Q521/Q522/R618 corner to the memory-voltage MOSFET, which may finally tie Q521's burn to this fault (**hypothesis**).
- C503, U501, U19 are no longer suspects for the short.

**Two possible outcomes**
1. Only the stage's own parts failed (switches, a capacitor on its output) → replace them; repairable with hot air.
2. The stuck switch put 12 V onto a low-voltage rail and damaged what it feeds (e.g. memory chips) → much harder (BGA work).

**Next**
- [ ] 📷 close-up of the dark inductor and every part around it (markings, labels).
- [ ] Injection running: mV on the small capacitors beside each memory chip (M1–M8) and on the large capacitors near the dark inductor → which rail sits at ≈ 216 mV.
- [ ] Thermocouple / IPA on the stage's transistor packages, the capacitors near it, and each memory chip.
- [ ] Supply disconnected: zero the meter leads, then Ω to ground at each inductor with decimals.

#### Step 5f. Faulty stage identified: memory supply, inductor L3, dual MOSFET Q13 (2026-11-22 ~03:42)
📷 dark inductor (front, two angles), area behind it (back), meter on an R22 leg.
- Dark inductor = **L3**. It is heat-discoloured (blue/purple); the four R22s (L4–L7 region) are clean grey.
- Injection at 3 A: small capacitors beside the memory chips all read **≈ 215 mV**; the capacitor row next to L3 reads 1.5 mV one end / **216 mV** the other; capacitors next to the R22s read 1.5 mV both ends. → **L3's stage is the memory supply (VMem)**, and the memory rail is what sits at ≈ 215 mV.
- Transistor packages beside the inductors are marked **ZF906** = Vishay **SiZF906** family: two 30 V N-channel MOSFETs (high-side + low-side) in one PowerPAIR 6×5 package. The one serving L3 is **Q13** (exact variant DT / ADT / BDT to be confirmed from the full marking).
- Back side behind L3 (R731 "1R0", R732 "1R8", Q128, D32, R994–R997): nothing visibly burnt.
- Resistance check: R22 leg reads **0.3 Ω** including leads → normal; the core rail is under 1 Ω by design. Values for 1R0, 2R2 and L3 still to be written down with decimals.

**Diagnosis so far**
- Q13's high-side MOSFET is shorted (stuck on): filtered slot 12 V passes straight into the 1.5 V-class memory rail. That is the "short" that burnt beads LB12–LB15.
- Not yet known: whether the ≈ 0.07 Ω on the memory rail is (a) Q13's own low-side MOSFET also shorted, (b) a capacitor on the rail, or (c) memory chips / GPU damaged by the overvoltage. The 1.9 mV across L3 and the ≈ 1.5 mV between L3 and the memory capacitors suggest real current enters the rail, which leans toward (b)/(c): **to be tested**.
- Precedent on the same board family (forum, lower-tier): a shorted dual MOSFET in the memory supply of a reference-PCB GTX 1080 was replaced and the memory and GPU had survived.

**Next**
- [ ] 0.1 mV map of the memory rail during injection: both L3 legs, the capacitors next to L3, one capacitor at each of M1–M8, one near the GPU. Lowest = where the current goes.
- [ ] IPA / thermocouple on Q13, each memory chip and the GPU.
- [ ] Then: remove Q13 with hot air and re-measure the memory rail and the input net unpowered. Rail back to tens of Ω → only Q13 failed.
- Parts list (not ordered): SiZF906 (variant TBC), 4 × ferrite bead LB12–LB15, Q501, Q521, solder-mask repair.

#### Step 5g. Fine map of the memory rail (2026-11-22 ~04:13, injection at 3 A)
| Point | mV |
|---|---|
| L3, switch side / output side | 216.5 / 214.5 |
| Capacitors next to L3 (live ends) | 214.4, 214.4, 214.3, 214.3 |
| Capacitor beside M1 … M8 | 214.2, 214.2, 214.3, 214.2, 214.4, 214.3, 214.3, 214.3 |
| Small capacitor next to the GPU | 214.3 |

Unpowered resistance to ground: **1R0** inductor = 4 kΩ one leg, 2 MΩ the other (legs should match: check Ω directly across it); **2R2** inductor = 1 kΩ both legs (plausible for a small rail).

Temperature: no part found warmer. Thermocouple touched to L3's metal ends showed 100+ °F while cold to the finger → artefact (a thermocouple on live metal picks up the millivolts under test; a K-type moves ≈ 25 °C per mV). Insulate the bead with tape or measure on a non-metal surface.

**Reading it**
- 2 mV across L3 → current flows through L3 into the memory rail (how much depends on L3's unknown resistance; roughly 1 A or more).
- The memory rail is **flat** (214.2–214.4 mV) from L3 to every memory chip and the GPU: no single chip stands out as the sink.
- So the rail takes meaningful current at 0.21 V, i.e. it is far below the tens of ohms a memory rail should show, but the map cannot say whether that is Q13's low-side switch, a part near L3, or load spread evenly over the chips. Probing has reached its limit here.

**Next: remove Q13 (hot air), then measure unpowered**
- Input net (LB13 pads) → GND: should jump from ~0 Ω to high.
- Memory rail (L3 leg) → GND: tens of Ω = only Q13 failed; still near 0 Ω = damage on the rail.

#### Step 6. Q13 removed (2026-11-22 evening) → input short cleared, memory rail still shorted
- First attempt (hot air alone, station at its "800" setting, full airflow): Q13 would not release; the package broke apart from repeated pushing. Cause: heavy copper planes carry the heat away; no bottom preheat.
- Second attempt: large flat-plate PCB preheater under the card (bracket overhanging the edge) + hot air from the top → Q13's remains lifted cleanly (📷 **P42** before, **P43** after). 📷 bare pads: all present. Empty Q14/Q26/Q29 footprints are by design.
- Collateral: one scratch above Q13 near the board edge now shows a little **exposed copper** (to be identified and covered before power).

| Check (unpowered) | Reading |
|---|---|
| LB13 pads (filtered slot-12 V net) → GND | **a couple of MΩ** (was ≈ 0 Ω) |
| L3 legs (memory rail) → GND | **still 0 Ω** |
| Q13 large left pad → GND | 0 Ω (ground) |
| Q13 right strip pad → GND | 2–2.5 MΩ |
| Q13 small lower-left pad → GND | 2–2.5 MΩ |
| Between those three pads | no beeps |

**Conclusions**
- **Q13 was the short on the input net.** With it gone the filtered-12 V net is healthy; C503, U501, R1034, the fan header and the rest of "node X" are cleared.
- **The memory rail is shorted independently of Q13** → something on the rail was damaged (capacitor, memory chip(s) or the GPU's memory interface). This is the harder branch.
- Still to rule out: a solder bridge at Q13's small side pads (the switch-node pads sit next to the large ground pad).

**Next**
- [ ] Microscope: no solder bridge between Q13's side pads and the large ground pad; note which side pads read 0 Ω.
- [ ] Scratch copper → GND reading (is it ground pour?).
- [x] Inject straight into the memory rail (≤ 1.0 V, current-limited, + on a large capacitor's live end beside L3): record V and A, 0.1 mV map over the capacitors by L3, by M1–M8 and by the GPU, IPA drying test on each. → **Step 7** (1 A run done; needs a higher-current run)
- [ ] ~~If nothing localizes: lift the large capacitors beside L3 one at a time~~ → **deprioritized by Step 7** (those capacitors read highest on the map, i.e. they sit at the source end, not at the fault).

#### Step 7. Injection straight into the memory rail, run 1 (2026-11-22 ~23:25, 1 A)
- Setup: Q13 removed; wire soldered to the **top (live) pad of C172**, the first of the four 330 µF capacitors beside L3 (C172, C159, C145, C127). 📷 **P44** wire joint.
- Supply: **0.23 V, 1.000 A, C.C, 0.230 W.**

| Point (red probe; black on ground) | Reading |
|---|---|
| C172, C159, C145, C127 (beside L3) | **71.2 mV** each |
| Capacitors beside M1–M8 | **70.9–71.0 mV**, every chip |
| GPU capacitors | within 71–72 mV on the first pass; not re-read on this pass |
| Heat (finger) | nothing warm |

**Reading it**
- Rail resistance = 71.2 mV ÷ 1 A ≈ **71 mΩ**. Same figure as the run through Q13 (214.3 mV ÷ 3 A ≈ 71 mΩ) → two independent measurements agree; this is the short's real size.
- **Why nothing is warm:** only 0.071 V × 1 A ≈ **0.07 W** reaches the fault. The other ≈ 0.16 W is lost in the leads and the thin wire (≈ 0.16 Ω). Far too little to feel on any part.
- **Direction of flow:** the capacitors beside L3 read highest (equal to the entry pad) and every memory capacitor reads 0.2–0.3 mV lower → current leaves the L3 corner and flows toward the memory/GPU area. So the **four capacitors beside L3 are unlikely to be the short** (a fault there would leave the memory chips at the same voltage as the entry pad). Caveat: this is 2–3 counts on the meter; confirm at higher current.
- All eight memory positions are equal to 0.1 mV → no single memory chip stands out at this resolution. The missing reading is the GPU: capacitors around it on the front and directly behind it on the back.
- Context (repair.wiki, VMem on Pascal cards): this rail feeds the memory chips **and** the memory controller inside the GPU. Micron 8 Gb GDDR5 (MT51J256M32 family; this card's chips are marked D9TCB, decode UNVERIFIED) is specified for 1.5 V / 1.35 V ± 3 %, and Q13's failure put slot 12 V on it. Several damaged loads is therefore a realistic outcome; not proven yet.

**Next: run 2 at higher current (same wire position)**
- [ ] Voltage limit 1.0 V, current limit 5 A. With ≈ 0.16 Ω of leads the supply should settle near 4 A in C.V; that is fine. Expect ≈ 0.3 V on the rail and ≈ 1.3 W in the fault.
- [ ] Differential map: black probe on the wire pad (C172), red on each memory capacitor, GPU capacitors (front, four sides) and the capacitors behind the GPU and behind each memory chip (back). Largest number = nearest the fault.
- [x] L3's two legs (differential): Q13-side leg clearly lower than the capacitor side = current flowing backwards through L3 = solder bridge at Q13's pads. → both legs equal (run 2), **no bridge**.
- [ ] IPA on all eight memory chips and the GPU die; wait 1–2 min at current.
- Outcomes: one small capacitor hot = cheap fix; one memory chip hot/lowest = that chip (BGA job); GPU warm/lowest = GPU memory interface dead → practice board; nothing stands out at > 1 W = damage spread over several chips → practice board.

**Run 2, partial (2026-11-22 ~23:59, higher current, black probe on the wire pad)**

| Point (red probe) | mV relative to the wire pad |
|---|---|
| Ground (first reading) | −365 → rail sits at **≈ 365 mV** |
| L3 leg, capacitor side | −1.1 |
| L3 leg, Q13 side | −1.1 |
| Capacitors beside M1–M8 | −365.3, −365.3, −365.3, −365.4, −365.4, −365.3, −365.4, −365.5 |
| GPU capacitors (front) | "similar" (≈ −365) |
| Capacitors on the back | "nothing" (meaning to be clarified) |

- 365 mV ÷ 71 mΩ ≈ **5 A**, ≈ **1.9 W** in the fault (supply display values not recorded).
- **L3 legs equal → no current through L3 → a solder bridge at Q13's pads is ruled out.**
- The M1–M8 and GPU readings equal the ground reading → the red probe was on each capacitor's **ground end**; they say nothing about the rail. Redo on the other (live) end: valid readings are between 0 and about −3 mV.
- Heat/IPA result at this current: not reported yet.

**Run 2, completed (2026-11-23 ~00:03)**
- Supply: **0.79 V, 4.997 A, C.C, 3.947 W** (📷 **P45**). Rail 365 mV → **≈ 1.8 W in the fault**, short ≈ 73 mΩ (unchanged); leads ≈ 0.085 Ω.
- Capacitors on the back: **1–3 mV below the wire pad** (valid live-end readings; which positions read 3 mV not recorded yet).
- Heat: IPA dried evenly everywhere; GPU die and all eight memory chips cold to the touch after the run.

**Reading it**
- 1.8 W into one small capacitor would make it too hot to touch, and into one memory chip clearly warm → **a single small part is effectively ruled out.**
- Heat that nobody can feel means it is spread over a large mass: the GPU (big die + package + board copper) or several chips sharing it (≈ 0.2 W each). Both are the over-voltage outcome.
- Remaining unknowns: GPU vs several chips (same practical result), and the small chance of one memory chip or a short inside the PCB near the heat-damaged L3 corner.

**Last checks before the verdict (optional, no extra current)**
- [ ] Live-end differential map: M1–M8, GPU front capacitors, and which back capacitors read 3 mV.
- [ ] Thermocouple taped to the GPU die, one memory chip and a bare board spot far away: reading before power and after 3 min at 5 A. A rise of several °C on one and not the others names the sink.
- Verdict if nothing singles out one memory chip: **practice board** (no parts order for this card).

**VERDICT (2026-11-23 00:09): case closed as PRACTICE BOARD.** Owner's decision: no more diagnostic time on this card; the two optional checks above were not run, so "GPU vs several memory chips" stays undetermined. All unchecked boxes in this file (Q521 identification/removal, small-rail survey, PCB number, 1R0 inductor check, exposed-copper scratch) are **abandoned, not pending**. The board is kept for hot-air and BGA rework practice.

- [ ] **3d-4. Identify the part:** marking code from the twin (if it's the same part) → SMD marking-code lookup. Better still: find a photo of an **intact** EVGA 1070 SC (P/N 5173) back side (review photos or a working-card eBay listing) and read Q521's code there.
- [ ] **3d-5 (later, after review): remove Q521's remains** with hot air + flux (first hot-air job; Kapton/foil over the BIOS sticker and neighbors), then re-measure the bare pads. That separates "the part is dead" from "the circuit behind it is shorted".
- [ ] **Step 4 (cooler off): 📷 the front side directly opposite the burn spot.** Look for scorching there too and follow the traces from the burnt pads (which choke or IC do they reach?).
- [ ] **Step 7 extra:** measure every small rail (the small chokes and regulator outputs) as well as core/memory. A burnt support transistor often comes with a shorted aux rail (e.g., 1.8 V, 3.3 V, 5 V, PEX). Record all of them.
- [ ] Look for a schematic or boardview for this PCB (EVGA 1070 SC / 5173). Availability UNVERIFIED. With the cooler off, read the **PCB number** printed on the front (e.g., an NVIDIA "PG4xx" reference code or an EVGA code): it tells us whether NVIDIA reference-board documents apply.
- 99% IPA + ESD brush: owned.

**Card stays unpowered** until 3b–3d and Steps 4–7 are logged and reviewed.

## 7. Measurement log (raw, in order)
| # | Date/time | What | Value | Photo |
|---|---|---|---|---|
| 1 | 2026-11-06 22:50 | Continuity, 8-pin pins to bracket | 5 beeped (incl. chirps), 3 silent; see Step 3 note | — |
| 2–9 | 2026-11-06 | Ω, red→GND, black→pin (top L→R, bottom R→L) | 0.2 Ω, 0.2 Ω, 45.22 kΩ, 0.1 Ω, 3.980 kΩ, 109.3 kΩ, 2.345 kΩ, 34.16 kΩ | P12 series |
| 10–17 | 2026-11-06 | Ω, swapped probes, same order | 1.9 Ω, 2.5 Ω, 54.67 kΩ, 3.6 Ω, 3.885 kΩ, 104.8 kΩ, 3.109 kΩ, 42.95 kΩ | P12 series |
| 18 | 2026-11-06 | Microscope, back of PCB | Burnt Q52_ near BIOS sticker; soot trail | P10, P10a |
| 19 | 2026-11-06 23:16 | Settled Ω, 12 V pins to GND | pin 2 ≈ 4–5 kΩ, pin 3 ≈ 4–5 kΩ, pin 1 ≈ 40–50 kΩ (order/charge effect) | — |
| 20 | 2026-11-06 23:16 | Ω between 12 V pins 1–2–3 | ~0 Ω (one net) | — |
| 21 | 2026-11-06 23:16 | Burnt part designator | Q521 | P10b |
| 22–27 | 2026-11-20 | Q521 + Q522 pads, Ω and diode to GND | see "3d-3 results" table | pad map |
| 28 | 2026-11-20 | R618 A↔B | 100 Ω | — |
| 29 | 2026-11-20 | Q521 pad 1 ↔ pad 3 | 0 Ω (internal short) | — |
| 30 | 2026-11-20 | R618 end B → GND | 2.1 kΩ both ways; diode 1.2 V / 0.6 V | — |
| 31 | 2026-11-20 | R618 end B → 8-pin 12 V | 30 kΩ, climbing (separate net) | — |
| 32 | 2026-11-20 | R618 end B → J501 | no beep; J501 unpopulated | J501 photo |

## 8. Root cause
**Confirmed by measurement**
- **Q13's high-side MOSFET was shorted** (memory supply, front, beside L3). With Q13 on the board the filtered slot-12 V net read ≈ 0.09 Ω to ground; with Q13 removed it reads MΩ.
- **Ferrite beads LB12–LB15 burnt open** between slot 12 V and that net (they carried the short-circuit current).
- **The memory rail is shorted on its own**: ≈ 71–73 mΩ to ground with Q13 removed, same value at 1 A, 3 A and 5 A.
- **No single part takes the current**: at 5 A (≈ 1.8 W) nothing warmed, IPA dried evenly, the millivolt map is flat across all eight memory chips, and the capacitors beside L3 sit at the source end. A solder bridge at Q13's pads is ruled out (no current through L3).

**Most likely explanation (UNVERIFIED)**
- Q13's high-side switch failed short and put slot 12 V on a rail whose loads are rated 1.35–1.5 V. The GPU's memory interface and/or several GDDR5 chips failed short; the beads then burnt.
- The reverse order (a load shorted first and overloaded Q13) cannot be excluded from these measurements. Either way the result is the same.

**Why the card was "not detected"**
- The memory rail cannot rise above a few millivolts, and the stage that feeds it had lost its 12 V input. Without that rail the GPU cannot complete power-up, so nothing answers on the PCIe bus (inference from the measurements; the card was never slot-tested here).

**Not explained**
- **Q521** (back, burnt, pad 1 ↔ 3 shorted): type (2N7002 or NPN) and role not identified. A forum repair on a sibling board links this corner to the memory-voltage MOSFET (lower-tier source).
- **Q501** (back, knocked off): mechanical damage, probably unrelated. Its pads read normal after removal.
- 1R0 inductor reading different on its two legs (4 kΩ / 2 MΩ): never re-checked.

## 9. Fix
- **None. Not economical.** A repair would need at least: Q13 (SiZF906 variant), four ferrite beads, Q521, Q501, solder-mask repair, **plus** a GPU and/or several BGA memory chips. A working card costs ≈ $78–92 used.
- Removed during diagnosis: Q501 (iron), bead remains LB12–LB15, Q13 (preheater + hot air).
- No parts were ordered. That was the point of removing Q13 and measuring the rail before buying anything.

## 10. Verification
- Not applicable. The card was never powered from a PC; every test was unpowered or ≤ 1.0 V from the bench supply with a current limit.

## 11. Cost & time
| Item | Cost |
|---|---|
| Card | $29.97 |
| Parts | $0 (none ordered) |
| **Total** | **$29.97** |
| Time spent | Not tracked. Bench sessions on 11/06, 11/20, 11/21, 11/22 and 11/22–23 |

## 12. Lessons learned
**Method**
- **Diff against a known-good reference photo before proposing a fault theory.** An empty footprint (R1035) was taken for a missing part because a sibling board (GTX 1080) fits one there. The reference photo of the same model showed it empty by design, and showed that the four "solder balls" were ferrite beads.
- **Ω mode cannot tell ground from a net shorted to ground.** Both read 0 Ω. Injecting a low, current-limited voltage and mapping millivolts can.
- **Measure every rail inductor to ground as soon as the cooler is off.** The memory rail would have shown ≈ 0 Ω on day one and pointed straight at this corner. (Candidate for an intake SOP.)
- **Parts near a supply input that look burnt may be beads or fuses doing their job.** Look downstream of them for the short.
- **Remove the suspect switch, then measure what is behind it, before ordering parts.** Here that saved a parts order for a board that could not be saved.

**Voltage injection**
- Set volts and amps before connecting; stay below the rail's normal voltage.
- **Work out the power that reaches the board** (board mV × A), not the supply's watt reading. At 1 A into ≈ 0.07 Ω only 0.07 W arrives, so "nothing is warm" means nothing. Leads and thin wire take most of the voltage.
- Points at the same millivolts as the injection pad are at the source end; lower readings are toward the fault.
- With the black probe on the injection pad, a reading equal to the full rail voltage means the red probe is on a **ground** end. Valid readings are a few mV.
- If ≈ 2 W warms nothing and IPA dries evenly, the fault is not one small part.
- A thermocouple touching live metal reads false. Tape the bead to plastic or a chip top.

**Rework**
- Thick multi-layer boards need **bottom preheat**. Hot air alone at maximum did not release Q13, and pushing on it destroyed the package. With the plate preheater it lifted cleanly.
- Never pry or push a part that has not floated.

**Buying**
- "Not detected, fans don't spin" plus a healthy 8-pin reading does not rule out a dead memory rail. The slot-12 V side and the low-voltage rails are only visible with the cooler off.
- A $30 final-sale card is a fair price for the practice, not for a likely repair.

## 13. Evidence (photos)
All in `docs/img/`, long edge ≤ 1600 px, metadata removed, serial stickers cropped or blacked out. Raw originals belong in `private/`.

| ID | Shows | Section |
|---|---|---|
| [P30](../docs/img/2026-10-25-gtx-1070-sc-P30.jpg) | Back: burnt Q521 and its neighbours (Q515, Q518, Q522, R618) | 3d |
| [P31](../docs/img/2026-10-25-gtx-1070-sc-P31.jpg) | Q521 close-up; Q522 marking S72 | 3d |
| [P32](../docs/img/2026-10-25-gtx-1070-sc-P32.jpg) | Pad map: Q521 / Q522 pads 1–3, R618 ends A/B | 3d-3 |
| [P33](../docs/img/2026-10-25-gtx-1070-sc-P33.jpg) | Back: Q501 knocked off its footprint; C503, R1035 (empty by design), U501 | 3e |
| [P34](../docs/img/2026-10-25-gtx-1070-sc-P34.jpg) | Q501 removed, pads intact | 3h |
| [P35](../docs/img/2026-10-25-gtx-1070-sc-P35.jpg) | Bare PCB, front, cooler off | Step 4 |
| [P36](../docs/img/2026-10-25-gtx-1070-sc-P36.jpg) | Burnt corner as found (soot, four metal balls) | Step 4 / 5a |
| [P37](../docs/img/2026-10-25-gtx-1070-sc-P37.jpg) | Same corner after cleaning | 5a |
| [P38](../docs/img/2026-10-25-gtx-1070-sc-P38.jpg) | Label map of the corner: A–D, L1/L2, R1/R2, Cu1/Cu2 | 5a |
| [P39](../docs/img/2026-10-25-gtx-1070-sc-P39.jpg) | Bead remains removed; slot-12 V strip and filtered-net strip | 5b / 5c |
| [P40](../docs/img/2026-10-25-gtx-1070-sc-P40.jpg) | Injection wire on the filtered-12 V pads (LB13 side) | 5c |
| [P41](../docs/img/2026-10-25-gtx-1070-sc-P41.jpg) | Memory supply: heat-darkened L3, Q13 (ZF906), core-phase R22 inductors | 5f |
| [P42](../docs/img/2026-10-25-gtx-1070-sc-P42.jpg) | Q13 after the failed hot-air-only attempt | Step 6 |
| [P43](../docs/img/2026-10-25-gtx-1070-sc-P43.jpg) | Q13 removed with preheater + hot air; pads intact | Step 6 |
| [P44](../docs/img/2026-10-25-gtx-1070-sc-P44.jpg) | Injection wire on C172's live pad (memory rail); M6 marking D9TCB | Step 7 |
| [P45](../docs/img/2026-10-25-gtx-1070-sc-P45.jpg) | Bench supply during the 5 A run: 0.79 V, 4.997 A | Step 7 |
| [P46](../docs/img/2026-10-25-gtx-1070-sc-P46.jpg) | Disassembled: cooler, midplate and bare board side by side | Step 4 |

Reference used for comparison (not copied here): TechPowerUp GTX 1070 review, high-resolution PCB front/back photos.
