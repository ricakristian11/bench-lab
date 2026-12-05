# bench-lab

Repair and test bench notes: GPUs, audio gear, 3D printers and whatever else lands on the bench broken. Each fault gets a case study with measurements and photos; anything I do more than once becomes an SOP.

Related repos: `iot-lab` (home IoT + robotics), `garage-lab` (car).

## Case studies
| Date | Device | Fault | Status | PDF |
|---|---|---|---|---|
| 2026-10-21 | [ELEGOO Centauri Carbon 3D printer](case-studies/2026-10-21-centauri-carbon-printhead-fault.md) | ErrorCode 103 / "Printhead anomaly detected" | **closed 2026-11-11 — fixed.** The mainboard had failed; a donor unit's board cured it. The printhead cable, the usual suspect, tested fine | [PDF](case-studies/2026-10-21-centauri-carbon-printhead-fault.pdf) |
| 2026-10-25 | [EVGA GTX 1070 SC Black](case-studies/2026-10-25-gtx-1070-sc-not-detected.md) | Not detected, no display, fans off | **closed 2026-11-23 — practice board.** Memory-supply MOSFET shorted, slot 12 V reached the memory rail; rail shorted with no single faulty part. Not economical; no parts ordered | [PDF](case-studies/2026-10-25-gtx-1070-sc-not-detected.pdf) |
| 2026-10-25 | [Onkyo TX-SR393 AV receiver](case-studies/2026-10-25-onkyo-tx-sr393-no-power.md) | Dead: no lights, display or relay click | open — unplugged checks done (standby input path intact); tester arrived; **second in line: first power-up through the dim-bulb tester, lid on** | — |
| 2026-11-09 | [Intel i9-10850K (used)](case-studies/2026-11-09-i9-10850k-multicore-instability.md) | Crashes under multi-core load | **closed 2026-11-15 — CPU defective (one physical core), replaced.** Same board, RAM and PSU pass every test with the replacement. Return not completed; defective CPU kept as a spare | [PDF](case-studies/2026-11-09-i9-10850k-multicore-instability.pdf) |
| 2026-11-20 | [ASUS RTX 3060 12 GB](case-studies/2026-11-20-rtx-3060-not-working.md) | "Not working", no details | open — **next up:** unpowered intake (Session 1) | — |

Each closed case study has two files: the **working log** (`.md`, written as the work happened, checklists and all) and a **finalized report** (PDF, each step with its result). The report's source is in `docs/pdf-src/`; rebuild with `python3 scripts/md2pdf.py docs/pdf-src/<name>.md -o case-studies/<name>.pdf`.

### Order of work (updated 2026-12-04)
1. **RTX 3060**: Session 1 diagnostics (unpowered intake)
2. **Onkyo TX-SR393**: Session 2, first power-up through the dim-bulb tester
3. **RTX 2080 (probably a 2080 Ti)**: intake
4. Whenever it's in hand: Xbox 360 controller
5. **2 × Tesla V100 16 GB SXM2**: after everything above

### Queue (no case study yet)
| Device | Reported fault | Status |
|---|---|---|
| Gigabyte RTX 2080 Windforce | Disabled by Windows (likely Code 43), fans 100%, possible artifacts | arrived 2026-11-06; 8+8-pin power suggests it is a 2080 Ti (confirm with the cooler off). Intake after the 3060 and the Onkyo |
| Xbox 360 controller (friend's) | "Stopped working" — symptoms TBD | not in hand yet (added 2026-10-28) |
| 2 × NVIDIA Tesla V100 16 GB SXM2 modules | "Not detected by system", sold as faulty server pulls | bought December 2026; last in line. Needs an SXM2-to-PCIe adapter board before any test |

### Builds (not repairs)
| Build | Status |
|---|---|
| [Tesla V100 32 GB SXM3](bench-pc/v100-sxm3-build.md) on an SXM3-to-PCIe adapter with a separate 48 V supply | module, adapter board and 48 V cables in hand. To buy: 48 V supply (Mean Well LRS-600-48) with a switched mains relay box for remote start/stop, a heatsink that fits SXM3, two fans. To make: a printed fan shroud (PETG/ASA). No power-up until the supply and plug polarity are verified and the heatsink is mounted |

## Layout
- `case-studies/` — one fault per file
- `sop/` — repeatable procedures ([index](sop/README.md))
- `bench-pc/` — the bench workstation ([build](bench-pc/README.md))
- `scripts/` — helper scripts
- `docs/img/` — photos (cropped, no serials)
- `docs/pdf-src/` — finalized-report sources for the case-study PDFs
- `tools.md` — tool inventory · `SAFETY.md` — safety rules
- `templates/` — case study and SOP templates
