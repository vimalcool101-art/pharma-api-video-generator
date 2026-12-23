"""Generate a clean animated API reactor explainer with Pillow + FFmpeg.
Run: python render.py. Requires pillow, numpy and ffmpeg.
"""
from PIL import Image, ImageDraw, ImageFont
import numpy as np, math, os, subprocess
W,H,FPS=1280,720,12
OUT="output"
os.makedirs(OUT,exist_ok=True)
FONT="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def font(n,b=False): return ImageFont.truetype(BOLD if b else FONT,n)
def frame(t,duration):
    y,x=np.mgrid[0:H,0:W]
    glow=np.maximum(0,1-np.sqrt(((x-620)/900)**2+((y-350)/650)**2))
    bg=np.stack((5+5*glow,13+24*glow,28+38*glow),axis=-1).astype("uint8")
    im=Image.fromarray(bg); d=ImageDraw.Draw(im,"RGBA")
    for gx in range(0,W,48): d.line((gx,0,gx,H),fill=(50,100,140,22))
    for gy in range(0,H,48): d.line((0,gy,W,gy),fill=(50,100,140,22))
    s=min(4,int(t/(duration/5)))
    titles=["INSIDE AN API REACTOR","AGITATION & MIXING","HEATING / COOLING JACKET","INSTRUMENTATION & CONTROL","GMP • SAFETY • QUALITY"]
    desc=["The heart of pharmaceutical manufacturing","The impeller drives controlled circulation","Thermal fluid moves through the outer jacket","Sensors monitor process conditions","Procedures, records and safeguards matter"]
    d.text((64,42),"PHARMA ENGINEERING  /  ANIMATED EXPLAINER",font=font(18,True),fill=(67,224,210))
    d.text((64,78),titles[s],font=font(36,True),fill=(245,250,255))
    d.text((64,130),desc[s],font=font(19),fill=(176,201,221))
    cx,top,bot=520,220,590
    d.rounded_rectangle((cx-155,top+28,cx+155,bot-5),radius=100,outline=(51,207,218,210),width=8)
    d.rounded_rectangle((cx-130,top+40,cx+130,bot-18),radius=82,fill=(16,39,59),outline=(120,190,210),width=5)
    level=bot-90
    d.rectangle((cx-118,level,cx+118,bot-32),fill=(13,112,139,140))
    for xx in range(cx-115,cx+115,5):
        yy=level+int(6*math.sin(xx*.035+t*4)); d.line((xx,yy,xx+5,yy),fill=(65,234,218,190),width=3)
    for i in range(24):
        a=i/24*2*math.pi+t*1.4; xx=cx+148*math.cos(a); yy=405+165*math.sin(a)
        d.ellipse((xx-5,yy-5,xx+5,yy+5),fill=(255,177,74,240))
    d.ellipse((cx-145,top-20,cx+145,top+52),fill=(35,66,89),outline=(161,201,220),width=4)
    d.rounded_rectangle((cx-62,top-86,cx+62,top-18),radius=14,fill=(45,71,94),outline=(129,191,209),width=3)
    d.rectangle((cx-12,top-18,cx+12,bot-95),fill=(200,222,230))
    angle=t*3.4
    for z in [0,1]:
        yy=bot-155-z*80
        for k in range(2):
            a=angle+k*math.pi
            d.line((cx+8*math.cos(a),yy+8*math.sin(a),cx+88*math.cos(a),yy+30*math.sin(a)),fill=(239,178,82),width=13)
    for i in range(35):
        xx=cx+math.sin(i*8+t*2.1)*(35+(i%4)*18); yy=level+((i*31-t*90)%(bot-level-35)); r=2+i%4
        d.ellipse((xx-r,yy-r,xx+r,yy+r),outline=(125,242,231,180),width=2)
    d.line((cx-270,top+95,cx-155,top+95,cx-155,top+145),fill=(75,190,228),width=13)
    d.line((cx+155,top+125,cx+155,top+70,cx+270,top+70),fill=(75,190,228),width=13)
    for i in range(5):
        xx=cx-260+((t*115+i*43)%100); d.ellipse((xx-5,top+88,xx+5,top+102),fill=(105,242,230))
    d.rounded_rectangle((900,230,1180,570),radius=25,fill=(10,28,47,235),outline=(57,120,150,190),width=2)
    d.text((940,255),"LIVE PROCESS",font=font(20,True),fill=(120,225,220))
    for i,(a,b) in enumerate([("TEMP","78.4 °C"),("PRESSURE","1.2 bar"),("AGITATOR","145 rpm")]):
        yy=315+i*78; d.text((940,yy),a,font=font(15,True),fill=(139,167,190)); d.text((940,yy+24),b,font=font(26,True),fill=(245,250,255))
    calls=["Vessel + drive assembly","Rotating impeller creates circulation","Jacket loop transfers thermal energy","Transmitters feed the control system","Follow validated SOPs and site safety rules"]
    d.rounded_rectangle((65,590,1215,660),radius=18,fill=(9,27,45,235),outline=(40,190,184,190),width=2)
    d.text((95,608),calls[s],font=font(24,True),fill=(234,247,250))
    sx=int(t*180%W); d.line((sx,185,sx,575),fill=(60,220,210,45),width=3)
    d.rounded_rectangle((64,685,1216,692),radius=4,fill=(50,75,95,160))
    d.rounded_rectangle((64,685,64+int(1152*t/duration),692),radius=4,fill=(54,218,198))
    return im
def render(name,seconds):
    folder=f"{OUT}/{name}_frames"; os.makedirs(folder,exist_ok=True)
    for i in range(seconds*FPS): frame(i/FPS,seconds).save(f"{folder}/{i:05d}.jpg",quality=90)
    subprocess.run(["ffmpeg","-y","-framerate",str(FPS),"-i",f"{folder}/%05d.jpg","-c:v","libx264","-pix_fmt","yuv420p","-crf","22",f"{OUT}/{name}.mp4"],check=True)
if __name__=="__main__":
    render("long",285); render("short",48)
