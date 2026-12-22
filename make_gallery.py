from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math

root=Path('public/gallery');(root/'thumbs').mkdir(parents=True,exist_ok=True)
items=[('TRACEVISION AI','COMPUTER VISION',(20,69,76),(68,179,167)),('URL DETECTION','CYBERSECURITY',(45,38,78),(154,115,192)),('PLANT DISEASE','DEEP LEARNING',(29,75,62),(157,188,89)),('CYBER RISK','SECURITY SYSTEMS',(65,38,59),(202,113,118)),('VIDEO ANALYTICS','GO + DEEPSTREAM',(28,65,90),(99,171,205)),('AI SYSTEMS','BUILT WITH PURPOSE',(53,60,67),(216,171,104))]
font=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',92)
small=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',35)
for idx,(title,sub,a,b) in enumerate(items,1):
 w,h=1600,900;im=Image.new('RGB',(w,h));px=im.load()
 for y in range(h):
  for x in range(w):
   t=.35*x/w+.65*y/h;px[x,y]=tuple(int(a[k]*(1-t)+b[k]*t) for k in range(3))
 d=ImageDraw.Draw(im,'RGBA')
 for j in range(11):
  r=130+j*72;d.ellipse((w*.7-r,h*.48-r,w*.7+r,h*.48+r),outline=(249,232,190,35),width=3)
 for j in range(45):
  x=(j*137)%w;y=(j*211)%h
  d.line((x,y,x+140+70*math.sin(j),y+50*math.cos(j)),fill=(225,240,224,38),width=2)
  d.ellipse((x-5,y-5,x+5,y+5),fill=(245,224,170,100))
 d.rounded_rectangle((90,650,1200,800),24,fill=(14,29,40,105),outline=(240,230,205,80),width=2)
 d.text((125,670),title,font=font,fill=(252,238,209,255))
 d.text((128,785),sub,font=small,fill=(236,236,216,220))
 p=f'{idx:02d}.webp';im.save(root/p,quality=88);im.resize((400,240)).save(root/'thumbs'/p,quality=84)
