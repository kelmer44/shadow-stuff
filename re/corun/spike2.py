import sys, struct
sys.path.insert(0,'.')
import corun_rig as C
from unicorn.x86_const import *
c=C.Corun(); uc=c.uc
c.poll_script=lambda t: {0x5A06:(0x1C if (t//20)%2==0 else 0,1), 0x5A0C:(0,2)}
try:
    print('load returned', C.boot(c), 'ints', c.ints, 'blocks', len(c.blocks), 'frames', c.t)
except BaseException as e:
    ss=uc.reg_read(UC_X86_REG_SS); sp=uc.reg_read(UC_X86_REG_SP)
    w=struct.unpack('<24H',bytes(uc.mem_read(ss*16+sp,48)))
    print('stopped:', type(e).__name__, e, 'ints', c.ints, 'frames', c.t, 'stack', [hex(x) for x in w], 'log', [l for l in c.rig.log if l[0] in ('ems','open','open-miss')][-20:])
