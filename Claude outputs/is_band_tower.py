#!/usr/bin/env python3
"""
is_band_tower.py - VFA-style speed sweep on the input-shaping scallop tower,
for Bambu Lab printers (Orca / Bambu Studio "Bambu" G-code flavor).

Workflow
  1. Import Input_shaping_Frequency_test.stl into OrcaSlicer on your Bambu
     printer profile (it drops to the bed automatically).
  2. Slice, then File > Export > Export plate sliced file  (-> *.gcode.3mf)
     (exporting plain .gcode also works).
  3. python3 is_band_tower.py tower.gcode.3mf
     -> writes tower_bands.gcode.3mf, prints the band table.
  4. Send/print the new file (SD card or Orca "Print" with the file opened).

What it changes (per band = one 5 mm scallop, 12 bands on this model)
  * Outer-wall (and by default overhang-wall) extrusion moves get the band's
    feedrate, exactly like Orca's VFA tower which steps outer_wall_speed.
  * Optional per-band M204 acceleration and M975 shaper on/off.
  * Travel/wipe/retract moves and every other feature keep their slicer speeds.
  * Embedded Metadata/plate_N.gcode.md5 is recomputed so the printer accepts it.

Nothing else (temperatures, fans, start/end G-code) is touched.
"""
import argparse, hashlib, io, math, re, sys, zipfile
from pathlib import Path

MOVE_RE = re.compile(r'^(G[0-3])(?=[\s;]|$)')
PARAM_RE = re.compile(r'([XYZEFIJR])(-?\d*\.?\d+)')


def parse_args():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('input', help='*.gcode.3mf (plate sliced file) or *.gcode')
    p.add_argument('-o', '--output', help='output path (default: <name>_bands.<ext>)')
    p.add_argument('--band-height', type=float, default=5.0, help='scallop pitch in mm (default 5)')
    p.add_argument('--bands', type=int, default=12, help='number of bands (default 12)')
    p.add_argument('--z-start', type=float, default=0.0, help='Z where band 1 begins (default 0)')
    g = p.add_mutually_exclusive_group()
    g.add_argument('--speeds', help='comma list of mm/s, one per speed step')
    g.add_argument('--range', nargs=2, type=float, metavar=('START', 'END'),
                   help='linear speed sweep across the steps (default 40 205)')
    p.add_argument('--accels', help='comma list of mm/s^2 per speed step, or a single value for all bands')
    p.add_argument('--shaper', choices=['keep', 'off', 'ab'], default='keep',
                   help="keep: leave M975 alone; off: M975 S0 for whole tower; "
                        "ab: each speed gets two bands, shaper OFF then ON (halves the speed steps)")
    p.add_argument('--features', default='Outer wall,Overhang wall',
                   help='comma list of FEATURE names to retime (default "Outer wall,Overhang wall")')
    p.add_argument('--include-first-layer', action='store_true', help='also retime the first layer')
    p.add_argument('--max-flow', type=float, default=21.0,
                   help='warn if a band needs more than this mm^3/s (default 21)')
    p.add_argument('--plate', type=int, default=None, help='plate number inside the 3mf (default: first sliced)')
    return p.parse_args()


def build_plan(a):
    """Return list of dicts, one per band: speed, accel, shaper."""
    steps = a.bands // 2 if a.shaper == 'ab' else a.bands
    if a.shaper == 'ab' and a.bands % 2:
        sys.exit('--shaper ab needs an even number of bands')
    if a.speeds:
        speeds = [float(s) for s in a.speeds.split(',')]
        if len(speeds) != steps:
            sys.exit(f'--speeds has {len(speeds)} values, need {steps}')
    else:
        s0, s1 = a.range if a.range else (40.0, 205.0)
        speeds = [s0 + (s1 - s0) * i / max(steps - 1, 1) for i in range(steps)]
    accels = [None] * steps
    if a.accels:
        vals = [float(x) for x in a.accels.split(',')]
        if len(vals) == 1:
            vals *= steps
        if len(vals) != steps:
            sys.exit(f'--accels has {len(vals)} values, need 1 or {steps}')
        accels = vals
    plan = []
    for b in range(a.bands):
        i = b // 2 if a.shaper == 'ab' else b
        shaper = {'keep': None, 'off': 0, 'ab': (0 if b % 2 == 0 else 1)}[a.shaper]
        plan.append(dict(speed=speeds[i], accel=accels[i], shaper=shaper))
    return plan


