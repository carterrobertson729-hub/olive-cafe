"""Makes favicon.png, apple-touch-icon.png (from favicon.svg) and og.jpg (link preview) in the site folder."""
import subprocess,sys
from PIL import Image,ImageDraw,ImageFont
# og.jpg: pancake photo, cropped to 1200x630, olive bar along the bottom with the name
W,H=1200,630
im=Image.open('photos/pancakes.jpg').convert('RGB')
r=max(W/im.width,H/im.height);im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS)
x=(im.width-W)//2;y=int((im.height-H)*0.35);im=im.crop((x,y,x+W,y+H))
d=ImageDraw.Draw(im);d.rectangle((0,H-150,W,H),fill=(68,79,26))
f1=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf',68)
f2=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf',34)
d.text((56,H-138),'The Olive Cafe',font=f1,fill=(246,242,226))
d.text((58,H-52),'Breakfast & lunch  ·  8412 Wicker Ave, St. John, IN',font=f2,fill=(223,229,196))
im.save('og.jpg',quality=88,optimize=True)
