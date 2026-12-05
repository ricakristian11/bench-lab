# SOP: Verify a used modular PSU and its cables

| | |
|---|---|
| **Applies to** | Used semi/fully modular ATX PSUs (written for the EVGA 850 GQ, 210-GQ-0850-V1) |
| **Time** | 45–60 min |
| **Last verified** | not yet — DRAFT v2 (2026-10-28: row-based checks), first run on the bench PC's EVGA 850 GQ (log at the bottom) |

**Why:** modular cables are only standardized at the **device** end. The PSU end varies by brand and even by model, so a cable from another PSU can put 12 V where a device expects ground. EVGA's GQ manual: use only the included cables or EVGA cables labeled for this PSU. An EVGA moderator says GQ and G3 **SATA** pinouts are reversed.

**Analogy:** contract-testing an untrusted client before it talks to production. Check every response at the device end, with nothing valuable connected.

## Safety
- The PSU is a **mains** device. **Never open it.** Only probe the DC connectors at the cable ends.
- **Nothing else connected:** no motherboard, GPU, drives, pump or fans during the powered steps.
- **Rocker switch OFF** before plugging/unplugging any cable or the jumper. Wait ~10 s after switching off.
- Probe tips touch the metal contact **lightly at the opening**. Don't push probes deep into terminals (spreads them → loose contact → melted connector later).
- One probe must never bridge two pins. If it slips and the PSU shuts off, switch off, wait, and restart the step.
- Unpowered steps (A–C): **AC cord unplugged**.

## Tools and parts
- Multimeter (KAIWEETS HT118A): continuity/Ω and DC V
- Jumper for the 24-pin: a paperclip or a U of solid hookup wire (~5 cm), middle wrapped in electrical tape
- Masking tape + marker for labels; two zip bags marked **OK** and **DO NOT USE**
- Phone camera
- For step C: the unpowered Z490-P (and a GPU if you want a second check)

## Pin reference (GQ cables are all black: go by position, not color)

### 8-pin plugs (device end): it's all about which ROW carries 12 V
Hold the plug with the **pin holes facing you** and the **latch on top**.

| Plug | Latch-side row | Far row | +2 part (PCIe only) |
|---|---|---|---|
| **CPU / EPS 4+4** | **4 × +12 V** | 4 × ground | — |
| **PCIe 6+2** | 3 × ground (6-pin part) | **3 × +12 V** (6-pin part) | both pins ground (sense) |

- **They're opposite.** That's why the plugs are keyed differently: an EPS plug forced into a GPU (or PCIe into the CPU socket) would put 12 V on ground pins.
- Sources: EPS "yellow wires on the same side as the clip" (Corsair staff, forum); PCIe ground on the tab side, 12 V on the other (personal blog, lower-tier); PCIe pin table 1–3 = +12 V, 4 = Sense1, 5–7 = GND, 8 = Sense0 (Hardware Secrets). Steps B–D confirm it on your own hardware either way.
- **Rows never mirror.** When plug and socket mate, the plug's latch row lands on the socket's latch-catch row. Only left/right flips, and nothing in this SOP depends on left/right.

### 24-pin (fixed to the GQ, 20+4)
Clip the 4-pin piece onto the 20-pin first. Hold it with the **clip facing up** and the **pin holes facing you**:
- **Top row (clip side)** = pins 13–24, left → right. **Bottom row** = pins 1–12, left → right.

| Position (left → right) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Top row (clip side)** = 13–24 | +3.3 V | −12 V | GND | **PS_ON** | **GND** | GND | GND | n/c | +5 V | +5 V | +5 V | **GND (black probe)** |
| **Bottom row** = 1–12 | +3.3 V | +3.3 V | GND | +5 V | GND | +5 V | GND | PWR_OK | **+5VSB** | **+12 V** | **+12 V** | +3.3 V |

