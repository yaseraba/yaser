"""Still frames only: no video or audio is produced here."""
import os
from PIL import Image, ImageDraw
from coffee import *
out=f"{D}/storyboard_coffee"; os.makedirs(out,exist_ok=True)
KEY=[1.3,1.3,.7,.6,1.2,.7,.75,.9]
S=2; P=20; TOP=34
sheet=Image.new("RGB",(4*(W*S+P)+P,2*(H*S+P+TOP)+P),(12,13,22)); d=ImageDraw.Draw(sheet)
for i,k in enumerate(KEY):
    im=draw(i,k*SLOW); assert len(im.getcolors())<=16
    im.convert("RGB").resize((W*4,H*4),Image.NEAREST).save(f"{out}/frame_{i+1}.png",optimize=True)
    x=P+(i%4)*(W*S+P); y=P+(i//4)*(H*S+P+TOP)
    d.text((x,y),f"{i+1}   {SHOTS[i][0]:.1f}-{SHOTS[i][1]:.1f}s",font=font(22,"Bold"),fill=(255,205,117))
    sheet.paste(im.convert("RGB").resize((W*S,H*S),Image.NEAREST),(x,y+TOP))
sheet.save(f"{out}/storyboard.png",optimize=True)
