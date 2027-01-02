import json,math,random
from math import sin,cos,pi,radians
from pathlib import Path
from functools import lru_cache

import skia as sk,numpy as np
from PIL import Image
track,cues=json.loads(Path('tempo.json').read_text(encoding='utf8'))
K='302031';W='fff9e9';Y='ffcc38';B='244456';red='ed4047'
def sat(x):return max(0,min(1,x))
def e(x):
 x=sat(x);return x*x*(3-2*x)
def ease(a,b):return e((t-a)/(b-a))
def bump(a,d):return sin(pi*sat((t-a)/d))
def col(f):return int(('ff' if len(f)==6 else '')+f,16)
@lru_cache(256)
def pen(f,w=0):
 p=sk.Paint(AntiAlias=True)
 if type(f)==tuple:
  a,b,y,h=f;p.setShader(sk.GradientShader.MakeLinear([(0,y),(0,h)],[col(a),col(b)]))
 else:p.setColor(col(f))
 if w:p.setStyle(sk.Paint.kStroke_Style);p.setStrokeWidth(w);p.setStrokeCap(sk.Paint.kRound_Cap);p.setStrokeJoin(sk.Paint.kRound_Join)
 return p
def draw(fn,f,w,o):
 if f:fn(pen(f))
 if w:fn(pen(o,w))
def R(x,y,a,b,f,r=0,w=0,o=K):
 q=sk.Rect.MakeXYWH(x,y,a,b);draw(lambda p:c.drawRoundRect(q,r,r,p),f,w,o)
def E(x,y,a,b,f,w=0,o=K):
 q=sk.Rect.MakeXYWH(x-a,y-b,a*2,b*2);draw(lambda p:c.drawOval(q,p),f,w,o)
def L(x,y,X,Z,f=K,w=4):c.drawLine(x,y,X,Z,pen(f,w))
def path(q):
 p=sk.Path();p.moveTo(*q[:2])
 for h in q[2:]:
  if len(h)==2:p.lineTo(*h)
  elif len(h)==4:p.quadTo(*h)
  else:p.cubicTo(*h)
 return p
def P(f,*q,w=4,o=K):
 p=path(q)
 if f:p.close()
 draw(lambda z:c.drawPath(p,z),f,w,o)
def Q(*q,f=K,w=4):P(None,*q,w=w,o=f)
def push(x=0,y=0,s=1,r=0,sy=None):
 c.save();c.translate(x,y);c.rotate(r);c.scale(s,s if sy==None else sy)
def pop():c.restore()
@lru_cache(256)
def font(n):return sk.Font(sk.Typeface.MakeFromFile('C:/Windows/Fonts/seguisb.ttf' if n<20 else 'C:/Windows/Fonts/seguibl.ttf'),n)
def T(txt,x,y,n,f=W,w=0):
 h=font(n);x-=h.measureText(txt)/2
 if w:c.drawString(txt,x,y,h,pen(K,w))
 c.drawString(txt,x,y,h,pen(f))
def flower(x,y,s,f):
 for i in range(5):E(x+s*cos(i*1.257),y+s*sin(i*1.257),s*.76,s*.76,f)
 E(x,y,s*.6,s*.6,Y)
def marks(x,y,s=1,r=0):
 push(x,y,s,r)
 for i in [-1,0,1]:
  push(0,0,1,i*28);P(Y,0,-12,(-7,-44),(7,-44),w=2.3);pop()
 pop()
def speaking(k):
 for start,g,env,off in track:
  j=int((t-start)*60)
  if g==k and not off and 0<=j<len(env) and start<=t:
   v=env[j];letter='a'
   for a,words in cues:
    if a==k:
     for word,b,d in words:
      if b<=t<=d:
       letters=word.lower().strip('!?,.');letter=letters[min(len(letters)-1,int(len(letters)*(t-b)/max(.01,d-b)))]
       if t-b<.055 and letters[0] in 'bmp':return 0,'m'
   return v if v>.13 else 0,letter
 return 0,''
