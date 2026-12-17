#!/usr/bin/env python3
"""Trace the point-and-click hotspots over the room pictures. Our own feature, not part of the original game.

Reads the CD data, lists every rectangle the room scripts test the hero against (look, talk, walk-into), groups rooms that show the same
picture, and serves a page on localhost where each zone's real object is drawn as rectangles or polygons.
Saved to re/hotspots/hotspots.json (the work) and re/hotspots/pointclick_hotspots.h (generated, for the engine).
Usage: re/.venv/bin/python -I re/tools/hotspot_tool.py [port]      (opens the browser; stop with Ctrl-C)
       re/.venv/bin/python -I re/tools/hotspot_tool.py --header   (writes the engine's built-in header from the saved work, then exits)
"""
import base64, collections, io, json, struct, sys, threading, webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
import script_parse as S
import render_va2 as R
import text_cc4 as T
from emu_raster import Screen
from render_scene import image, palettes
from PIL import Image

GAME = Path('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW')
OUT = TOOLS.parent / 'hotspots'
JSON_PATH = OUT / 'hotspots.json'
HEADER_PATH = OUT / 'pointclick_hotspots.h'
TEXT_PATH = OUT / 'hotspots.txt'      # read by the engine while tracing: set hotspots_file to it, then `reloadHotspots`
ENGINE_DIR = Path('/Users/gabriel/Desktop/source/scummvm-shadow/engines/comet')

ZONE_OPS = {0x0e: 'walk', 0x28: 'trigger', 0x3f: 'talk', 0x42: 'look'}
# A door is a walk-into or wait-for-the-hero zone whose script goes on to another scene (number 4 stands for either)
KINDS = {'look': 'ScriptZone::kLook', 'talk': 'ScriptZone::kTalk', 'walk': 'ScriptZone::kOther', 'door': '4'}
KIND_NUMBER = {'look': 0, 'talk': 1, 'walk': 2, 'door': 4}
OP_NEXT_SCENE = 0x2c
LANGUAGES = {'en': 'E.CC4', 'es': 'S.CC4'}
OP_START_SCRIPT, OP_START_SCRIPTS = 0x1b, 0x1d
OP_WALK_AREA, OP_EXITS, OP_ITEMS = 0x16, 0x17, (0x19, 0x54)
ITEM_REACH = 10          # an item's box (8 each way) plus the 2 pixels around the mouse that point and click looks in
OP_SET_TEXT_TABLE, OP_LOAD_SCENE, OP_SAY, OP_SAY_ACTOR, OP_DIALOGUE = 0x60, 0x3a, 0x36, 0x52, 0x59
SAME_PICTURE = 0.90      # share of equal pixels above which two backgrounds are one tracing job
SAME_ZONE = 0.60         # overlap (intersection / union) above which two zones of a kind share their shapes


def ref_key(chapter, scene, kind, rect):
    return '.'.join(map(str, (chapter, scene, kind, *rect)))


def item_names(langs):
    """Table 1 of a language file names the items."""
    return {name: [' '.join(x.decode('cp850', 'replace') for x in T.lines_of(s)).strip() for s in lang.tables[1]]
            for name, lang in langs.items()}


