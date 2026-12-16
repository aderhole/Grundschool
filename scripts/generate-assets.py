from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import math
base=Path(__file__).resolve().parent.parent
assets=base/'package/usr/share/grundschule-2ab-branding'
F='/usr/share/fonts/truetype/dejavu/DejaVuSans'
def font(size,bold=False): return ImageFont.truetype(F+('-Bold.ttf' if bold else '.ttf'),size)
NAVY='#17354B'; TEAL='#0F807E'; CREAM='#FFF8E9'; YELLOW='#FFD06A'; BLUE='#B7E4E6'; CORAL='#E98D72'
def owl(size):
    im=Image.new('RGBA',(600,560)); d=ImageDraw.Draw(im)
    d.ellipse((91,490,510,535),fill='#C6DFDE')
    # little ears, soft body
    d.polygon([(143,178),(124,64),(226,128),(377,128),(475,63),(455,177)],fill=TEAL)
    d.rounded_rectangle((122,105,477,459),radius=158,fill=TEAL)
    d.ellipse((163,255,435,459),fill='#68B9AD')
    d.ellipse((150,149,322,331),fill=CREAM);d.ellipse((278,149,450,331),fill=CREAM)
    for x in (237,363):
        d.ellipse((x-29,211,x+29,269),fill=NAVY)
        d.ellipse((x-11,219,x+4,234),fill='white')
    d.polygon([(276,271),(324,271),(300,305)],fill='#EBA94E')
    # feet and little wings
    d.ellipse((200,439,279,477),fill=YELLOW);d.ellipse((321,439,400,477),fill=YELLOW)
    d.ellipse((99,291,174,407),fill='#08716F');d.ellipse((426,291,501,407),fill='#08716F')
    # open book in front
    d.rounded_rectangle((145,352,455,443),radius=12,fill=NAVY)
    d.polygon([(156,339),(233,333),(300,354),(300,440),(231,421),(156,424)],fill='#FFF8E9')
    d.polygon([(300,354),(367,333),(444,339),(444,424),(369,421),(300,440)],fill='#FFE5A5')
    for s in (0,15,30):
        d.line([(175,365+s),(233,362+s),(284,377+s)],fill='#C6A971',width=3)
        d.line([(315,377+s),(367,362+s),(425,365+s)],fill='#C6A971',width=3)
    d.line([(300,355),(300,437)],fill='#C6A971',width=3)
    return im.resize(size,Image.Resampling.LANCZOS)
def star(d,x,y,r,fill):
    pts=[(x+math.cos(-math.pi/2+i*math.pi/5)*r*(1 if i%2==0 else .44),y+math.sin(-math.pi/2+i*math.pi/5)*r*(1 if i%2==0 else .44)) for i in range(10)]
    d.polygon(pts,fill=fill)
# Login: light and uncluttered with artwork on the left, right reserved for native authentication.
w,h=1920,1080
im=Image.new('RGB',(w,h),CREAM);d=ImageDraw.Draw(im)
d.ellipse((-380,-310,1130,1220),fill='#DAF1EC')
d.ellipse((-320,770,910,1440),fill='#B7E4E6')
d.ellipse((1530,-260,2190,360),fill='#FCE9BD')
d.ellipse((1630,830,2130,1300),fill='#FBE9D8')
for x,y,r in [(150,284,23),(820,350,28),(745,270,18),(195,730,18),(855,770,16)]:
    star(d,x,y,r,CORAL if x<200 else '#E4AA38')
d.text((100,104),'GrundSchule-2AB',font=font(43,True),fill=NAVY)
d.text((100,165),'Schön, dass du da bist!',font=font(59,True),fill=NAVY)
art=owl((520,485));im.paste(art,(235,270),art);d=ImageDraw.Draw(im)
d.text((100,873),'Entdecken. Lernen. Gemeinsam wachsen.',font=font(29),fill=NAVY)
im.save(base/'package/usr/share/backgrounds/grundschule-2ab-login.jpg',quality=95,subsampling=0)
# transparent boot watermark, small enough for low-resolution framebuffer.
logo=Image.new('RGBA',(440,230));a=owl((186,174));logo.alpha_composite(a,(127,0));d=ImageDraw.Draw(logo)
d.text((220,174),'GrundSchule-2AB',font=font(33,True),fill=CREAM,anchor='mt')
d.text((220,215),'Gleich geht’s los!',font=font(15),fill='#C5E9E8',anchor='mt')
logo.save(assets/'watermark.png')
# Preview (simulated native GTK fields; not part of real authentication screen)
p=im.copy();d=ImageDraw.Draw(p)
d.rounded_rectangle((1160,306,1720,774),radius=30,fill='white',outline='#D5E4E1',width=3)
d.text((1440,356),'Anmelden',font=font(41,True),fill=NAVY,anchor='mt')
for y,t in [(440,'Benutzername'),(546,'Passwort')]:
    d.text((1215,y-30),t,font=font(20,True),fill=NAVY)
    d.rounded_rectangle((1215,y,1665,y+62),radius=12,fill='#F3F8F7',outline='#AACDC8',width=2)
d.rounded_rectangle((1215,655,1665,716),radius=12,fill=TEAL)
d.text((1440,685),'Anmelden',font=font(26,True),fill='white',anchor='mm')
p.save(base/'docs/GrundSchule-2AB-login-vorschau.jpg',quality=93)
b=Image.new('RGB',(1920,1080),NAVY);b.paste(logo,(740,375),logo);bd=ImageDraw.Draw(b)
for i in range(5):bd.ellipse((926+i*17,750,936+i*17,760),fill='#FFE5A5' if i==2 else '#4B7885')
b.save(base/'docs/GrundSchule-2AB-boot-vorschau.jpg',quality=93)
