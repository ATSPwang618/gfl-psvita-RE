"""Regenerate the built-in reader control atlas (Pillow, no game-data inputs)."""
from math import sin, cos, pi
from pathlib import Path
import random

from PIL import Image, ImageDraw

S = 4
atlas = Image.new('RGBA', (1024*S, 352*S))
draw = ImageDraw.Draw(atlas)
rng = random.Random(2401)
ox = oy = 0


def origin(x, y):
    global ox, oy
    ox, oy = x, y


def pt(x, y):
    return round((x+ox)*S), round((y+oy)*S)


def line(points, color, width=1.8):
    draw.line([pt(*p) for p in points], color, width=round(width*S), joint='curve')


def polygon(points, color):
    draw.polygon([pt(*p) for p in points], color)


def box(x, y, w, h, color):
    a, b = pt(x+w, y+h)
    draw.rectangle([pt(x,y), (a-1,b-1)], color)


def disk(x,y,r,color):
    draw.ellipse([pt(x-r,y-r),pt(x+r,y+r)],color)


def arc(x,y,r,start,end,color,width=1.8):
    line([(x+r*cos(t*pi/180), y+r*sin(t*pi/180)) for t in range(start,end+1,3)],color,width)


def cut(w, h, corner, fill, stroke):
    points = [(0,0),(w-1,0),(w-1,h-corner),(w-corner,h-1),(0,h-1),(0,0)]
    polygon(points,fill)
    line(points,stroke,1)


white, gold, ink = '#ffffff', '#ffbe48', '#171d24'
for selected in (False, True):
    origin(0,48*selected)
    cut(528,46,9,'#f5b647' if selected else '#1e2934','#ffd785' if selected else '#354452')
    box(0,0,4,46,'#ffe4a8' if selected else '#425161')
    box(51,12,1,22,'#c08d37' if selected else '#3c4b58')
    if selected:
        for x in range(174,250,9):
            polygon([(x,45),(x+25,1),(x+29,1),(x+4,45)],'#f0af40')
    for right in (False,True):
        origin((2*selected+right)*48,100)
        cut(44,36,6,'#272b2e' if selected else '#303e4b','#484131' if selected else '#52616e')
        d=1 if right else -1
        line([(22-3*d,11),(22+4*d,18),(22-3*d,25)],gold if selected else '#e3ebf2',2.5)

# Action buttons, switches, and the header's adjustment glyph.
origin(0,144)
cut(200,48,12,gold,'#ffe196')
box(54,12,1,24,'#ce9532')
origin(208,144)
cut(212,46,10,'#202a34','#5b6a78')
box(51,12,1,22,'#4a5867')
for on in (False,True):
    origin(195+on*72,100)
    draw.rounded_rectangle([pt(0,3),pt(63,32)],radius=15*S,fill='#242d37',outline='#5c6b76',width=S)
    if on:
        draw.rounded_rectangle([pt(2,5),pt(61,30)],radius=13*S,fill='#b6781d')
    disk(48 if on else 15,17.5,10.5,'#ffda7a' if on else '#9eabb7')
    if on: line([(11,18),(15,22),(22,14)],white,2)
    else: line([(41,18),(51,18)],'#9eabb7',2)

# White glyph masks, tinted at draw time. 32px cells.
for i in range(8):
    origin(32*i,200)
    if i==0:
        line([(5,25),(12,7),(14,7),(21,25)],white,2.2);box(8,18,10,2,white)
        line([(20,11),(29,11)],white);line([(24.5,11),(24.5,22)],white)
    elif i==1:
        for x,y,w in [(5,8,21),(5,15,13),(5,22,10)]: box(x,y,w,2,white)
        polygon([(21,14),(29,19.5),(21,25)],white)
    elif i==2:
        arc(16,16,11,-62,235,white,2);line([(8,6),(8,11),(13,11)],white,2)
        polygon([(13,11),(21,16),(13,21)],white)
    elif i==3:
        line([(12,22),(12,9),(25,6),(25,20)],white,2.3);line([(12,13),(25,10)],white,2)
        disk(9,23,3.8,white);disk(22,21,3.8,white)
    elif i==4:
        for x,h in [(5,6),(10,16),(15,24),(20,12),(25,18)]:box(x,16-h/2,2.5,h,white)
    elif i==5:
        arc(16,16,11,0,360,white,2)
        polygon([(16+10*cos(a*pi/180),16+10*sin(a*pi/180)) for a in range(90,271,3)],white)
    elif i==6:
        for x,y,w in [(4,9,11),(2,15,9),(6,21,8)]:box(x,y,w,2,white)
        line([(18,8),(26,16),(18,24)],white,2.3);line([(13,12),(17,16),(13,20)],white,2)
    elif i==7:
        for y,x in [(7,11),(16,21),(25,13)]:
            box(3,y-1,26,2,white);disk(x,y,3.8,white);disk(x,y,1.7,'#111820')

