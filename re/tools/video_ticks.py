#!/usr/bin/env python3
"""Update rate of a DOSBox-X capture (AVI at the 70.086 Hz mode 13h rate): a frame counts as an update when it differs from the one before. Prints the gaps
(in video frames = vertical retraces) between updates, the updates per second in 10 s windows, and the tick rate of every continuous stretch of 40 or more updates.
The floppy game presents once per game tick, so a gap of 5 retraces is 14.02 ticks a second. Step 80. Usage: python3 re/tools/video_ticks.py file.avi  (needs ffmpeg)"""
import subprocess, sys, collections
def changes(path, w=160, h=100):
    p=subprocess.Popen(['ffmpeg','-v','error','-i',path,'-vf',f'scale={w}:{h}:flags=area,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE)
    prev=None; idx=0; ch=[]; n=w*h
    while True:
        b=p.stdout.read(n)
        if len(b)<n: break
        if prev is not None and b!=prev: ch.append(idx)
        prev=b; idx+=1
    return idx,ch
path=sys.argv[1]; total,ch=changes(path); fps=70.0856
print(path,'frames',total,'changed frames',len(ch))
gaps=[b-a for a,b in zip(ch,ch[1:])]
print('gap histogram (video frames between changes):',sorted(collections.Counter(gaps).items())[:16])
t=[c/fps for c in ch]; 
for s in range(0,int(total/fps)+1,10):
    n=sum(1 for x in t if s<=x<s+10); print(f'{s:4d}-{s+10:4d}s  changed frames {n:4d}  per second {n/10:5.2f}')

# continuous runs: sequences of gaps <= 8
runs=[]; cur=[]
for g in gaps:
    if g<=8: cur.append(g)
    else:
        if len(cur)>=40: runs.append(cur)
        cur=[]
if len(cur)>=40: runs.append(cur)
print('continuous runs (>=40 changes):',len(runs))
for r in runs:
    print('  changes',len(r),'frames',sum(r),'mean gap %.3f'%(sum(r)/len(r)),'ticks/s %.2f'%(fps*len(r)/sum(r)),'first 30 gaps',r[:30])
