"""Run with Python 3 and Pillow to rebuild the profile banner."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
from math import sin, cos, pi, hypot
import random
rng = random.Random(737)
W,H = 1200,384
sky = '#081227'
ink = '#fff1d9'
orange = '#ff905c'
base = Image.new('RGB',(W,H),sky)
draw = ImageDraw.Draw(base)
def font(n):
    for path in ['Menlo.ttc','DejaVuSansMono.ttf','consola.ttf']:
        try:
            return ImageFont.truetype(path,n)
        except OSError:
            pass
    raise RuntimeError('Install DejaVu Sans Mono')
small, label = font(12),font(18)
def put(d,x,y,s,c,f=small):
    d.text((x,y),s,c,font=f,anchor='mm')
# Five-column bitmap lettering, drawn one terminal cell at a time.
letters = dict(A=[14,17,17,31,17,17,17], N=[17,25,25,21,19,19,17],
 K=[17,18,20,24,20,18,17], I=[31,4,4,4,4,4,31], T=[31,4,4,4,4,4,4],
 R=[30,17,17,30,20,18,17], W=[17,17,17,21,21,21,10])
for i,ch in enumerate('ANKIT RAWAT'):
    for j,row in enumerate(letters.get(ch,[])):
        for k in range(5):
            if row & (16>>k):
                x,y=54+9*(6*i+k),66+j*9
                draw.rectangle((x,y,x+7,y+7),ink)
draw.text((54,149),'R A B O N G L A    /    S I K K I M',orange,font=label)
for y in range(18,236,9):
    for x in range(780,1030,6):
        r=hypot(x-903,y-128)
        if r<92:
            put(draw,x,y,'#' if y<118 else '=+:-'[min(3,(y-118)//24)],'#ffca86' if y<101 else orange)
        elif r<120 and rng.random()<.22:
            put(draw,x,y,'.','#a45459')
def terrain(peaks,palette):
    for (a,h),(b,z) in zip(peaks,peaks[1:]):
        for x in range(a,b,8):
            top=round((h+(z-h)*(x-a)/(b-a)+4*sin(x*.107)+rng.uniform(-4,4))/12)*12
            draw.line((x,top-6,x,H),sky,8)
            for y in range(top,H+8,12):
                depth=y-top
                level=min(3,int(depth/28+rng.random()*.9)+(z>h))
                glyph=rng.choice(['/|','/\\','x+','.:' ][level])
                if y==top: glyph='/' if h>z else chr(92)
                put(draw,x,y,glyph,palette[level])
terrain([(0,240),(120,204),(240,258),(432,208),(520,234),(672,145),(728,184),(816,110),(952,208),(1016,150),(1112,202),(1200,150)],
        ['#fff1d9','#91c9ef','#507cbb','#294776'])
terrain([(0,276),(176,300),(320,242),(488,306),(648,226),(744,271),(920,193),(1048,264),(1200,202)],
        ['#60bace','#398cae','#235a84','#16315a'])
terrain([(0,286),(144,264),(312,330),(488,360),(720,306),(840,341),(1064,270),(1200,303)],
        ['#639bac','#345e82','#193555','#101f39'])
for i in range(12):
    x,y=488,222+i*11
    put(draw,x,y,'|' if i<2 else '/'+' '*(2*(i//2)-1)+chr(92),ink)
    if i>1: put(draw,x,y,'X','#79afce')
for y in (239,274):
    put(draw,488,y,'--+--',ink)
# A wooded foreground and a single cabin on the near ridge.
forest = random.Random(51)
def pine(x, foot, height, color):
    for j in range(height):
        width = int((j+1)*.38)
        y = foot - (height-j)*9
        draw.rectangle((x-width*7-4,y-5,x+width*7+4,y+5),sky)
        put(draw,x,y,'/'*width+'^'+chr(92)*width,color)
    put(draw,x,foot,'|',color)

for x in list(range(0,325,18))+list(range(765,1215,18)):
    y=int(348+32*sin((x-145)*.009))
    pine(x,y,forest.randint(3,7),'#285773')
for x in list(range(0,310,27))+list(range(755,1230,27)):
    y=int(372+34*sin((x-145)*.009))
    pine(x,y,forest.randint(4,10),'#438697')
draw.polygon([(0,332),(175,363),(303,384),(0,384)],sky)
draw.polygon([(785,384),(998,333),(1200,326),(1200,384)],sky)
for x,h in [(18,12),(65,7),(126,10),(185,5),(242,4),(845,6),(903,8),(1139,10),(1184,13)]:
    pine(x,378,h,'#306279')
for i,line in enumerate(['     _______  ','    /  \\___|_','   /____\\____\\','   | [] | [] |','   |____|____|']):
    x,y=950,288+11*i
    draw.rectangle((x+line.index(line.strip()[0])*7,y-5,x+len(line.rstrip())*7+3,y+5),sky)
    for k,ch in enumerate(line):
        put(draw,x+4+7*k,y,ch,'#aad3dc')

# A real Morse transmission. One dot lasts three frames.
code = ['.-','-.','-.-','..','-']
signal = '000'.join('0'.join('1' if s=='.' else '111' for s in letter)
                     for letter in code) + '0000000'
count = len(signal)*3
stars=[(rng.randrange(12,W-12),rng.randrange(10,180),rng.random()) for _ in range(115)]
lights=[(rng.randrange(346,650),rng.randrange(324,360),rng.random()) for _ in range(55)]
frames=[]
for frame in range(count):
    im=base.copy()
    d=ImageDraw.Draw(im)
    t=frame/count
    for x,y,p in stars:
        if x<644 and y>43 or 775<x<1025 or (630<x<1100 and y>116): continue
        a=sin(2*pi*(2*t+p))
        put(d,x,y,'+' if a>.94 else '.',ink if a>.65 else '#5879a5')
    for x,y,p in lights:
        put(d,x,y,'.',orange if sin(2*pi*(t*3+p))>.2 else '#895758')
    for n in range(2):
        a=(t*3+n/2)%1
        for side in [-1,1]:
            for i in range(-3,4):
                angle=i*.21
                put(d,488+side*(14+52*a)*cos(angle),216+(14+52*a)*sin(angle),
                    '(' if side<0 else ')',['#ff9d62','#ce6962','#774453','#372741'][int(a*4)])
    if signal[frame//3]=='1':
        for r,c in [(8,'#702f36'),(5,orange),(2,ink)]:
            d.ellipse((488-r,213-r,488+r,213+r),fill=c)
    else:
        put(d,488,213,'*','#c05a48',label)
    for x in (992,1027):
        d.rectangle((x-2,318,x+2,323),fill='#ffcf82' if sin(6*pi*t+x)>.1 else orange)
    for j in range(8):
        age=(j/8+2*t)%1
        put(d,1031+33*age+4*sin(9*age+4*pi*t),282-49*age,
            '~' if age<.6 else '.', ['#96c1d0','#6495af','#43698b','#274162'][int(age*4)])
    for i in range(13):
        k=frame-i*.52
        if 0<k<19:
            put(d,782-8*k,6+4*k,'+' if i==0 else '/', [ink,'#ffac76','#b56966','#65415a','#342944'][i//3])
    if not frames:
        palette = im.quantize(192, dither=Image.Dither.NONE)
    frames.append(im.quantize(palette=palette, dither=Image.Dither.NONE))
frames[0].save(Path(__file__).with_name('ridge.gif'),save_all=True,append_images=frames[1:],duration=80,loop=0,optimize=True)
