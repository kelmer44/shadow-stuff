#!/usr/bin/env python3
"""Shared deterministic helpers for the Step 31 screen tests: the stubs of the Unicorn rig and the Python models call the SAME functions, so only the screen routines themselves are under test."""
import random


def width_of(s: bytes) -> int:           # stand-in for 2529:018e (verified in Step 27): any deterministic function of the string
    return 5 * len(s) + (sum(s) % 3)


SHORT = False


def gen_text(table: int, ident: int) -> bytes:     # stand-in for the language-file loader 168f:0a97 (verified in Step 27): '*' lines... '*'
    r = random.Random(table * 100003 + ident)
    if SHORT and table == 2 and 0x28 <= ident < 0x32:      # the map labels: short names (the original's local slots are 0x14 bytes)
        return b'*' + bytes(r.randrange(65, 91) for _ in range(r.randrange(0, 13))) + b'\0*'
    n = r.randrange(0, 30)
    out = bytearray(b'*')
    for _ in range(n): out += bytes(r.randrange(65, 91) for _ in range(r.randrange(0, 12))) + b'\0'
    out += b'*'
    return bytes(out)


MENU_TEXT_BASE = 0x7C00


def menu_text_ptr(ident: int) -> int:     # stand-in for 18dd:1d03 (menu text pointer): a fixed table of strings the test puts in the data segment
    return MENU_TEXT_BASE + (ident & 15) * 0x40


def read_far_string(uc, off, seg, limit=0x400):
    b = bytes(uc.mem_read(seg * 16 + off, limit)); return b.split(b'\0')[0]
