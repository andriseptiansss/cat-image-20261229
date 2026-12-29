import os, zlib, struct, math, random
W=H=1024
px=bytearray(W*H*3)
def C(h): return tuple(int(h[i:i+2],16) for i in (0,2,4))
def setp(x,y,c):
    if 0<=x<W and 0<=y<H:
        i=(y*W+x)*3; px[i:i+3]=bytes(c)
def rect(x0,y0,x1,y1,c):
    for y in range(max(0,y0),min(H,y1)):
        row=y*W*3
        for x in range(max(0,x0),min(W,x1)):
            i=row+x*3; px[i:i+3]=bytes(c)
def ell(cx,cy,rx,ry,c):
    for y in range(int(cy-ry),int(cy+ry)+1):
        if not 0<=y<H: continue
        t=(y-cy)/ry
        if abs(t)>1: continue
        dx=rx*math.sqrt(1-t*t)
        rect(int(cx-dx),y,int(cx+dx)+1,y+1,c)
def circ(cx,cy,r,c): ell(cx,cy,r,r,c)
def poly(pts,c):
    ys=[p[1] for p in pts]
    for y in range(max(0,min(ys)),min(H,max(ys)+1)):
        xs=[]
        n=len(pts)
        for i in range(n):
            x0,y0=pts[i]; x1,y1=pts[(i+1)%n]
            if (y0<=y<y1) or (y1<=y<y0):
                xs.append(x0+(y-y0)*(x1-x0)/(y1-y0))
        xs.sort()
        for i in range(0,len(xs)-1,2):
            rect(int(xs[i]),y,int(xs[i+1])+1,y+1,c)
