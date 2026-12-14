CALIBRATION MODELS - RevG (28 Nov 2026)
Models by other designers are included with credit where their license allows;
the rest are linked in the steps: download them into third_party/ (see ../THIRD_PARTY.md).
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

CN3D_Shrinkage_Bar_150mm.stl
CN3D_Shrinkage_Bar_200mm.stl
CN3D_Shrinkage_Bar_270mm.stl                Set B: B7, C3A shrinkage (CC BY-NC-SA 4.0, CN3D)
  https://docs.cn3d.eu/en/calibration/shrinkage. 150 x 25, 200 x 30, 270 x 35, all
  4 mm thick. Measure the straight end faces at mid-height.

Surface_Finish_Speed_Test_ordnerino.stl     Set A: A7 (CC BY-NC 4.0, ordnerino)
  https://www.printables.com/model/749906-surface-finish-speed-test. 107 x 56 x 30.
  Geometry only: set the speeds as A7 describes.

Overhang_Test_tomi3d.3mf                    Set B: B8A overhangs (CC BY-NC 4.0, tomi3d)
  https://www.printables.com/model/126029-overhang-test, as downloaded. 103 x 103 x 55, four sides,
  10 to 80 deg from vertical in 10 deg steps, steeper toward the top.

Bridge_Test_0.5-10_DanZbo.stl (+ Beginner_0.5-3, Pro_3.5-6.5, Expert_7-10)
                                            Set B: B8A bridges (CC BY 4.0, DanZbo)
  https://www.printables.com/model/109216-bridge-test-fast-low-cost-ender-3.
  Full test 106 x 100 x 8, or one of its three parts.

Retraction_Test.stl                         Set B: B6 retraction (CC BY-NC 4.0, Nir Dobovizki)
  20 mm square from the Fast over/under retraction test,
  https://www.printables.com/model/548788-fast-overunder-retraction-test.
  20 x 20 x 20, 2 mm base, four 5 x 5 corner pillars; built into the B6 plate
  builder (copies engraved with their values, plate prints by object).

Retraction_Test_Short.stl                   Set B: B6 retraction (CC BY-NC 4.0, modified from
                                            Nir Dobovizki's square above)
  The same square, 20 x 20 x 12 with 10 mm pillars, for a quicker print. Also
  built in: pick Short under Square in the B6 plate builder.

Variable_Retraction_Test_vietquocnguyen.stl Set B: B6 (CC BY, Viet Nguyen)
  Variable Retraction Test, https://www.thingiverse.com/thing:3318756 (the
  designer's Retraction_Test_v2.stl). 20 x 170 x 15.4, five pillars with
  10/20/40/80 mm gaps; optional check of longer travels at the chosen length.

Support_Removal_Test_UncleJessy.3mf         Set B: B9 supports (public domain, Uncle Jessy)
  https://www.printables.com/model/1038477-support-removal-test-no-more-stuck-supports
  (the designer's Test All Options.3mf). 11 plates, support top Z distance
  0.20-0.40 mm per object. Holds the designer's Elegoo presets: use the geometry
  with your own presets and check each copy keeps its override.

Ironing_Flow_Calibration_TreeFiddy_60mms.3mf Set B: B8 ironing (CC BY 4.0, Tree Fiddy)
  https://www.printables.com/model/1356734-orca-slicer-basic-ironing-calibration
  (the designer's ironing-flow-calibration-universal-60mms.3mf). Five copies,
  ironing flow 5/10/15/20/25% at 60 mm/s per object.

SmartTempTower_Floor_Plain_10mm.stl
SmartTempTower_Stand_1p4mm.stl              Set B: B5 cooling (CC BY-SA, gaaZolee)
  Plain floor (44.5 x 10 x 10) and stand (42.9 x 28.2 x 1.4) of the Smart compact
  temperature calibration tower by gaaZolee, https://www.thingiverse.com/thing:2729076,
  licensed CC BY-SA. Floor converted to STL from the designer's TempFloor_base.step.
  Each floor: stepped overhang 60/45/30/25 deg, bridge, stringing cone, rounded
  overhang. The B5 tower builder has both built in and stacks one floor per value
  with the value engraved on the front (left as sliced: the stand).

Input_shaping_Frequency_test.stl             Set A: A7A (reference only; OrcaSlicer model, AGPL-3.0)
  OrcaSlicer input-shaping tower: L-shaped, 120 x 120 x 60, twelve 5 mm
  scallops, vertical V-grooves. The A7A band tower generator in the guide has
  this geometry built in and writes the G-code itself (vase mode, one
  outer-wall speed per scallop). Slicing this STL in Orca for a Bambu printer
  is not the A7A test.
