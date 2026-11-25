#!/usr/bin/env python3
"""Step 33 bookkeeping, run once: ledger rows for the script handlers and helpers that Ghidra has no function for, then names / statuses / notes through tools/mark.py (which regenerates the checklist),
and the matching Ghidra renames through the GhidraMCP HTTP bridge (functions only; rows without a Ghidra function keep the ledger name only).
Usage: re/.venv/bin/python re/tools/step33_ledger.py [--dry]"""
import json, re, struct, subprocess, sys, urllib.parse, urllib.request
from pathlib import Path
import capstone
R = Path(__file__).resolve().parents[1]
PY = sys.executable
DRY = '--dry' in sys.argv
img = open('/Users/gabriel/Desktop/ags/SHADOWCD/SHADOW.EXE', 'rb').read()[0x1c0 * 16:]
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_16)
NOTE = 'Step 33 emu-compared (Unicorn vs python model, 3 seeds x 200)'


def load(): return {x['addr']: x for x in json.loads((R / 'ledger.json').read_text())}


def size_to_retf(seg, off):
    base = (seg - 0x1000) * 16 + off
    for i in md.disasm(img[base:base + 600], off):
        if i.mnemonic == 'retf': return i.address + i.size - off
    raise SystemExit(f'no retf after {seg:04x}:{off:04x}')


# handler table -> addresses and op numbers
ds = (0x27c4 - 0x1000) * 16
hand = {}
for op in range(0x68):
    o, s = struct.unpack_from('<HH', img, ds + 0x43B8 + 4 * op)
    hand.setdefault('%04x:%04x' % (s + 0x1000 if s < 0x1000 else s, o), []).append(op)
names = {}
for l in (R / 'contracts' / 'scripts.md').read_text().splitlines():
    m = re.match(r'\| ([0-9A-F]{2}) \| (18dd:[0-9a-f]{4}) \| `(\w+)` \|', l)
    if m: names[int(m.group(1), 16)] = m.group(3)

STEP26 = {0x02, 0x03, 0x06, 0x08, 0x09, 0x0A, 0x13, 0x15, 0x17, 0x19, 0x1A, 0x1B, 0x1C, 0x1D, 0x1F, 0x20, 0x21, 0x22, 0x23, 0x2A, 0x2B, 0x2C, 0x2F, 0x37, 0x38, 0x39, 0x3B, 0x3C, 0x3D, 0x40, 0x43,
          0x44, 0x45, 0x46, 0x47, 0x48, 0x4A, 0x50, 0x53, 0x54, 0x55, 0x5C, 0x62}
EXTRA = {  # not in the Ghidra function list
    '18dd:162e': ('confirmed_script_read_rect_test', 'ops 0E / 3F / 42: reads x2 b x2 b, stores them in the script record +0xE..+0x14, tests the overlap with the player box (234a:000e)'),
    '18dd:13c0': ('confirmed_op_walk_rel_axis', 'ops 0F / 10: walk to player.x + b / player.y + b; marks +0x22 bit 8 / 0x10'),
    '18dd:2338': ('confirmed_script_error_screen', 'debug screen "WARNING:OVERFLOW DETECTION!" with room and sequence numbers, waits for a key, exit; nothing in the program calls it'),
    '18dd:0447': ('confirmed_native_call_1', 'DS:3D58 := 1, 1d54:02a1(DS:5E62, 5E64, 0x32, 0x1F4); index 1 of the op 0x32 table DS:4554'),
    '18dd:0466': ('confirmed_native_call_2', 'DS:3D5C := 1; index 2 of the op 0x32 table'),
    '18dd:046d': ('confirmed_native_call_3', 'font colour 0x49, "The End" drawn at DS:5E62 / 5E64 on the display screen; index 3 of the op 0x32 table'),
    '18dd:0629': ('confirmed_native_call_0', 'DS:3D58 := 0; index 0 of the op 0x32 table and the whole body of the op 0x67 handler'),
}
CALLEE_NOTE = {0x1E: 'callee 1b34:10d1 (effect clip player) stand-in, NOT verified', 0x2E: 'callee 1d54:0103 stand-in, NOT verified', 0x3A: 'callee 1b34:159a stand-in, NOT verified',
               0x35: 'draw callee 1b34:078e stand-in, NOT verified', 0x4D: 'play callee 1d54:006e stand-in, NOT verified', 0x63: 'load callee 2436:000c stand-in, NOT verified', 0x64: 'load callee 2436:000c stand-in, NOT verified'}

