# Third-party models and content

## Not included: download these yourself

These models belong to their designers and are **not redistributed** in this repository. Download them from the original pages (check each page's license) and put them in `Models/third_party/`. The guide's local links point there.

| Model | Designer | Used in | Source |
|---|---|---|---|
| Shrinkage calibration bar (150 / 200 / 270 mm) | CN3D | B7, C3A | <https://docs.cn3d.eu/en/calibration/shrinkage> |
| Square XY test (skew) | CN3D | Reference (sources) | <https://docs.cn3d.eu/en/calibration/skew> |
| 20 mm retraction square (B6 plate builder model) | *(add designer)* | B6 | *(add link)* |
| Efficient Tuning Tower | TrocheHole | B5 | <https://www.printables.com/model/551764-efficient-tuning-tower-for-temperature-fan-etc> |
| Bridge test, fast & low cost | DanZbo | B8A | <https://www.printables.com/model/109216-bridge-test-fast-low-cost-ender-3> |
| 4 way overhang test | ilikeapples12 | B8A | <https://www.printables.com/model/355866-4-way-overhang-test> |
| Support Removal Test | Uncle Jessy | B9 | <https://www.printables.com/model/1038477-support-removal-test-no-more-stuck-supports> |
| Orca Slicer basic ironing calibration | Tree Fiddy | B8 | <https://www.printables.com/model/1356734-orca-slicer-basic-ironing-calibration> |
| Surface Finish Speed Test | ordnerino | A7 | <https://www.printables.com/model/749906-surface-finish-speed-test> |
| Variable Retraction Test | Viet Nguyen | B6 (alternative) | <https://www.thingiverse.com/thing:3318756> |
| CaliLantern Mk2 (paid) / Mk1 | Vector 3D | A6, B7A | <https://vector3d.shop/products/calilantern-calibration-tool-mk2> · <https://www.printables.com/model/900441-calilantern-calibration-stl-calculator-mk1> |

The B6 plate builder asks you to load the retraction square yourself (`.stl` or `.3mf`); nothing of it is embedded in the guide.

Projects that combine these models with your own settings (for example a `Dimensional Test.3mf` holding the CN3D bar, the Orca Tolerance Test and the models from `Models/`) also belong in `Models/third_party/`.

## Included under their own licenses

| Item | Source | License |
|---|---|---|
| `Models/Input_shaping_Frequency_test.stl` and the tower geometry built into the A7A generator | OrcaSlicer calibration models, <https://github.com/OrcaSlicer/OrcaSlicer> | AGPL-3.0 |
| Two ringing photos embedded in the guide (`ringing-test.jpg`, `ringing-benchy.jpg`) | Klipper documentation, <https://www.klipper3d.org/Resonance_Compensation.html> | GPL-3.0 |

## Referenced, not included

Several figures are loaded from the OrcaSlicer wiki (<https://github.com/OrcaSlicer/OrcaSlicer_WIKI>) when the page is viewed online; they are not copied into this repository. Methods are credited to their authors in each step's sources (OrcaSlicer wiki, CNC Kitchen, Ellis' Print Tuning Guide, Klipper, Prusa, CN3D, Vector 3D, Bambu Lab).
