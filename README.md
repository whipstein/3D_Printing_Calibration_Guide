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

Every step has three levels: an overview (what to do, pass criterion, what to save), a step-by-step page (model, test settings, what to measure, settings to update) and a background page (how it works, how to read the result, pitfalls, sources).

Built-in tools:

- **B2 blob test (CNC Kitchen method):** generates a ready-to-print `.gcode.3mf` from your own sliced base-cube template, then turns blob weights into a max volumetric speed.
- **B4A overlap plate** and **B6 retraction plate:** multi-copy test plates with each value engraved on the part, plus a post-processor that applies a different retraction length to each copy.
- **A7A band tower:** VFA / ringing by speed, written as vase-mode G-code.
- **Calculators** for flow ratio, shrinkage, elephant foot, hole and contour compensation.
- **Calibration tracker** and **Import / Export** of all entered values as a JSON file (nothing is stored in the browser).

## Third-party models

Some tests use models by other designers (the CN3D shrinkage bar, the retraction square, several Printables/Thingiverse tests). They are **not redistributed here**. [THIRD_PARTY.md](THIRD_PARTY.md) lists each one with its source link; download them into `Models/third_party/` so the guide's links work offline.

## Repository layout

```
A1_X2D_Calibration_Guide.html   the guide (single self-contained file)
START_HERE.html                 opens the guide
Models/                         test models made for this guide
Models/third_party/             your downloads of third-party models (not tracked)
Claude outputs/                 is_band_tower.py, a standalone generator script for the A7A tower
THIRD_PARTY.md                  third-party models, sources and licenses
CHANGELOG.md                    revision history
LICENSE                         CC BY-NC 4.0
```

Keep the folder structure together so the model links keep working. The current revision is shown in the guide's header; see [CHANGELOG.md](CHANGELOG.md) for what changed.

## License

The guide, its tools and the models in `Models/` are licensed under [CC BY-NC 4.0](LICENSE): you may share and adapt them with attribution, for non-commercial purposes. Exceptions are listed in [THIRD_PARTY.md](THIRD_PARTY.md).

Use at your own risk. The generated G-code drives a real machine; check the preview before printing.
