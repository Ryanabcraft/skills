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
    if a==k or (t>28 and a=='C'):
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
def sky():
 R(-1500,-600,4000,1500,('52cce4','ffefc7',-15,460))
 cloud(87,115,.9);cloud(661,183,.64);cloud(1003,56,1.3);E(759,98,79,79,'52fffaca');E(759,98,56,56,'fff9cc')
 for j in range(-3,20):
  y=268+42*sin(j*3.51);R(j*72,y,71,260,'8ab7bd')
  for k in range(4):R(j*72+9+16*k,y+9,10,19,'b3d1c7')
def yard():
 sky()
 for j in range(-2,7):house(236*j,342+26*sin(12*j),.98,['ffdd8c','8cd4c1','efa082'][j%3])
 tree(848,271,1.03);tree(47,218,.9)
 Q(-27,59,(387,194,999,66),f='615267',w=3)
 for i in range(5):
  push(39+i*99,78+i*9,.88,8*sin(i))
  P(['ffb237','f5f2dd','27a89d','f47276','9173c9'][i],-19,0,(-38,13),(-30,31),(-20,27),(-25,65),(26,65),(21,24),(35,31),(42,10),(14,0),(0,13,-9,0),w=2,o='865866')
  for j in [-13,13]:L(j,-4,j,7,'d7864a',5)
  pop()
def wall():
 R(-200,376,1500,280,('fdb564','bf5446',385,535))
 R(-200,379,1500,26,'4e5c2d38');R(-200,365,1500,20,'ffdf91',3,3,'9b4741')
 for i in range(-1,10):L(i*132,366,i*132+5,383,'c7764e',2)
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
def table():
 R(-400,372,1800,420,('ffcc84','c77a53',375,590),10,4,'774436')
 for i in range(4):L(-300,396+53*i,1390,396+53*i,'ab613f',2)
 for i in range(40):L(i*77%1010,379+i*29%162,i*77%1010+48,380+i*29%162,'55a64e34',1.5)
 P('fcf1cd',365,375,(594,375),(678,602),(280,602),w=0)
 for x in range(7):L(375+x*35,375,320+x*54,590,'65dd5946',16)
 for y in range(7):L(357-y*10,384+y*31,600+y*11,384+y*31,'62dd5946',13)
def mug(x,y,s):
 push(x,y,s);E(-12,2,83,15,'574a2237');E(0,0,68,12,'ffefd2',3)
 E(45,-43,22,22,None,14);E(45,-43,22,22,None,8,'ffd275')
 P(('ffd967','eb722f',-65,0),-44,-70,(44,-70),(45,-14,34,-4),(20,4,-20,4,-34,-4),(-45,-17,-44,-70))
 E(0,-71,44,10,'fff1c0',3);E(0,-70,39,7,'56222b')
 Q(-29,-69,(-18,-73,0,-73),f='c46e44',w=2)
 flower(0,-37,13,W)
 for i in (-1,1):Q(i*14,-90,(i*10+14*sin(t*4),-113,i*17-16*sin(t*3),-125,i*16,-146),f='adfff7e8',w=4)
 pop()
def plane(x,y,s,rot=0,bank=1):
 push(x,y,s,rot);c.scale(1,bank)
 P('ffe6a4',-70,-34,(104,0),(-33,10),(-81,-9),w=3)
 P('e9af64',-34,10,(104,0),(-49,32),w=3)
 P('fff9d9',-37,-2,(104,0),(-80,47),w=3)
 P('fc6049',-57,21,(-46,9),(-18,31),(-36,36),w=0)
 P('fc6049',-63,-27,(-54,-25),(-34,-7),(-49,-8),w=0)
 for i in range(4):E(-17+11*i,10,3.4,3.4,'147973')
 pop()
def phone(x,y,s,r=0):
 push(x,y,s,r);R(-31,-66,62,125,'672448',12,4);R(-27,-66,60,118,'f76179',11,3)
 R(-21,-59,29,32,'ffd6ac',7,2)
 for i in range(2):E(-12,-51+15*i,6,6,'243457',1);E(-13,-53+15*i,2,2,white)
 flower(4,0,13,W);pop()
