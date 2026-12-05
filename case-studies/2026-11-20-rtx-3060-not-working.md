# Case study: ASUS RTX 3060 12 GB — "not working" (no details)

_Repo: `bench-lab/case-studies/2026-11-20-rtx-3060-not-working.md`. Built from the GTX 1070 case study, with the Step 3 corrections learned there._
_Status: **IN PROGRESS** — Session 1 (intake, unpowered) not started._

> **Privacy (repo rule):** no seller names, order numbers or serial numbers in this file or its photos. Serial-sticker photos go in `private/` only.

---

## 1. Summary
| Field | Value |
|---|---|
| Device | ASUS RTX 3060 12 GB (listed as "Phoenix"; noted on arrival as a Dual — confirm in Step 1) |
| Acquired | eBay, "not working", no fault details |
| Cost | $125 |
| Working value | ~$295–309 used (Oct 2026) |
| Arrived | 2026-10-27 |
| Started | 2026-11-20 |
| Power | 1× 8-pin, 170 W |
| Outcome | — (FIXED / PARTS / PRACTICE BOARD) |

## 2. Reported symptoms (seller)
- "Not working." Nothing else.

## 3. Hypotheses (ranked before testing; expanded 2026-11-24)
Ranked by how likely each seems for an untested "not working" card with no details. The ranking is a starting guess, not data.

| # | Hypothesis | What it would look like | Tested by | If true |
|---|---|---|---|---|
| 1 | **Shorted power stage on a 12 V input** (8-pin or slot side), maybe with a blown fuse | 12 V pin or slot finger near 0 Ω; or a fuse that doesn't beep | Steps 3, 3b, 6 | Usually repairable: find it by injection, replace the stage and fuse. Check #2 before ordering |
| 2 | **12 V got through a failed high-side switch into the core or memory rail** (what killed the 1070) | Memory rail near 0 Ω; low resistance between a 12 V input and a rail inductor | Step 7, done right after the cooler comes off | Usually not economical |
| 3 | **Nothing electrically wrong / setup problem at the seller** (cable, PSU, BIOS mode) or a minor fault such as a dead fan | Every unpowered check passes | Whole of Session 1, then the slot test | Best case: clean, repaste, test |
| 4 | **Memory fault** | Card is detected but shows artifacts, a driver error or a black screen | Only visible powered: slot test, then a memory test | BGA chip swap; practise on the 1070 first |
| 5 | **Corrupted or modified BIOS** (this model was widely used for mining) | Detected but no picture or driver error; all rails present | Powered: read the BIOS chip with the CH341A and compare | Cheap fix: reflash |
| 6 | **A small rail is missing** (5 V, 3.3 V, 1.8 V or the PCIe rail) | Rail shorted, or its regulator burnt; card stays dark | Step 7 small rails; powered voltage checks later | Often repairable (regulator or capacitor) |
| 7 | **Physical damage or an earlier repair attempt** | Missing or knocked-off parts, bent fingers, damaged ports, flux residue, chewed screws | Steps 1, 2, 5 against a reference photo of this model | Depends on what is missing |
| 8 | **Dead GPU chip with no short** | Everything measures normal, rails come up, card never detected | By elimination, last | Not repairable |

Order of work follows from this: #1 and #2 are checked first and unpowered, because they decide whether the card may ever go in the slot.

## 4. Tools
- KAIWEETS HT118A multimeter, TOMLOV DM9 microscope, ESD strap, precision kit + screw mat, phone camera
- 99% IPA + ESD brush (owned), thermal paste (owned)
- Not owned yet: replacement thermal pads (measure thickness before buying)

## 5. Safety
- **The card stays unpowered for all of Session 1.** No PSU, no bench supply, not in the slot.
- Ω / continuity / diode modes only.
- ESD strap on bare metal. IPA is flammable: away from the iron and hot air.

---

## 6. Session 1 — Intake (unpowered)

> **Carried over from the GTX 1070 case (closed 2026-11-23):**
> 1. Before calling any part missing or wrong, compare with a photo of an intact board of the **same model**.
> 2. **Do Step 7 (every rail inductor to ground) as soon as the cooler is off.** On the 1070 that single reading would have found the dead memory rail on day one.
> 3. Burnt small parts near a power input may be beads or fuses that did their job: look downstream.
> 4. 0 Ω does not mean ground. It can be a net shorted to ground.

### Step 1 — Document as received
- 📷 **P01** packaging · **P02** front (fan side) · **P03** back · **P04** bracket/ports · **P05** top edge with power connector · **P06** PCIe fingers close-up · **P07** model/serial stickers (**private**).
- Record the exact model on the sticker. Two fans = Dual; one fan = Phoenix.
- Tilt gently: anything rattling? Any burnt smell?

### Step 2 — Exterior inspection (microscope)
- [ ] **PCIe fingers:** burns, scratches, missing gold. (Two shorter fingers near the ends are normal: presence-detect pins.) 📷 **P08** if anything found.
- [ ] **8-pin connector:** melted plastic, dark or bent pins. 📷 **P09**.
- [ ] **Back of PCB / backplate edges, especially behind the power connector:** dark halos, soot, cracked parts. Use the microscope: the 1070's burnt part was invisible to the naked eye. 📷 **P10**.
- [ ] **Screws and stickers:** missing or chewed screws, torn warranty sticker = opened before. 📷 **P11**.
- [ ] **Fans:** spin freely by hand? Cables intact?

### Step 3 — 8-pin input (cooler still on)
Black probe on the metal bracket (ground). Note the order you measure in (e.g., top row left→right, bottom row right→left).