def read_rooms():
    """(chapter, scene) -> (background indexes, {(kind, rect): {language: lines said there}}, what else is in the room)."""
    langs = {name: T.LangFile((GAME / file).read_bytes()) for name, file in LANGUAGES.items()}
    rooms, names = {}, item_names(langs)
    for ch in range(10):
        data, offs = S.records(GAME / f'R0{ch}.CC4')
        for scene in range(len(offs) - 1):
            rec = data[offs[scene]:offs[scene + 1]]
            if len(rec) < 2:
                continue
            so = S.scripts_of(rec)
            scripts = [S.disasm(rec, so[i], so[i + 1]) for i in range(len(so) - 1)]
            tables = [a[0] for sc in scripts for _, op, a, _ in sc if op == OP_SET_TEXT_TABLE]
            backgrounds, zones = [], {}
            for sc in scripts:
                for n, (_, op, a, q) in enumerate(sc):
                    if op == OP_LOAD_SCENE and 2 * a[0] not in backgrounds:
                        backgrounds.append(2 * a[0])
                    if op not in ZONE_OPS:
                        continue
                    rect = (2 * a[0], a[1], 2 * a[2], a[3])
                    if rect[2] - rect[0] >= 300 and rect[3] - rect[1] >= 190:
                        continue          # the whole room is not a place to point at
                    kind = ZONE_OPS[op]
                    body = sc[n + 1:n + 8] if op == 0x28 else [x for x in sc[n + 1:] if x[0] < a[4][2]]
                    goes_to = [x[2][0] for x in body if x[1] == OP_NEXT_SCENE]
                    if kind in ('walk', 'trigger') and goes_to:
                        kind = 'door'
                    elif kind == 'trigger':
                        continue          # waiting for the hero somewhere is not a place to point at
                    said = zones.setdefault((kind, rect), {name: [] for name in LANGUAGES})
                    if kind == 'door':
                        for name in LANGUAGES:
                            line = f'a door: goes on to scene {goes_to[0]}'
                            if line not in said[name]:
                                said[name].append(line)
                    for name, lang in langs.items():
                        for table in sorted(set(tables)) or [None]:     # a room may pick among several text sets by a variable
                            lines = said_in(body, table, lang)
                            if not lines:          # some zones only start another script, which does the talking
                                for other in started(body):
                                    if other < len(scripts):
                                        lines += said_in(scripts[other], table, lang)
                            if len(set(tables)) > 1:
                                lines = [f'(text set {table}) {x}' for x in lines]
                            said[name] += [x for x in lines if x not in said[name]]
            extra = others(scripts)
            exit_zones = extra.pop('exit_zones')
            items = {}
            for index, x, y in extra.pop('positions'):
                items[(index, x, y)] = {name: [table[index]] if index < len(table) else [] for name, table in names.items()}
            rooms[(ch, scene)] = (backgrounds, zones, items, extra, exit_zones)
    return rooms


def floor_map(points):
    """The floor's upper line, one height per column, as the game builds it from the walk area points."""
    out = []
    for (x1, y1), (x2, y2) in zip(points, points[1:]):
        width, height, step, y = x2 - x1, y2 - y1, 1, y1
        if not width:
            last = x1
            continue
        if height < 0:
            height, step = -height, -1
        if width > height:
            error = width >> 1
            for _ in range(width):
                out.append(y)
                error += height
                if error >= width:
                    error -= width
                    y += step
        else:
            error = height >> 1
            for _ in range(height):
                y += step
                error += width
                if error >= height:
                    error -= height
                    out.append(y)
        last = y
    if points[1:]:
        out.append(last)
    return (out + [0] * 320)[:320]


def others(scripts):
    """The walk area lines, ways out and items any script of the room may set up."""
    floors, exit_rows, items = [], [], []
    for sc in scripts:
        for _, op, a, _ in sc:
            if op == OP_WALK_AREA:
                floors.append([(2 * a[1][i], a[1][i + 1]) for i in range(0, len(a[1]), 2)])
            elif op == OP_EXITS:
                exit_rows += [a[1][i:i + 5] for i in range(0, len(a[1]), 5)]
            elif op in OP_ITEMS:
                items.append((a[0], 2 * a[1], a[2]))
    exits, exit_zones = [], {}
    for points in floors or [[]]:
        floor = floor_map(points)
        for direction, module, scene, x1, x2 in exit_rows:
            x1, x2 = 2 * x1, 2 * x2
            y1 = floor[min(x1, 319)]
            y2 = 199 if x1 == x2 or direction == 3 else floor[min(x2, 319)]
            if direction == 3:
                y1 = 198
            exits.append(([x1, min(y1, y2), x2, max(y1, y2)], f'exit to {module}/{scene}'))
            if x1 != x2 and direction != 3:          # doors in the picture; the others lie on the screen's edges
                exit_zones.setdefault((direction, module, scene, x1, x2), [x1, min(y1, y2), max(x2, x1 + 2), min(max(y1, y2) + 2, 199)])
    return {'exit_zones': exit_zones, 'floors': floors, 'exits': exits, 'positions': items,
            'items': [([x - ITEM_REACH, y - ITEM_REACH, x + ITEM_REACH, y + ITEM_REACH], f'item {i}') for i, x, y in items]}


def started(ops):
    """The scripts that a stretch of script starts."""
    out = []
    for _, op, a, _ in ops:
        out += [a[0]] if op == OP_START_SCRIPT else a[0] if op == OP_START_SCRIPTS else []
    return out


def said_in(ops, table, lang):
    """The lines spoken in a stretch of script, starting with the given text set."""
    out = []
    for _, op, a, _ in ops:
        if op == OP_SET_TEXT_TABLE:
            table = a[0]
        index = a[0] if op == OP_SAY else a[1] if op in (OP_SAY_ACTOR, OP_DIALOGUE) else None
        if index is not None and table is not None:
            try:
                lines = T.lines_of(lang.tables[table + 3][index])
            except IndexError:
                continue
            out.append(' '.join(x.decode('cp850', 'replace') for x in lines).strip())
    return out


