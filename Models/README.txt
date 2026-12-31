CALIBRATION MODELS - RevG (28 Nov 2026)
Models by other designers are included with credit where their license allows;
the rest are linked in the steps: download them into third_party/ (see ../THIRD_PARTY.md).
All dimensions in millimetres. Import into your current printer/filament/process
presets at 100% scale. The STLs contain geometry only.

First_Layer_Patch_30x30x0p10_mm.stl        Set A: A2, A5; Set G: G1 (0.2 nozzle)
First_Layer_Patch_50x50x0p10_mm.stl          the same, 50 x 50
First_Layer_Patch_30x30x0p20_mm.stl        Set A: A2, A5; Set G: G1 (0.4 nozzle)
First_Layer_Patch_50x50x0p20_mm.stl          the same, 50 x 50
First_Layer_Patch_30x30x0p30_mm.stl        Set A: A2, A5; Set G: G1 (0.6 nozzle)
First_Layer_Patch_50x50x0p30_mm.stl          the same, 50 x 50
First_Layer_Patch_30x30x0p40_mm.stl        Set A: A2, A5; Set G: G1 (0.8 nozzle)
First_Layer_Patch_50x50x0p40_mm.stl          the same, 50 x 50
  30 x 30 (or 50 x 50), one first layer thick: 0.10 / 0.20 / 0.30 / 0.40 mm,
  the first layer height of Bambu's A1 and X2D process presets for the
  0.2 / 0.4 / 0.6 / 0.8 mm nozzle. A post in the back left corner lifts the
  patch off the plate: 2 x 2 x 4 mm (0.10: 40 layers; 0.20: 20 layers),
  3 x 3 x 6 mm (0.30) and 4 x 4 x 8 mm (0.40), 20 layers each.
  First layer height = the patch thickness: the square is exactly ONE layer
  in Preview, the post starts on layer 2. A small inner-wall loop under the
  post on layer 1 is normal.
  No raft (Raft layers = 0), brim or ironing. Start at bed center; five
  positions only to check bed coverage. Judge joined lines and adhesion;
  don't adjust the gap to make a caliper read 0.20.

PA_Check_Piece_47x22x10_mm.stl              Set B: B3 (and C2)
  47 x 22 x 10 block: a 60 degree point, a 150 degree corner either side of
  it, four square outside corners, one inside corner, and a back wall bowed
  out 2 mm. Print with the K you chose and your production settings. Seam
  position Aligned hides the seam in the inside corner; set it to Back on
  the piece and it runs up the middle of the bowed back wall. Bulging corners: K up a step; a gap after the corners
  or a seam opening into a groove: K down a step.

Measurement_Cross_40mm.stl
Measurement_Cross_150mm.stl                 Set B: B6 without a CaliLantern, C5, E3
  Plus-shaped, arms 10 mm wide, 6 mm tall; X and Y engraved on top.
  Outside jaws fully seated on the two flat end faces of each arm, X and Y
  separately, 3-5 readings each. The 0.6 mm chamfer at the bottom of each
  end face keeps the jaws off the first layer. Seam position: Aligned (not
  Aligned back) so seams go into the four inner corners; check in Preview.
  40 + 150 mm along the same axis separate scale from outline offset.

Flare_Block_30x30x10_mm.stl
Verification_Block_30x30x10_mm.stl
Verification_Ring_OD30_ID20_H10_mm.stl      (no longer used in B6)
  B6 now takes contour and holes from the CaliLantern and the Orca Tolerance
  Test, and elephant foot from the gauge plate that the guide's B6 builder makes.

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

CN3D_Shrinkage_Bar_150mm.stl
CN3D_Shrinkage_Bar_200mm.stl
CN3D_Shrinkage_Bar_270mm.stl                Set B: B6, C3A shrinkage (CC BY-NC-SA 4.0, CN3D)
  https://docs.cn3d.eu/en/calibration/shrinkage. 150 x 25, 200 x 30, 270 x 35, all
  4 mm thick. Measure the straight end faces at mid-height.

