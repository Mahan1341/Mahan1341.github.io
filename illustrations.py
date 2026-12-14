"""Original editorial illustrations. The drawings are schematics, not model outputs."""
from pathlib import Path
from math import sin, cos, pi
from random import Random

DEST = Path(__file__).parent / 'docs' / 'art'
DEST.mkdir(parents=True, exist_ok=True)
ink='#183f37'
teal='#237565'
light='#8ab49a'
pale='#ced9ad'
paper='#fff9e8'
gold='#dda758'
red='#b74938'
sand='#f0e2c7'
moss='#708658'

def box(x,y,w,h,c,rounding=0,style=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rounding}" fill="{c}" {style}/>'

def circle(x,y,r,c,style=''):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {style}/>'

def path(d,c='none',s='none',width=1,extra=''):
    return f'<path d="{d}" fill="{c}" stroke="{s}" stroke-width="{width}" {extra}/>'

def stroke(d,c=ink,w=2):
    return path(d,s=c,width=w)

def text(x,y,value,size,c=ink,f='monospace'):
    return f'<text x="{x}" y="{y}" font-family="{f}" font-weight="bold" font-size="{size}" fill="{c}">{value}</text>'

def group(body,transform):
    return f'<g transform="{transform}">{body}</g>'

def ring(x,y,r,c=ink,w=2):
    return circle(x,y,r,'none',f'stroke="{c}" stroke-width="{w}"')

def marks(x,y,w,h,c=paper):
    return ''.join(stroke(f'M{X} {Y+v*16}v{-v*16}h{u*16}',c,2) for X,u in [(x,1),(x+w,-1)] for Y,v in [(y,1),(y+h,-1)])

def image(name,body,bg,grid=True):
    defs='<defs><pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#fff9e8" stroke-opacity=".27"/></pattern><pattern id="stripe" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(32)"><path d="M0 0V5" stroke="#fff9e8" stroke-opacity=".48" stroke-width="2"/></pattern><pattern id="dots" width="8" height="8" patternUnits="userSpaceOnUse"><circle cx="4" cy="4" r="1.5" fill="#143a33" opacity=".3"/></pattern></defs>'
    art='<svg xmlns="http://www.w3.org/2000/svg" width="480" height="250" viewBox="0 0 480 250" stroke-linecap="round" stroke-linejoin="round">'+defs+box(0,0,480,250,bg)
    if grid: art+=box(0,0,480,250,'url(#grid)')
    art+=body+'</svg>\n'
    (DEST/(name+'.svg')).write_text(art,encoding='utf-8',newline='\n')

rng=Random(72)
field=''
for j in range(10):
    y=-184+j*65
    x=-185+rng.randint(-48,0)
    while x<730:
        w=rng.choice([46,57,76,96,110])
        h=rng.choice([27,33,63])
        for yy,hh in [(y,h),(y+h+2,61-h)]:
            if hh<5:continue
            c=rng.choice([gold,'#c38f4c','#b2bd79',teal,'#3f8661',moss,'#9eac73','#e0bf79'])
            field+=box(x,yy,w,hh,c)
            pattern=rng.choice(['url(#stripe)','url(#dots)',None,None])
            if pattern:field+=box(x,yy,w,hh,pattern)
        x+=w+2
field=group(field,'rotate(-24 230 130)')
river="M305 -40C302 29 136 5 171 78S376 107 326 171 122 174 157 299"
field+=stroke(river,ink,65)+stroke(river,'#77a985',51)+stroke(river,paper,34)+stroke(river,'#165949',31)
field+=stroke("M309 -50C313 29 149 5 182 74S389 107 337 177 129 174 167 296",'#568c78',1.8)
field+=path('M0 151L89 121 130 126 237 95 284 92 485 5',s=paper,width=3)
field+=path('M246 242L410 167 393 125 481 85',s=paper,width=2)
field+=path('M30 0V250M450 0V250M0 27H480M0 223H480',s=paper,width=1,extra='opacity=".45"')
field+=marks(76,45,328,160)+stroke("M228 125h24M240 113v24",paper)+box(28,192,99,29,ink)+text(39,212,'6 BANDS',17,paper)
image('segmentation',field,sand,False)

def sheet(title='RAGTruth'):
    b=box(0,0,201,181,paper,3)+text(18,33,title,22,ink,'Georgia,serif')+stroke('M18 45h164',ink,1)
    for i,w in enumerate([146,164,103,156,132,161,78]):
        if i==2:b+=box(32,85,81,12,'#efaa82')
        b+=box(19,58+i*15,w,3,ink,1)
    return b

a=group(box(0,0,194,183,'#ca9763',2),'translate(147 38) rotate(9 100 90)')
a+=group(sheet(),'translate(122 33) rotate(-5 100 90)')
a+=group(box(0,0,138,55,red,2)+text(12,34,'[ 12 : 27 ]',17,paper),'translate(270 106) rotate(6 70 28)')
a+=stroke('M187 130l-57 43H64',red)+circle(187,130,4,red)+circle(64,173,4,red)+marks(61,24,354,202,ink)
image('groundcheck',a,'#d7cba9')

a=''
for i in range(3):a+=ring(235,123,128+i*20,'#598876',1)
slip=box(0,0,154,222,paper)+text(17,29,"RETAIL",23)+text(108,26,"30D",13)
slip+=path('M14 41h126M14 123h126M14 162h126',s=ink,extra='stroke-dasharray="4 4"')
for i in range(4):slip+=box(16,54+i*16,[43,66,50,73][i],4,ink)+box(109,54+i*16,27,4,ink)
for i in range(10):slip+=box(16+i*12.5,136,9,13,teal if i!=8 else red)
for i in range(37):slip+=box(16+i*3.35,176,rng.choice([1,1.8,2.4]),26,ink)
a+=group(slip,'translate(164 14) rotate(-9 77 110)')
a+=group(box(0,0,102,45,paper,3,f'stroke="{red}" stroke-width="3"')+text(10,32,'9/10',31,red),'translate(269 135) rotate(12 51 24)')
image('retail',a,ink)

