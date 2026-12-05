# Build: Tesla V100 32 GB (SXM3) in the bench PC

_Status (2026-12-04): **planning, parts arriving.** Nothing has been powered. This is a build log, not a repair case study._

> **⚠️ Safety.** This build uses a mains-powered 48 V supply with screw terminals (mains is exposed at the input block until the cover is on) and a 48 V DC rail that can deliver hundreds of watts. Unplug before touching any wiring. See `SAFETY.md`, section "48 V DC supply".

## Goal
Run a 32 GB datacenter GPU module in the bench PC for local AI models (target: a 27–32B model with a large context at 8–10 tokens/s or better). The module was made for a server baseboard, so it needs a carrier board, its own 48 V supply and a cooler.

**Analogy:** the module is a library built for one framework. The adapter board is the compatibility shim, and the 48 V supply and cooler are the runtime it expects to find.

## Parts
| Part | Status | Notes |
|---|---|---|
| NVIDIA Tesla V100 32 GB, SXM3 module | owned | Bare module, no cooler. SXM3 is not interchangeable with SXM2 |
| SXM3-to-PCIe adapter board | owned | Marketplace board; no pinout or power-on notes in the listing |
| 2 × adapter power cable (mini 8-pin plug to two ring lugs) | owned | Yellow + black wires. Polarity to be confirmed by meter |
| 48 V supply: Mean Well LRS-600-48 (48 V, 12.5 A, 600 W) | to buy (≈ $60) | Set the input selector to 115 V if it has one. Buy from an authorized distributor |
| Mains relay box: Digital Loggers IoT Relay | to buy (≈ $38–40) | Enclosed, 12 A breaker, trigger input 3–48 V DC. Switches the supply's mains from a low-voltage signal |
| Heatsink that fits SXM3 | to find | Bare die and memory stack: spring-loaded screws, even pressure |
| 2 × high-static-pressure PWM fans | to buy after the heatsink | Size them to the heatsink; check fan current against the header |
| Printed fan shroud | to design | PETG or ASA (both owned), not PLA. Both printers are working |
| Power cord + fork terminals for the supply | to buy if no spare | |

## Why a separate 48 V supply
- The module's server platform distributes power at 48 V, and the adapter takes 48 V on a mini 8-pin socket.
- The module ran at up to about 350 W in its original server. With fans and conversion losses that is roughly 8 A at 48 V, so a 600 W supply runs at about two-thirds load.
- The bench PC's own 850 W PSU is not loaded by the GPU, apart from what the adapter takes through the slot.

## Power plan
**Stage 1, manual:** 48 V on → wait about 2 seconds → PC on. Shut down in reverse.

**Stage 2, remote start/stop:** the supply plugs into a normally-off outlet of the relay box. A low-voltage signal (the PC's 12 V, or an ESP32 pin from the planned power-button node) turns it on. Automate only after the adapter's power-on behaviour is known: a supply that comes up after the PC may make the card miss detection at boot.

| From | To | Voltage | Why |
|---|---|---|---|
| Wall | Relay box input | 120 V AC | switched mains, with breaker |
| Relay box, normally-off outlet | 48 V supply L / N / ground (via its cord) | 120 V AC | supply is live only when triggered |
| Supply +V | Adapter cable, positive lug | 48 V DC | GPU power |
| Supply −V | Adapter cable, ground lug | 0 V | return |
| Relay trigger + / − | PC 12 V and ground, or ESP32 pin and ground (stage 2) | 12 V or 3.3 V DC | remote start/stop |

## Cooling plan
1. Find and buy a heatsink confirmed for SXM3.
2. Measure its fin stack with the caliper.
3. Design a shroud that ducts two fans straight through the fins; print it in PETG or ASA.
4. Fit fans, then check temperatures at idle before any load. Option to verify later: cap the card's power with `nvidia-smi -pl`.

## First-power checklist (in this order)
- [ ] Supply alone, nothing on the output: reads 48.0 V on the multimeter. Unplug; wait for 0 V.
- [ ] Cable polarity, everything unplugged: the lug that has continuity to the adapter's bracket is ground.
- [ ] Adapter close-up photographed: number and type of power sockets, any markings.
- [ ] Cable fitted to the supply with the supply unplugged; terminal cover on.
- [ ] Voltage at the cable's plug measured before it ever meets the adapter.
- [ ] Heatsink mounted with fresh paste; fans running.
- [ ] BIOS: "Above 4G Decoding" located and enabled if the card is not detected (commonly needed for these cards; UNVERIFIED for this board).
- [ ] Never plug or unplug the 48 V connector live.

## Open items
- Adapter pinout and power-on order (asked of the seller).
- Whether the adapter also needs a 12 V PCIe input.
- Which heatsink fits the SXM3 hole pattern.
- Where the fans get power and PWM.
- Driver: this GPU generation is supported by the NVIDIA 580 driver branch only; the other cards on the bench also run on 580.

## Decisions so far
| Date | Decision | Why |
|---|---|---|
| 2026-12-04 | LRS-600-48 plus a mains relay box, not a supply with a built-in remote pin | About $100 total against $130–186; no mains relay wiring; the relay box is reusable for ESP32 projects |
| 2026-12-04 | Manual power sequence first | The adapter's required order is unknown |
| 2026-12-04 | Heatsink before shroud and fans | A shroud only moves air; the chip needs metal on it first |

## Later, separate from this build
Two Tesla V100 16 GB SXM2 modules bought as "not detected" are in the repair queue (last). They need an SXM2 adapter board to test, a different part from the SXM3 adapter above.