class Pictures:
    def __init__(self):
        R.EXE_PATH = GAME.parent / 'SHADOW.EXE'
        self.palette = palettes(GAME)['CTU']
        self.cache = {}

    def background(self, ch, index):
        if (ch, index) not in self.cache:
            self.cache[(ch, index)] = R.load_entry(GAME / f'D0{ch}.PAK', index)[1]
        return self.cache[(ch, index)]

    def png(self, ch, scene, index):
        """The background with the room's fixed scenery on top, as a data URI."""
        # What a room script draws itself, a mask on a wall say, is not in the data's pictures; a saved picture
        # of the room stands in for those
        shown = OUT / 'views' / f'{ch}-{scene}.png'
        if shown.exists():
            return 'data:image/png;base64,' + base64.b64encode(shown.read_bytes()).decode()
        screen = Screen()
        screen.px[:] = self.background(ch, index)
        try:
            sprite = R.Sprite(R.load_entry(GAME / f'D0{ch}.PAK', index + 1)[1])
            R.draw_element(screen, sprite, 0, 0, 0)
        except Exception as e:                  # the plain background is still usable for tracing
            print(f'scenery of D0{ch}.PAK #{index + 1} not drawn: {e}')
        buf = io.BytesIO()
        image(bytes(screen.px), self.palette).save(buf, 'PNG')
        return 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode()


