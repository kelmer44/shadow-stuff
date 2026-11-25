#!/usr/bin/env python3
"""Step 33: builds the complete table of the 104 script command slots (contracts/script_commands.md) from the Step 26 table (contracts/scripts.md) and the Step 33 results.
Run: re/.venv/bin/python re/tools/script_cmd_table.py > /tmp/table.md   (the contract embeds its output)"""
import re
from pathlib import Path
R = Path(__file__).resolve().parents[1]
rows = {}
for l in (R / 'contracts' / 'scripts.md').read_text().splitlines():
    m = re.match(r'\| ([0-9A-F]{2}) \| (18dd:[0-9a-f]{4}) \| `(\w+)` \| `([^`]*)` \| (\d+) \| ([\w-]+) \| (.*) \|$', l)
    if m: rows[int(m.group(1), 16)] = dict(handler=m.group(2), name=m.group(3), operands=m.group(4), count=int(m.group(5)), old=m.group(6), what=m.group(7))
assert len(rows) == 104, len(rows)
# callee -> (short name, who verified it)
C = {
 '168f:108c': ('actor_set_dir', 'Step 28'), '168f:10dc': ('direction_toward', 'Step 28'), '168f:0f68': ('actor_set_anim', 'Step 28'), '168f:0f3a': ('build_floor_line', 'Step 28'),
 '168f:11f2': ('actor_stop', 'Step 28'), '168f:0fd9': ('actor_init', 'Step 28'), '1cc6:0250': ('actor_walk_to', 'Step 28'), '168f:0a97': ('load_text_string', 'Step 27'),
 '1b34:0483': ('measure_text_block', 'Step 27'), '1f04:0428': ('voice_play_entry', 'Step 32'), '1f04:00d9': ('voice_file_open', 'Step 32'), '112a:0006': ('wait_inputs_released', 'Step 30'),
 '1d54:002c': ('music_stop', 'Step 25'), '1d54:000f': ('music_set_volume', 'Step 25'), '1d54:0211': ('set_red_palette', 'Step 20-24'), '1d54:01b4': ('set_white_palette', 'Step 20-24'),
 '1b34:0324': ('set_font_colour', 'Step 27'), '2529:0014': ('font_draw_string', 'Step 27'), '2073:000e': ('scale_palette', 'Step 20'), '1d54:0674': ('set_palette', 'Step 20'),
 '2073:0087': ('wait_vretrace', 'Step 20'), '2546:01ad': ('set_dac_from_rgb8', 'Step 20'), '1fb1:007c': ('sample_stop', 'Step 25'), '1fb1:00b5': ('sample_is_playing', 'Step 25'),
 '1fb1:0036': ('sample_play_once', 'Step 25'), '1fb1:0052': ('sample_play_repeat', 'Step 25'), '1f04:000b': ('ems_map_four_pages', 'Step 32'),
 '168f:0173': ('free_actor_slot', 'Step 33'), '168f:0484': ('slot_get', 'Step 33'), '168f:1ef4': ('actor_set_position', 'Step 33'),
 '1cc6:0170': ('clamp_to_walk_area', 'Step 33, real'), '234a:000e': ('boxes_overlap', 'Step 28, real'), '168f:0762': ('random', 'Step 29, real'),
}
U = {  # callees never run in any step (stand-in only, behaviour NOT verified)
 '1b34:10d1': 'effect_sequence (read in part)', '1b34:159a': 'load_background (read, Step 21/22)', '1b34:078e': 'draw_menu_text (read)', '1d54:0103': 'music_jingle (read)',
 '1d54:006e': 'music_play (read; query + commands run in Step 25)', '1d54:02a1': 'music effect list (read, not even named)', '2436:000c': 'pak_load_entry_into (read)',
}
# per opcode: (calls other modules, status)
S = {}
def s(ops, calls, status):
    for o in ops: S[o] = (calls, status)