Surface_Finish_Speed_Test_ordnerino.stl     Set F: F1 (CC BY-NC 4.0, ordnerino)
  https://www.printables.com/model/749906-surface-finish-speed-test. 107 x 56 x 30.
  Geometry only: set the speeds as F1 describes.

Overhang_Test_tomi3d.3mf                    Set B: B9A overhangs (CC BY-NC 4.0, tomi3d)
  https://www.printables.com/model/126029-overhang-test, as downloaded. 103 x 103 x 55, four sides,
  10 to 80 deg from vertical in 10 deg steps, steeper toward the top.

Bridge_Test_0.5-10_DanZbo.stl (+ Beginner_0.5-3, Pro_3.5-6.5, Expert_7-10)
                                            Set B: B9A bridges (CC BY 4.0, DanZbo)
  https://www.printables.com/model/109216-bridge-test-fast-low-cost-ender-3.
  Full test 106 x 100 x 8, or one of its three parts.

Retraction_Test.stl                         Set B: B5 retraction (CC BY-NC 4.0, Nir Dobovizki)
  20 mm square from the Fast over/under retraction test,
  https://www.printables.com/model/548788-fast-overunder-retraction-test.
  20 x 20 x 20, 2 mm base, four 5 x 5 corner pillars; built into the B5 plate
  builder (copies labeled with raised values, plate prints by object).

Retraction_Test_Short.stl                   Set B: B5 retraction (CC BY-NC 4.0, modified from
                                            Nir Dobovizki's square above)
  The same square, 20 x 20 x 12 with 10 mm pillars, for a quicker print. Also
  built in: pick Short under Square in the B5 plate builder.

Variable_Retraction_Test_vietquocnguyen.stl Set B: B5 (CC BY, Viet Nguyen)
  Variable Retraction Test, https://www.thingiverse.com/thing:3318756 (the
  designer's Retraction_Test_v2.stl). 20 x 170 x 15.4, five pillars with
  10/20/40/80 mm gaps; optional check of longer travels at the chosen length.

Support_Removal_Test_UncleJessy.3mf         Set B: B10 supports (public domain, Uncle Jessy)
  https://www.printables.com/model/1038477-support-removal-test-no-more-stuck-supports
  (the designer's Test All Options.3mf). 11 plates, support top Z distance
  0.20-0.40 mm per object. Holds the designer's Elegoo presets: use the geometry
  with your own presets and check each copy keeps its override.

Ironing_Flow_Calibration_TreeFiddy_60mms.3mf No longer used: flow only; the B9 plate builder tests speed and flow (CC BY 4.0, Tree Fiddy)
  https://www.printables.com/model/1356734-orca-slicer-basic-ironing-calibration
  (the designer's ironing-flow-calibration-universal-60mms.3mf). Five copies,
  ironing flow 5/10/15/20/25% at 60 mm/s per object.

SmartTempTower_Floor_Plain_10mm.stl
SmartTempTower_Stand_1p4mm.stl              Set B: B7 cooling (CC BY-SA, gaaZolee)
  Plain floor (44.5 x 10 x 10) and stand (42.9 x 28.2 x 1.4) of the Smart compact
  temperature calibration tower by gaaZolee, https://www.thingiverse.com/thing:2729076,
  licensed CC BY-SA. Floor converted to STL from the designer's TempFloor_base.step.
  Each floor: stepped overhang 60/45/30/25 deg, bridge, stringing cone, rounded
  overhang. The B7 tower builder has both built in and stacks one floor per value
  with the value raised on the front (left as sliced: the stand).

Input_shaping_Frequency_test.stl             Set F: F1A (reference only; OrcaSlicer model, AGPL-3.0)
  OrcaSlicer input-shaping tower: L-shaped, 120 x 120 x 60, twelve 5 mm
  scallops, vertical V-grooves. The F1A band tower generator in the guide has
  this geometry built in and writes the G-code itself (vase mode, one
  outer-wall speed per scallop). Slicing this STL in Orca for a Bambu printer
  is not the F1A test.