def bird(x,y,s):
 push(x,y,s)
 for i in [-1,1]:L(10*i,20,16*i,45,'ad5931',5);L(i*16-9,46,i*16+8,46,'ad5931',4)
 P('444c68',-23,0,(-68,-23),(-62,1),(-27,21))
 E(0,4,39,35,'7d98aa',4);E(14,-16,26,28,'42707b',3)
 E(19,-30,26,25,'768199',4);P('ffab45',35,-29,(58,-19),(37,-15),w=3)
 E(28,-34,9,10,W,2);E(28+5*sin(t*12),-32,4,5,K)
 push(-4,0,1,-34-59*sin(t*34)*bump(18.1,.88))
 P('a2afc0',0,0,(-62,-8),(-52,17,-29,25),(9,25,0,0),w=3);pop();pop()
@lru_cache(6)
def bg(name):
 global c
 old=c;s=sk.Surface(1920,1080);c=s.getCanvas();c.scale(2,2)
 {'k':kitchen,'y':yard,'s':sky}[name]();im=s.makeImageSnapshot();c=old;return im
def back(name):
 c.drawImageRect(bg(name),sk.Rect.MakeWH(960,540),sk.SamplingOptions(sk.FilterMode.kLinear))
def cam(x=480,y=270,z=1,rot=0):
 push(480,270,z,rot);c.translate(-x,-y)


def cafe():
 # reverse angles
 boy=t<2 or 4.23<=t<4.99 or 7<=t<8.1 or 10.74<=t<12.5 or 23.65<=t<25.5
 if t<2:cam(417,261,1.13+.05*ease(0,2))
 elif t<3.31:cam(563,226,1.20)
 elif t<4.23:return fold()
 elif t<4.99:cam(461,248,1.16,-3*bump(4.28,.5))
 elif t<7:cam(628,223,1.36+.21*ease(4.99,5.42))
 elif t<8.1:cam(306,194,1.68)
 elif t<10.74:cam(643,189,1.48+.52*ease(8.11,10.64))
 elif t<12.5:cam(308+6*sin(t*63)*bump(10.74,.32),189,1.64+.32*ease(10.75,11.05))
 elif t<13.4:cam(537,243,1.17)
 elif t<25.5:cam(322,203,1.64)
 else:cam(480,211,1.2+.26*ease(28,28.4))
 if 10.74<=t<12.5 or 28.05<=t<29:
  R(-240,-200,1500,1000,('ff693f','ffd146',20,424))
  for j in range(31):
   push(309 if t<15 else 480,197,1,j*11.62+4*t)
   P('9cfff8af',0,148+61*sin(t*20+j),(-54,618),(46,618),w=0);pop()
 else:back('k')
 if not (10.74<=t<12.5 or 7<=t<8.1 or 23.65<=t<25.5):
  x=667 if t<13.4 else 600;y=191+2*sin(t*4)
  mood=('' if t<1.84 else 'joy') if t<3.32 else 'fear'
  if 4.99<=t<7:mood='shock' if t<5.45 else 'mad';x-=48*ease(5.1,6.94)
  if 8.1<=t<10.74:mood='worry' if t<9.35 else 'fear';x=658;y=195
  if t>12.49:mood='yell' if 12.77<t<13.18 or 28.35<t<28.88 else 'fear'
  if t>=27.76:x=631-13*ease(27.82,28.41);y-=22*bump(28.12,.8)
  body('V',x,y,1.18,-1,mood,(.72 if t<1.9 else 1) if t<27 else .1,.7 if t<4 else -.36 if t>12 else 0,5*sin(t*5) if t<4 else -15*bump(5,.59),8*ease(5,5.35) if t<7 else 0)
  arm('V',x+60,y+117,x+104,348,x+75,395)
  if 5<t<7:
   p=ease(5.07,5.44);X=x-102-114*p;Z=343-97*p
   arm('V',x-54,304,x-120,328,X,Z)
   push(X,Z);c.scale(-1,1);hand('V',0,0,1,13,True);pop()
  elif t>=12.49:
   arm('V',x-54,y+115,x-91,y+154,x-84,y+52);hand('V',x-84,y+52,1.3,28)
  else:
   X=528+18*sin(9*t);Z=291+5*sin(18*t)
   arm('V',x-56,y+115,x-104,350,X,Z)
   L(X-6,Z-26,556,369,K,12);L(X-6,Z-26,556,369,'ac6a3d',6);hand('V',X,Z)
 if boy or t>=12.49 or t<3.31:
  x=289;y=206+2*sin(t*5);tilt=-5;gx=1;gy=.32;pose='smirk'
  if t<2:gy=.98-1.42*ease(.19,.51);tilt=-8+12*ease(1,1.67)
  elif 4<=t<5:tilt=-16+27*ease(4.28,4.61);pose='joy';x+=61*ease(4.31,4.64)
  elif 7<=t<8.1:pose='worry';tilt=-13*bump(7,1.15);gy=-.26
  elif 10.74<=t<13.42:pose='yell' if 11.52<t<12.29 else 'shock';gy=-.65;tilt=-8*bump(10.8,1.58);y-=20*bump(10.78,.59)
  elif 23<=t<25.51:pose='sigh' if t>23.94 else 'fear';y+=26*ease(23.84,24.54);tilt=11*ease(23.7,24.5);gy=-.6
  elif t>27:x=337+10*ease(27.77,28.16);gx=.1;pose='yell' if 28.32<t<28.81 else 'fear';y-=23*bump(28.08,.88)
  body('C',x,y,1.037,1,pose,gx,gy,tilt)
  if t<3.31:
   arm('C',x-51,307,x-93,350,x-62,392)
   X=401+21*ease(.6,1.34);Z=321+37*ease(.48,1.32)+15*ease(2.68,3.23)
   arm('C',x+49,305,x+76,347,X,Z);hand('C',X,Z,1.02,45,True)
  elif 4<=t<5:
   p=ease(4.31,4.61);X=x-108+291*p;Z=279+42*sin(pi*p)-16*p
   arm('C',x-52,303,x-92,350,x-66,392)
   arm('C',x+49,306,x-84+219*p,274,X,Z)
   plane(X+27+518*ease(4.54,4.98),Z-13-115*ease(4.54,4.98),.88,-8+16*p)
   hand('C',X,Z,1.09,26,p>.86)
  elif 23<=t<25.5:
   arm('C',x-47,y+103,x-88,y+150,x+14,y+119);hand('C',x+14,y+119,1.07)
   arm('C',x+53,y+99,x+74,y+139,x+69,390)
  else:
   for d in (-1,1):
    a=ease(10.75,11.09) if t<20 else ease(27.72,28.21)
    if 7<=t<8.1:
     v=bump(7.07,.98);X=x+124*d;Z=y+113-60*v
     arm('C',x+49*d,y+99,x+d*79,y+155,X,Z);hand('C',X,Z,1.1,-35*d);continue
    X=x+d*(103-39*a);Z=y+136-87*a
    arm('C',x+49*d,y+99,x+d*104,y+143,X,Z);hand('C',X,Z,1.17,d*9)
 table()
 if t<3.31:
  push(447,409,1,-7);R(-76,-29,152,58,'fff6cd',3,3);R(-74,-28,23,56,red);T('BILHETE',9,-5,17,B)
  for j in range(6):E(-36+j*18,13,6,6,'147973')
  pop()
 mug(566,405,1.04)
 if t<2 and .75<t<1.6:marks(489,375,.72*bump(.75,.85),14)
 if 5.25<t<6.87:marks(815,114,1.06,38)
 if 7.1<t<8:T('?',480,155+12*sin(t*7),92,Y,9)
 if t>27.9:marks(480,113,1.1,0)
 pop()