def mouth(k,mood):
 a,l=speaking(k)
 if mood=='yell':a=max(a,.95)
 if not a:
  if mood=='gasp':E(0,1,7,10,'591f33',3)
  elif mood in ('fear','shock'):Q(-20,3,(-11,-6,-3,2),(4,8,12,-3),(15,-5,21,0),w=3.4)
  elif mood in ('mad','worry'):Q(-17,4,(1,-7,17,2),w=3.8)
  elif mood=='smirk':Q(-22,-4,(-13,16,15,0));Q(-26,-2,(-25,-7,-19,-8),w=2)
  else:Q(-16,-2,(0,13,18,-3),w=3.4)
  return
 rounded=l in 'ouôóõú';wide=l in 'eiéíê';anger=mood in ('fear','worry','mad')
 if l in 'fv':R(-13,-2,26,8,W,4,3);return
 b=(12 if rounded else 23 if wide else 19)+a*6;h=5+a*(12 if wide else 21)
 if mood=='yell':b=32;h=36
 z=5 if anger else -4
 p=path([-b,z,(-b,-10,b,-10,b,z),(b*.85,h*1.5,-b*.78,h*1.55,-b,z)]);p.close()
 c.drawPath(p,pen('522036'));c.save();c.clipPath(p,True)
 if not rounded:R(-b-1,-12,b*2+2,13,white,6)
 E(-3,h*1.08,b*.72,h*.45,'fc6474');c.restore();c.drawPath(p,pen(K,3))
