import sys, struct, collections
sys.path.insert(0,'.')
import corun_rig as C
from unicorn import UC_HOOK_CODE
from unicorn.x86_const import *
c=C.Corun(); uc=c.uc; rig=c.rig
c.poll_script=lambda t: {0x5A06:(0x1C if (t//20)%2==0 else 0,1), 0x5A0C:(0,2)}
C.boot(c)
c.poll_script=None
rd=lambda a,n=2: int.from_bytes(uc.mem_read(C.DS*16+a,n),'little')
print('scene/chapter next/cur', rd(0x2DFA),rd(0x2DF8),rd(0x2DF4),rd(0x2DF2),'title',rd(0x3D4A),'timer',rd(0x190))
hist=collections.Counter(); on={'v':False}
def hk(uc,a,s,u):
    if on['v']: hist[a]+=1
uc.hook_add(UC_HOOK_CODE,hk)
for i in range(3):
    on['v']= i==0
    try:
        rig.call(0x168F,0x23CF,(),max_ins=50_000_000)
        print('tick',i,'ok; hero x,y',rd(0x2E54),rd(0x2E56),'scene',rd(0x2DF8),'ints',c.ints)
    except Exception as e:
        print('tick',i,type(e).__name__,e); break
for a,n in hist.most_common(6): print(hex(a),n)