def fold():
 push(480,260,1+.08*ease(3.32,4.23),-9)
 R(-660,-460,1400,900,('ffdc91','d7814d',-370,360))
 for j in range(-4,5):L(-700,j*103,700,j*103,'a04a37',3)
 E(313,-97,124,127,'683341');E(313,-97,114,114,Y);E(313,-97,98,98,W);E(313,-97,91,91,'501f2a')
 Q(248,-119,(258,-171,320,-168),f='af6340',w=8)
 a=ease(3.3,3.56);b=ease(3.56,3.86);d=ease(3.88,4.2)
 push(-48+82*d,0,1,-13*d)
 P('fff5c3',-170,-132,(169-239*a,-132),(169,0),(169-239*b,132),(-170,132),w=5)
 R(-162,-125,46,252,'f35a47')
 T('BILHETE',-29,-32,32,'237675')
 for j in range(6):E(-83+j*37,32,14,14,'197379')
 L(-170,0,168,0,'cd9651',3)
 for i,p in [(-1,a),(1,b)]:
  P('fff9df',-70,i*132,(169,0),(169-p*300,i*132*(1-p)),w=3)
 if d>.01:plane(-1,0,1.8,-4)
 pop()
 for i,j in [(-1,a),(1,b)]:
  x=88-188*j;z=(145-95*j)*i
  L(-360,i*340,x,z,K,93);L(-360,i*340,x,z,'ffbc77',83);hand('C',x,z,3,90*i)
 pop()
