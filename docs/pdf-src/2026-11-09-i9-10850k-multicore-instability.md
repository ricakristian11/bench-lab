# Case study: i9-10850K (used) — crashes under multi-core load

_Finalized report, 2026-11-24; cost and return updated 2026-12-04. My working log is `case-studies/2026-11-09-i9-10850k-multicore-instability.md` in the bench-lab repo._

| | |
|---|---|
| **Part** | Intel Core i9-10850K (LGA1200, 10 cores / 20 threads), bought used |
| **Platform** | ASUS Prime Z490-P (BIOS 1602), 2 × 16 GB DDR4-3200, EVGA 850 GQ, 360 mm AIO, Debian 13 |
| **Symptom** | Restarts or freezes whenever many cores run at once; single-core work is fine |
| **Worked on** | 2026-11-06 to 2026-11-15 |
| **Outcome** | **CPU defective: one physical core. I replaced it and validated the system.** |
| **Proof** | A second CPU in the same board, RAM, PSU and BIOS passes every test the first one failed |

## Result in brief

One physical core of the first CPU (core 9, seen by Linux as cpu7 and cpu17) froze the whole system as soon as I brought it online, even at idle. With both of its threads offline, the other 18 ran at full load. Swapping only the CPU fixed everything, which also cleared my motherboard, memory, power supply and cooler mount.

**Method.** I treated it like bisecting a regression: reproduce the failure, remove one variable at a time, narrow down to the smallest unit that still fails, then confirm with a swap. For each step below I state what I did, the result, and what it meant.

---

## Investigation

### Step 1. Reproduce the failure (2026-11-08 and 11-09)

**What I did:** I ran Memtest86+ in Parallel mode (all 20 threads at once) at BIOS defaults.

**Result:** a restart about 5–6 seconds into the first all-core test, on every run.

**What it meant:** I had a reliable, fast reproduction that does not depend on the operating system.

### Step 2. Rule out the usual suspects (2026-11-09)

| Suspect | My test | Result | Verdict |
|---|---|---|---|
| RAM or XMP | Memtest86+ Round robin (one thread at a time), XMP 3200 CL16 | 1 pass, 0 errors | RAM good |
| XMP setting | Parallel test with XMP off (DDR4-2133) | still restarts | not XMP |
| Temperature | Temperature at the moment of the crash | 31–38 °C, crash within ~5 s | not heat |
| Power draw | Package power limits set to 125 / 125 W | still restarts | not average power |
| PSU cables | Verified earlier with my PSU cable SOP | pass | not cabling |
| Graphics driver | Debian boot with `nomodeset` | still freezes | not the driver |

**What it meant:** memory passes when tested one thread at a time, yet the system dies when threads run together. That pointed me at the CPU or the board, not the RAM.

### Step 3. Does it happen outside the memory test? (2026-11-09)

**What I did:** I booted a Debian live image normally, then with `maxcpus=1`.

| Boot | Result |
|---|---|
| Normal (20 threads) | freezes at a different point each time |
| `maxcpus=1` | boots and runs |

**What it meant:** the fault follows the number of active threads, not a particular program.

### Step 4. Bisect the cores (2026-11-09)

**What I did:** starting from `maxcpus=1`, I brought threads online one at a time through `/sys/devices/system/cpu/cpuN/online`, and checked the thread-to-core mapping with `lscpu -e`.

| Thread | Result |
|---|---|
| **cpu7** | **freezes the system, repeatedly, even at idle** |
| cpu18 | froze once; I could not reproduce it |
| all others | fine |

Mapping: **cpu7 and cpu17 are the two threads of physical core 9.**

**What it meant:** one specific core was suspect. To exclude it properly I had to take both of its threads offline; the pairing is not simply "N and N+10".

### Step 5. Load test with and without the suspect core (2026-11-09)

