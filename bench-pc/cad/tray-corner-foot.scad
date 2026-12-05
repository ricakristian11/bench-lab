// tray-corner-foot.scad
// Corner cradle foot for the bench PC's open-air tray.
// No screws or glue: the tray corner drops into the pocket; gravity and the two lips hold it.
// All 4 feet are identical (the shape is symmetric about its diagonal); just rotate each one to its corner.
//
// Material: PETG. Orientation: as modeled (flat bottom on the bed). No supports.
// Suggested: 0.2 mm layers, 3 walls, 30-40 % infill.
// Measure with the caliper before printing (see the two "Measure first" values).

/* [Measure first] */
lift  = 12;   // mm of air between desk and tray bottom; must clear anything under the tray (screw heads, standoffs)
lip_h = 6;    // mm the lips rise up the tray's side; keep it below any holes or bends in the tray wall

/* [Foot size] */
pocket = 30;  // mm the tray corner reaches into the foot (size of the ledge it rests on)
wall   = 4;   // mm lip thickness

size = pocket + wall;

difference() {
    // solid block: base (lift) + lips (lip_h)
    cube([size, size, lift + lip_h]);

    // pocket: the tray corner sits here, resting on the ledge at z = lift
    translate([wall, wall, lift])
        cube([size, size, lip_h + 1]);
}