def flight():
 back('s')
 for j in range(6):
  x=((243*j-227*(t-13.4))%1458)-210
  house(x,358+40*sin(j*15),1.14,['fba271','73caba','ffd576'][j%3])
 if t<17.14:
  # a previous failed launch
  u=t-13.4
  R(-20,388,1030,220,'f9ca86');R(-20,371,1030,19,'a8604a')
  for j in range(3):
   push(90+102*j,352,.6,-13+j*36);P('fff4d2',-64,1,(-42,-49),(38,-44),(59,13),(34,40),(-20,41));Q(-55,1,(18,-9),(-19,27));pop()
  x=90+450*min(1,u/2.10);y=142-53*sin(u*2)+196*ease(15.52,16.08)
  if t>15.5:y=100+164*ease(15.5,16.06)-25*bump(16.06,.25)+13*ease(16.08,16.41);x=540+18*ease(16.06,16.3)
  plane(x,y,1.04,14*cos(u*2)*(1-ease(15.42,15.73))+89*ease(15.45,16.03)-26*ease(16.09,16.37))
  if t>16.05:marks(641,353,.81*bump(16.05,.45),55)
  if t<15.48:T('ANTES',103,72,32,W,6)
 else:
  u=t-17.14
  for j in range(12):
   X=(j*127-780*u)%1210-150;L(X,j*39+13,X+86,j*39+13,'99ffffec',3)
  X=885-u*258;Yp=249+156*(X/960)*(1-X/960)-57*bump(18.1,.91)
  Q(-10,249,(440,405,985,240),w=6)
  bird(X,Yp-67,1.47)
  a=2*pi*ease(18.2,19.52);x=94+u*234+125*sin(a);y=227-131*ease(17.31,18.24)+226*(1-cos(a))*.5+197*ease(19.5,20.36)
  r=-20*cos(u*2.16)+a*57.296+55*ease(19.53,20.1)
  for j in range(3):L(x-175-j*12,y+j*9,x-114,y+j*9,W,3)
  plane(x,y,1.1+.3*sin(u*3),r,.78+.21*cos(a))
  if 18.05<t<18.9:marks(X+36,Yp-158,.83,24)
def neighbor():
 back('y')
 p=ease(20.09,20.43);a=ease(25.42,25.95)
 x=489;y=428-234*p+5*sin(6*t)
 body('M',x,y,1.23,1,'smirk' if t<25 else 'joy' if t>27 else '',-.93,-.4,6*sin(4*t))
 arm('M',428,y+120,332,y+160,285,y-12,29)
 arm('M',552,y+124,645,y+160,679,y+221-a*213,29)
 if t>=25.45:phone(682,y+192-a*213,1.24,12-24*a)
 hand('M',679,y+221-a*213,1.49,12)
 a2=ease(20.09,20.45);plane(262-362*(1-a2),y-53-249*(1-a2),1.21,(-18+14*sin(t*4))*a2+21*(1-a2));hand('M',285,y-12,1.39,-30)
 wall()
 if 25.93<t<27.7:marks(778,105,.94,40)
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
def frame(time):
 global t
 t=time;c.clear(col(K))
 if t<13.4 or 23.65<=t<25.5 or 27.76<=t<29.04:cafe()
 elif t<20.09:flight()
 elif t<29.04:
  if t>=25.5:cam(512,219,1.26+.17*ease(26.3,27.74))
  else:cam()
  neighbor();pop()
 else:
  back('y');R(0,0,960,540,'a8211c39')
  push(480,270,1+.055*bump(29.1,.25),-3);R(-310,-73,620,146,'fff9ed',33,6)
  E(-237,0,46,46,'128778');Q(-254,-13,(-259,15,-223,20),f=W,w=13)
  T('GRUPO DA RUA',-62,-13,30,B);T('Marlene enviou uma foto',30,34,32,K)
  if t>29.28:marks(331,-61,.95,53)
  pop()
 if t<29:subtitles()
 if t>29.87:R(0,0,960,540,('%02x'%max(1,int(255*ease(29.87,29.98))))+'171526')
def proof():
 global c
 pics=[.89,2.55,3.53,4.48,5.7,7.5,9.6,11.7,12.85,14.95,16.44,18.36,19.16,21.56,24.42,26.94,28.45,29.65]
 im=Image.new('RGB',(1200,1350));s=sk.Surface(960,540);c=s.getCanvas()
 for j,time in enumerate(pics):
  frame(time);im.paste(Image.fromarray(s.makeImageSnapshot().toarray(colorType=sk.kRGBA_8888_ColorType)).resize((400,225)),(400*(j%3),225*(j//3)))
 im.save('prova.jpg',quality=94)
if __name__=='__main__':proof()