def overlap(a, b):
    w = min(a[2], b[2]) - max(a[0], b[0])
    h = min(a[3], b[3]) - max(a[1], b[1])
    if w <= 0 or h <= 0:
        return 0
    i = w * h
    return i / ((a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - i)


def build_scenes():
    rooms, pictures = read_rooms(), Pictures()
    scenes = []
    for (ch, scene), (backgrounds, zones, items, extra, exit_zones) in sorted(rooms.items()):
        if not (zones or items or exit_zones) or not backgrounds:
            continue
        px = pictures.background(ch, backgrounds[0])
        group = next((g for g in scenes if sum(x == y for x, y in zip(g['px'], px)) >= SAME_PICTURE * len(px)), None)
        if not group:
            group = {'px': px, 'rooms': [], 'views': [], 'view_keys': set(), 'zones': [], 'floors': [], 'exits': [], 'items': []}
            scenes.append(group)
        group['rooms'].append(f'{ch}/{scene}')
        for name, found in extra.items():
            for value in found:
                value = [list(v) for v in value] if name == 'floors' else list(value)
                if value not in group[name]:
                    group[name].append(value)
        for index in backgrounds:
            data = pictures.background(ch, index)
            if data not in group['view_keys']:
                group['view_keys'].add(data)
                view = {'name': f'room {ch}/{scene}, picture {index}', 'png': pictures.png(ch, scene, index)}
                # A saved picture shows more than the data's own, so it is the one the page opens with
                group['views'].insert(0 if (OUT / 'views' / f'{ch}-{scene}.png').exists() else len(group['views']), view)
        for (kind, rect), said in zones.items():
            zone = next((z for z in group['zones'] if z['kind'] == kind and overlap(z['rect'], rect) > SAME_ZONE), None)
            if not zone:
                zone = {'kind': kind, 'rect': list(rect), 'said': {name: [] for name in LANGUAGES}, 'refs': []}
                group['zones'].append(zone)
            for name, lines in said.items():
                zone['said'][name] += [x for x in lines if x not in zone['said'][name]]
            zone['refs'].append(ref_key(ch, scene, kind, rect))
        for (direction, module, dest, x1, x2), rect in exit_zones.items():
            # The same way out in rooms that share the picture is one thing to trace
            zone = next((z for z in group['zones'] if z['kind'] == 'exit' and z['rect'] == rect and z['to'] == f'{module}/{dest}'), None)
            if not zone:
                said = f'a way out to chapter {module}, scene {dest}'
                zone = {'kind': 'exit', 'to': f'{module}/{dest}', 'rect': rect, 'said': {name: [said] for name in LANGUAGES}, 'refs': []}
                group['zones'].append(zone)
            zone['refs'].append('.'.join(map(str, (ch, scene, 'exit', direction, module, dest, x1, x2))))
        for (index, x, y), said in items.items():
            rect = [x - ITEM_REACH, y - ITEM_REACH, x + ITEM_REACH, y + ITEM_REACH]
            # Different items placed at one spot (at different times) are one thing to trace
            zone = next((z for z in group['zones'] if z['kind'] == 'item' and overlap(z['rect'], rect) > SAME_ZONE), None)
            if not zone:
                zone = {'kind': 'item', 'items': [], 'rect': rect, 'said': {name: [] for name in LANGUAGES}, 'refs': []}
                group['zones'].append(zone)
            if index not in zone['items']:
                zone['items'].append(index)
                for name, lines in said.items():
                    zone['said'][name] += lines
            zone['refs'].append('.'.join(map(str, (ch, scene, 'item', index, x, y))))
    order = {'look': 0, 'talk': 1, 'item': 2, 'exit': 3, 'door': 3, 'walk': 4}
    for g in scenes:
        del g['px'], g['view_keys']
        spots = {}
        for rect, label in g['items']:
            spots.setdefault(tuple(rect), []).append(label.split()[1])
        g['items'] = [(list(rect), ('items ' if len(n) > 1 else 'item ') + ', '.join(n)) for rect, n in spots.items()]
        g['zones'].sort(key=lambda z: (order[z['kind']], z['rect'][1], z['rect'][0]))
    return scenes


LICENSE = '''/* ScummVM - Graphic Adventure Engine
 *
 * ScummVM is the legal property of its developers, whose names
 * are too numerous to list here. Please refer to the COPYRIGHT
 * file distributed with this source distribution.
 *
 * This program is free software; you can redistribute it and/or
 * modify it under the terms of the GNU General Public License
 * as published by the Free Software Foundation; either version 2
 * of the License, or (at your option) any later version.

 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU General Public License for more details.

 * You should have received a copy of the GNU General Public License
 * along with this program; if not, write to the Free Software
 * Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.
 *
 */
'''


def header(saved):
    points, shapes, areas, items, exits = [], [], [], [], []
    for key in sorted(saved, key=lambda k: (lambda p: (int(p[0]), int(p[1]), p[2], k))(k.split('.'))):
        entry = saved[key]
        if not entry.get('shapes'):
            continue
        ch, scene, kind, *numbers = key.split('.')
        span = f'{len(shapes)}, {len(entry["shapes"])}'
        if kind == 'exit':
            exits.append(f'\t{{ {ch}, {scene}, {", ".join(numbers)}, {span} }},')
        elif kind == 'item':
            items.append(f'\t{{ {ch}, {scene}, {", ".join(numbers)}, {span} }},')
        else:
            areas.append(f'\t{{ {ch}, {scene}, {KINDS[kind]}, {", ".join(numbers)}, {span} }},')
        for shape in entry['shapes']:
            shapes.append(f'\t{{ {len(points)}, {len(shape)} }},')
            points += [f'\t{{ {int(x)}, {int(y)} }},' for x, y in shape]
    lines = [LICENSE, '// Generated from hand-traced shapes, do not edit by hand', '',
             '#ifndef COMET_POINTCLICK_HOTSPOTS_H', '#define COMET_POINTCLICK_HOTSPOTS_H', '',
             '#include "comet/scene.h"', '', 'namespace Comet {', '',
             'struct HotspotPoint { int16 x, y; };', 'struct HotspotShape { uint16 firstPoint, pointCount; };',
             '// A script zone, named by its room and rectangle, and the shapes that are pointed at for it',
             'struct HotspotArea { byte module, scene, kind; int16 x1, y1, x2, y2; uint16 firstShape, shapeCount; };',
             '// An item to pick up, named by its room, number and place',
             'struct HotspotItem { byte module, scene, itemIndex; int16 x, y; uint16 firstShape, shapeCount; };',
             '// A way out, named by its room, direction, destination and span',
             'struct HotspotExit { byte module, scene, direction, toModule, toScene; int16 x1, x2; uint16 firstShape, shapeCount; };', '']
    for name, type_, rows in (('kHotspotPoints', 'HotspotPoint', points), ('kHotspotShapes', 'HotspotShape', shapes),
                              ('kHotspotAreas', 'HotspotArea', areas), ('kHotspotItems', 'HotspotItem', items),
                              ('kHotspotExits', 'HotspotExit', exits)):
        # The row of zeroes keeps an array with nothing traced valid; with no shapes it never matches
        lines += [f'static const {type_} {name}[] = {{', *rows, '\t{}', '};', '']
    lines += ['} // End of namespace Comet', '', '#endif', '']
    return '\n'.join(lines)


def text_file(saved):
    """One line per traced zone or item: its room and rectangle, then each shape's points, separated by bars."""
    rows = []
    for key, entry in sorted(saved.items()):
        if not entry.get('shapes'):
            continue
        ch, scene, kind, *numbers = key.split('.')
        head = [ch, scene] + (numbers if kind in ('item', 'exit') else [KIND_NUMBER[kind]] + numbers)
        shapes = ' | '.join(' '.join(f'{int(x)} {int(y)}' for x, y in shape) for shape in entry['shapes'])
        rows.append(f'{"I" if kind == "item" else "E" if kind == "exit" else "A"} {" ".join(map(str, head))} | {shapes}')
    return '\n'.join(rows) + '\n'


def write_header(saved):
    """The engine's built-in shapes; only on request (--header), while tracing the engine reads hotspots.txt"""
    text = header(saved)
    HEADER_PATH.write_text(text)
    # Also into the engine, when the checkout is on a branch that includes it
    source = ENGINE_DIR / 'pointclick.cpp'
    if source.exists() and 'pointclick_hotspots.h' in source.read_text():
        (ENGINE_DIR / 'pointclick_hotspots.h').write_text(text)


def load_saved():
    return json.loads(JSON_PATH.read_text()) if JSON_PATH.exists() else {}


def valid(saved):
    def shape_ok(s):
        return isinstance(s, list) and len(s) >= 3 and all(
            isinstance(p, list) and len(p) == 2 and all(isinstance(v, int) and 0 <= v < 320 for v in p) for p in s)

    def key_ok(k):
        p = k.split('.')
        return len(p) > 2 and len(p) == {'item': 6, 'exit': 8}.get(p[2], 7) and (p[2] in ('item', 'exit') or p[2] in KINDS) and all(x.isdigit() for x in p[:2] + p[3:])

    return isinstance(saved, dict) and all(
        key_ok(k) and isinstance(v, dict) and all(shape_ok(s) for s in v.get('shapes', [])) for k, v in saved.items())


def save(saved):
    OUT.mkdir(exist_ok=True)
    tmp = JSON_PATH.with_suffix('.tmp')
    tmp.write_text(json.dumps(saved, indent=1, sort_keys=True))
    tmp.replace(JSON_PATH)
    TEXT_PATH.write_text(text_file(saved))


class Handler(BaseHTTPRequestHandler):
    scenes = None
    lock = threading.Lock()

    def log_message(self, *args):
        pass

    def local(self):
        # Only the page itself may talk to this server
        return self.headers.get('Host', '').split(':')[0] in ('127.0.0.1', 'localhost')

    def send(self, status, kind, body):
        self.send_response(status)
        self.send_header('Content-Type', kind)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if not self.local():
            return self.send(403, 'text/plain', b'no')
        if self.path == '/':
            return self.send(200, 'text/html; charset=utf-8', (TOOLS / 'hotspot_tool.html').read_bytes())
        if self.path == '/data':
            return self.send(200, 'application/json', json.dumps({'scenes': self.scenes, 'saved': load_saved()}).encode())
        self.send(404, 'text/plain', b'not found')

    def do_POST(self):
        # A JSON content type cannot be sent across sites without a permission this server never gives
        if not self.local() or self.path != '/save' or self.headers.get('Content-Type') != 'application/json':
            return self.send(403, 'text/plain', b'no')
        changes = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        if not isinstance(changes, dict) or not valid({k: v for k, v in changes.items() if v is not None}):
            return self.send(400, 'text/plain', b'bad data')
        with self.lock:
            saved = load_saved()
            for key, value in changes.items():
                if value is None:
                    saved.pop(key, None)
                else:
                    saved[key] = value
            save(saved)
        self.send(200, 'text/plain', b'saved')


def main():
    OUT.mkdir(exist_ok=True)
    if '--header' in sys.argv:
        write_header(load_saved())
        print('wrote', HEADER_PATH, 'and the engine copy')
        return
    port = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 8765
    print('reading the game data...')
    TEXT_PATH.write_text(text_file(load_saved()))
    Handler.scenes = build_scenes()
    count = collections.Counter(z['kind'] for g in Handler.scenes for z in g['zones'])
    print(f'{len(Handler.scenes)} pictures; zones to trace: {dict(count)}')
    url = f'http://127.0.0.1:{port}/'
    server = ThreadingHTTPServer(('127.0.0.1', port), Handler)
    print(f'open {url}  (Ctrl-C to stop)', flush=True)
    if '--no-browser' not in sys.argv:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == '__main__':
    main()