def fmt(v):
    s = f'{v:.5f}'.rstrip('0').rstrip('.')
    return s if s not in ('', '-0') else '0'


def set_param(line, key, value):
    code, sep, comment = line.partition(';')
    indent = code[:len(code) - len(code.lstrip())]
    toks = code.split()
    for i, t in enumerate(toks):
        if i and t[0] == key:
            toks[i] = key + fmt(value)
            break
    else:
        toks.append(key + fmt(value))
    return indent + ' '.join(toks) + ((' ;' + comment) if sep else '')


def process(text, a, plan):
    feats = {f.strip() for f in a.features.split(',') if f.strip()}
    out = []
    z = None; lh = None; lw = None
    layer_idx = -1
    band = None; last_band_emitted = None
    feature = None; in_target = False; in_wipe = False
    orig_f = None          # feedrate the slicer believes is active
    stats = {b: dict(lines=0, lw=[], lh=None, zlo=None, zhi=None) for b in range(len(plan))}
    accels_seen = set()
    after_layers = False

    def band_of(zt, h):
        if zt is None:
            return None
        mid = zt - (h or 0) / 2
        b = math.floor((mid - a.z_start) / a.band_height + 1e-9)
        return b if 0 <= b < len(plan) else None

    def leave_target():
        nonlocal in_target
        if in_target and orig_f is not None:
            out.append(f'G1 F{fmt(orig_f)} ; IS_BANDS restore slicer feedrate')
        in_target = False

    for raw in text.splitlines():
        line = raw
        s = line.strip()

        if s.startswith('; CHANGE_LAYER'):
            leave_target()
            layer_idx += 1
            out.append(line); continue
        if s.startswith('; Z_HEIGHT:'):
            z = float(s.split(':', 1)[1]); out.append(line); continue
        if s.startswith('; LAYER_HEIGHT:'):
            lh = float(s.split(':', 1)[1]); out.append(line)
            band = band_of(z, lh)
            if layer_idx == 0 and not a.include_first_layer:
                band = None
            if band is not None:
                st = stats[band]
                st['lh'] = lh
                st['zlo'] = z - lh if st['zlo'] is None else min(st['zlo'], z - lh)
                st['zhi'] = z if st['zhi'] is None else max(st['zhi'], z)
                if band != last_band_emitted:
                    p = plan[band]
                    out.append(f'; IS_BANDS band {band + 1}/{len(plan)} start Z{fmt(z - lh)}: '
                               f'speed {fmt(p["speed"])} mm/s'
                               + (f', accel {fmt(p["accel"])}' if p['accel'] else '')
                               + ('' if p['shaper'] is None else f', shaper {"ON" if p["shaper"] else "OFF"}'))
                    if p['shaper'] is not None:
                        out.append(f'M975 S{p["shaper"]} ; IS_BANDS shaper')
                    if p['accel']:
                        out.append(f'M204 S{int(p["accel"])} ; IS_BANDS accel')
                    last_band_emitted = band
            continue
        if s.startswith('; LINE_WIDTH:'):
            try: lw = float(s.split(':', 1)[1])
            except ValueError: pass
            out.append(line); continue
        if s.startswith('; WIPE_START'):
            in_wipe = True; out.append(line); continue
        if s.startswith('; WIPE_END'):
            in_wipe = False; out.append(line); continue
        if s.startswith('; FEATURE:'):
            leave_target()
            feature = s.split(':', 1)[1].strip()
            out.append(line)
            in_target = band is not None and feature in feats
            continue
        if s.startswith('; MACHINE_END_GCODE_START') or s.startswith('; filament end gcode'):
            leave_target(); band = None
            if not after_layers and a.shaper != 'keep':
                out.append('M975 S1 ; IS_BANDS restore shaper')
            after_layers = True
            out.append(line); continue

        m = MOVE_RE.match(s)
        if m:
            code = s.split(';', 1)[0]
            params = dict(PARAM_RE.findall(code))
            has_xy = 'X' in params or 'Y' in params or m.group(1) in ('G2', 'G3')
            e = float(params['E']) if 'E' in params else 0.0
            if in_target and not in_wipe and has_xy and e > 0:
                line = set_param(line, 'F', plan[band]['speed'] * 60)
                st = stats[band]; st['lines'] += 1
                if lw: st['lw'].append(lw)
            elif in_target and has_xy and 'F' not in params and orig_f is not None:
                # travel / wipe inside the section: pin it to the slicer's intended speed
                line = set_param(line, 'F', orig_f)
            if 'F' in params:
                orig_f = float(params['F'])
            out.append(line); continue

        if s.startswith('M204') and band is not None:
            mm = re.search(r'S(\d+)', s)
            if mm: accels_seen.add(int(mm.group(1)))
        out.append(line)

    leave_target()
    if not after_layers and a.shaper != 'keep':
        out.append('M975 S1 ; IS_BANDS restore shaper')
    return '\n'.join(out) + ('\n' if text.endswith('\n') else ''), stats, accels_seen