# existing rows that get a new name and the emu-compared status (rename inferred_ -> confirmed_ where the routine was run)
NEWNAME = {
    '168f:0045': 'confirmed_slot_find', '168f:0089': 'confirmed_slot_in_use_by_actor', '168f:00c9': 'confirmed_slot_unlink_actors', '168f:0106': 'confirmed_slots_free_all_unused',
    '168f:0173': 'confirmed_slot_free_for_actor', '168f:01f2': 'confirmed_slots_free_unused', '168f:0332': 'confirmed_fatal_slot_or_memory', '168f:038b': 'confirmed_slot_first_empty',
    '168f:03c6': 'confirmed_slot_fixed_pointer', '168f:0410': 'confirmed_slot_load_with_retry', '168f:0484': 'confirmed_slot_get_or_load', '168f:0c66': 'confirmed_free_slots_and_vector_file',
    '168f:0c7b': 'confirmed_free_slots_and_vector_file_if_set', '168f:0e85': 'confirmed_free_far_pointer', '168f:0ea1': 'confirmed_free_session_buffers', '168f:0263': 'confirmed_exit_game_with_thanks',
    '18dd:0125': 'confirmed_script_clear_actor_busy', '18dd:0154': 'confirmed_script_reset_scene_flags', '18dd:1568': 'confirmed_empty_function', '18dd:1e18': 'confirmed_say_actor_text',
    '1cc6:0170': 'confirmed_clamp_to_walk_area', '168f:1ef4': 'confirmed_actor_set_position', '1b34:077c': 'confirmed_text_state_reset', '1dbc:06e0': 'confirmed_exit_random_wipe',
    '1dbc:056d': 'confirmed_rebase_script_records', '1dbc:065e': 'confirmed_free_resource_slots_and_reload', '238f:0067': 'confirmed_dos_free', '27b5:0011': 'confirmed_crt_rand',
    '1000:0411': 'confirmed_crt_long_multiply', '1000:0451': 'confirmed_crt_long_divide', '2768:0001': 'confirmed_crt_abs', '1000:0395': 'confirmed_far_ptr_add_long',
}
NOTES = {
    '168f:0045': 'slot table DS:3286 (20 x 6 bytes: kind, id, far pointer): index of the slot with this kind and id, 0xFFFF if none; kind and id compared as sign-extended bytes (ids >= 0x80 never match)',
    '168f:0089': '1 if any of the 11 actors has +0xB == slot and +0x1A != 0 (it is using the slot)',
    '168f:00c9': 'actors 1..10 that use the slot: +0xB := 0xFF, +0x1A := 0',
    '168f:0106': 'free (DOS) every kind-0 slot buffer except the slot named by DS:2E5F, unlinking its actors first; pointer := 0 (does NOT check whether an actor is using it)',
    '168f:0173': 'free the kind-0 slot buffer of the actor passed (far pointer), only if no actor is using it',
    '168f:01f2': 'free every kind-0 slot buffer that no actor is using',
    '168f:0332': '(0) draws NO SLOT FREE !! (never called with 0) / (1) message box OUT OF MEMORY, then waits for a key and exits with code 7',
    '168f:038b': 'first slot whose far pointer is 0, else 0xFFFF',
    '168f:03c6': 'fixed buffers: kind 1 -> DS:609E, 2 -> DS:4212, 3 -> DS:421A (far pointers), else null',
    '168f:0410': 'load PAK entry with a retry ladder: load; free unused slots + retry; free everything and reload + retry; OUT OF MEMORY exit(7)',
    '168f:0484': 'get-or-load a slot (kind, id): find, else first empty, else free unused and look again; QUIRK: if still none the stores go to DS:3280 (index 0xFFFF * 6); returns a char (AH stale)',
    '168f:0c66': 'free unused slots, free the buffer at DS:4212 (vector file) unconditionally', '168f:0c7b': '1b34:077c, free unused slots, free DS:4212 only if set',
    '168f:0e85': 'DOS free of a far pointer passed by value; its two writes of 0 only reach its own stack copy (the variable is not cleared)',
    '168f:0ea1': 'frees ten session buffers (DS:5E84, 4218, the data segment itself, 60A4, 60C2, 5E60, 5E78, 60CA, 5E8E, 5E80)',
    '168f:0263': 'exit with the thank-you text: sample/voice stop, EMS release, text 0x11, display cursor, exit wipe (colour 0), free buffers, driver shutdown, keyboard hook removed, printf, cd.. via system(), exit(0); the code argument is ignored',
    '18dd:0125': 'actors 1..10: +0x1A := 0', '18dd:0154': 'DS:3D58, 2E06 := 0xFF, 2E2A, click flags, exits count, 3 more words := 0; hot-spot rows inactive',
    '18dd:1568': 'empty function (op 0x4C helper)', '18dd:1e18': 'actor says text: show_text with the actor colour, then the talk animation (or none if 0xFF), flag 0x40 wait, yield',
    '1cc6:0170': 'clamp a walk target into x 1+w..0x13E-w and below the floor line (table DS:339E) at both ends, y <= 199',
    '168f:1ef4': 'actor n: x, y := args, byte +0x19 := 0, word +0x22 := 0', '1b34:077c': 'DS:3D54 := 0, 3D62 := 0, 3D50 := 0',
    '1dbc:06e0': 'exit wipe: 30 passes x 200 rows of black spans (random centre per pass, width grows with the pass number), edges in colour 0x87, drawn straight onto the display, no waiting',
    '1dbc:056d': 'after a saved game was read: every script record gets start := record base + its table offset, IP := start + (old IP - old start), both in the record segment DS:4218',
    '1dbc:065e': 'free ALL kind-0 slot buffers (pointers kept) and reload every slot (memory compaction); only used by 168f:0410',
    '238f:0067': 'DOS INT 21h AH=49h free of a segment (returns 0xFFFF on success)', '27b5:0011': 'Turbo C rand: seed (DS:5D6A) * 0x015A4E35 + 1, returns bits 16..30',
    '1000:0411': 'C long multiply (run inside the wipe and the script tests)', '1000:0451': 'C signed long divide (run inside the wipe)', '2768:0001': 'abs', '1000:0395': 'far pointer + long, normalised (run inside 18dd:1d03)',
}
# existing rows in 18dd that were only 'understood' and are now run
UPGRADE = ['18dd:000b', '18dd:00ac', '18dd:01ac', '18dd:01f5', '18dd:0718', '18dd:0737', '18dd:07c9', '18dd:084e', '18dd:0879', '18dd:0b81', '18dd:0bbe', '18dd:0c13', '18dd:0e30', '18dd:0e93', '18dd:10cf',
           '18dd:1308', '18dd:156d', '18dd:15dc', '18dd:1722', '18dd:1b35', '18dd:1c9f', '18dd:1d03', '18dd:1d49', '18dd:1ebb', '18dd:1ef6', '18dd:1f15', '18dd:1f34', '18dd:1ff6', '18dd:20c8', '18dd:218b',
           '18dd:21cc', '18dd:2239', '18dd:2261', '18dd:22f5', '18dd:254d']