a=group(sheet('P49'),'translate(108 37) rotate(-8 101 90)')+group(sheet('P50'),'translate(184 33) rotate(6 101 90)')
a+=stroke('M280 149l60 60',ink,20)+stroke('M296 165l44 44',gold,12)
a+=circle(244,111,59,paper)+ring(244,111,62,ink,7)
a+=box(198,107,93,15,'#edc16f')
for i in range(5):a+=box([218,205,202,204,217][i],79+i*17,[52,77,85,76,41][i],4,ink)
image('sciaudit',a,'#b97456')

a=circle(240,360,281,'#92b69b')+circle(240,360,261,'#347968')
for i in range(1,6):a+=ring(240,360,258+i*20,paper,.7)
a+=path('M32 250Q110 111 226 142T488 211V270H0Z',s=paper,width=2)
sat=''
for x in [0,188]:
    sat+=box(x,26,93,56,paper,2)
    for i in range(4):
        for j in range(3):sat+=box(x+3+i*22,29+j*17,20,15,teal if i%2 else ink)
sat=stroke("M75 54h133",gold,10)+sat+box(105,12,71,81,gold,5)+box(112,19,57,66,'url(#stripe)',3)
sat+=box(119,-2,43,14,paper,3)+box(129,-12,23,11,ink)
sat+=path('M108 94Q141 139 174 94Z',paper)+stroke('M141 110v17',paper,3)+circle(141,128,5,paper)
a+=group(sat,'translate(94 47) rotate(-20 140 55)')
a+=circle(71,68,3,paper)+circle(375,52,4,gold)+circle(412,107,2,paper)
image('geo-satellites',a,'#163d39',False)

a=marks(64,30,352,190,ink)
for side in [-1,1]:
    for j in range(86):
        x=rng.gauss(0,46)
        y=rng.gauss(0,32)
        px=240+side*80+x
        py=123+side*23+y-.18*x
        if not (45<px<435 and 24<py<223) or (px-240+0.6*(py-125))*side<21:continue
        if side==-1:a+=circle(round(px,1),round(py,1),rng.choice([3.2,4.2,5.3]),teal)
        else:a+=path('M-3 -3l6 6M-3 3l6 -6',s=red,width=2.8,extra=f'transform="translate({px:.1f} {py:.1f})"')
for dx in [-24,0,24]:
    a+=path('M306 8C311 114 163 129 172 252',s=ink,width=1 if dx else 2.5,extra=f'transform="translate({dx} 0)"'+(' stroke-dasharray="4 5"' if dx else ''))
image('hidden-pairs',a,'#e7d9bb')

a=box(64,48,314,79,paper,3)+box(102,128,314,78,ink,3)
a+=text(85,101,'Ә ө ң җ ү һ',44,ink,'Georgia,serif')+text(120,180,'Ә ө ң җ ү һ',44,paper,'Georgia,serif')
a+=stroke("M128 91l106 -10M131 85l105 8",red,4)+path("M261 92Q300 18 347 42",s=red,width=3)
a+=stroke("M339 27l11 16-21 1",red,3)+box(122,190,130,3,gold)
image('tatar',a,'#b9c9ae')

board=box(-9,-9,235,172,paper)
for i in range(7):
    for j in range(5):
        if (i+j)%2==0:board+=box(i*31,j*31,31,31,ink)
a=group(board,'translate(112 52) skewX(-14) rotate(-7 105 74)')
a+=stroke('M327 36v176M305 36h45M305 212h45',paper)
a+=group(box(0,0,245,39,gold,3)+''.join(stroke(f'M{6+i*5} 0v{17 if i%5==0 else 8}',ink,1.4) for i in range(47))+text(184,32,'67 mm',15),'translate(205 142) rotate(-17 123 20)')
image('camera',a,'#4e826f')

a=marks(96,26,288,198)+ring(240,125,94,'#9dbdad',1)
face='M197 110Q187 60 240 59Q290 60 283 110Q300 105 283 135Q269 175 240 177Q211 175 197 135Q182 105 197 110'
a+=stroke(face,paper,3)+stroke("M213 107h10M257 107h10M239 111l-4 18h10M226 145q14 6 28 0",paper,3)
a+=path('M196 110L218 107 240 128 262 107 283 110M218 107L228 146 253 146 262 107M228 146L240 128 253 146',s=gold,width=1)
for x,y in [(218,107),(262,107),(240,128),(228,146),(253,146)]:a+=circle(x,y,4,gold)
a+=stroke("M166 203Q183 172 204 173M314 203Q297 172 276 173",paper,3)
image('intercom',a,ink)

a=path("M137 75L235 31 345 74 245 119Z",paper)+path("M137 75L245 119V223L137 177Z",gold)+path("M245 119L345 74V177L245 223Z","#aa542f")
a+=path("M176 57L281 102V140L305 129V91L200 46Z",ink)
a+=stroke("M137 75L235 31 345 74V177L245 223 137 177ZM245 223V119L137 75M245 119L345 74",ink,3)
a+=group(box(0,0,58,35,paper)+''.join(box(5+i*3,5,rng.choice([1,2]),25,ink) for i in range(16)),'translate(153 109) skewY(23)')
a+=stroke("M53 120H113M69 139H112M85 157H113",ink,3)
image('ozon',a,'#c5d0b1')
