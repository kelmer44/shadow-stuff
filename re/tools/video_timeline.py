#!/usr/bin/env python3
"""Per-3-second timeline of a DOSBox-X capture (70.086 Hz frames): number of picture changes, the most common gaps (in retraces) and the median
number of changed pixels (160x100 grey). Used in Step 87 to tell the intro, scene changes (the 7-phase dissolve = six gaps of 2) and play apart. Usage: python3 re/tools/video_timeline.py file.avi (needs ffmpeg)"""
import subprocess, sys, collections
path=sys.argv[1]; w,h=160,100
p=subprocess.Popen(['ffmpeg','-v','error','-i',path,'-vf',f'scale={w}:{h}:flags=area,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE)
prev=None;i=0;ch=[];diff=[]
while True:
    b=p.stdout.read(w*h)
    if len(b)<w*h: break
    if prev is not None and b!=prev:
        ch.append(i); diff.append(sum(1 for x,y in zip(b,prev) if x!=y))
    prev=b;i+=1
fps=70.0856
for s in range(0,int(i/fps)+1,3):
    idx=[k for k,c in enumerate(ch) if s<=c/fps<s+3]
    gaps=[ch[k]-ch[k-1] for k in idx if k>0]
    c=collections.Counter(gaps).most_common(4)
    md=sorted(diff[k] for k in idx)[len(idx)//2] if idx else 0
    print(f'{s:4d}s n={len(idx):3d} gaps={c} median_changed_px={md}')