| Threads online | Load | Result |
|---|---|---|
| All except cpu7 (cpu17, the same core, still on) | full load on every thread | crashed |
| **All except cpu7 and cpu17 (core 9 fully off), 18 threads** | 100 % for 10 minutes | **stable** |

**What it meant:** with core 9 out of the picture the CPU handles full load. With any thread of core 9 active it fails. I planned a control run with a different core removed but did not record one, so my swap test in Step 8 is the stronger proof.

### Step 6. Rule out the socket (2026-11-09)

**What I did:** I removed the CPU, inspected the socket pins under the microscope and reseated it.

**Result:** same fault.

**What it meant:** not a contact or mounting problem.

### Step 7. Return, replacement and a workaround (2026-11-09 to 11-14)

- I filed a return as "item defective" and ordered a replacement i9-10850K from a refurbisher with 30-day returns.
- The return did not complete: I could not ship the CPU back within the window, so I kept it. It stays on the shelf as a spare with nine good cores.
- Meanwhile I kept the machine usable: boot with `maxcpus=7`, then a small systemd service brings every thread online except the two of core 9. Result: 18 working threads.

### Step 8. Swap test with the replacement CPU (2026-11-14 and 11-15)

**What I did:** I fitted the replacement and changed nothing else: same board, BIOS, RAM, PSU, cooler and Debian install. Then I repeated every test.

| Test | First CPU | Replacement CPU |
|---|---|---|
| Bring cpu7 + cpu17 online at idle | freeze | **no freeze, 20 threads** |
| Normal 20-thread boot, workaround removed | freeze | **OK** |
| `stress-ng --cpu 20`, 30 minutes | not run: the system would not stay up with 20 threads | **passed 20, failed 0** |
| Memtest86+ Parallel, XMP off | restart in ~5 s | **1 pass, 0 errors** |
| Memtest86+ Parallel, XMP DDR4-3200 CL16 | restart in ~5 s | **4 passes, 0 errors, 6 h 04 min** |

![stress-ng on the replacement CPU: 20 workers for 30 minutes, 0 failed](../img/2026-11-09-i9-10850k-P01.jpg)

| BIOS after I enabled XMP: 32 GB at DDR4-3200 | Memtest86+ Parallel: pass 4, errors 0 |
|---|---|
| ![](../img/2026-11-09-i9-10850k-P02.jpg) | ![](../img/2026-11-09-i9-10850k-P03.jpg) |

**What it meant:** I changed one part and every failing test now passes. The first CPU was defective, and the same result clears the board, memory, power supply and cooler mount.

---

## Root cause

The first CPU had one defective physical core (core 9). Bringing it online froze the system even with no load.

## Fix and verification

I replaced the CPU on 2026-11-14 and verified it with the table in Step 8. I signed the bench PC off on 2026-11-15 with XMP enabled.

## Cost

| Item | Cost |
|---|---|
| First CPU (defective) | $180.17 order total; return filed 2026-11-09 but not completed, no refund |
| Replacement CPU | $184.99 listing price |
| **Total** | **about $365** for one working CPU and one spare with a dead core, plus roughly a week of delay |

## What I learned

- I bisect CPUs like code: `maxcpus=1`, then bring cores online one at a time.
- To exclude a physical core I take **both** of its threads offline, and I check the mapping with `lscpu -e`.
- **Round-robin memory tests hide per-core faults.** One thread at a time passed on the bad CPU; only the parallel mode exposed it.
- **A swap test is the cleanest proof.** I changed one part and repeated every test, so the result also clears everything that stayed.
- I run an all-core stability test on a used CPU as soon as it arrives, inside the return window.
- Memtest86+'s RAM line shows the module's SPD/XMP profile, not the live speed. I confirm the running speed in the BIOS.
- I don't diagnose other hardware on an unstable platform. My GPU testing waited until this was closed.
- I keep a software workaround ready so the machine stays usable while a return runs.
- A filed return is not a refund. Next time I ship the part back the day the label arrives, before anything else can get in the way.
