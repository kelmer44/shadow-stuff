#!/usr/bin/env python3
"""Make a copy of an original save file (CTUn.SAV / INIT.SAV) with inventory items added, for trying the inventory screen in the original game.
Layout (re/contracts/menus.md): 'NED\\0', 30-byte slot name, 30 bytes of settings, then 3,902 bytes of game state = DS:2DEE..3D2B, each byte i XOR (5*(i+1)) & 0xFF.
The item flags are the words at DS:392A + 2 * id (1 = in the inventory, 2 = in use), so the id's word is at state offset 0x392A - 0x2DEE + 2 * id.
Usage: re/.venv/bin/python re/tools/save_add_items.py IN.SAV OUT.SAV ID[,ID...] [slot name]
Never writes over IN.SAV. Copy OUT.SAV into the game's save folder as CTU<n>.SAV (the CD game: C:\\INFOGRAM\\SHADOW.CD) and load that slot."""
import sys
from pathlib import Path

HDR = 64
FLAGS = 0x392A - 0x2DEE


def key(i): return (5 * (i + 1)) & 0xFF


def read_flag(d, ident):
    o = FLAGS + 2 * ident
    return (d[HDR + o] ^ key(o)) | ((d[HDR + o + 1] ^ key(o + 1)) << 8)


def set_flag(d, ident, value):
    o = FLAGS + 2 * ident
    d[HDR + o] = (value & 0xFF) ^ key(o); d[HDR + o + 1] = (value >> 8) ^ key(o + 1)


def main():
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    if src.resolve() == dst.resolve(): sys.exit('refusing to write over the input')
    ids = [int(x) for x in sys.argv[3].split(',')]
    d = bytearray(src.read_bytes())
    if d[:4] != b'NED\0' or len(d) != 3966: sys.exit('not a save file of this game (NED signature, 3,966 bytes)')
    before = [i for i in range(256) if read_flag(d, i)]
    for i in ids:
        if not 0 <= i < 256: sys.exit('item ids are 0..255')
        set_flag(d, i, 1)
    if len(sys.argv) > 4:
        name = sys.argv[4].encode('ascii')[:29]; d[4:34] = name + bytes(30 - len(name))
    dst.write_bytes(bytes(d))
    chk = bytearray(dst.read_bytes())
    after = [i for i in range(256) if read_flag(chk, i)]
    print('items before:', before); print('items after: ', after); print('written', dst)


if __name__ == '__main__':
    main()
