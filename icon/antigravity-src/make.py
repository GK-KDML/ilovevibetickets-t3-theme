import random, io, json, re, base64
from PIL import Image, ImageFilter, ImageChops
random.seed(7)
S=768
src=Image.open('ag/antigravity.png').convert('RGBA').getchannel('A')
bbox=src.getbbox(); src=src.crop(bbox)
# fit shape into ~80% of the canvas, leave room for extrusion down-right
w,h=src.size; scale=(S*0.60)/max(w,h)
shape=src.resize((int(w*scale),int(h*scale)),Image.LANCZOS)
mask=Image.new('L',(S,S),0)
ox=(S-shape.size[0])//2-14; oy=(S-shape.size[1])//2-20
mask.paste(shape,(ox,oy))
mask=mask.point(lambda v:255 if v>110 else 0)
depth=30
def noise(size,density,seed):
    r=random.Random(seed); n=Image.new('L',size,0); px=n.load()
    for _ in range(int(size[0]*size[1]*density)):
        x=r.randrange(size[0]); y=r.randrange(size[1]); px[x,y]=255
    return n.filter(ImageFilter.MaxFilter(3))
out=Image.new('RGBA',(S,S),(0,0,0,0))
# extrusion: side faces
side=Image.new('L',(S,S),0)
for k in range(1,depth+1):
    side=ImageChops.lighter(side,ImageChops.offset(mask,int(k*0.35),k))
side=ImageChops.subtract(side,mask)
side_col=Image.new('RGBA',(S,S),(214,52,66,255))
dots=noise((S,S),0.16,1)
side_col=Image.new('RGBA',(S,S),(196,46,60,255))
side_img=Image.composite(Image.new('RGBA',(S,S),(196,46,60,70)),side_col,dots)
out.alpha_composite(Image.composite(side_img,Image.new('RGBA',(S,S),(0,0,0,0)),side))
# contact line between top and side
edge=ImageChops.subtract(mask.filter(ImageFilter.MaxFilter(7)),mask)
edge=ImageChops.multiply(edge,side.filter(ImageFilter.MaxFilter(9)))
out.paste(Image.new('RGBA',(S,S),(120,28,38,255)),(0,0),edge)
# top face with grain + slight shade towards bottom-left
top=Image.new('RGBA',(S,S),(248,74,86,255))
grain=noise((S,S),0.07,2)
top=Image.composite(Image.new('RGBA',(S,S),(248,74,86,120)),top,grain)
o2=Image.composite(top,Image.new('RGBA',(S,S),(0,0,0,0)),mask); out=Image.composite(o2,out,mask)
out.save('ag/mark768.png')
img=out.resize((96,96),Image.LANCZOS)
img.save('ag/antigravity_mark.png')
buf=io.BytesIO(); img.save(buf,'WEBP',quality=80,method=6); open('ag/antigravity_mark.webp','wb').write(buf.getvalue())
print('webp bytes',len(buf.getvalue()))
# preview next to existing
c=json.load(open('/Users/simonbloom/.t3/userdata/themes/ilovevibetickets.json'))['css']
m=re.findall(r'--ilvt-model-icon:\s*url\(data:image/webp;base64,([A-Za-z0-9+/=]+)',c)
ims=[Image.open(io.BytesIO(base64.b64decode(b))).convert('RGBA') for b in m]+[Image.open(io.BytesIO(buf.getvalue())).convert('RGBA')]
for bg,name in [((34,35,38,255),'dark'),((255,255,255,255),'light')]:
    sh=Image.new('RGBA',(288*8,288),bg)
    for i,im in enumerate(ims): sh.alpha_composite(im.resize((288,288),Image.LANCZOS),(i*288,0))
    sh.save(f'ag/compare_{name}.png')
print([len(b)*3//4 for b in m])