white='fffdf0'
skins={'C':('ffbd78','e78a52'),'V':('d98955','af523e'),'M':('ffad7a','dd674b')}
def face(k,mood,gx=1,gy=0,tilt=0):
 kid=k=='C';v=k=='V';f,shadow=skins[k];mad=mood in ('mad','yell');shock=mood in ('fear','shock','yell','gasp')
 push(0,0,1,tilt)
 if v:
  E(-60,-80,60,54,'93869a',5);E(-66,-90,47,39,'e8dce2')
  E(-5,-30,107,94,'858099',5)
 if k=='M':
  for i in range(10):
   X=-12+cos(i*.64)*83;Z=sin(i*.64)*83-12
   E(X,Z,48,55,'863145',4);E(X+7,Z-8,38,38,'bf4744')
 # jaw and cheek
 P((f,shadow,36,93),-85,-25,(-83,-115,64,-116,86,-40),(97,-11,83,11,90,23),(105,69,55,85,18,83),(-30,86,-84,66,-85,-25),w=5)
 E(-77,22,22,23,f,4);E(-70,19,16,18,f);Q(-88,25,(-84,12,-74,21),(-81,22,-78,29),w=3,f=shadow)
 if not kid:E(-81,45,11,16,None,7);E(-81,45,11,16,None,4,Y)
 if kid:
  P(('563143','2b2132',-130,-36),-78,9,(-91,-17),(-111,-30),(-92,-32),(-129,-73),(-78,-64),(-106,-119),(-51,-94),(-46,-142),(-12,-115),(53,-146),(40,-115),(115,-114),(87,-88),(124,-73),(84,-42),(51,-60),(16,-44),(24,-64),(-23,-44),(-20,-61),(-60,-32),(-68,4),w=5)
  P('9c5042',-84,-89,(-47,-78),(-39,-117),(-17,-98),(27,-120),(15,-102),(72,-105),(20,-88),(-12,-88),(-44,-70),w=0)
  Q(-96,-114,(-52,-92),f='ffbf66',w=3)
 elif v:
  P(('fff5df','b1a3b1',-98,-10),-83,6,(-117,-45,-97,-93,-61,-92),(-21,-127,38,-113,58,-90),(89,-90,110,-58,86,-26),(53,-27,33,-59,19,-67),(3,-42,-17,-33,-51,-37),(-53,-13,-66,-3,-83,6),w=4)
  Q(-55,-44,(-12,-49,0,-76),f='b9acba',w=4)
  for x,y,r,hue in [(-74,-74,-40,'fa6681'),(-29,-98,-12,'45cbcd'),(24,-99,11,'ffbd3a'),(72,-78,35,'f46c89')]:
   push(x,y,1,r);R(-20,-14,41,30,hue,7,3);E(16,1,7,14,'ffe8bd',3);E(17,1,3,7,shadow);L(-13,-8,6,-8,white,3);pop()
 else:
  P('973349',-84,9,(-132,-106,-1,-151,73,-80),(116,-59,87,-25,78,-35),(53,-46,37,-53,19,-77),(-24,-34,-55,-49,-74,8))
  Q(-80,-33,(-39,-93,23,-91),f='fa7757',w=9)
  flower(-75,-68,17,'fff0c3')
 closed=(t+.381*ord(k))%3.51<.102 or mood in ['joy','sigh']
 for d in [-1,1]:
  x=14+d*34;y=3
  E(x,32,19,6,'df654d' if v else 'f18360')
  if kid:
   for j in range(3):E(x-8+j*7,31+j%2*4,1.6,1.6,'9c503d')
  if closed:Q(x-18,5,(x,-16 if mood=='joy' else 21,x+18,4),w=5)
  else:
   ry=29 if shock else 22 if mood!='smirk' else 17
   E(x,y,25,ry,white,3)
   u=x+gx*(10 if shock else 8);z=y+gy*8
   scale=.62 if shock else 1
   E(u,z,12*scale,15*scale,'734137',2);E(u,z-2,9*scale,12*scale,K)
   E(u+3,z-6,3.7,4,white);E(u-4,z+5,1.7,1.7,white)
   if not kid:Q(x+20*d,-10,(x+28*d,-12,x+29*d,-17),w=3)
  if v:
   R(x-32,-25,64,56,None,22,8,K);R(x-32,-25,64,56,None,22,5,'ec2942')
   Q(x-23,-13,(x-20,-19,x-12,-19),f='fff5d3',w=2.8)
  a=-34-(10 if shock else 0)+(6 if mood=='smirk' and d==1 else 0)
  b=12 if mad else -8 if shock or mood=='worry' else (5 if d==1 else -4)
  Q(x-d*16,a+b,(x,a-5,x+d*15,a-b*.32),w=5 if kid else 4)
 if v:L(-64,-11,-51,-6,'bc243d',5);L(11,-5,17,-5,'c32942',5)
 Q(15,12,(15,16,25,19),(29,24,17,25),f='8a4236',w=2.6)
 push(17,40 if mood!='yell' else 36);mouth(k,mood);pop()
 if mood=='fear':
  push(-60,1+38*((t*1.6)%1),.72);P('95ecff',0,-18,(-23,14,21,14,0,-18),w=2);pop()
 pop()
def body(k,x,y,s,dir=1,mood='',gx=1,gy=0,tilt=0,lean=0):
 push(x,y,s);c.scale(dir,1);push(0,0,1,lean)
 f,d=skins[k];h={'C':'ed4142','V':'198882','M':'964782'}[k]
 P((h,'aa243f' if k=='C' else '255066' if k=='V' else '672962',115,239),-38,65,(-74,78,-62,127,-58,164),(-64,216),(64,216),(58,141),(70,80,42,65),w=5)
 E(0,78,34,21,K);E(0,76,30,18,d)
 if k=='C':
  Q(-33,78,(-2,116,36,80),f='ffab44',w=6)
  P(Y,3,112,(28,112),(6,144),(22,144),(-17,189),(-6,155),(-24,155),w=3)
 elif k=='V':
  P('ffdfa1',-44,76,(-30,78),(-25,115),(26,115),(31,78),(44,75),(41,117),(65,201),(-65,201),(-41,115),w=3)
  for i in range(3):
   for j in [-1,0,1]:flower((27+i*6)*j,131+i*27,6,'fc6663' if (i+j)%2 else '138c8b')
 else:
  for i in range(9):E(35*cos(i*.39),86+32*sin(i*.39),5,5,white,1)
 face(k,mood,gx,gy,tilt)
 pop();pop()
