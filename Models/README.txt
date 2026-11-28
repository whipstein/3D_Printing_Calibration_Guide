CALIBRATION MODELS - RevG (28 Nov 2026)
Third-party models (CN3D bar, retraction square, Printables tests) are not
included: download them into third_party/ (see ../THIRD_PARTY.md).
All dimensions in millimetres. Import into your current printer/filament/process
presets at 100% scale. The STLs contain geometry only.

First_Layer_Patch_30x30x0p20_mm.stl        Set A: A2, A5
  30 x 30 x 0.20. First layer height 0.20, exactly ONE layer in Preview.
  No raft (Raft layers = 0), brim or ironing. Start at bed center; five
  positions only to check bed coverage. Judge joined lines and adhesion;
  don't adjust the gap to make a caliper read 0.20.

Measurement_Cross_40mm.stl
Measurement_Cross_150mm.stl                 Set B: B7 size (shrinkage + outline offset), C5, E3
  Plus-shaped, arms 10 mm wide, 6 mm tall; X and Y engraved on top.
  Outside jaws fully seated on the two flat end faces of each arm, X and Y
  separately, 3-5 readings each. The 0.6 mm chamfer at the bottom of each
  end face keeps the jaws off the first layer. Seam position: Aligned (not
  Aligned back) so seams go into the four inner corners; check in Preview.
  40 + 150 mm along the same axis separate scale from outline offset.

Flare_Block_30x30x10_mm.stl                 Set B: B7 base flare
  30 x 30 x 10 with 3 mm corner notches: seams sit in the notches, the flat
  faces between them are for the jaws. B = jaws flat on the first layer,
  W = 3-5 mm up. X and Y.

Verification_Block_30x30x10_mm.stl         (previous flare block, replaced by Flare_Block)
  Measure X and Y. Base width B (jaws on the bottom lip) vs wall width W
  3-5 mm up, above the flare. Three readings each, away from the seam.
  Elephant-foot trial ~ current + (B - W) / 2 per side.

Verification_Ring_OD30_ID20_H10_mm.stl     Set B: B7 holes / outer diameter
  Measure OD and ID in X and Y above the base.
  Hole/contour offset ~ old + (nominal - measured) / 2 per side.
  Also check the real hole sizes your parts use.

Verification_Z_Pillar_10x10x20_mm.stl
Verification_Z_Pillar_10x10x80_mm.stl      Set A: A8 (optional)
  Only if heights are off. Same absolute error on both = fixed offset;
  error that grows with height = proportional (Z shrinkage).

third_party/Dimensional Test.3mf            Sets A/B/C  (not shared: contains CN3D models)
  Your X2D project (Bambu Lab X2D 0.4, 0.20 mm Standard). Contains all of the
  above plus the CN3D shrinkage bars (150 and 200 mm), CN3D Square XY Test and
  Orca Tolerance Test. Bars: measure the straight end faces at mid-height, not
  the chamfered top edges; keep the saved instance scaling. The project stores
  XY shrinkage 99.88% - record the value actually active when you print.

PRINT SETUP (block, ring, pillars)
  0.20 mm layers, 3 walls, 15% infill, at least 4 top and 3 bottom layers,
  no raft, brim, supports or ironing. Cool fully before measuring.

Orca Tolerance Test (built in): Prepare > right-click plate > Add Handy Model.

Overlap_Test_TopBottom_10-40pct.3mf  B4A: six overlap specimens (10/15/20/25/30/40% top/bottom infill/wall overlap as per-object settings, value engraved on the front). Geometry only; other values: use the B4A plate builder in the guide.

Input_shaping_Frequency_test.stl             Set A: A7A (reference only; OrcaSlicer model, AGPL-3.0)
  OrcaSlicer input-shaping tower: L-shaped, 120 x 120 x 60, twelve 5 mm
  scallops, vertical V-grooves. The A7A band tower generator in the guide has
  this geometry built in and writes the G-code itself (vase mode, one
  outer-wall speed per scallop). Slicing this STL in Orca for a Bambu printer
  is not the A7A test.
