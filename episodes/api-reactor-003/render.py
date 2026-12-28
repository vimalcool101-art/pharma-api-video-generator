from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
W,H=1280,720
OUT=Path("output"); OUT.mkdir(exist_ok=True)
scenes=[
("SS316L REACTOR PASSIVATION","What it does — and what it does not do","Reactor hero / macro stainless surface"),
("THE PASSIVE FILM","Corrosion resistance depends on surface condition","Macro metal texture / surface-film illustration"),
("FABRICATION MATTERS","Welds, grinding and handling can change the surface","Weld seam / nozzle / manway close-ups"),
("WHAT IS PASSIVATION?","A controlled surface treatment — not a magic fix","Neutral technical surface-treatment animation"),
("CLEANING IS DIFFERENT","Remove process soil and residues first as required","Cleaning vs passivation split-screen"),
("WELD QUALITY","Passivation cannot repair cracks or poor weld profiles","Inspection light / borescope / weld detail"),
("API GMP CONTEXT","Equipment must suit intended use, cleaning and maintenance","Engineer reviewing reactor dossier"),
("WATER SYSTEM CONTEXT","WHO guidance cited here is specifically for pharma water","316L sanitary water pipework"),
("VERIFY AND DOCUMENT","Use approved checks, criteria and QA review","QC sample handling / record review"),
("NOT STERILIZATION","Not cleaning validation, sterilization or mechanical repair","Clear comparison graphic"),
("CONTROL THE RISKS","Material, fabrication, cleaning and process compatibility","QA / engineering team with equipment"),
("KEY TAKEAWAY","Passivation is one control within a GMP system","Reactor hero / channel end card"),
]
font_path="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
bold_path="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def font(path,size): return ImageFont.truetype(path,size)
def draw_card(size,idx,scene,vertical=False):
    w,h=size; im=Image.new("RGB",size,(9,22,36)); d=ImageDraw.Draw(im)
    d.rectangle((0,0,w,12),fill=(26,169,163))
    margin=int(w*.075)
    d.text((margin,int(h*.09)),"PHARMA API MANUFACTURING  •  GMP EXPLAINER",font=font(bold_path,max(14,int(w*.018))),fill=(92,211,201))
    title,sub,visual=scene
    if vertical:
        d.text((margin,int(h*.20)),f"SCENE {idx+1:02d}",font=font(bold_path,22),fill=(92,211,201))
        y=int(h*.31); wrap=22
        words=title.split(); lines=[]; line=""
        for word in words:
            test=(line+" "+word).strip()
            if len(test)>wrap and line: lines.append(line); line=word
            else: line=test
        if line: lines.append(line)
        for j,line in enumerate(lines): d.text((margin,y+j*64),line,font=font(bold_path,44),fill=(245,248,250))
        d.text((margin,int(h*.56)),sub,font=font(font_path,27),fill=(186,208,223))
        d.rounded_rectangle((margin,int(h*.77),w-margin,int(h*.91)),radius=16,fill=(18,45,62),outline=(42,112,126),width=2)
        d.text((margin+20,int(h*.80)),"Follow for API plant engineering",font=font(bold_path,20),fill=(92,211,201))
    else:
        d.text((margin,int(h*.30)),title,font=font(bold_path,48),fill=(245,248,250))
        d.text((margin,int(h*.44)),sub,font=font(font_path,28),fill=(186,208,223))
        d.rounded_rectangle((margin,int(h*.64),w-margin,int(h*.80)),radius=16,fill=(18,45,62),outline=(42,112,126),width=2)
        d.text((margin+22,int(h*.69)), "VISUAL CUE: "+visual,font=font(font_path,18),fill=(92,211,201))
        d.text((margin,int(h*.91)),"Educational overview • Follow approved site procedures",font=font(font_path,16),fill=(132,157,178))
    return im
for i,s in enumerate(scenes):
    draw_card((W,H),i,s).save(OUT/f"long_{i:02d}.png")
    draw_card((720,1280),i,s,True).save(OUT/f"short_{i:02d}.png")
draw_card((W,H),0,("SS316L REACTOR PASSIVATION","Cleaning vs passivation • API plant GMP","Thumbnail artwork")).save(OUT/"thumbnail.jpg",quality=92)