def arm(k,x,y,a,b,u,v,w=26):
 f,d=skins[k];h={'C':'e83b40','V':'188d85','M':'a7407d'}[k]
 for z,g in [(K,w+7),(f,w)]:
  L(x,y,a,b,z,g);L(a,b,u,v,z,g)
 for z,g in [(K,w+16),(h,w+9)]:
  L(x,y,x+(a-x)*.44,y+(b-y)*.44,z,g)
def hand(k,x,y,s=1,r=0,point=False):
 push(x,y,s,r);f,d=skins[k]
 if point:
  P(f,-13,14,(-23,2,-12,-11),(-4,-14),(35,-19),(45,-17,42,-8),(15,-2),(20,10,8,18),(-7,17),w=3)
 else:
  P(f,-16,12,(-22,-18,-10,-19),(-2,-24,6,-18),(17,-19,19,-9),(25,-1,17,10),(9,19,-10,20,-16,12),w=3)
  Q(-6,-17,(-2,-17,-2,-8),f=d,w=2);Q(6,-17,(10,-17,10,-9),f=d,w=2)
 Q(-16,3,(-11,-9,-1,-4),(-1,1,-8,4),w=2.6);pop()


def cloud(x,y,s):
 push(x,y,s);P('fff4d8',-170,12,(-160,-14,-118,-8),(-85,-70,-45,-28),(-19,-117,72,-83,66,-27),(88,-47,126,-35,133,-10),(176,-8,180,12),w=0);pop()