def line(x0,y0,x1,y1,w,c):
    d=max(abs(x1-x0),abs(y1-y0),1)
    for i in range(d+1):
        t=i/d; circ(int(x0+(x1-x0)*t),int(y0+(y1-y0)*t),w//2,c)
def rrect(x0,y0,x1,y1,r,c):
    rect(x0+r,y0,x1-r,y1,c); rect(x0,y0+r,x1,y1-r,c)
    for cx,cy in [(x0+r,y0+r),(x1-r,y0+r),(x0+r,y1-r),(x1-r,y1-r)]:
        circ(cx,cy,r,c)
def outline_ell(cx,cy,rx,ry,w,c):
    for a in range(0,720):
        t=a*math.pi/360
        circ(int(cx+rx*math.cos(t)),int(cy+ry*math.sin(t)),w//2,c)

# room
rect(0,0,W,700,C('f3e2c7'))          # wall
rect(0,700,W,H,C('b07a4a'))          # floor
for x in range(0,W,128): line(x,700,x-60,H,3,C('9a6538'))
line(0,700,W,700,6,C('8a5a33'))
# window + picture (lived-in, no text)
rrect(70,45,330,265,18,C('fff6e0')); rrect(88,63,312,247,12,C('bfe3ef'))
circ(255,120,34,C('ffd95e')); ell(150,205,72,24,C('ffffff')); ell(205,192,52,20,C('ffffff'))
line(200,63,200,247,8,C('fff6e0')); line(88,155,312,155,8,C('fff6e0'))
rrect(760,60,960,210,10,C('7a4a2b')); rrect(775,75,945,195,8,C('e8f0d8'))
ell(860,150,70,32,C('8fbf6f')); circ(815,110,22,C('f2a65a'))
# rug
ell(540,905,470,105,C('c94f4f')); ell(540,905,420,88,C('e07a5f')); ell(540,905,360,70,C('f2cc8f'))

# SOFA (right, big) teal
SOFA=C('1f7a7a'); DARK=C('155e5e'); LIGHT=C('2a9696')
# shadow
ell(660,835,360,42,C('8a5a33'))
# back
rrect(400,300,980,620,55,SOFA)
rrect(425,325,955,600,45,LIGHT)
# back cushions
rrect(440,340,665,560,38,C('238888')); rrect(680,340,940,560,38,C('238888'))
# cat-shaped dent pressed into right back cushion (shallow, fur-lined)
ell(810,478,86,58,C('1b6b6b')); circ(810,412,44,C('1b6b6b'))
poly([(776,384),(766,338),(804,366)],C('1b6b6b')); poly([(844,384),(854,338),(816,366)],C('1b6b6b'))
ell(810,490,60,38,C('175f5f')); circ(810,420,32,C('175f5f'))
outline_ell(810,478,86,58,5,C('2a9696'))
# arms
rrect(370,470,500,790,50,DARK); rrect(880,470,1000,790,50,DARK)
ell(435,490,62,34,LIGHT); ell(940,490,58,34,LIGHT)
# seat cushions
rrect(490,560,700,720,32,C('2a9696')); rrect(700,560,900,720,32,C('2a9696'))
# base + legs
rrect(400,700,980,800,28,DARK)
rect(440,795,475,845,C('5a3a22')); rect(900,795,935,845,C('5a3a22'))
# CLAW TEARS on left arm + seat: white stuffing slashes
for (x,y,ln,ang) in [(405,520,95,0.55),(405,552,100,0.55),(405,584,90,0.55),
                     (525,590,115,0.32),(525,624,120,0.32),(525,658,105,0.32),
                     (715,640,95,-0.42),(715,606,100,-0.42),(715,572,85,-0.42)]:
    x1=int(x+ln*math.cos(ang)); y1=int(y+ln*math.sin(ang))
    line(x,y,x1,y1,15,C('123f3f')); line(x,y+3,x1,y1+3,10,C('fff8e7'))
    for t in (0.3,0.65):
        circ(int(x+(x1-x)*t),int(y+(y1-y)*t)+6,11,C('ffffff'))
# stuffing spilling onto floor
for (x,y,r) in [(470,830,26),(520,855,20),(610,840,24),(700,860,18),(800,845,22),(880,865,16)]:
    circ(x,y,r,C('ffffff')); circ(x+r//2,y-8,r*2//3,C('fff3d6'))
# toppled cushion on floor in front of sofa
poly([(560,790),(760,760),(800,870),(600,905)],C('e9c46a'))
poly([(575,800),(745,775),(780,860),(610,890)],C('f4d58a'))
for (x,y) in [(640,820),(700,805),(670,850)]:
    line(x,y,x+55,y+22,13,C('fff8e7')); circ(x+25,y+8,12,C('ffffff'))
# orange fur tufts everywhere on sofa
random.seed(7)
for _ in range(55):
    x=random.randint(420,960); y=random.randint(350,720)
    line(x,y,x+random.randint(-20,20),y+random.randint(-5,5),4,C('f28c28'))
# dense fur inside the dent
for _ in range(35):
    x=random.randint(745,875); y=random.randint(390,520)
    line(x,y,x+random.randint(-18,18),y+random.randint(-4,4),4,C('f28c28'))
for _ in range(25):
    x=random.randint(380,980); y=random.randint(800,950)
    line(x,y,x+random.randint(-14,14),y+random.randint(-5,5),5,C('f28c28'))
# paw prints leading from sofa to cat
def paw(cx,cy,s,c):
    ell(cx,cy,s,s*3//4,c)
    for dx,dy in [(-s,-s),(0,-s*5//4),(s,-s)]:
        ell(cx+dx,cy+dy,s//2,s*2//3,c)
for (x,y) in [(500,900),(430,925),(365,905)]:
    paw(x,y,20,C('8a5a33'))

# CAT (left foreground, sitting, innocent)
OR=C('f28c28'); OR2=C('e07a1a'); CRM=C('fff1d6')
ell(215,925,150,32,C('9a6538'))            # shadow
# tail curled around, tip twitching up
for a in range(0,200):
    t=a*math.pi/180
    circ(int(215+150*math.cos(t+2.6)),int(880+55*math.sin(t+2.6)),24,OR)
for i,(x,y) in enumerate([(345,830),(360,790),(365,750)]):
    circ(x,y,24-i*3,OR)
circ(365,725,18,CRM)
# body sitting pear shape
ell(215,760,125,165,OR)
ell(215,800,82,115,CRM)                    # belly
# stripes on sides
for y in (680,730,780):
    line(105,y,150,y+18,10,OR2); line(325,y,280,y+18,10,OR2)
# front legs straight, paws neatly together (too neat)
rrect(160,800,205,925,20,OR); rrect(225,800,270,925,20,OR)
ell(182,928,34,20,CRM); ell(248,928,34,20,CRM)
line(182,915,182,938,4,C('c96a12')); line(248,915,248,938,4,C('c96a12'))
# a bit of white stuffing stuck on one paw (the giveaway)
circ(268,905,16,C('ffffff')); circ(282,892,11,C('ffffff')); circ(255,890,10,C('fff3d6'))
# head big
circ(215,545,128,OR)
# ears
poly([(118,470),(95,350),(200,425)],OR); poly([(312,470),(335,350),(230,425)],OR)
poly([(128,450),(115,380),(180,425)],C('f7a8b8')); poly([(302,450),(315,380),(250,425)],C('f7a8b8'))
# forehead stripes
for dx in (-38,0,38): line(215+dx,432,215+dx,468,9,OR2)
# muzzle
ell(215,600,72,48,CRM)
# HUGE innocent eyes looking up-left, away from sofa
for cx in (160,270):
    ell(cx,540,34,42,C('ffffff'))
    circ(cx-10,528,21,C('2b2b2b'))
    circ(cx-17,518,8,C('ffffff')); circ(cx-2,540,4,C('ffffff'))
    # raised innocent brows
    line(cx-30,482,cx+28,470,8,OR2)
# nose + tiny 'who, me?' mouth
poly([(200,585),(230,585),(215,602)],C('e56b8c'))
line(215,602,215,612,5,C('8a4a2b'))
for a in range(0,181,6):
    t=a*math.pi/180
    circ(int(198+17*math.cos(t)),int(612+12*math.sin(t)),3,C('8a4a2b'))
    circ(int(232+17*math.cos(t)),int(612+12*math.sin(t)),3,C('8a4a2b'))
# blush
ell(118,600,24,13,C('f7a8b8')); ell(312,600,24,13,C('f7a8b8'))
# whiskers
for dy in (-14,0,14):
    line(150,595+dy,55,580+dy*2,4,C('ffffff'))
    line(280,595+dy,375,580+dy*2,4,C('ffffff'))
# halo of innocence above head (visual gag, no text)
outline_ell(215,320,78,22,10,C('ffd95e'))
outline_ell(215,320,78,22,4,C('fff0a8'))

def chunk(t,data):
    return struct.pack('>I',len(data))+t+data+struct.pack('>I',zlib.crc32(t+data)&0xffffffff)
raw=b''.join(b'\x00'+bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
png=(b'\x89PNG\r\n\x1a\n'
     +chunk(b'IHDR',struct.pack('>IIBBBBB',W,H,8,2,0,0,0))
     +chunk(b'IDAT',zlib.compress(raw,9))
     +chunk(b'IEND',b''))
out='/output/entry.png' if os.path.isdir('/output') else 'entry.png'
os.makedirs(os.path.dirname(out) or '.',exist_ok=True)
open(out,'wb').write(png)
print(out,len(png))
