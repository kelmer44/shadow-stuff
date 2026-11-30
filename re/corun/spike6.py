import sys, collections
sys.path.insert(0,'.')
import corun_rig as C, corun_orig as O
from unicorn import UC_HOOK_CODE
c=C.Corun(); uc=c.uc; rig=c.rig
d=bytearray(rig.dseg0); rig.reset(d)
uc.mem_write(C.DS*16+0x7B,(0x0FF0).to_bytes(2,'little'))
hist=collections.Counter()
def hk(u,a,s,ud):
    if c.t>=2: hist[a]+=1
uc.hook_add(UC_HOOK_CODE,hk)
try: rig.call(0x1062,0x09D4,(),max_ins=30_000_000)
except Exception as e: print(type(e).__name__)
for a,n in hist.most_common(10): print(hex(a),n)
