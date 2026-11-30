import sys, collections
sys.path.insert(0,'.')
import corun_rig as C
from unicorn import UC_HOOK_CODE
from unicorn.x86_const import *
c=C.Corun(); uc=c.uc; rig=c.rig
c.poll_script=lambda t: {0x5A06:(0x1C if (t//20)%2==0 else 0,1), 0x5A0C:(0,2)}
hist=collections.Counter()
state={'on':False}
def hk(uc,a,s,u):
    if state['on']: hist[a]+=1
h=uc.hook_add(UC_HOOK_CODE,hk)
class Stop(Exception): pass
orig_call=rig.call
try:
    # boot in two phases: run to the load call, then profile
    d=bytearray(rig.dseg0); rig.reset(d)
    wr=lambda a,v,n=2: uc.mem_write(C.DS*16+a,int(v).to_bytes(n,'little'))
    wr(0x7B,0x0FF0); wr(0x4284,1); wr(0x568,1,1)
    rig.call(0x1062,0x01C2,(),max_ins=300_000_000); wr(0x5DA4,9); wr(0x5DA2,0)
    rig.call(0x1062,0x05EF,(),max_ins=300_000_000); wr(0x3D4A,1)
    state['on']=True
    rig.call(0x112A,0x109F,(),max_ins=2_000_000)
except Exception as e: print(type(e).__name__)
for a,n in hist.most_common(8): print(hex(a), n)
print('t,polls',c.t,c.polls, c.mouse_calls)
