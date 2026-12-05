# Case study: Onkyo TX-SR393 AV receiver — dead, no lights

_Repo: `bench-lab/case-studies/2026-10-25-onkyo-tx-sr393-no-power.md`_
_Status: **IN PROGRESS** — Session 1 (unplugged checks) done 2026-11-20. Session 2 (first power-up through the dim-bulb tester, lid on) is next: the tester arrived by 2026-12-04 and Session 2 is rewritten for it. Queue position: after the RTX 3060 diagnostics, before the 2080 Ti._

> **Privacy (repo rule):** no seller names, order numbers or serial numbers in this file or its photos. The rear-panel label photo stays in `private/`.

> **⚠️ MAINS DEVICE.** 120 V AC inside, plus large capacitors that stay charged after unplugging. Read section 5 before every session. The lid stays **on** until a session says otherwise.

---

## 1. Summary
| Field | Value |
|---|---|
| Device | Onkyo TX-SR393, 5.2-channel AV receiver (North American model, AC 120 V 60 Hz) |
| Acquired | Used, sold as not working; 30-day free returns |
| Cost | $59.99 shipped |
| Working value | ~$139–149 used (Oct 2026) |
| Arrived | 2026-10-25 |
| Decision | **Keep as a repair project** (2026-11-20) |
| Outcome | — |

## 2. Reported symptoms
- Completely dead: no standby light, no display, no relay click.
- FM antenna jack bent (cosmetic, separate from the fault).
- Came with the power cord only.

| Front, as received | Top, as received |
|---|---|
| ![](../docs/img/2026-10-25-onkyo-tx-sr393-P01.jpg) | ![](../docs/img/2026-10-25-onkyo-tx-sr393-P02.jpg) |

## 3. Hypotheses (ranked before testing)
1. **Standby supply not producing its low-voltage rail** (failed regulator, rectifier or capacitor after the standby transformer). The microcontroller never wakes, so nothing lights and the main relay never clicks.
2. **Open fuse or thermal fuse on the main transformer side.** Would stop full power-on, but usually leaves the standby light working, so less likely on its own.
3. **Short in the main supply or an output stage** that made a protection circuit or fuse act. The dim-bulb test screens for this.
4. Front-panel or microcontroller fault (hardest; only after 1–3).

**Analogy:** a receiver has a tiny always-on "init process" (the standby supply and microcontroller) that decides whether to start the big service (the main transformer and amplifiers) by closing a relay. No lights at all means init itself isn't running, or isn't getting power.

## 4. Tools
Multimeter (KAIWEETS HT118A), enclosed dim-bulb tester with voltmeter (arrived by 2026-12-04), capacitor discharger (1000 V rated), ESR meter (MESR-100), screwdrivers, microscope, phone camera.

## 5. Safety (mains)
- **Unplug before touching anything inside.** Switching off at the tester or the front panel is not enough.
- After unplugging, wait, then **discharge the large capacitors** with the discharger and **confirm 0 V with the multimeter** before any contact.
- First power-up, and every power-up after a repair, goes **through the dim-bulb tester**.
- If a live measurement is ever needed: one hand only, the other hand away from the chassis, no jewelry, probes with insulated shafts, meter range set before touching. Nothing in Session 2 needs it.
- Never bridge a fuse or fit a higher-rated one.
- Work on a dry, clear, non-conductive surface. Keep liquids away.

## 6. Session 1 — Unplugged checks (done 2026-11-20)
**Did:** with the receiver unplugged, measured resistance across the two plug prongs and from each prong to the metal chassis.

| Check | Reading | Meaning |
|---|---|---|
| Plug prong ↔ prong, both probe directions | **4.4 kΩ** | A complete path exists: cord, input fuse and the standby transformer's primary winding are intact |
| Each prong ↔ chassis | **OL** (open) | No leakage from the mains side to the metal case |

**What this shows**
- The standby input path is not open. Earlier research names the parts on that path as fuse **F9002** and the **sub (standby) transformer**; designators to be confirmed on the board when the lid comes off.
- This reading is the standby side only. The main transformer sits behind a relay that is open when the unit is off, so it is not part of this measurement.
- A dead unit with an intact standby primary points at hypothesis 1: the fault is probably **after** the standby transformer.

## 7. Session 2 — First power-up through the dim-bulb tester (lid ON)
_Revised 2026-12-04: the tester arrived with an instruction sheet written for antique tube radios. This section adapts it to a modern solid-state receiver._

**How the tester works:** an incandescent bulb is wired in series with the receiver. A healthy device draws little, so the bulb stays dim and the device gets nearly full voltage. A shorted device draws a lot, so the bulb lights up and takes the voltage instead of the fault. *Analogy:* a rate limiter in front of an untrusted service; a misbehaving client gets throttled instead of taking the system down.

**This tester (from its sheet):** a bulb position in series with a **device outlet**, a **voltmeter** that shows the voltage reaching the device, and a grounded outlet. The sheet shows two builds: a one-piece model (top outlet = bulb, bottom outlet = device) and a three-piece model. Mine is: ______. The receiver always goes in the **device** outlet; with no bulb fitted, the device outlet is dead.

**What I use from the sheet**
- Read the voltmeter: lower voltage and a brighter bulb mean the device is drawing more current.
- Start with the smaller bulb, step up only if needed.
- A dim glow is normal; a bright glow that stays is a problem.
- After it passes, the first run without the tester is on a power strip with a circuit breaker.
- Check the cord for frayed or exposed wire first.

