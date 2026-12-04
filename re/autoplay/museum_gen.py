Z={0:{10:'120 168 200 187'},
1:{11:'150 162 186 183',12:'196 162 246 189',13:'254 162 280 181',40:'290 162 314 181'},
2:{35:'4 162 48 183',19:'68 169 124 183',20:'130 171 176 185',28:'180 165 238 183'},
6:{30:'50 167 96 179',33:'100 167 134 179',34:'180 180 240 188'},
7:{23:'114 191 202 198'},
5:{25:'106 163 126 182',29:'130 166 152 182',38:'160 166 180 182',26:'194 171 232 189',27:'250 171 278 189'},
3:{22:'4 164 24 180',14:'40 164 62 180',16:'78 164 104 180',15:'116 164 164 180'},
4:{32:'96 166 132 182',21:'140 166 176 176',24:'184 166 222 183',37:'230 166 276 179',36:'280 166 314 183',39:'74 165 88 178'}}
CHAIN={30:[31],33:[18]}
print("# Museum: every room and exhibit, a picture of each (generated)\nroom 0/0\nidle")
here=0; done=set()
for r in [0,1,2,1,6,7,6,5,3,4,3,0]:
    if r!=here: print(f"exit 0/{r}\nroom 0/{r}\nidle"); here=r
    if r in done or r not in Z: continue
    done.add(r); print(f"ticks 40\nshot room{r}.bmp")
    for n,z in Z[r].items():
        x1,y1,x2,y2=map(int,z.split()); c=(x1+x2)//2; print(f"zone {c-3} {y1} {c+3} {y2}\nlook")
        for p in [n]+CHAIN.get(n,[]):
            print(f"room 0/{p}\nticks 4\nshot ex{p:02}.bmp\nticks 850\nbutton")
        print(f"room 0/{r}\nidle")
print("quit")
