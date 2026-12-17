#!/usr/bin/env python3
"""Extract the material no script uses (candidates listed by data_usage_audit.py) into a folder: sprites as PNG sheets, the unused background as PNG,
samples as WAV, songs as raw .ADD, unused voiced lines as WAV + text, item names.
Usage: re/.venv/bin/python re/tools/extract_unused.py <CD install dir> <out dir>
Sprite colours: the sprite's own scene palette is not known from the file, so the CTU palette is used; colours can look off, shapes are right."""
import struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pakdec, voc, text_cc4, render_va2 as R, render_scene as S
from emu_raster import Screen
from PIL import Image

SPR = {0: [7, 45, 84, 90], 1: [54, 55, 83, 103], 2: [45], 4: [20], 6: [23, 36], 7: [22], 9: [3]}
SMP = [10, 15, 17, 20, 21, 85, 87, 88, 91]
MUS = [9, 10, 12, 14]
BG = ('D09.PAK', 8)                          # pair 4 = entry 8, PLAG0001.RAW
VOICE = {0: [333, 515, 528, 620, 650, 714], 2: [333, 335, 340], 5: [2, 7, 8, 9, 10, 11]}   # NAR file k -> text-table k + 3
ITEMS = [29, 54, 86, 87, 88]


def entry(pak, i):
    d = Path(pak).read_bytes()
    for e in pakdec.entries(d):
        if e[0] == i:
            data = d[e[7]:e[7] + e[2]] if e[4] == 0 else pakdec.implode(d[e[7]:e[7] + e[2]], e[3], *pakdec.MAPS['zip(bit2=lit,bit1=8K)'](e[5]))[0]
            return e[6][2:].split(b'\0')[0].decode('latin1'), data


def main():
    root, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    R.EXE_PATH = root.parent / 'SHADOW.EXE'
    pal = S.palettes(root)['CTU']
    notes = []
    # sprites: every element drawn alone at an anchor, cropped, laid on a grey grid
    (out / 'sprites').mkdir(exist_ok=True)
    for ch, ids in SPR.items():
        for i in ids:
            name, data = entry(root / f'A0{ch}.PAK', i)
            (out / 'sprites' / f'A0{ch}_{i:03d}_{name}').write_bytes(data)
            spr = R.Sprite(data); tiles = []
            for k in range(len(spr.elements)):
                for ax, ay in ((160, 140), (0, 0)):          # most sprites are relative to an anchor; a few hold screen-absolute points
                    s = Screen(); s.px[:] = bytes([255]) * (320 * 200)
                    try: R.draw_element(s, spr, k, ax, ay)
                    except Exception as ex: notes.append(f'{name} element {k}: {ex}'); break
                    if any(v != 255 for v in s.px): break
                im = Image.frombytes('RGB', (320, 200), b''.join(bytes(pal[3 * v:3 * v + 3]) if v != 255 else b'\x30\x30\x30' for v in s.px))
                bbox = Image.frombytes('L', (320, 200), bytes(0 if v == 255 else 255 for v in s.px)).getbbox()
                if bbox: tiles.append((k, im.crop(bbox)))
            if not tiles: notes.append(f'{name}: nothing drawn'); continue
            cols = 6; cw = max(t.width for _, t in tiles) + 6; chh = max(t.height for _, t in tiles) + 6
            rows = (len(tiles) + cols - 1) // cols
            sheet = Image.new('RGB', (cols * cw, rows * chh), (48, 48, 48))
            for n, (k, t) in enumerate(tiles): sheet.paste(t, ((n % cols) * cw + 3, (n // cols) * chh + 3))
            sc = 3 if cw < 120 else 2 if cw < 200 else 1
            sheet.resize((sheet.width * sc, sheet.height * sc), Image.NEAREST).save(out / 'sprites' / f'A0{ch}_{i:03d}_{name[:-4]}.png')
            notes.append(f'{name} (A0{ch} #{i}): {len(spr.elements)} elements, {len(tiles)} drawn')
    # background
    (out / 'background').mkdir(exist_ok=True)
    name, data = entry(root / BG[0], BG[1])
    for pn, p in S.palettes(root).items():
        Image.frombytes('RGB', (320, 200), b''.join(bytes(p[3 * v:3 * v + 3]) for v in data)).resize((960, 600), Image.NEAREST).save(out / 'background' / f'{name[:-4]}_{pn}.png')
    # samples
    (out / 'samples').mkdir(exist_ok=True)
    for i in SMP:
        name, data = entry(root / 'SMP.PAK', i); r, pcm, _ = voc.parse_voc(data)
        voc.write_wav(out / 'samples' / f'SMP{i:03d}_{name[:-4]}.wav', r, pcm); notes.append(f'{name}: {r} Hz, {len(pcm) / r:.1f} s')
    # music
    (out / 'music').mkdir(exist_ok=True)
    for i in MUS:
        name, data = entry(root / 'MUS.PAK', i); (out / 'music' / f'MUS{i:02d}_{name}').write_bytes(data)
    # voiced lines
    (out / 'voice').mkdir(exist_ok=True)
    lang = text_cc4.LangFile((root / 'E.CC4').read_bytes()); lines = []
    for k, ids in VOICE.items():
        d = (root / f'D0{k}.NAR').read_bytes(); j = 0
        while struct.unpack_from('<I', d, 4 * j)[0] == 0: j += 1
        n = struct.unpack_from('<I', d, 4 * j)[0] // 4; offs = struct.unpack_from('<%dI' % n, d, 0)
        for i in ids:
            nxt = next((x for x in offs[i + 1:] if x), len(d)); e = d[offs[i]:nxt - 1]
            r, pcm, _ = voc.parse_voc(b'C' + e[1:] + b'\0'); voc.write_wav(out / 'voice' / f'D0{k}_{i:04d}.wav', r, pcm)
            txt = b' '.join(text_cc4.lines_of(lang.tables[k + 3][i])).decode('latin1')
            lines.append(f'D0{k}.NAR line {i} ({len(pcm) / r:.1f} s): {txt}')
    (out / 'voice' / 'lines.txt').write_text('\n'.join(lines) + '\n')
    items = [f'item {i}: ' + b' '.join(text_cc4.lines_of(lang.tables[1][i])).decode('latin1') for i in ITEMS]
    (out / 'unused_items.txt').write_text('\n'.join(items) + '\n')
    (out / 'notes.txt').write_text('\n'.join(notes + lines + items) + '\n')
    print('\n'.join(notes + lines))


if __name__ == '__main__':
    main()
