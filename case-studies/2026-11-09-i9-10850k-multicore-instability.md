# Case study: i9-10850K (used) — crashes under multi-core load

_Repo: `bench-lab/case-studies/2026-11-09-i9-10850k-multicore-instability.md`_
_Status: **CLOSED 2026-11-15 — CPU DEFECTIVE, REPLACED.** One physical core (core 9) of the first CPU froze the system; a replacement CPU on the same board, RAM, PSU and BIOS passed every test. The return of the first CPU was filed 2026-11-09 but not completed (it could not be shipped back in time), so it was kept as a spare. Short version: section 7._

> **Privacy (repo rule):** no seller name, order/item number or CPU serial in this file or its photos. Keep the listing screenshots, order page and the CPU's serial photo in `private/` only.

---

## 1. Summary
| Field | Value |
|---|---|
| Part | Intel Core i9-10850K (LGA1200, 10C/20T), used, eBay |
| Platform | ASUS Prime Z490-P (BIOS 1602), 2×16 GB TeamGroup DDR4-3200, EVGA 850 GQ, Nautilus 360 RS (3rd-party LGA1200 bracket) |
| Delivered | ~2026-11-05 (confirm on order page) |
| Return deadline | ~30 days after delivery → ~2026-12-05 (**UNVERIFIED**, check order page) |
| Symptom | Restarts/freezes whenever many cores run at once; single-core works |
| Outcome | **CPU defective (physical core 9). Replaced; platform validated 2026-11-15** |

## 2. Already ruled out
| Suspect | Evidence |
|---|---|
| RAM / XMP | Memtest86+ v9.00 Round robin, XMP 3200 CL16: **1 pass, 0 errors** (2026-11-09). Parallel crash also happens with XMP **off** (DDR4-2133) |
| Temperature | 31–38 °C in memtest at crash time; crash within ~5 s |
| Average power draw | Package Power Limits 125/125 W → still crashes |
| PSU cables | Verified with `sop/psu-cable-verification.md` (2026-11-06) |
| Graphics driver | Freezes also happen with `nomodeset` |

## 3. Key findings
1. Memtest86+ v9.00 **Parallel** (20 threads): restart ~5–6 s into the first all-core test, every run. **Round robin** (one thread at a time): passes.
2. Debian live 13 boot: freezes at **different points** (splash, `systemd-udevd`, after SATA scan). With **`maxcpus=1`** it boots fine.
3. Bringing cores online one at a time (`/sys/devices/system/cpu/cpuN/online`): **cpu7 freezes the system repeatedly**; cpu18 froze once (retest).
4. Topology (`lscpu -e`): **cpu7 + cpu17 = physical core 9**; cpu8 + cpu18 = core 7; cpu9 + cpu19 = core 8.
5. All threads except cpu7 under full `yes` load (cpu17 still on): **crashed**.

## 4. Controlled tests (fill in)
| Test | Threads online | Load | Duration | Result | Max temp | Video |
|---|---|---|---|---|---|---|
| A | All except cpu7 + cpu17 (core 9 off) = 18 | `yes` ×18 | 10 min (then 30–60 min) | **Stable, 10 min at 100 %** (longer run not done) | not recorded | V3 |
| B (control) | All except cpu3 + cpu13 (core 3 off, core 9 on) = 18 | `yes` ×18 | 10 min | not recorded | | V4 |
| C | Online cpu7 from maxcpus=1 (×3 repeats) | idle | — | **Freezes even at idle** (repeat count not recorded) | | V2 |
| D | cpu18 online test (×3 repeats) | idle | — | not recorded | | — |

**Verdict rule:** A stable + B crash → physical core 9 defective (same load, only the core differs).

**What actually settled it:** test A stable, test C freezing at idle, the fault unchanged after a socket inspection and reseat, and then the swap test in section 7 (a different CPU in the same system passes everything). The control test B was not recorded, so the swap is the stronger proof.

## 5. Evidence checklist
_Note at close-out: these boxes were not ticked as the work happened. The return was filed on 2026-11-09 with the evidence gathered that day; listing/order screenshots, videos and the CPU photos belong in `private/`._

**Before anything else**
- [ ] 📷 Listing screenshots (title, description, condition, any "tested/working" wording, photos) → `private/`
- [ ] 📷 Order page with delivery date → `private/`

