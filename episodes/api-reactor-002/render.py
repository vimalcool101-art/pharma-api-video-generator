"""Render static text-led pharma explainer cards; no animated objects."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
W,H=1280,720
OUT=Path("output"); OUT.mkdir(exist_ok=True)
FONT="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
titles=["API REACTOR CLEANING","EQUIPMENT DESIGN","CLEANING METHODS","CIP: WHAT IT MEANS","MANUAL CLEANING","PROCEDURE CONTROL","CLEANING PARAMETERS","CLEANING VALIDATION","RESIDUE ACCEPTANCE","SAMPLING STRATEGY","INSPECTION","DOCUMENTATION","CLEAN EQUIPMENT STATUS","DEVIATION HANDLING","CROSS-CONTAMINATION","TEAM RESPONSIBILITY","KEY TAKEAWAYS","PHARMA ENGINEERING"]
points=["Why cleaning matters in pharmaceutical manufacturing","Product-contact surfaces, welds, drainability and access","Manual cleaning, CIP or dismantling when required","CIP is a defined cycle without routine dismantling","Follow approved instructions, tools, PPE and inspection criteria","Define responsibilities, frequency, method and records","Use only site-approved, equipment-specific parameters","Demonstrate repeatable cleaning effectiveness with evidence","Residue limits must be scientifically justified and documented","Swab or rinse sampling depends on equipment and method suitability","Check equipment against approved inspection criteria","Maintain accurate cleaning logs, labels and release status","Protect cleaned equipment from recontamination before use","Investigate failures and follow QA disposition procedures","Control carryover risks through suitable equipment and facility controls","Production, QA, QC, Engineering and Validation work together","Suitable design, approved method, verification and records","Patient safety starts with disciplined process control"]
for i,(title,point) in enumerate(zip(titles,points)):
    im=Image.new("RGB",(W,H),(10,22,38)); d=ImageDraw.Draw(im)
    d.rectangle((0,0,W,12),fill=(30,178,170))
    d.text((74,54),"PHARMA API MANUFACTURING  /  GMP EXPLAINER",font=ImageFont.truetype(BOLD,18),fill=(91,214,204))
    d.text((74,210),title,font=ImageFont.truetype(BOLD,46),fill=(246,249,252))
    f=ImageFont.truetype(FONT,30); words=point.split(); lines=[]; line=""
    for word in words:
        candidate=(line+" "+word).strip()
        if d.textbbox((0,0),candidate,font=f)[2]>1050 and line:
            lines.append(line); line=word
        else: line=candidate
    if line: lines.append(line)
    for j,line in enumerate(lines[:3]): d.text((78,300+j*48),line,font=f,fill=(187,207,224))
    d.line((78,560,1202,560),fill=(45,83,107),width=2)
    d.text((78,592),"Educational overview • Follow approved site procedures and validated documents",font=ImageFont.truetype(FONT,17),fill=(132,157,178))
    d.text((78,655),f"{i+1:02d} / {len(titles):02d}",font=ImageFont.truetype(BOLD,16),fill=(91,214,204))
    im.save(OUT/f"text_{i:02d}.png")