**What I do differently for this receiver, and why**
- **No "full volume".** That advice is for radios. Here nothing is connected: no speakers, no HDMI, no antenna.
- **No 25 W or 40 W bulb for the power-on attempt.** A small bulb cannot pass enough current for the receiver to start, and the sagging voltage can look like a fault or trip its protection. The tester came with one **100 W incandescent** bulb, which is the right size: use it. (A 60 W first pass is gentler but optional.)
- **No 15–20 minute soak per bulb at this stage.** First pass is seconds: watch, read, switch off. A longer run comes only after it powers normally.
- The bulb limits current; it is **not** a fuse. The receiver's own fuses stay exactly as they are.

### Step 1 — Acceptance check of the tester (unplugged, multimeter)
| Check | Expect | Reading |
|---|---|---|
| Tester plug ground pin ↔ device-outlet ground hole | ≈ 0 Ω | |
| One plug blade ↔ one device-outlet slot (the straight-through side) | ≈ 0 Ω | |
| Other plug blade ↔ other device-outlet slot, bulb fitted | the bulb's cold resistance (guide below) | |
| Same, bulb removed | OL | |
| Each plug blade ↔ ground pin | OL | |

Cold-filament guide (approximate; a cold filament is roughly a twelfth to a fifteenth of its hot resistance):

| Bulb | 25 W | 40 W | 60 W | 100 W | 150 W |
|---|---|---|---|---|---|
| Cold resistance | 40–50 Ω | 25–30 Ω | 16–20 Ω | 9–12 Ω | 6–8 Ω |

- Bulbs must be real **incandescent or halogen**. LED and CFL bulbs do not work for this.
- Bulb supplied with the tester: **100 W incandescent** (cold resistance should read about 9–12 Ω in the check above). A 60 W bulb is optional.
- Meter check (plugged in, nothing in the device outlet, hands off): voltmeter reads ______ V. Expect roughly wall voltage.

### Step 2 — Record the receiver's rating
- Rear-panel label: ______ W or ______ A. (Not confirmed from the manual here; sibling models list about 3.3–3.8 A. **UNVERIFIED** for the TX-SR393.)

### Step 3 — Power-up
1. Nothing connected to the receiver. Lid on. Hands off its metal.
2. Fit the **100 W** bulb. Wall outlet → tester (off) → receiver in the **device** outlet.
3. Switch the tester on. Watch the bulb and the voltmeter for 10 seconds.
4. Press **ON/STANDBY** once. Watch the bulb, the voltmeter and the front panel, and listen for a relay click.
5. **Bulb bright for more than 2–3 seconds and the meter stays low (under about 40 V): switch off and unplug.**
6. If a smaller bulb is ever used and the receiver tries to start but the bulb glows steadily orange, the meter sits around 60–100 V and the unit clicks off or cycles: that is a bulb that is too small, not a fault. With the 100 W bulb the same picture means the receiver really is drawing too much: switch off and unplug.
7. Whatever happens: switch off at the tester, then **unplug**, before touching any cable or changing the bulb.

| Bulb | Moment | Bulb | Voltmeter | Front panel | Relay click? |
|---|---|---|---|---|---|
| 100 W | Tester on, receiver in standby | | | | — |
| 100 W | After pressing ON/STANDBY | | | | |

### Step 4 — Read the result
| What you see | Meaning | Next session |
|---|---|---|
| Bulb dark, meter near wall voltage, nothing on the panel, no click | No short. Standby supply is not waking the unit (hypothesis 1) | Lid off, unplugged: discharge, inspect the standby section, check fuses, then a planned standby-rail measurement |
| Bulb flashes then goes dim, meter recovers to near wall voltage, unit powers on | No hard short and it works on limited power | Step 5 |
| Standby light on, but no power-on or it shuts off (also on the 100 W bulb) | Standby works; main side or protection is acting | Lid off, unplugged: main fuses, relay, protection sense |
| Bulb bright and **stays** bright, meter stays low | Short on the powered side | Do not run it without the tester. Lid off, unplugged: rectifier, main capacitors, output transistors |

### Step 5 — Only if it powered on normally
1. Leave it on the 100 W bulb for 10–15 minutes. Watch the meter; stop at any smell, smoke or a brightening bulb.
2. Unplug. Then run it without the tester, plugged into a **power strip with a circuit breaker**.
3. Function test comes after that, in its own session.

**Stop after Session 2.** No lid-off work until the result is logged here and reviewed.

## 8. Measurement log (raw, in order)
| # | Date | What | Value |
|---|---|---|---|
| 1 | 2026-11-20 | Plug prong ↔ prong, unplugged | 4.4 kΩ both directions |
| 2 | 2026-11-20 | Prongs ↔ chassis | OL |

## 9. Root cause
_TBD._

## 10. Fix
_TBD._

## 11. Verification
_TBD (powers on without the tester, all channels play, runs warm for an hour without protection tripping)._

## 12. Cost & time
| Item | Cost |
|---|---|
| Receiver | $59.99 |
| Dim-bulb tester | fill in |
| Parts | |
| **Total** | |

## 13. Lessons learned
_TBD._

## Sources
- The tester's own instruction sheet (photographed 2026-12-04; adapted in section 7).
- Dim-bulb method: antiqueradio.org "Powering Your Radio Safely With a Dim-bulb Tester"; applied-ee notebook "Dim bulb tester"; AudioKarma forum threads (lower-tier) for bulb sizing.
- Onkyo TX-SR393 instruction manual (specifications page) for the power rating: to be read and filled in at Step 2.
- Service manual: not obtained yet.
