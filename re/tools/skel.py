"""Instruction skeletons that survive a change of compiler options. The floppy program was built for the 80186 (push imm, leave, shl r,imm, imul r,r,imm,
pusha-free) and the CD program for the 8086: the same C code gives different instruction forms. This module disassembles a stretch and returns a list of
tokens where those forms are rewritten to the 8086 forms and numbers are replaced by N."""
import re
import capstone
NUM = re.compile(r'0x[0-9a-f]+|\b\d+\b')
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_16)

def tokens(img, o, size):
    out = []; pos = o
    while pos < o + size and pos < len(img):
        i = next(md.disasm(img[pos:pos + 16], 0, 1), None)
        if i is None: out.append('??'); pos += 1; continue
        m, ops = i.mnemonic, i.op_str; pos += i.size
        if m == 'push' and re.fullmatch(r'(0x[0-9a-f]+|\d+)', ops): out += ['mov ax, N', 'push ax']; continue          # push imm
        if m == 'leave': out += ['mov sp, bp', 'pop bp']; continue
        if m == 'imul' and ops.count(',') == 2: out += ['mov bx, N', 'imul']; continue                                   # imul r, r, imm
        if m in ('shl', 'shr', 'sar', 'sal', 'rol', 'ror') and re.search(r', (0x[0-9a-f]+|[2-9]|1\d)$', ops):         # shift by an immediate > 1
            out += [m + ' ' + NUM.sub('N', ops.split(',')[0]) + ', N']; continue
        if m == 'cdq': out += ['cwd']; continue
        out.append(m + ' ' + NUM.sub('N', ops))
    # collapse runs of the same single-bit shift into one token (8086 code repeats shl r, 1)
    res = []
    for t in out:
        if res and t == res[-1] and re.match(r'(shl|shr|sar|sal|rol|ror) [a-z]+, N$', t): continue
        res.append(t)
    return res
