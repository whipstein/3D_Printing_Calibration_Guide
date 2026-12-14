# Revision history

The guide's current revision is shown in its header bar. Earlier revisions are not kept as files; this log records what changed.

## RevH · 28 Nov 2026
- **Track box on every step page** (Sets A, B, C, E): pick the printer, filament type, color or port the step applies to (or add a new one right there), enter the key value and press **✓ Complete** or **– Skip** (not needed). The choice carries over to the next step; each option shows that step's status. A3 and A4 offer the X2D only.
- Same tracker data as before, so existing Export files import unchanged.
- B5 **tower builder**: stacks plain 10 mm floors of gaaZolee's Smart compact temperature calibration tower (Thingiverse 2729076, CC BY-SA; the tower OrcaSlicer's temperature calibration uses), one per value, each value engraved on its front, with or without the 1.4 mm stand. Geometry-only `.3mf`. The floor and stand are built in and also in `Models/`.
- B5 **fan band applier** and step-by-step file setup: fan-test filament copy, cooling settings, slicing and export. The applier sets one part-fan speed per floor in your sliced `.gcode.3mf` (the slicer's part-fan commands inside the floors are commented out, the stand or first 1 mm stays as sliced), can hold the X2D auxiliary fan fixed, and warns about slowdown, a changing aux fan, chamber auto-cooling (M142) and a tower taller than the bands. The tower builder passes its values and heights to the applier. Presets also for OrcaSlicer's own tower and TrocheHole's Efficient Tuning Tower (CC BY-NC-SA 4.0; 8 mm tiers, base left as sliced below 0.8 mm), or your own heights. Separate fixed-fan jobs stay as the alternative and for the bonding check. Background explains why bands and why the applier.
- B3 **Option: adaptive PA** with multiple accelerations and speeds (OrcaSlicer PA pattern grid). Setup for the grid, a **measurements builder** (one test per acceleration × speed pair, flow estimate or the flow printed on the sample, checks against B2 max volumetric speed and the A7 acceleration, model checks, `PA, flow, acceleration` lines to copy into the filament profile; saved with Export), profile settings, a G-code check and a pass test against the auto / single-K route. Flagged as untested on Bambu printers, as the Orca wiki states. Background, C2 spot check and the "Where each number belongs" table updated.
- **B2 blob generator takes the nozzle temperature from the template**: loading a template fills in its nozzle temperature, and a warning shows when the temperatures to print don't include it. Before, the box kept its last value, so a 220 °C template could print at 250 °C unnoticed.
- **OrcaSlicer version stamp**: every 3MF the guide builds (blob base, overlap plate, B5 tower, B6 plate, also with Settings from) now carries the stamp OrcaSlicer 2.5.3 writes: `OrcaSlicer` 2.5.3 and `Application` BambuStudio-02.08.01.55 in the model, plus the `slice_info.config` header. Previously 2.5.1, without the header; Settings from no longer copies an older file's version.
- **Third-party models included** where the license allows, with credit and license in THIRD_PARTY.md, the steps and Files and models: CN3D shrinkage bars 150/200/270 mm (CC BY-NC-SA 4.0), ordnerino's Surface Finish Speed Test (CC BY-NC 4.0), tomi3d's Overhang Test (CC BY-NC 4.0; replaces the 4 way overhang test in B8A), DanZbo's bridge test (CC BY 4.0), Viet Nguyen's Variable Retraction Test (CC BY; the B6 strip, earlier credited to the wrong designer), Uncle Jessy's Support Removal Test (public domain; B9) and Tree Fiddy's ironing calibration (CC BY 4.0; B8). Files supplied as 3MF by their designers are included as downloaded.
- B7 **simplified to two prints and a follow-up**: the CaliLantern sets shrinkage, contour and a starting hole compensation; the Orca Tolerance Test with a 6 mm Allen key fine-tunes the holes. The CN3D bar (or the measurement crosses) is only for use without a CaliLantern, or as a comparison. The flare block and the ring are no longer used. The calculator has three sections in the order of the steps, and keeps the old shrinkage if the change is within 0.03 %.
- B7 **elephant foot gauges** replace the flare block: a plate builder makes small blocks (16 × 12 × 6 mm) with a line down the middle, one half square down to the bed and the other with its bottom edge beveled away, each block sliced with its own elephant foot compensation (0, 0.1 and 0.2 mm, engraved). Both halves are gripped the same way, half the difference is the lip, and shrinkage, contour and caliper offset cancel. The calculator works out the compensation, says whether a gauge confirms it, and warns if the lip doesn't respond, the first layer needs fixing first, or the halves were swapped. A gauge at 0 is included because too much compensation can't be felt with calipers.
- B7 **contour compensation from the CaliLantern**: one measurement now decides each setting, so the results no longer pull the contour back and forth. The dimension calculator has a section for readings 1–8 of the 100 mm CaliLantern Mk2 (typed in, or from its calculator's Export file). It separates scale, outer contour and hole edges, gives the contour compensation with an error estimate, a starting hole compensation and the shrinkage, and takes the contour error out of a single bar length. Vector 3D's own calculator gives skew and shrinkage only. Without a CaliLantern, the bar width or the crosses give a less certain value.
- B7 **Tolerance Test no longer changes the contour for one hole of difference** between the printed tester and the Allen key: that fits any error from 0 to 0.075 mm per side (0.1 and 0.2 holes), and was turned into a fixed 0.05 mm correction. The key still sets the hole compensation.
- B7A is now **CaliLantern: contour for B7** (was an optional check after B7): which readings to take and how the contour follows from them. Skew stays in the A1's firmware and the X2D's Vision Encoder calibration.
- **Tracker: nozzles, filaments and automatic records**
  - Nozzles have a flow type (Standard, High Flow, E3D High Flow). An X2D nozzle always has its left and right side, with the same flow type.
  - Printer calibration (Set A) is one entry per printer, not per nozzle or X2D side. Nozzles are a separate list that the filaments refer to. Set A records made per nozzle are combined on the printer when the guide opens or imports them: redo wins, then done with the latest date, and key values that differ are all kept with their nozzle.
  - Filaments are entered once, with a manufacturer, a material and an optional product. You tick the printer / nozzle combinations a filament can't be used with; it's added to all the others, and to nozzles added later. The list has Select all, Deselect all and toggles per printer and for the X2D's left and right side. Colors follow their filament.
  - Printer, nozzle size, flow type, side and filament are read from OrcaSlicer files loaded in the guide (settings file, B2 and A7A templates, B5 and B6 sliced files).
  - The calculators in B2, B4, B7, C3 and C3A and the B3 adaptive PA builder record their result for the filament shown above them. Entries set by hand are never replaced.
  - Nozzles collapse per printer, and per filament and color, to one line; filaments and colors show a status summary there; Collapse all / Expand all per table. New entries and the What's calibrated section start collapsed.
  - New summary at the top of the tracker: what's calibrated, per printer and per filament on its nozzles. Set A steps need nothing typed.
  - Older entries are upgraded when the guide opens or imports them: flow type Standard, missing X2D side added, manufacturer and material taken from the filament name. A filament stays on the nozzles it was listed for; **Nozzles…** adds the others.
- **"Latest results not exported"** now appears only after an entry has really changed. Opening the guide, switching rows or filters, guide updates and undone edits no longer trigger it.
- **Local copy of your entries**: tracker, calculators, generator and builder fields and the optional settings file are saved in the browser's storage shortly after each change and restored when the guide opens (header shows "Saved in browser" and the time). A red **Latest results not exported** marker in the header appears while the entries differ from the last export or import; clicking it opens Export. Import shows the file and the local copy side by side and asks before replacing the local copy. The "unsaved changes" warnings only appear if the browser blocks local storage.
- **Optional OrcaSlicer settings file** (top of Start here): OrcaSlicer keeps a plate's own settings only when it opens the file as a project, which needs a full set of preset values. With a settings file loaded, the plates the guide builds (B4A, B5, B6) carry its values and the builders set what each test needs (B6: By object). Those saved values replace newer ones in your presets, so use a recent file; without one, plates open with your current presets and B6 asks you to set By object on the plate. Replaces the per-step Settings from input in B6.
- B6 **print sequence**: the plate builder sets Print sequence By object on the plate (as OrcaSlicer saves a plate-level setting), leaving the process preset unchanged. It is kept when the plate opens as your project; without loaded settings, set it on the plate after opening. The applier refuses a file that prints by layer.
- B6 **retraction square included**: Nir Dobovizki's 20 mm square (CC BY-NC 4.0) is built into the plate builder, so no model has to be loaded (another model can still be loaded instead); the plate file credits the designer. The square is also in `Models/`.
- B6 **retraction applier now works on A1 files**: A1 slices don't mark where the start code ends, so the applier changed nothing and still offered a "_retraction" file, and every square printed with the sliced retraction. Repeat B6 tests made with an A1 before this fix. It now also stops with an error instead of making a file when it finds no retractions to change.
- B6 **short retraction square**: the plate builder has a Square choice, Standard (20 mm tall) or Short (12 mm, 10 mm pillars, `Models/Retraction_Test_Short.stl`), and shows which model the plate will use. Plates made with the short square or your own model carry `Short` or `Custom` in the file name. If "Other model" is picked but no file is loaded, it now asks for one instead of using the built-in square.
- B6 **retraction plate spacing**: copies are now 93 mm apart (was 80), so the 20 mm squares keep the 73 mm by-object clearance of the A1 profile without moving them by hand. The X2D needs 60 mm.
- B6 **retraction applier fixes**: refuses a file that doesn't print by object (checks the print sequence and that each square prints in one piece). Retractions between squares and in the start and end code stay as sliced; layer-change retractions count for their own square. Each square now starts with a `; B6 retraction test: …` note and every changed move carries its sliced value in a comment, so the change is visible in the G-code. Unchanged values are no longer rewritten.
- B6 **model source**: link to the Printables page of Nir Dobovizki's Fast over/under retraction test (CC BY-NC 4.0) for the 20 mm square in the plate builder; the 170 mm strip with 10–80 mm travel gaps is Viet Nguyen's Variable Retraction Test (CC BY). A table of both models, and the same link in the plate builder note, Files and models, Sources and THIRD_PARTY.md.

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