def tree(x,y,s):
 push(x,y,s)
 Q(-8,192,(-26,70,9,0),f='935350',w=29)
 for j in range(20):
  X=sin(j*4)*103;Z=cos(j*.93)*64
  E(X,Z,59,52,['328573','51a369','78b962','b7d864'][j//5])
  if j%2:E(X,Z,9,13,'ffb431')
 pop()
def house(x,y,s,h):
 push(x,y,s);R(-125,0,250,205,h)
 R(54,-56,57,66,'806777');R(47,-62,70,10,'684862',3)
 P('cf5c45',-148,9,(-90,-39),(88,-39),(148,9),w=3,o='873e45')
 for j in range(14):L(-90+j*13.7,-36,-141+j*21.5,7,'f88853',6)
 R(-122,11,244,17,'32902d46')
 for X in (-90,14):
  R(X,47,71,102,'fff2c6');R(X+7,54,57,85,'417187');L(X+36,55,X+36,139,'fff2c6',5);R(X-6,136,84,10,'fff0cc')
 pop()
def kitchen():
 R(-400,-300,1900,1200,('ffc67e','fff4ce',0,390))
 for j in range(6):
  for i in range(-4,19):
   x=i*78;y=128+j*78;R(x,y,76,76,'f5ebcb',3)
   if (i+j)%2==0:
    for s in range(4):
     push(x+38,y+38,1,s*90);P('bcd9c5',0,0,(31,0,33,33),(0,33,0,0),w=0);pop()
    E(x+38,y+38,6,6,'e9b572')
 # open window
 R(528,-56,379,350,'a76945',8,4,'814736');R(536,-52,363,333,('6bd9ed','fff3bf',0,277))
 cloud(698,112,.87);house(670,215,.68,'ffa779');tree(851,222,.49)
 for x in (541,883):R(x,-20,13,296,W)
 R(526,271,382,23,'fff4c4',5,3,'9b5542')
 for x,d in [(536,1),(899,-1)]:
  push(x,-10,d,0,1)
  P('e85a4d',-8,0,(111,0),(105,78,36,157),(59,189,71,260),(-14,251),w=3,o='9a3939')
  for j in range(3):Q(15+30*j,0,(12+20*j,123,6+11*j,157),(15+j*19,204,20+j*20,250),f='ff9667',w=8)
  R(-15,149,62,21,Y,6,3,'af5436');pop()
 for i in range(4):
  x=i*128-80;R(x,-40,126,202,'317a77',5,4,'2e5159');R(x+9,-20,108,161,'72b9a5',6,4,'44998d')
  R(x+19,-20,87,148,'60ab96',4);E(x+97,118,7,7,'ffc065',2,'744538')
 R(-150,157,584,13,'b46642');R(-140,171,581,16,'364d3032')
 for x in (15,80,145):
  R(x,241,57,64,'fff5db',10,3,'89584b');R(x-1,232,59,17,'db6843',4,2,'89584b');flower(x+28,274,11,'68baa0')
 R(-160,327,1450,335,'469b96')
 for j in range(8):
  R(163*j-34,346,158,202,'72b19d',7,4,'307073')
  R(163*j+14,359,66,10,'fff1ab',4,2,'795340')
 Q(762,302,(762,189,698,209,698,245),f='53777a',w=13);L(689,246,707,246,'517077',8)
 R(-180,298,1550,32,'ffeab9',5,3,'955744')
 R(0,303,960,5,'fff9de');R(-20,330,1040,16,'422c3739')
 for j in range(8):
  push(468,263,1,20*j-71);E(0,-30,10,39,['328761','85b64a'][j%2]);pop()
 P('dd6c48',433,251,(502,251),(490,296),(446,296),w=3,o='9c5745')
 R(425,248,84,13,'ff9d53',4,3,'9c5745')
 P('30fffbd2',593,0,(798,0),(425,480),(170,480),w=0)
@lru_cache(6)
def bg(name):
 global c
 old=c;s=sk.Surface(1920,1080);c=s.getCanvas();c.scale(2,2)
 kitchen();im=s.makeImageSnapshot();c=old;return im
def back(name):
 c.drawImageRect(bg(name),sk.Rect.MakeWH(960,540),sk.SamplingOptions(sk.FilterMode.kLinear))
def cam(x=480,y=270,z=1,rot=0):
 push(480,270,z,rot);c.translate(-x,-y)

def subtitles():
 for k,ww in cues:
  if not ww[0][1]<=t<ww[-1][2]+.015:continue
  n=35;h=font(n);words=[v[0] for v in ww];wd=h.measureText(' '.join(words));s=min(1,800/wd)
  push(480,495,s)
  R(-wd/2-19,-40,wd+38,56,'e322192b',16)
  for i,(word,a,b) in enumerate(ww):
   u=-wd/2+h.measureText(' '.join(words[:i])+(' ' if i else ''))
   c.drawString(word,u,0,h,pen(Y if a<=t<=b+.02 else W))
  pop()
def pudding(x,y,s,r=0):
 push(x,y,s,r)
 E(0,6,67,15,'7bb8c6',3);E(0,1,68,14,W,3);E(0,0,54,10,'a53319')
 P(('ffe883','ef9a26',-42,4),-44,-2,(-36,-38),(35,-38),(45,-2),(33,12,-36,12,-44,-2),w=3)
 for i in range(6):L(i*12-30,-31,i*13-32,-4,'ffc549',5)
 P('ab3418',-37,-36,(-39,-59,40,-56,37,-34),(40,-9,28,-9,25,-29),(9,-24,4,-27),(-4,-7,-10,-12,-11,-27),(-31,-26,-37,-36),w=2)
 E(0,-39,30,6,'e5631c');E(-13,-41,10,2,'ffda7a');pop()
def tube(x,y,X,Z):
 for f,w in [(K,21),('7196ad',14),('d9f8ff',6)]:
  Q(x,y,(x-95,y+77,X,Z),f=f,w=w)
def glove(x,y,r=0):
 push(x,y,1,r)
 R(-23,-14,47,39,Y,13,4);E(-17,-9,11,10,'ffd651',3)
 for i in range(2):L(1+i*10,14,1+i*10,22,'9b4122',2)
 pop()
def bot():
 a=speaking('E')[0];h=ease(3.94,4.22);sh=bump(9.58,.43)+bump(21,.4)
 push(649+sh*6*sin(t*70),449,1,3*bump(4,.43)-6*bump(9.65,2.17)+5*bump(20.65,1.67),1+.025*a+.034*sh)
 E(10,0,167,16,'65322431')
 for x in [-85,85]:R(x-19,-24,38,27,K,9)
 R(-130,-404,288,387,'8d1d3b',37,6)
 for j,(y,H) in enumerate([(-404,182),(-218,202)]):
  R(-132,y,260,H,('ff6250','be1731',y,y+H),31,5)
  R(-120,y+10,235,H-24,None,23,3,'ff9880')
  Q(-112,y+39,(-111,y+16,-76,y+16),f='ffe6c7',w=6)
  R(-116,y+59,14,66,'691731',6,2);R(-121,y+53,16,67,'fff4c4',6,3)
 R(-88,-370,193,119,('44203f','192b42',-370,-241),28,4)
 if h<.02:
  T('−18°',8,-296,40,'93ffff')
 else:
  push(8,-328,h,0)
  for d in [-1,1]:
   x=d*39;v=1-.94*bump(5.12,.18)-.92*bump(17.25,.18)-.95*bump(23.74,.2)
   E(x,0,24,26*v,'85fff5')
   E(x-8,4+7*ease(20,21),12,15*v,'142037');E(x-4,-3,4,4*v,W)
   Q(x-18,-25+d*6,(x,-29,x+19,-24-d*7),f='2d1934',w=8)
  push(0,33,1.43)
  if a:mouth('E','')
  else:Q(-19,5 if 21<t<25 else 0,(3,-10 if 21<t<25 else 13,23,5 if 21<t<25 else -5),f='86fff4',w=5)
  pop();pop()
 R(-63,-193,142,27,'701d30',10,2)
 T('FRIO • X9',7,-173,18,'fff2bb')
 for i in range(5):R(-49+i*25,-63,16,5,K,2)
 push(25,-121,1,-8)
 R(-37,-28,74,58,'fff3bf',4,2)
 if t<7:
  flower(0,0,18,'ff8844')
 else:
  pudding(0,10,.43)
  if t<16:L(-25,-20,25,20,red,6)
 E(0,-26,7,7,'47bba4',2);pop()
 pop()
def broom(x,y,ang):
 push(x,y,1,ang)
 R(-6,-127,12,125,'ffa238',6,3)
 for i in range(-5,6):L(5*i,-2,8*i,23+sin(i)*2,K,12);L(5*i,-2,8*i,23+sin(i)*2,'ffeab9',7)
 R(-38,-16,76,21,'36b7b4',6,4);pop()
def frame(time):
 global t
 t=time;c.clear(col('fed692'))
 if t<1.46:cam(661,273-88*ease(.14,1.45),1.91+.24*ease(0,1.4),-3)
 elif t<4:cam(464,253,1+.11*ease(1.46,4))
 elif t<5.66:cam(653,149,1.8+.45*ease(4,4.35))
 elif t<7.22:cam(298,212,1.61+.32*ease(5.66,7))
 elif t<9.64:cam(426,238,1.14)
 elif t<11.82:cam(519,193,1.22+.21*bump(9.65,1.9),1.7*sin(58*t)*bump(9.65,.38))
 elif t<13.48:cam(315,259,1.27+.12*ease(11.84,13.4))
 elif t<14.73:cam(245,178,2.04)
 elif t<16.65:cam(376,225,1.35)
 elif t<18.82:cam(532,210,1.47+.2*ease(16.65,18.82))
 elif t<20.59:cam(323,239,1.51)
 elif t<22.05:cam(478,260,1.12,3*sin(25*t)*bump(21,.45))
 elif t<23.23:cam(465,397,1.81-.32*ease(22,23.23))
 elif t<25.21:cam(435,306,1.17)
 elif t<26.77:cam(647,148,1.72+.33*ease(25.2,25.59))
 else:cam(480,297,1.13+.03*ease(26.8,30))
 back('k')
 R(-130,415,1300,240,('fac283','ba7457',415,550),0,4)
 for i in range(10):L(i*118-30,418,i*179-315,569,'b66f53',2)
 for y in [467,532]:L(-80,y,1010,y,'b66f53',3)
 bot()
 g=ease(7.18,7.64)-ease(14.56,15.12)+ease(26.8,27.26)
 if g:
  x=-137+g*282;y=186+sin(t*5)*3
  E(x,455,90,9,'66311524')
  R(x-78,374,156,80,'1d6864',14,4)
  body('V',x,y,1.19,1,'smirk' if t>13.4 else 'mad',1,.4,-5+4*sin(6*t))
  u=x+102;v=y+100-101*bump(8.1,1.52)
  arm('V',x+51,y+111,x+92,y+164,u,v);hand('V',u,v,1.14,-17,True)
  arm('V',x-58,y+113,x-96,y+160,x-45,y+182);hand('V',x-45,y+182)
 scared=4.11<t<5.72 or 7.4<t<15 or 20.94<t<23.2 or t>27.2
 m='fear' if scared else 'smirk' if t<2 else 'joy' if 18.87<t<20.33 else 'worry' if 5.7<t<7.4 or 15<t<16.6 or 23<t<25 else ''
 dx=71*ease(7,7.7)-46*ease(14.6,15.08)-30*bump(9.72,2.1)+26*ease(26.7,27.19)+4*sin(89*t)*bump(11.87,2.8)
 x=290+dx+18*sin(8*t)*ease(26.77,27.12);y=220+5*sin(t*5)-36*(bump(4.1,.44)+bump(9.79,.48)+bump(21,.47))+17*bump(22,.71)
 look=-1 if 7.5<t<9.36 or 13.4<t<14.6 or 27.3<t<29 else 1
 E(x,467,78,9,'55312432')
 for d in (-1,1):
  R(x+d*37-22,y+163,44,max(22,293-y),'314575',9,4)
  E(x+d*44,457,31,13,W,4)
  E(x+d*44,452,29,11,'227699',3)
  L(x+d*44,445,x+d*46,451,W,3)
 body('C',x,y,1.015,look,m,1,.9 if 21.6<t<24 else -.47,look*(5*sin(4*t)-11*bump(5.79,1.17)+7*bump(15,1.6)))
 if scared and t<29.18:marks(x-96,y-92,.89,-38)
 q=ease(16.49,17.26)
 u=x+119+23*q;v=y+114-50*q-130*bump(2,1.93)-83*bump(15.14,1.46)
 if 16.49<t<21:
  v=v*(1-q)+q*286
  u=u*(1-q)+q*435
 if t>21:v-=83*bump(21,1.36)
 clean=ease(26.72,27.16)
 if clean:
  u=421+43*sin(8*t);v=345
 arm('C',x+55,y+95,x+84,y+159,u,v);hand('C',u,v,1.09,-22,t<4 or 23<t<25)
 z=y+133-156*bump(9.69,1.83)-87*bump(15.06,1.53)
 arm('C',x-54,y+96,x-89,y+151,x-104,z);hand('C',x-104,z,1.03,17)
 if 8.08<t<9.64:
  a=bump(8.08,1.56)
  push(478,123,1.12*a**.35,-5)
  R(-74,-60,148,118,W,22,5);pudding(0,19,.91);T('?',53,-16,42,'ffcc38',5)
  E(-81,46,10,10,W,3);E(-103,55,5,5,W,2);pop()
 if 9.64<t<12.01:
  h=bump(9.64,2.37)**.32
  tube(547,288,529-51*h,292-33*h);push(529-51*h,292-33*h,1.03,180);R(-17,-18,37,37,Y,12,3);R(7,-1,42,13,Y,6,3);pop()
 if 11.79<t<14.99:
  h=ease(11.79,12.52)-ease(14.68,14.99)
  push(x,447,1,0,h+.001)
  R(-139,-376,278,372,'694eeaff',33,7,'a3faff')
  for i in [-1,1]:
   Q(119*i,-96,(119*i,-324),(120*i,-355,83*i,-355),f=white,w=7)
  for i in range(13):
   push(160*sin(i*13),-340+i*26,1,t*59+i*23)
   for j in range(3):L(-12,0,12,0,W,3);c.rotate(60)
   pop()
  pop()
 if 16.54<t<18.88:
  push(461,133,.90*(ease(16.54,16.83)-ease(18.6,18.88))+.001,-6)
  R(-68,-23,136,42,'153649',13,3);T('PLANO B',0,7,24,'ffcc38')
  pop()
 if 16.55<t<22.24:
  a=ease(20.65,21.15);b=sat((t-21.13)/1.1)
  px=455+44*a-46*b;py=555-292*q-63*a-91*b+321*b*b
  pudding(px,py,1.1,460*b)
  if t>19.86:
   h=ease(19.86,20.79)
   tube(550,327,552-58*h,327-110*a);glove(552-58*h,327-110*a)
 if t>=22.2:
  v=ease(22.2,22.4)*(1-.69*clean)
  E(477,437,164*v,23*v,'a73a14',3);E(476,435,139*v,16*v,'e96b19')
  for i in range(17):
   h=bump(22.2,.5+i*.018)
   E(480+sin(13*i)*v*(110+75*h),430+18*cos(i)-h*(i*9+16),v*11,v*(6+8*h),'ffbc39',2)
  if t<26.8:
   push(514+296*ease(25.46,26.78),425,1,180+21*bump(22.2,.46));E(0,0,64,11,'f8ffff',4);pop()
 if clean:
  for a in [-1,1]:
   X=493+a*72+43*sin(8*t);by=435+6*cos(16*t)
   if a==1:tube(544,329,X,337);glove(X,337)
   broom(X,by+210*(1-clean),a*4*sin(t*8))
 if t>=28.84:
  a=ease(28.84,29.18)
  for i in range(11):
   X=470+(x-470+57*sin(i*31))*a;Z=440+(y-440+46*cos(i*23))*a-80*sin(a*pi)
   if a<1 or i in (1,4,8,10):
    E(X,Z,6+i%4,8+3*sin(i)+10*(t-29.18 if a==1 else 0),'b43a16',2)
    E(X-2,Z-3,3,3,'ff9e24')
  if a==1:marks(x-88,y-97,1,-30)
 pop();subtitles()
if __name__=='__main__':
 sheet=Image.new("RGB",(1280,1080))
 for j,u in enumerate([0,1.8,3,4.7,6.1,7.9,8.7,10.5,11.3,12.9,14,15.8,17.4,18,19.6,20.95,21.65,22.5,23.9,25.9,27.1,28,29,29.98]):
  s=sk.Surface(960,540);c=s.getCanvas();frame(u)
  im=Image.fromarray(s.makeImageSnapshot().toarray(colorType=sk.kRGBA_8888_ColorType))
  sheet.paste(im.resize((320,180)),(320*(j%4),180*(j//4)))
 sheet.save('folha.jpg',quality=92)
