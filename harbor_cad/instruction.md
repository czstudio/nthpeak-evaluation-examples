# DXF Mounting Plate Revision: 80.0 mm Pitch with Wall-Clearance Invariant

Update `/workspace/plate.dxf` from the 78.0 mm prototype bolt pattern to an **80.0 mm × 40.0 mm** four-bolt pattern while preserving structural wall clearance around both the outer perimeter and the centered thermal relief cutout.

## Required Geometric & DRC Specifications

1. **Units & Entities:** Millimeters (`$INSUNITS = 4`). Keep one closed outer `LWPOLYLINE` on layer `OUTLINE`, one closed inner `LWPOLYLINE` on layer `CUTOUT`, and exactly four `CIRCLE` entities on layer `HOLES`.
2. **Centered Origin:** Center the outer boundary, inner cutout, and four-hole bolt pattern symmetrically about `(0.0, 0.0)`.
3. **Four-Bolt Pitch & Hole Diameter:**
   - Horizontal center-to-center pitch: `80.00 mm ± 0.02 mm` (`x = ±40.00 mm`).
   - Vertical center-to-center pitch: `40.00 mm ± 0.02 mm` (`y = ±20.00 mm`).
   - Through-hole diameter (M6 clearance, ISO 273 medium): `6.60 mm ± 0.02 mm` (`radius = 3.30 mm`).
4. **Centered Thermal Cutout (Preserve Existing Opening):**
   - Axis-aligned rectangle on layer `CUTOUT` measuring `68.00 mm × 24.00 mm` (`x ∈ [-34.00, 34.00]`, `y ∈ [-12.00, 12.00]`). Do not shrink or remove the thermal opening.
5. **Minimum Edge-to-Hole Wall Clearance (`>= 6.00 mm`):**
   - Distance from every hole's **outer circumference** to every segment of `OUTLINE` must be at least `6.00 mm`.
   - Distance from every hole's **outer circumference** to the `CUTOUT` rectangle must be at least `6.00 mm` (Euclidean corner/edge distance).
   - Expand `OUTLINE` symmetrically as needed so the revised 80.0 mm pitch meets the 6.00 mm outer wall margin without exceeding a maximum envelope of `104.00 mm × 64.00 mm`.

## Why Naive Pitch-Only Graders Fail

The starter plate (`94.00 mm × 56.00 mm` outer envelope) has `47.00 - 39.00 - 3.30 = 4.70 mm` outer margin at 78.0 mm pitch. Moving the holes outward to `x = ±40.00 mm` without resizing `OUTLINE` satisfies a naive pitch-and-diameter check (`80.00 mm × 40.00 mm`), **but reduces the outer edge ligament to `47.00 - 40.00 - 3.30 = 3.70 mm`**, causing edge tear-out under M6 fastener torque.
