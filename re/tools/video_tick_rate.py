#!/usr/bin/env python3
"""How often does the picture of a DOSBox / DOSBox-X video capture (.avi, zmbv, one video frame per VGA retrace, 70.086 Hz in mode 13h) change?
A game that redraws once per game tick makes the picture stay the same for a whole number of video frames; the most common run length is
then the tick period in retraces. Needs ffmpeg. Usage:  python3 -I re/tools/video_tick_rate.py <capture.avi> [window seconds]   (output also to stdout only)
"""
import subprocess, sys
from collections import Counter

def main():
    path = sys.argv[1]; win = float(sys.argv[2]) if len(sys.argv) > 2 else 3.0
    info = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate,width,height,nb_frames', '-of', 'default=nw=1:nk=1', path]).decode().split()
    w, h, fr, nb = int(info[0]), int(info[1]), info[2], int(info[3])
    num, den = fr.split('/'); fps = int(num) / int(den)
    out = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', path, '-map', '0:v', '-f', 'framemd5', '-']).decode()
    h_ = [l.split(',')[-1].strip() for l in out.splitlines() if l and not l.startswith('#')]
    runs = []; cur = 1
    for a, b in zip(h_, h_[1:]):
        if a == b: cur += 1
        else: runs.append(cur); cur = 1
    runs.append(cur)
    print(f'{path}: {w}x{h}, {len(h_)} video frames at {fps:.3f} per second = {len(h_) / fps:.1f} s; picture changes {len(runs) - 1} times = {(len(runs) - 1) / (len(h_) / fps):.1f} per second on average')
    print('run lengths in video frames (how long the picture stays the same), most common first:', Counter(runs).most_common(8))
    top = Counter(runs).most_common(1)[0][0]
    print(f'most common run = {top} frames = {top / fps * 1000:.1f} ms = {fps / top:.1f} picture changes per second')
    step = int(fps * win)
    for s in range(0, len(h_), step):
        seg = h_[s:s + step]; ch = sum(1 for a, b in zip(seg, seg[1:]) if a != b)
        print(f'  {s / fps:5.1f}-{(s + len(seg)) / fps:5.1f} s: {ch / (len(seg) / fps):5.1f} picture changes per second')

if __name__ == '__main__':
    main()