- PS_ON = pin 16, GND = pin 17: **top row, 4th and 5th from left** (Corsair's PSU test guide). The rest follows the standard ATX layout; **step D2 confirms orientation** before the jumper goes in.

## Steps

### A. Inventory and labels (AC unplugged)
1. Lay out the PSU and every cable. 📷 **P01** whole set.
2. 📷 **P02** PSU label sticker → **`private/`** (has the serial).
3. 📷 **P03** modular socket panel, labels readable (CPU / VGA / SATA / PERIF).
4. Read each cable's label. 📷 **P04a, P04b…** one per cable.
   - **expect:** every label names this PSU/series or matches a socket label.
   - No label or another model's label → **DO NOT USE** bag.
5. Set the GQ's **ECO switch off** (fan runs whenever the PSU is on). 📷 **P05** switch position.

### B. Unpowered: which row is ground? (AC unplugged, rocker off), one cable at a time
1. Plug the cable into **its labeled socket** on the PSU.
2. Meter on **continuity**. Black probe in **24-pin top row, 12th from left (pin 24, GND)**. Hold it there (or clip it).
3. Red probe on each pin of the cable's **device-end** plug (latch up, holes facing you).
   - **expect EPS:** far row all 4 **beep**; latch row all 4 **silent**.
   - **expect PCIe 6+2:** 6-pin part latch row (3) **beep**, far row (3) **silent**; +2 part both **beep**.
4. If a pin in the row that should be silent **beeps**, that cable (or socket choice) is wrong → **DO NOT USE**.
5. 📷 **P06** probes in place, one per cable type.

### C. Unpowered: confirm against the real socket (optional but recommended)
**Goal:** prove the socket on your hardware expects 12 V on the same row the cable delivers it.

**Motherboard CPU socket (Z490-P)** — board unpowered, nothing plugged in:
1. Look at the socket face: find the **latch catch** (the little ledge the plug's latch hooks onto). That side = "catch row."
2. Black probe on the **metal shell of a rear USB port** (ground).
3. Red probe on each socket pin.
   - **expect:** **far row beeps** (ground); **catch row silent**.
4. Red probe on one catch-row pin, black on another catch-row pin → **expect beep** (all four are the same 12 V input).
5. 📷 **P07** socket face with the catch visible.
6. **Compare:** step B said the EPS cable's grounds are in its **far** row → they land on the socket's far row (ground). ✓ Match = safe.

**GPU 8-pin socket** (optional; 3060 or 1070, unpowered):
- Black probe on the **metal bracket**. **expect:** catch row's 3 ground pins beep. The two sense positions may not beep (the card reads them through a circuit; that's normal).
- Red on one far-row pin, black on another far-row pin → **expect beep** (shared 12 V input).
- **If every pin beeps to the bracket:** that card's 12 V input is shorted. Stop, write it in that card's case study (it's the Session 1 finding), and use the other card or skip the GPU check.

### D. Powered, no load: the definitive test
1. Only the **fixed 24-pin** and **one** modular cable attached to the PSU. Nothing plugged into anything else. AC cord in, **rocker OFF**.
2. **Orientation check (no jumper yet):** rocker **ON** (PSU idles in standby). DC V, black probe on pin 24 (top row, 12th), red on **bottom row, 9th from left (+5VSB)**.
   - **expect:** ~5 V (4.75–5.25). Anything else → rocker off, stop, re-check orientation.
   - 📷 **P08** meter reading with probes.
3. Rocker **OFF**, wait ~10 s. Insert the jumper into **top row, 4th and 5th from left (pins 16 + 17)**. 📷 **P09** jumper in place (**key photo**).
4. Rocker **ON**. **expect:** fan spins (ECO off) and stays on.
5. **24-pin rails** (black probe stays on pin 24):

| Pin (position) | Rail | Expected (ATX limits) |
|---|---|---|
| Bottom 10, 11 | +12 V | 11.40–12.60 V |
| Bottom 4, 6 / Top 9–11 | +5 V | 4.75–5.25 V |
| Bottom 1, 2, 12 / Top 1 | +3.3 V | 3.14–3.47 V |
| Bottom 9 | +5VSB | 4.75–5.25 V |
| Top 2 | −12 V | about −10.8 to −13.2 V |

   📷 **P10** the +12 V reading.

6. **Modular cable, device end** (black probe still on pin 24):
   - **expect EPS:** latch row all ≈ +12 V; far row 0 V.
   - **expect PCIe 6+2:** 6-pin part far row ≈ +12 V; everything else 0 V (including the +2 part).
   - **Pass rule:** +12 V appears **only** on the pins step B found silent, and only on the row in the table above. Anything else → **DO NOT USE**.
   - 📷 **P11** one reading per cable.
7. Rocker **OFF**, wait ~10 s, swap to the next modular cable, repeat 4–6 (the jumper can stay in).
8. Done: rocker off, **remove the jumper**, unplug AC.

### E. Label and bag
1. Tape-label each passed cable: `OK <date> – <socket>` (e.g. `OK 10/28 – CPU1`). Failed ones go in the **DO NOT USE** bag with the reason written on the bag.
2. 📷 **P12** the OK set + the DO NOT USE bag.
3. Fill in the run log below.

## SATA and Molex
- Only test them **if the build needs them** (e.g. if the AIO pump has a SATA plug).
- A correct SATA plug has separate +12 V, +5 V and sometimes +3.3 V groups, with grounds between. A **reversed** cable still shows a valid-looking pattern, just mirrored.
- Which end of the plug should carry +12 V is **UNVERIFIED** here → photograph the plug and check it against a reference before trusting it.

## Checks
- [ ] Every cable in use has a GQ/EVGA label matching its socket
- [ ] Step B: ground rows correct (EPS far row; PCIe 6-pin latch row + both +2 pins)
- [ ] Step C: motherboard CPU socket grounds on the far row; catch-row pins tied together
- [ ] 24-pin rails within ATX limits; +5VSB present before jumpering
- [ ] Each modular cable: +12 V only on the expected row, 11.40–12.60 V
- [ ] Jumper removed; cables labeled; failures bagged

## Troubleshooting
| Symptom | Likely cause | Fix |
|---|---|---|
| No +5VSB in step D2 | Rocker off, AC cord loose, wrong row/orientation, or dead standby supply | Re-check cord and orientation; if still 0 V, the PSU fails |
| PSU won't turn on with jumper | Jumper in wrong holes or poor contact; a modular cable shorted | Rocker off; check P09 against the table; retry with the 24-pin only |
| PSU turns on then shuts off | Short protection tripped (miswired cable, or a probe bridged pins) | Rocker off; retest with no modular cable; then add cables one at a time |
| A rail out of tolerance | Failing PSU | Don't use it for the bench PC |
| Every GPU socket pin beeps to the bracket (step C) | The card's 12 V input is shorted | Not a cable problem: log it in that card's case study |
| Fan doesn't spin | ECO switch on, or fan failure | Check ECO; rely on the voltages either way |

## Photos
`docs/img/psu-cable-verification-P01.jpg` … `P12`. **P02 (label with serial) stays in `private/`.**

## Related
- `bench-pc/README.md` (build checklist), `SAFETY.md`
- Sources: EVGA GQ manual (210-GQ-1000-0850-0750-0650.pdf); EVGA forum "Are 850 GQ and 850 G2 modular cables compatible"; Corsair "How to test a PSU"; Corsair forum "CMPSU-650TX 12V plugs reversed" (EPS 12 V on clip side); insecure.ws "ATX PCI plug as EPS" (PCIe row, lower-tier); Hardware Secrets PSU connector pinouts; ATX limits (±5%, −12 V ±10%)

---

## Run log: EVGA 850 GQ (bench PC), 2026-__-__

### Cables received
| Cable | Label text | PSU socket used | Status |
|---|---|---|---|
| CPU #1 | | | |
| CPU #2 | | | |
| PCIe #1 | | | |
| PCIe #2 | | | |
| SATA | | (not tested unless needed) | |
| Molex | | (not tested unless needed) | |

### 24-pin rails
| Rail | Position | Measured |
|---|---|---|
| +5VSB (before jumper) | bottom 9 | |
| +12 V | bottom 10 | |
| +5 V | bottom 4 | |
| +3.3 V | bottom 1 | |
| −12 V | top 2 | |

### Modular cables
| Cable | Step B: rows that beep | Step C: socket match? | Step D: 12 V row + reading | Pass? |
|---|---|---|---|---|
| CPU #1 | | | | |
| CPU #2 | | | | |
| PCIe #1 | | | | |
| PCIe #2 | | | | |

### Notes
-