**What a healthy card shows (learned on the 1070):**
- **3 pins ≈ 0 Ω** (hard grounds)
- **2 pins in the kΩ range** (sense pins: "cable present" inputs)
- **3 pins in the kΩ range and climbing** (+12 V; capacitors charging). A short chirp in beep mode is normal.

1. Ω from each of the 8 pins to ground. Wait ~5 s each. Record.
2. Swap the probes, repeat.
3. Ω between the three 12 V pins (pin to pin): expect ≈ 0 Ω (one net).
4. 📷 **P12** meter + probes for at least one 12 V reading.

| Pos. | Red→pin, black→GND | Swapped | Looks like |
|---|---|---|---|
| Top 1 | | | |
| Top 2 | | | |
| Top 3 | | | |
| Top 4 | | | |
| Bottom 1 | | | |
| Bottom 2 | | | |
| Bottom 3 | | | |
| Bottom 4 | | | |

| Check | Result |
|---|---|
| 12 V pins to each other | |

**Read it:** any 12 V pin **under ~5 Ω** to ground = shorted 12 V input → Session 2 (voltage injection), skip the slot test. kΩ = no hard short → continue.

### Step 3b — PCIe-slot power fingers (do this today)
The slot also feeds the card 12 V and 3.3 V. On the 1070 the whole fault sat on the slot-fed side and the 8-pin looked healthy, so this is no longer optional.

Hold the card with the **back (solder side)** facing you and count fingers from the **bracket end**. Positions used and self-checked on the 1070 (standard PCIe pinout):

| Finger (back side) | Rail |
|---|---|
| 2 and 3 | +12 V |
| 4 | ground |
| 9 and 10 | +3.3 V |

1. Self-check first: finger 4 beeps to the bracket; 2 ↔ 3 beep; 9 ↔ 10 beep. If not, recount.
2. Ω to ground (black on the bracket): finger 2, then finger 9. Wait ~5 s each.

| Check | Reading |
|---|---|
| Finger 4 ↔ bracket | |
| Slot 12 V (finger 2) → GND | |
| Slot 3.3 V (finger 9) → GND | |

**Read it:** kΩ or MΩ = fine (the 1070 read 4 MΩ and 1 MΩ). Near 0 Ω = short on that input → no slot test.

### Step 4 — Remove the cooler
- 📷 **P13** back with all screws before removal. Sort screws on the mat in the same pattern. 📷 **P14** screw mat.
- Lift the cooler a few mm first: **unplug the fan / LED cables from the board** before pulling it away.
- 📷 **P15** cooler underside: where every thermal pad sits. 📷 **P16** bare PCB front. 📷 **P16b** bare PCB back (if the backplate comes off).
- Pads that tear need replacing: measure their thickness with the caliper before ordering.

### Step 5 — Bare-board inspection (microscope)
- [ ] **Power section** (grey chokes + small black power chips beside them): cracks, burns, bulges. 📷 **P17** wide, **P18+** close-ups.
- [ ] **Fuses** near the 8-pin and near the PCIe fingers. 📷 **P19**.
- [ ] **Around the GPU chip:** missing tiny parts, chipped corners. 📷 **P20**.
- [ ] **Memory chips:** count them and read the brand/part number. 📷 **P21**. (Expected: 6 chips for 12 GB — UNVERIFIED.)
- [ ] **PCB number** printed on the board (helps find a boardview or reference values). 📷 **P21b**.
- [ ] Old paste: dry/crusty or OK.

### Step 6 — Fuse continuity
| Fuse location | Beeps? |
|---|---|
| Near 8-pin | |
| Near PCIe slot | |

Beep = good. Silent = blown. A blown fuse with a short behind it: fix the short first.

### Step 7 — Rail resistances (bare board)
Each grey choke feeds one rail; measure on the choke side **away** from the power chips. Ground = bracket or a screw-hole ring.
- Ω: black on ground, red on the choke. Then swapped.
- Diode mode: **red on ground, black on the rail**. Near 0.000 = short.
- 📷 **P22** marking which choke is which.

| Rail | Where measured | Ω (normal) | Ω (swapped) | Diode | Notes |
|---|---|---|---|---|---|
| GPU core | largest group of chokes | | | | low Ω is normal here |
| Memory | 1–2 chokes near the memory chips | | | | |
| Small rails (1.8 V, 5 V, 3.3 V, others) | small chokes / regulators | | | | measure every one |

Healthy reference values for this card are **UNVERIFIED**: record yours and we compare before deciding.

### Step 8 — Decide the next session
| Finding | Next |
|---|---|
| 12 V input shorted | Session 2: voltage injection on 12 V |
| Core or memory rail near 0 Ω / 0.000 | Session 2: injection on that rail, at or below its normal voltage |
| Blown fuse, no short | Replace fuse, re-measure, then slot test |
| Burnt part found | Identify it against a twin, as on the 1070 |
| Nothing found | Reassemble with fresh paste → slot test on the bench (iGPU drives the display); `lspci \| grep -i nvidia` |

**Stop after Session 1. No power of any kind until the numbers are reviewed.**

---

## 7. Measurement log (raw, in order)
| # | Date/time | What | Value | Photo |
|---|---|---|---|---|
| 1 | | | | |

## 8. Root cause
_TBD._

## 9. Fix
_TBD._

## 10. Verification
_TBD (detected by `lspci` / `nvidia-smi`, display output, stress test)._

## 11. Cost & time
| Item | Cost |
|---|---|
| Card | $125 |
| Parts | |
| **Total** | |
| Time spent | |

## 12. Lessons learned
_TBD._
