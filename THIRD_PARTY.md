# Third-party models and content

Models by other designers keep their own licenses. Where the license allows sharing, the model is included in `Models/` (or built into the guide) with credit; the rest are linked from the steps and can be downloaded into `Models/third_party/`, which git ignores.

## Included under their own licenses

| Item | Designer and source | License |
|---|---|---|
| `Models/Retraction_Test.stl`, `Models/Retraction_Test_Short.stl` and the same squares built into the B6 plate builder | Nir Dobovizki, Fast over/under retraction test, <https://www.printables.com/model/548788-fast-overunder-retraction-test> | CC BY-NC 4.0. The short square is a modified copy (pillars 10 mm instead of 18 mm). Plates made with the builder are modified copies (raised values) |
| `Models/Variable_Retraction_Test_vietquocnguyen.stl` (B6, the 170 mm strip) | Viet Nguyen (vietquocnguyen), Variable Retraction Test, <https://www.thingiverse.com/thing:3318756> | CC BY. The designer's `Retraction_Test_v2.stl`, renamed |
| `Models/Support_Removal_Test_UncleJessy.3mf` (B10) | Uncle Jessy, Support Removal Test, <https://www.printables.com/model/1038477-support-removal-test-no-more-stuck-supports> | Public domain. The designer's `Test All Options.3mf`, renamed |
| `Models/Ironing_Flow_Calibration_TreeFiddy_60mms.3mf` (formerly B9, no longer used) | Tree Fiddy, Orca Slicer basic ironing calibration, <https://www.printables.com/model/1356734-orca-slicer-basic-ironing-calibration> | CC BY 4.0. The designer's `ironing-flow-calibration-universal-60mms.3mf`, renamed |
| `Models/SmartTempTower_Floor_Plain_10mm.stl`, `Models/SmartTempTower_Stand_1p4mm.stl` and the same floor and stand built into the B5 tower builder | gaaZolee, Smart compact temperature calibration tower, <https://www.thingiverse.com/thing:2729076> (the tower OrcaSlicer's temperature calibration generates). The floor is converted to STL from the designer's `TempFloor_base.step` | CC BY-SA. Towers made with the builder are adaptations, shared under the same license |
| `Models/CN3D_Shrinkage_Bar_150mm.stl`, `_200mm.stl`, `_270mm.stl` (B8, C3A) | CN3D, shrinkage calibration, <https://docs.cn3d.eu/en/calibration/shrinkage> | CC BY-NC-SA 4.0. Exported from the designer's 3MF, where one bar is scaled to the three sizes (150 × 25, 200 × 30, 270 × 35 mm, 4 mm thick); the label modifiers are left out |
| `Models/Surface_Finish_Speed_Test_ordnerino.stl` (F1) | ordnerino, Surface Finish Speed Test, <https://www.printables.com/model/749906-surface-finish-speed-test> | CC BY-NC 4.0. Geometry only; the per-object speed settings of the original project are not included |
| `Models/Overhang_Test_tomi3d.3mf` (B9A) | tomi3d, Overhang Test, <https://www.printables.com/model/126029-overhang-test> | CC BY-NC 4.0. The designer's `Overhang Test.3mf`, renamed |
| `Models/Bridge_Test_0.5-10_DanZbo.stl` and its parts `Bridge_Test_Beginner_0.5-3_DanZbo.stl`, `Bridge_Test_Pro_3.5-6.5_DanZbo.stl`, `Bridge_Test_Expert_7-10_DanZbo.stl` (B9A) | DanZbo, Bridge test - fast & low cost, <https://www.printables.com/model/109216-bridge-test-fast-low-cost-ender-3> | CC BY 4.0 |
| `Models/Input_shaping_Frequency_test.stl` and the tower geometry built into the F1A generator | OrcaSlicer calibration models, <https://github.com/OrcaSlicer/OrcaSlicer> | AGPL-3.0 |
| Letter and digit shapes of the raised labels on built models (embedded in the guide as meshes) | DejaVu Sans Bold, DejaVu fonts, <https://dejavu-fonts.github.io/> | Bitstream Vera Fonts license (copyright © 2003 Bitstream, Inc.; Bitstream Vera is a trademark of Bitstream, Inc.); DejaVu changes are in the public domain. Outlines converted to flat meshes, narrowed to 90% width, the slashes of % and / widened so they print |
| Two ringing photos embedded in the guide (`ringing-test.jpg`, `ringing-benchy.jpg`) | Klipper documentation, <https://www.klipper3d.org/Resonance_Compensation.html> | GPL-3.0 |

## Linked, not included

Download these from their pages if you want them.

| Model | Designer | Used in | License | Source |
|---|---|---|---|---|
| Efficient Tuning Tower | TrocheHole | B5 (alternative) | CC BY-NC-SA 4.0 | <https://www.printables.com/model/551764-efficient-tuning-tower-for-temperature-fan-etc> |
| Square XY test (skew) | CN3D | Reference (sources) | CC BY-NC-SA 4.0 | <https://docs.cn3d.eu/en/calibration/skew> |
| CaliLantern Mk2 (paid) / Mk1 | Vector 3D | A6, B8 | Shop terms (Mk2) | <https://vector3d.shop/products/calilantern-calibration-tool-mk2> · <https://www.printables.com/model/900441-calilantern-calibration-stl-calculator-mk1> |

Your own projects that combine these models with your settings (for example a `Dimensional Test.3mf` holding the CN3D bar, the Orca Tolerance Test and the models from `Models/`) also belong in `Models/third_party/`.

## Referenced, not included

Several figures are loaded from the OrcaSlicer wiki (<https://github.com/OrcaSlicer/OrcaSlicer_WIKI>) when the page is viewed online; they are not copied into this repository. Methods are credited to their authors in each step's sources (OrcaSlicer wiki, CNC Kitchen, Ellis' Print Tuning Guide, Klipper, Prusa, CN3D, Vector 3D, Bambu Lab).