# Original radio-post illustration for the dialogue preview. Keep all type live.
origin(544,0)
w,h=332,346
box(0,0,w,h,'#18222c')
for y in range(154):
    a = min(1, y/119)
    color = tuple(round(lo+(hi-lo)*a) for lo,hi in zip((35,55,75),(246,171,99)))
    box(1,y+1,330,1,color)
disk(213,85,34,'#ffdc95');disk(213,85,30,'#ffe6ab')
for _ in range(26):
    x=rng.randrange(1,312);y=rng.randrange(45,114);length=min(330-x,rng.randint(12,78))
    polygon([(x,y),(x+length*.4,y-1.6),(x+length,y),(x+length*.32,y+1)],'#efb982' if y>78 else '#bd9481')
for y,amp,seed,tone in [(103,18,3,'#766575'),(119,16,7,'#515269'),(138,24,1,'#303e50'),(152,11,4,'#192530')]:
    ridge=[]
    for x in range(1,332,2):
        dy = amp*(.67*sin(x/39+seed)+.24*sin(x/14)+.09*cos(x/6))
        ridge.append((x,y+dy+rng.uniform(-2,2)))
    polygon(ridge+[(330,179),(1,179)],tone)
for x in list(range(2,83,3))+list(range(255,331,3)):
    y=154-abs(170-x)*.13+rng.uniform(-6,6);size=rng.uniform(8,24)
    for j in (0,1,2):
        px=min(330,max(2,x)); py=y+j*size*.24
        polygon([(px,py-size*.52),(max(1,px-size*.14),py),(min(330,px+size*.14),py)],'#182430')
# Antenna, truss and guy wires.
steel='#182432'
for x in (43,173): line([(106,61),(x,149)],steel,.8)
for j in range(7):
    y=60+12*j; dx=2+j*1.65
    line([(106-dx,y),(106+dx,y),(106-dx-1.65,y+12)],steel,1.3)
    line([(106-dx,y),(106+dx+1.65,y+12)],steel,1.1)
line([(92,147),(106,49),(120,147)],steel,2.4);box(105,28,2,32,steel)
for y,length in [(52,16),(72,23),(95,29)]:
    box(106-length/2,y,length,2,steel);box(106-length/2,y-5,1.8,7,steel);box(105+length/2,y-5,1.8,7,steel)
disk(106,28,2,'#ffd27f');box(69,136,21,18,steel);box(75,131,10,7,steel)
for x in (72,77,82): box(x,139,2.4,2,'#edb16c')
# Viewfinder and dialogue rail.
for x,d in [(13,1),(318,-1)]:
    line([(x+11*d,12),(x,12),(x,22)],'#c4ced2',1.2)
    line([(x+11*d,139),(x,139),(x,129)],'#c4ced2',1.2)
box(1,155,330,190,'#151e27');box(1,155,330,1,'#54616a')
polygon([(1,155),(143,155),(154,166),(1,166)],gold)
box(1,155,142,4,gold);box(1,159,153,8,'#151e27')
for x in (283,290,297):
    line([(x,316),(x+5,321),(x,326)],gold,2)
line([(0,0),(331,0),(331,333),(319,345),(0,345),(0,0)],'#556370',1.5)
polygon([(332,335),(321,346),(332,346)],'#10171f')
# Export one small RGBA atlas; no rasterizer or font dependency on device.
path=Path(__file__).resolve().parents[2]/'runtime/ui/reader-controls.png'
atlas.resize((1024,352),Image.Resampling.LANCZOS).save(path,optimize=True)
