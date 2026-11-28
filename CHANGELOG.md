# Revision history

The guide's current revision is shown in its header bar. Earlier revisions are not kept as files; this log records what changed.

## RevG · 28 Nov 2026
- Prepared for sharing on GitHub: README.md, LICENSE (CC BY-NC 4.0), THIRD_PARTY.md, .gitignore.
- Third-party models are no longer bundled or embedded. They go in `Models/third_party/` (not tracked); THIRD_PARTY.md lists each source.
- B6 retraction plate builder: loads your own copy of the retraction square (`.stl` or `.3mf`) instead of a built-in copy; new "base top above bed" field.
- Previous revision folders removed; this changelog replaces them.

## RevF · 25 Nov 2026
- New A7A **Band tower: VFA and ringing by speed**. Generator in the guide: load a plate-sliced base-cube template, get a ready-to-print `.gcode.3mf` of the input-shaping tower in vase mode, one outer-wall speed per 5 mm scallop, optional acceleration bands and input shaping off/on pairs.
- **Calibration tracker** at the top of the left panel: one row per printer + nozzle, filament type, color and port to the other printer; mark each step done / not needed / redo with date and key value. Saved with Export/Import.

## RevE · 21 Nov 2026
- B7 reworked into two rounds: round 1 with current settings (CN3D 150 mm bar, flare block, ring), round 2 the Orca Tolerance Test sliced with the updated settings.
- New C3A **Shrinkage (CN3D bar)** for new colors.

## RevD · 20–21 Nov 2026
- Whole guide as one offline HTML page with a collapsible table of contents and three levels per step (overview, step by step, background).
- Pictures under "What to look for" in each step.
- B2 blob-test G-code generator (CNC Kitchen method) from your own sliced template, for A1 or X2D, with the blob calculator.
- B4A **Infill/wall overlap** step with an engraved overlap plate builder.
- B5 split: B5 **Cooling** stays in place; new B8A **Overhangs and bridges** (4-way overhang test).
- B6 retraction plate builder (engraved values, by-object sequence) and retraction applier for the sliced file.
- B7 rebuilt around the CN3D bar, with a dimension calculator (multiple readings, X/Y, contour compensation only when fits are off) and a "bulging corners" troubleshooting table.
- New B7A optional **CaliLantern check**.
- New Set E **Other printer**: what carries over between the A1 and X2D and what to recalibrate.
- X2D: encoder (Motion Accuracy) calibration is the only machine skew correction; CaliLantern skew is for the A1.
- B3: check that "Enable pressure advance" doesn't override the printer's own flow dynamics calibration.
- Import / Export of all entered values as JSON with comments; nothing stored in the browser.

## RevC · 20 Nov 2026
- Reorganized into sets: A printer calibration, B new filament type, C new color, D test colors.
- Max volumetric speed by the CNC Kitchen extrusion benchmark (blob weighing).
- Links point to files in the folder instead of external chat links. PDF format.

## RevB · 19 Nov 2026
- First complete version: 13 guides (roadmap plus steps 01–12) and a combined PDF.
