# A1 / X2D Calibration Guide

A step-by-step calibration guide for the **Bambu Lab A1** and **X2D** with **OrcaSlicer**, delivered as a single offline HTML page with built-in G-code generators, plate builders and calculators.

Open `A1_X2D_Calibration_Guide.html` in any browser (or `START_HERE.html`). Everything runs locally in the page; no install or internet connection is needed except for external links and a few illustrations loaded from the OrcaSlicer wiki.

## What's in it

The guide is split into sets you run at different times:

| Set | When |
|---|---|
| **A · Printer calibration** | Once per printer, and after hardware work |
| **B · New filament type** | Once per filament product on each printer and nozzle |
| **C · New color** | A new color of a product that already passed Set B |
| **D · Which color to test with** | Which colors make each test easy to read |
| **E · Other printer** | Moving a calibrated filament between the A1 and the X2D: what carries over, what to redo |
| **F · Process tuning** | Speed and acceleration, then a final process validation: per printer and nozzle, after the filament is calibrated |
| **G · Additional nozzle** | Another nozzle size, a High Flow nozzle or the X2D right nozzle, once the primary nozzle is done: what carries over, what to redo |

Every step has three levels: an overview (what to do, pass criterion, what to save), a step-by-step page (model, test settings, what to measure, settings to update) and a background page (how it works, how to read the result, pitfalls, sources).

Built-in tools:

- **B2 / C2 flow tower calculator:** for OrcaSlicer's max flowrate tower, printed coarse then fine for a filament (B2) and fine only for each of its colors (C2): gives each tower's range, turns the height of the first bad layer into a flow and the max volumetric speed (÷ flow ratio, 20 % margin), and records it in the tracker.
- **B2 blob test (CNC Kitchen method, the alternative with a 0.001 g scale):** generates a ready-to-print `.gcode.3mf` from your own sliced base-cube template, then turns blob weights into a max volumetric speed.
- **B5 retraction plate:** copies of the retraction square with each value raised on the part, printed by object; its post-processor applies a different retraction length to each copy and marks every change in the G-code.
- **F1A band tower:** VFA / ringing by speed, written as vase-mode G-code.
- **B7 tower builder:** stacks 10 mm floors of gaaZolee's Smart compact temperature calibration tower (CC BY-SA, built in), one per value, each value raised on the front, with or without the 1.4 mm stand.
- **B7 fan band applier:** gives each floor (or another tower's bands) its own part-fan speed in your sliced file, and holds the X2D auxiliary fan fixed.
- **B3 adaptive PA builder:** turns an OrcaSlicer PA grid (several accelerations × speeds) into the adaptive pressure advance measurement lines for the filament profile.
- **Calculators** for flow ratio, shrinkage, elephant foot, hole and contour compensation.
- **Settings summary:** opened from the **Settings** link on each row of the tracker (or **All settings** under its list): the recorded settings on one card per printer, plate, nozzle, filament and color, by filament or by printer, ready to print.
- **Calibration tracker:** what's calibrated per printer, per filament (manufacturer, material, product) on each nozzle (size, flow type, X2D left and right) and per color. Nozzles and filaments are read from the OrcaSlicer files you load, calculator results record themselves, and a Track box on each step page marks the rest complete or skipped. **Import / Export** of all entered values as a JSON file. Everything you enter is also kept in the browser's storage and restored when you open the guide; a red "Latest results not exported" marker in the header shows when entries have changed since the last export or import, and importing asks before replacing the local copy.

## Third-party models

Some tests use models by other designers. Those whose licenses allow it are included with credit under their own licenses: the CN3D shrinkage bars, the retraction square (Nir Dobovizki), the variable retraction test (Viet Nguyen), the Smart compact temperature calibration tower floors (gaaZolee), the surface finish test (ordnerino), the ironing calibration (Tree Fiddy), the overhang test (tomi3d), the bridge test (DanZbo) and the support removal test (Uncle Jessy). A few others are linked from the steps and **not redistributed here**. [THIRD_PARTY.md](THIRD_PARTY.md) lists each one with its source link and license; download those into `Models/third_party/` so the guide's links work offline.

## Repository layout

```
A1_X2D_Calibration_Guide.html   the guide (single self-contained file)
START_HERE.html                 opens the guide
Models/                         test models made for this guide
Models/third_party/             your downloads of third-party models (not tracked)
Claude outputs/                 is_band_tower.py (F1A tower), standalone generator script
THIRD_PARTY.md                  third-party models, sources and licenses
CHANGELOG.md                    revision history
LICENSE                         CC BY-NC 4.0
```

Keep the folder structure together so the model links keep working. The current revision is shown in the guide's header; see [CHANGELOG.md](CHANGELOG.md) for what changed.

## License

The guide, its tools and the models in `Models/` are licensed under [CC BY-NC 4.0](LICENSE): you may share and adapt them with attribution, for non-commercial purposes. Exceptions are listed in [THIRD_PARTY.md](THIRD_PARTY.md).

Use at your own risk. The generated G-code drives a real machine; check the preview before printing.