V = 'verified-run'
# no outside call at all: state only
s([0x02, 0x03, 0x06, 0x08, 0x09, 0x0A, 0x13, 0x15, 0x17, 0x19, 0x1A, 0x1B, 0x1C, 0x1D, 0x1F, 0x20, 0x21, 0x22, 0x23, 0x2A, 0x2B, 0x2C, 0x2F, 0x37, 0x38, 0x39, 0x3B, 0x3C, 0x3D, 0x40, 0x43, 0x44, 0x45, 0x46, 0x47, 0x48, 0x4A, 0x50, 0x53, 0x54, 0x55, 0x5C, 0x62], '-', V + ' (Step 26: whole data segment vs model)')
s([0x08, 0x09], '-', V + ' (Step 26 handler; the wait routines they arm, 18dd:20c8 rendezvous and 2239 sleep, were first run in Step 33)')
s([0x25, 0x33, 0x34, 0x49, 0x4C, 0x51, 0x5D, 0x5E], '-', V + ' (Step 33: state only, no callee)')
s([0x01], '168f:108c actor_set_dir', V + ' (Step 33), callee stand-in (verified Step 28)')
s([0x04, 0x05, 0x0F, 0x10, 0x24], '1cc6:0250 actor_walk_to', V + ' (Step 33), callee stand-in (verified Step 28)')
s([0x11], '1cc6:0170 clamp (real) + 1cc6:0250', V + ' (Step 33): clamp real, walk start stand-in (Step 28)')
s([0x07, 0x30], '168f:1ef4 actor_set_position (real)', V + ' (Step 33, callee run for real)')
s([0x0E, 0x27, 0x28, 0x3F, 0x42], '234a:000e boxes_overlap (real) via 18dd:162e / 1b35', V + ' (Step 33, all real)')
s([0x3E, 0x41, 0x61], '234a:000e boxes_overlap (real) via 18dd:1722', V + ' (Step 33, all real)')
s([0x12], '168f:11f2 actor_stop (stand-in, Step 28)', V + ' (Step 33)')
s([0x14], '168f:10dc direction_toward, 168f:108c actor_set_dir (stand-ins, Step 28)', V + ' (Step 33)')
s([0x16], '168f:0f3a build_floor_line (stand-in, Step 28)', V + ' (Step 33)')
s([0x1E], '1b34:10d1 effect_sequence (stand-in, callee NOT verified)', 'handler ' + V + ' (Step 33); callee stand-in, callee unverified')
s([0x26], '2073:000e scale_palette, 1d54:0674 set_palette (stand-ins, Step 20)', V + ' (Step 33)')
s([0x29], '168f:0173 free_actor_slot (stand-in; run for real in Step 33 slots test)', V + ' (Step 33)')
s([0x2D], '-', V + ' (Step 33)')
s([0x2E], '1d54:0103 music_jingle (stand-in, callee NOT verified)', 'handler ' + V + ' (Step 33); callee stand-in, callee unverified')
s([0x32], 'table DS:4554: index 0..3 = 18dd:0629 / 0447 / 0466 / 046d, 1d54:02a1 (stand-in, unverified), 1b34:0324 + 2529:0014 (stand-ins)', V + ' for indexes 0..3 (Step 33); index >= 4 jumps into garbage (unused)')
s([0x35], '1b34:077c (real), 168f:0a97, 18dd:1d03 (real), 112a:0006, 1b34:078e draw_menu_text (stand-in, callee NOT verified)', 'handler ' + V + ' (Step 33); draw callee unverified; the choice itself is resolved by the menu wait 18dd:22f5 (run)')
s([0x36, 0x52, 0x59], '18dd:1d49 show_text (real) -> 168f:0a97, 1b34:0483, 1f04:0428 (stand-ins, Steps 27 / 32); 18dd:1e18 (real); 168f:0f68; 168f:0484 / 0fd9 / 1ef4 for 0x59', V + ' (Step 33)')
s([0x3A], '1b34:159a load_background (stand-in, callee understood only)', 'handler ' + V + ' (Step 33); callee unverified')
s([0x4D], '1d54:006e music_play (stand-in, unverified) / 1d54:002c music_stop', 'handler ' + V + ' (Step 33); play callee unverified (0xFF = stop is verified)')
s([0x4E], '1d54:000f music_set_volume (stand-in, Step 25)', V + ' (Step 33)')
s([0x4F], '168f:0762 random + 27b5:0011 (real)', V + ' (Step 33)')
s([0x56], '27b5:0011 rand (real), polls DS:5A0C / 5A04 / 5A06', V + ' (Step 33, input scripted at the loop heads)')
s([0x57, 0x58], '168f:0f68 actor_set_anim (stand-in, Step 28)', V + ' (Step 33)')
s([0x5A], '168f:0fd9 actor_init (stand-in, Step 28)', V + ' (Step 33)')
s([0x5B], '168f:0173, 168f:0484 (stand-ins here; both run for real in the Step 33 slots test)', V + ' (Step 33)')
s([0x5F], '18dd:0a12 (real) -> 2073:000e, 2073:0087, 2546:01ad (stand-ins, Step 20)', V + ' (Step 33)')
s([0x60], '1f04:00d9 voice_file_open (stand-in, Step 32)', V + ' (Step 33)')
s([0x63, 0x64], '1fb1:00b5 / 007c / 0036 / 0052 (stand-ins, Step 25), 1f04:000b (Step 32), 2436:000c pak_load_entry_into (stand-in, NOT verified)', 'handler ' + V + ' (Step 33); load callee unverified')
s([0x65, 0x66], '1d54:0211 / 1d54:01b4 (stand-ins, Step 20-24)', V + ' (Step 33)')
for o in (0x00, 0x0B, 0x0C, 0x0D, 0x18, 0x31, 0x4B): S[o] = ('-', 'hang: bare RETF, IP not advanced, the interpreter loops for ever (run: instruction limit reached, state identical to the model); never in data')
S[0x67] = ('-', 'hang: sets DS:3D58 := 0 and returns without advancing IP (run: instruction limit reached, state identical); never in data')
missing = [o for o in range(0x68) if o not in S]
assert not missing, [hex(o) for o in missing]
print('| op | handler | name | operands | uses in CD data | other modules it calls | status |')
print('|---|---|---|---|---|---|---|')
for o in range(0x68):
    r = rows[o]; c, st = S[o]
    print(f'| {o:02X} | {r["handler"]} | `{r["name"]}` | `{r["operands"]}` | {r["count"]} | {c} | {st} |')
print()
print('Slots 68..6F do not exist: the interpreter stops at any opcode byte above 0x67 without calling a handler (it then loops, since DS:60C6 stays 0).')