def report(plan, stats, accels_seen, a):
    print(f'\n{"band":>4}  {"Z range (mm)":>15}  {"speed":>7}  {"accel":>6}  {"shaper":>6}  {"flow mm3/s":>10}  {"moves":>6}')
    warn = False
    for b, p in enumerate(plan):
        st = stats[b]
        zr = f'{st["zlo"]:.2f}-{st["zhi"]:.2f}' if st['zlo'] is not None else '(none)'
        w = sum(st['lw']) / len(st['lw']) if st['lw'] else None
        flow = p['speed'] * w * st['lh'] if (w and st['lh']) else None
        flag = ''
        if flow and flow > a.max_flow:
            flag = ' !'; warn = True
        sh = '-' if p['shaper'] is None else ('ON' if p['shaper'] else 'OFF')
        print(f'{b + 1:>4}  {zr:>15}  {fmt(round(p["speed"], 1)):>7}  {fmt(p["accel"]) if p["accel"] else "-":>6}  '
              f'{sh:>6}  {("%.1f" % flow) if flow else "-":>10}{flag}  {st["lines"]:>6}')
    if warn:
        print(f'\n! bands marked exceed --max-flow {a.max_flow} mm^3/s: the hotend may under-extrude there.')
    if any(stats[b]['lines'] == 0 for b in range(len(plan))):
        print('\n! some bands got no retimed moves: check --z-start/--band-height and the FEATURE names.')
    wanted = {int(p['accel']) for p in plan if p['accel']}
    if wanted and accels_seen - wanted:
        print(f'\n! the slicer changes acceleration inside the tower ({sorted(accels_seen)}); '
              'set all acceleration fields equal or your per-band M204 gets overwritten.')


def main():
    a = parse_args()
    src = Path(a.input)
    plan = build_plan(a)
    name = src.name
    if name.endswith('.gcode.3mf'):
        out_path = Path(a.output) if a.output else src.with_name(name[:-len('.gcode.3mf')] + '_bands.gcode.3mf')
        zin = zipfile.ZipFile(src)
        gnames = sorted(n for n in zin.namelist() if re.fullmatch(r'Metadata/plate_\d+\.gcode', n))
        if not gnames:
            sys.exit('no Metadata/plate_N.gcode in this 3mf - export the *plate sliced file*, not the project')
        target = f'Metadata/plate_{a.plate}.gcode' if a.plate else gnames[0]
        if target not in gnames:
            sys.exit(f'{target} not found; available: {gnames}')
        text = zin.read(target).decode('utf-8')
        new, stats, acc = process(text, a, plan)
        data = new.encode('utf-8')
        md5 = hashlib.md5(data).hexdigest().upper()
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as zout:
            for info in zin.infolist():
                if info.filename == target:
                    payload = data
                elif info.filename == target + '.md5':
                    payload = md5.encode()
                else:
                    payload = zin.read(info.filename)
                zout.writestr(info, payload, compress_type=zipfile.ZIP_DEFLATED)
        out_path.write_bytes(buf.getvalue())
        print(f'wrote {out_path}  ({target}, md5 {md5})')
    else:
        out_path = Path(a.output) if a.output else src.with_name(src.stem + '_bands' + src.suffix)
        new, stats, acc = process(src.read_text(encoding='utf-8'), a, plan)
        out_path.write_text(new, encoding='utf-8')
        print(f'wrote {out_path}')
    report(plan, stats, acc, a)


if __name__ == '__main__':
    main()
