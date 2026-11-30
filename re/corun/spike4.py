import sys, struct
sys.path.insert(0,'.')
import corun_rig as C
from unicorn.x86_const import *
c=C.Corun(); uc=c.uc; rig=c.rig
c.script=lambda t: {0x5A06:(0x1C if t%6<3 else 0,1), 0x5A0C:(0,2)}
try: C.boot(c)
except Exception as e: print(type(e).__name__)
ss=uc.reg_read(UC_X86_REG_SS); sp=uc.reg_read(UC_X86_REG_SP); bp=uc.reg_read(UC_X86_REG_BP)
print('cs:ip',hex(uc.reg_read(UC_X86_REG_CS)),hex(uc.reg_read(UC_X86_REG_IP)),'ss:sp',hex(ss),hex(sp))
w=struct.unpack('<64H',bytes(uc.mem_read(ss*16+sp,128)))
print([hex(x) for x in w[:40]])