def run(args):
    if DRY: print('would run', args); return
    subprocess.run([PY, str(R / 'tools' / 'mark.py')] + args, check=True, stdout=subprocess.DEVNULL)


def ghidra_rename(addr, new):
    if DRY: return 'dry'
    data = urllib.parse.urlencode({'function_address': addr, 'new_name': new}).encode()
    try: return urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:8089/rename_function_by_address', data=data), timeout=10).read().decode()
    except Exception as e: return f'ERROR {e}'


def main():
    led = load()
    add = []
    for a in list(hand) + list(EXTRA):
        if a not in led and a.startswith('18dd'): add.append(a)
    add = sorted(set(add))
    if add and not DRY:
        args = [f'{a}:{size_to_retf(int(a[:4], 16), int(a[5:], 16))}' for a in add]
        subprocess.run([PY, str(R / 'tools' / 'add_ledger_rows.py')] + args, check=True, stdout=subprocess.DEVNULL)
    print('rows added:', len(add))
    led = load(); report = []
    # 1. handlers
    for a, ops in sorted(hand.items()):
        op = ops[0]; hang = op in (0x00, 0x0B, 0x0C, 0x0D, 0x18, 0x31, 0x4B)
        if a in EXTRA: continue
        if hang: nm = 'confirmed_script_hang_handler'; note = NOTE + ': bare RETF, IP not advanced, the interpreter loops for ever (instruction limit reached in the run); ops ' + ' '.join('%02X' % o for o in ops)
        elif op in STEP26: nm = f'confirmed_op_{op:02x}_{names[op]}'; note = f'Step 26 emu-compared (emu_script.py, whole data segment vs model): script op 0x{op:02X}'
        else: nm = f'confirmed_op_{op:02x}_{names[op]}'; note = NOTE + f': script op 0x{op:02X} (contracts/script_commands.md)' + (('; ' + CALLEE_NOTE[op]) if op in CALLEE_NOTE else '')
        if op == 0x67: nm = 'confirmed_script_hang_handler_67'; note = NOTE + ': op 0x67 sets DS:3D58 := 0 and returns without advancing IP (loops for ever)'
        if led[a]['name'].startswith('confirmed_') and led[a]['status'] == 'emu-compared': continue   # run in Step 26
        run([a, 'emu-compared', '--name', nm, '--note', note])
        report.append((a, nm, ghidra_rename(a, nm) if led[a]['ghidra_name'] != '(no Ghidra function)' else 'no Ghidra function'))
    # 2. extra helpers
    for a, (nm, note) in EXTRA.items():
        run([a, 'emu-compared', '--name', nm, '--note', NOTE + ': ' + note])
        report.append((a, nm, ghidra_rename(a, nm) if led[a]['ghidra_name'] != '(no Ghidra function)' else 'no Ghidra function'))
    # 3. slot group, rebase, wipe, CRT leaves
    for a, nm in NEWNAME.items():
        if a not in led: print('MISSING', a); continue
        run([a, 'emu-compared', '--name', nm, '--note', 'Step 33 emu-compared (Unicorn vs python model, 3 seeds): contracts/slots_exit.md: ' + NOTES[a]])
        report.append((a, nm, ghidra_rename(a, nm)))
    # 4. helpers that were only 'understood': rename inferred_ -> confirmed_ and mark them
    for a in UPGRADE:
        old = led[a]['name']; nm = old.replace('inferred_', 'confirmed_', 1) if old.startswith('inferred_') else old
        run([a, 'emu-compared', '--name', nm, '--note', NOTE + ': contracts/script_commands.md'])
        if nm != old: report.append((a, nm, ghidra_rename(a, nm)))
    for r in report: print(*r)


main()