**Stock settings (show it isn't an overclock)**
- [ ] 📷 BIOS after F5 (Load Optimized Defaults): XMP off, no core ratio changes, BIOS version 1602, CPU detected
- [ ] 📷 Memtest86+ Round robin PASS screen (RAM is good)

**Videos (one continuous take each; show the clock)**
- [ ] V1: Memtest86+ Parallel at defaults → restart ~5 s in
- [ ] V2: Live Debian `maxcpus=1` → type the cpu7 online command → system freezes (mouse/clock stop)
- [ ] V3: Test A running 10+ min, System Monitor at 100%, clock at start and end
- [ ] V4: Test B (control) → crash

**Hardware condition (protects you from "buyer damaged it")**
- [ ] 📷 CPU top (model markings; crop the serial) and **bottom pads** under the microscope before reinstalling or returning
- [ ] 📷 Motherboard socket pins (microscope) — straight, none missing
- [ ] 📷 Cooler bracket mounted (even pressure)

**Optional (strengthens the claim)**
- [ ] Same failure with the PSU swapped (gaming PC's PSU + its own cables)
- [ ] LLC Level 3 / Turbo off results (shows it's the part, not settings)

## 6. Timeline (raw)
| Date/time | What | Result | Evidence |
|---|---|---|---|
| 2026-11-06 | First boot to BIOS | OK | photo |
| 2026-11-08 | Memtest Parallel, XMP on | restart ~5 s | photo |
| 2026-11-09 | Memtest Parallel, XMP off / 125 W cap | restart | photo |
| 2026-11-09 | Memtest Round robin, XMP 3200 | 1 pass, 0 errors | photo |
| 2026-11-09 | Live Debian boot (normal, nomodeset) | freezes at varying points | photos |
| 2026-11-09 | Live Debian `maxcpus=1` | boots | — |
| 2026-11-09 | Core-by-core onlining | cpu7 freezes (repeat), cpu18 once | — |
| 2026-11-09 | All but cpu7, full load | crash | photo |
| 2026-11-09 ~17:29 | Test A (core 9 off) | stable, 18 threads at 100 % for 10 min | |
| 2026-11-09 | Socket inspected, CPU reseated | same fault | |
| 2026-11-09 | Return filed (eBay Money Back Guarantee, "item defective") | filed, but **not completed**: the CPU was not shipped back within the window. No refund | `private/` |
| 2026-11-09 | Replacement i9-10850K ordered (refurbisher, 30-day returns) | — | |
| 2026-11-09 → 11-14 | Workaround on Debian: GRUB `maxcpus=7` + a service onlining every thread except core 9 (18 threads) | usable | |
| 2026-11-14 | Replacement CPU installed, same board / BIOS 1602 / RAM / PSU / cooler | boots, 20 threads | |
| 2026-11-14 | Online cpu7 + cpu17 at idle | `nproc` = 20, no freeze | |
| 2026-11-14 | Normal 20-thread boot, workaround removed | OK | |
| 2026-11-14 16:58 | `stress-ng --cpu 20 --timeout 30m` | passed 20, failed 0; 63 °C early in the run | P01 |
| 2026-11-14 | Memtest86+ v7.20 Parallel (20T), XMP off | 1 pass, 0 errors | |
| 2026-11-14 17:55–18:07 | XMP I enabled; DDR4-3200 CL16 confirmed in BIOS | OK | P02 |
| 2026-11-15 00:12 | Memtest86+ v7.20 Parallel (20T), XMP 3200 | **4 passes, 0 errors, 6:03:58**, CPU 37–40 °C | P03 |

## 7. Outcome
**Root cause:** the first CPU had one defective physical core (core 9 = logical cpu7 + cpu17). Bringing that core online froze the system even at idle; with it offline, 18 threads ran at full load.

**Fix:** CPU replaced with another used i9-10850K on 2026-11-14. Nothing else was changed: same motherboard, BIOS 1602, RAM, PSU, cooler and Debian install.

**Verification (replacement CPU)**

| Test | Result |
|---|---|
| Online cpu7 + cpu17 at idle | No freeze, 20 threads |
| Normal boot with the 18-thread workaround removed | OK |
| `stress-ng --cpu 20`, 30 min | Passed 20, failed 0 |
| Memtest86+ v7.20 Parallel (20 threads), XMP off | 1 pass, 0 errors |
| Memtest86+ v7.20 Parallel (20 threads), XMP DDR4-3200 CL16 | 4 passes, 0 errors, 6 h 04 min |

Because only the CPU changed, this also clears the motherboard, RAM, PSU and cooler mount.

![stress-ng: 20 workers, 30 minutes, 0 failed](../docs/img/2026-11-09-i9-10850k-P01.jpg)

| BIOS after enabling XMP (DDR4-3200) | Memtest86+ Parallel: 4 passes, 0 errors |
|---|---|
| ![](../docs/img/2026-11-09-i9-10850k-P02.jpg) | ![](../docs/img/2026-11-09-i9-10850k-P03.jpg) |

**Return:** filed 2026-11-09 under eBay's Money Back Guarantee as "item defective", but **not completed**: the CPU could not be shipped back within the window, so there was no refund. It is kept as a spare with nine good cores (possible use: a later build, only after a long soak test with core 9 offline).

**Cost**

| Item | Cost |
|---|---|
| First CPU (defective) | $180.17 order total; return not completed, no refund |
| Replacement CPU | $184.99 listing price |
| **Total** | **≈ $365** for one working CPU and one spare with a dead core, plus about a week of delay |

## 8. Lessons learned
- Bisect CPUs like code: `maxcpus=1`, then online cores one at a time.
- Exclude a physical core by offlining **both** threads (check `lscpu -e`, don't assume N+10).
- A control test with the same load but a different core removed separates "bad core" from "too much load".
- Run an all-core stability test on used CPUs as soon as they arrive (inside the return window).
- **A swap test is the cleanest proof.** One part changed, every test repeated, so the result also clears everything that stayed.
- **Round-robin memory tests hide per-core faults.** One thread at a time passed on the bad CPU; only the parallel mode exposed it.
- Memtest86+'s RAM line shows the module's SPD/XMP profile, not the live speed. Confirm the running speed in the BIOS.
- Don't diagnose other hardware on an unstable platform. GPU slot tests waited until this was closed.
- Keep a software workaround ready (offline the bad core at boot) so the machine stays usable while the return runs.
- A filed return is not a refund: ship the part back the day the label arrives.

## 9. Evidence (photos)
In `docs/img/`, resized, metadata removed. Listing and order screenshots, crash videos and CPU photos stay in `private/`.

| ID | Shows |
|---|---|
| [P01](../docs/img/2026-11-09-i9-10850k-P01.jpg) | `stress-ng --cpu 20 --timeout 30m` on the replacement CPU: passed 20, failed 0 |
| [P02](../docs/img/2026-11-09-i9-10850k-P02.jpg) | BIOS EZ Mode after XMP: i9-10850K, BIOS 1602, 32 GB at DDR4-3200 |
| [P03](../docs/img/2026-11-09-i9-10850k-P03.jpg) | Memtest86+ v7.20, 20 threads parallel: pass 4, errors 0, 6:03:58 |
