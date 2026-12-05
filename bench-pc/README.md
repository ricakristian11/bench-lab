# Bench PC

Linux workstation that doubles as the GPU test bench: the CPU's iGPU drives the display, so a broken card can sit in the slot for testing and BIOS work. Open-air frame for fast card swaps.

## Build
| Part | Item | Status (2026-12-04) |
|---|---|---|
| CPU | Intel Core i9-10850K (LGA1200, UHD 630 iGPU) | installed 2026-11-14. This is the replacement: the first unit had one defective core ([case study](../case-studies/2026-11-09-i9-10850k-multicore-instability.md)) and is kept as a spare |
| Board | ASUS Prime Z490-P (ATX) | installed; BIOS 1602 |
| RAM | TeamGroup Vulcan Z 32 GB (2×16) DDR4-3200 CL16 | installed in A2/B2; XMP on; Memtest86+ 4 passes, 0 errors (2026-11-15) |
| Cooler | Corsair Nautilus 360 RS (used) + LGA1200 bracket kit | installed; pump on AIO_PUMP, radiator fans on CPU_FAN |
| PSU | EVGA 850 GQ (80+ Gold, semi-modular; 24-pin fixed, rest modular) | installed; cables verified 2026-11-06 with the [SOP](../sop/psu-cable-verification.md) |
| SSD | SK hynix PC711 512 GB NVMe (OPAL 2.0) | installed; Debian 13 |
| Frame | Open-air metal test bench | assembled |
| Power button | DIY: momentary button on F_PANEL PWR_SW (printed box planned) | to build |

Total ≈ $595, plus about $185 for the replacement CPU.

**Validated 2026-11-15:** 20-thread stress test and four memory-test passes clean with XMP on.

**GPU build in progress:** [Tesla V100 32 GB (SXM3)](v100-sxm3-build.md) on a PCIe adapter with its own 48 V supply.

## Notes
- Display from the **motherboard DP port** (HDMI 1.4b is 4K@30 only).
- 2nd full-length PCIe slot runs x4. M.2 slots take 2242/2260/2280, not 2230.
- Power budget worst case ≈ 750 W (CPU 250 + RTX 2080 ~250 + RTX 3060 ~170 + rest) → 850 W PSU.
- Use only the EVGA GQ's own modular cables.

## Verify on arrival
- [ ] AIO: check whether the pump plug is a fan header or SATA (sources conflict); tubing/fittings OK, bracket fits 75 mm LGA1200 spacing, pump + fans run; fresh paste
- [ ] PSU: run [psu-cable-verification](../sop/psu-cable-verification.md) (labels, ground-pin counts, no-load voltages); no fan noise
- [ ] SSD: SMART health; if OPAL-locked → PSID revert (wipes)
- [ ] RAM: XMP 3200 stable (memtest)
- [ ] Power button wired to PWR_SW (check manual pinout)

## Software
- Debian 13 with KDE Plasma (installed November 2026). Docker + NVIDIA Container Toolkit; KiCad, slicer, FreeCAD.
- Ollama for local models (CPU-only so far).
- RTX 20-series and newer on current NVIDIA drivers; GTX 10-series on the legacy branch.
