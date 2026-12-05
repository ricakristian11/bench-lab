# Safety (applies to every procedure in this repo)

## Mains-powered devices (receivers, PSUs, TVs)
- Unplug first. Discharge large capacitors with the 1000 V discharger, then **confirm 0 V with the multimeter**.
- First power-up after any repair goes through the **dim bulb tester**. Bulb stays bright = short → unplug.
- Probe live circuits with **one hand only**, other hand away from the chassis. No jewelry.
- Never bypass a fuse with wire or a higher-rated fuse.

## Bench power supply (Jesverty SPS-3010) / voltage injection
- Set voltage **and** current limit **before** connecting leads.
- Never inject above a rail's normal operating voltage. Start current low (~1 A) and raise slowly.
- Check low-voltage accuracy against the multimeter before trusting the display.

## PC power supplies and GPUs
- Measure a GPU's 12 V input resistance to ground **before** connecting it to any PSU. ~0 Ω = short → bench supply only.
- Never mix modular PSU cables between brands or models (pinouts differ).

## Heat (iron, hot air, heat gun)
- Hot air: shield nearby plastic and parts with Kapton/foil tape. Preheat thick boards from below.
- Set the iron in its stand every time. Assume anything near the tip area is hot.
- Let parts cool before handling; boards hold heat longer than they look.

## Fumes and leaded solder
- Ventilate or use a fume extractor while soldering or heating flux.
- Leaded solder: no eating/drinking at the bench; wash hands after.

## ESD
- Wrist strap clipped to bare, unpainted metal (frame/bracket), not to a board or a powered PSU.
- Store loose boards in anti-static bags.

## Lithium batteries (phones, tablets, laptops)
- Disconnect the battery before working on a board. Never puncture, bend or heat a pouch cell.
- Swollen battery → stop, isolate it on a non-flammable surface, dispose of it at a battery drop-off.

## 48 V DC supply (GPU module build)
- Supplies with screw terminals have **mains on the input block**. Wire only when unplugged; terminal cover on before plugging in.
- Check the input-voltage selector (115 V) before first power.
- Verify the output voltage and the plug's polarity with the multimeter **before** connecting the load.
- Never plug or unplug the DC connector live. Switch off and wait for 0 V.
- 48 V is below the usual touch-hazard level when dry, but a short can arc and burn. Keep lugs covered and leave no loose wire ends.
- No GPU power without its heatsink mounted and the fans running.
