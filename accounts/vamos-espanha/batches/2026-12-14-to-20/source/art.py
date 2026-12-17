from PIL import Image,ImageDraw
ink='#172339'; paper='#fffaed'; red='#ff6451'; yellow='#ffcc43'; blue='#79beff'; green='#58d4af'
def sticker(name):
 im=Image.new('RGBA',(900,800));d=ImageDraw.Draw(im)
 def shape(f,xy,c,w=10,**kw):f(tuple(2*v for v in xy),fill=c,outline=ink if w else None,width=w*2,**kw)
 def box(x,y,a,b,c,r=18,w=10):shape(d.rounded_rectangle,(x,y,a,b),c,w,radius=r*2)
 def o(x,y,a,b,c,w=10):shape(d.ellipse,(x,y,a,b),c,w)
 def line(xy,c=ink,w=10):d.line([v*2 for v in xy],fill=c,width=w*2,joint='curve')
 def poly(xy,c):d.polygon([v*2 for v in xy],fill=c);line(xy+xy[:2])
 def face(x,y):
  for i in [-24,24]:o(x+i-6,y-9,x+i+6,y+9,ink,0)
  d.arc(((x-21)*2,y*2,(x+21)*2,(y+26)*2),10,170,ink,10)
 if name=='clock':
  box(167,20,283,380,red,30);o(87,62,363,338,yellow);o(115,90,335,310,paper);line([225,124,225,200,288,220],ink,14);o(214,189,236,211,red,5)
 if name=='chat':
  box(144,54,402,242,blue,60);poly([297,225,361,277,353,217],blue);box(44,118,311,305,paper,65);poly([100,280,83,345,165,282],paper)
  for x in [116,176,236]:o(x-12,198,x+12,222,ink,0)
 if name=='water':
  poly([225,36,310,149,340,207,342,250,326,292,297,325,255,345,200,345,156,325,120,284,108,235,118,189,148,141],blue);line([157,204,168,180,187,154],paper,15);face(229,234)
 if name=='coffee':
  o(267,146,403,276,yellow);o(300,175,372,247,paper);o(38,280,408,352,blue);box(81,124,333,319,yellow,78);o(82,106,332,181,paper);o(105,124,309,170,'#88492a',6);face(207,227)
  for x in [160,220,280]:line([x,88,x-9,66,x+6,43],ink,8)
 if name=='case':
  box(151,57,299,150,yellow,24);box(181,86,269,150,paper);box(43,119,407,336,red,31);box(43,110,407,226,yellow,31)
  for x in (110,294):box(x,197,x+46,252,paper,9)
 if name=='shirt':
  poly([157,49,68,88,21,179,101,221,133,173,124,351,326,351,317,173,349,221,429,179,382,88,293,49],green);o(167,30,283,106,paper);face(225,201)
 if name=='badge':
  box(42,91,408,336,paper,35);box(177,29,273,127,yellow);o(145,53,165,73,red,0);o(84,163,182,261,blue);face(133,201)
  for y,a in [(182,352),(220,310),(258,342)]:line([219,y,a,y])
 if name=='ticket':
  box(43,84,407,316,yellow,25);box(70,114,264,286,paper);box(112,134,222,235,red);box(129,151,205,192,blue,8,7)
  for x in [140,194]:line([x,234,x+(x-167)//2,263])
  for y in range(102,304,33):line([295,y,295,y+16],ink,6)
  for y in [145,168,200,237,254]:line([324,y,380,y],ink,7)
 if name=='cake':
  o(28,255,422,348,blue);poly([69,174,372,128,372,290,69,290],yellow);line([74,246,367,227],red,22);poly([69,174,265,80,372,128,372,173,69,218],paper);line([72,174,368,129]);o(209,59,284,133,red);line([245,79,265,39,302,24]);face(218,245)
 if name=='receipt':
  poly([107,40,343,40,343,356,303,330,264,356,225,330,186,356,147,330,107,356],paper);box(143,76,307,119,red,8,6)
  for y in [161,199,237]:line([144,y,228,y],ink,7);line([266,y,305,y],ink,7)
  line([144,284,305,284],ink,13)
 if name=='road':
  o(94,49,356,311,yellow);poly([35,338,148,231,275,177,278,155,182,101,245,101,344,145,350,195,251,281,253,338],ink);line([141,334,192,266,309,193,315,159,221,106],paper,8)
 if name=='phone':
  box(122,26,328,374,red,42);box(142,49,308,331,paper,29,7);line([201,67,249,67]);o(165,127,285,247,green);face(225,176)
  for x in [50,83,367,400]:line([x,122,x-11,164,x,204])
 if name=='plate':
  o(81,56,369,344,paper);o(116,91,334,309,yellow);face(225,189)
  for x in [22,43,64]:line([x,109,x,188],ink,9)
  line([22,187,64,187]);line([43,189,43,297]);poly([395,197,396,145,420,101,420,198],paper);line([420,190,420,297])
 if name=='tree':
  box(199,269,251,372,red,8);poly([225,53,117,175,162,175,83,246,143,246,62,320,388,320,307,246,367,246,288,175,333,175],green)
  for x,y in [(217,143),(168,212),(265,241),(196,281),(305,286)]:o(x-14,y-14,x+14,y+14,red,5)
  poly([225,12,241,47,281,50,250,79,259,112,225,94,191,112,200,79,169,50,209,47],yellow)
 assert im.getbbox()
 return im.rotate(-8 if name in ['ticket','case','shirt','badge','water','receipt','phone','clock'] else 0,resample=Image.Resampling.BICUBIC,expand=True)
