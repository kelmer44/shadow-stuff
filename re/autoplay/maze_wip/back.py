import re, collections
traps, exits, room = {}, {}, None
script=None
for line in open('events/events_ch4.txt'):
    if line.startswith('########'): room=int(line.split('/')[-1]); traps[room]=[]; exits[room]={}; rect=None; script=None
    elif line.startswith('-- script'): script=int(line.split()[-1]); body=[]; start={}
    elif room is not None:
        for to,d,a,b in re.findall(r'to 4/(\d+) dir(\d) x=(\d+)\.\.(\d+)', line): exits[room][int(to)]=(int(d),int(a),int(b))
        m=re.search(r'if v1122 == 1 else', line)
        if script==0 and m: pend=True
        m=re.search(r'start_script (\d+)', line)
        if script==0 and m: traps.setdefault(('s',room),[]).append(int(m.group(1)))
        m=re.search(r'(?:if_player_in_rect) (\d+),(\d+)\.\.(\d+),(\d+)', line)
        if script and m: traps.setdefault(('r',room,script),[]).append(tuple(map(int,m.groups())))
# a collapse script is the one that ends in death with a single rect
def trapped(room,to):
    d,a,b=exits[room][to]
    for k,v in traps.items():
        if isinstance(k,tuple) and k[0]=='r' and k[1]==room and len(v)==1 and room!=37:
            x1,y1,x2,y2=v[0]; cx=(a+b)//2
            if d==1 and y1<=120+30 and y2<=150 and x1<=cx<=x2: return True
            if d==3 and y1>=160 and x1<=cx<=x2: return True
            if d==2 and x1>=250: return True
            if d==4 and x2<=80: return True
    return False
q=collections.deque([[36]]); seen={36}
while q:
    p=q.popleft()
    if p[-1]==4: print('safe way:',p[1:]); break
    for n in sorted(exits.get(p[-1],{})):
        if n not in seen and not trapped(p[-1],n): seen.add(n); q.append(p+[n])
else: print('no way; reached',sorted(seen))
for r in (1,26,14,16,25,18,35): print(r,'exits',{n:('trap' if trapped(r,n) else 'ok') for n in exits[r]})
