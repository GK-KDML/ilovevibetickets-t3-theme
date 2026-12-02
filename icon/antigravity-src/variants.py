import random
from PIL import Image, ImageChops, ImageOps
random.seed(3)
N=348
m=Image.open('ag/mark768.png').resize((N,N),Image.LANCZOS)
A=m.getchannel('A')
def tint(col,alpha=255):
    im=Image.new('RGBA',(N,N),col+(255,)); im.putalpha(A.point(lambda v:v*alpha//255)); return im
def shift(im,dx,dy=0):
    o=Image.new('RGBA',(N,N),(0,0,0,0)); o.alpha_composite(im,(max(dx,0),max(dy,0)),(max(-dx,0),max(-dy,0))); return o
clean=m
split=Image.new('RGBA',(N,N),(0,0,0,0))
split.alpha_composite(shift(tint((0,216,255)),-12))
split.alpha_composite(shift(tint((255,31,75),230),12,-3))
split.alpha_composite(m)
slice_=split.copy()
for y,h,dx in [(62,14,24),(150,10,-30),(205,18,20),(262,9,-26)]:
    band=split.crop((0,y,N,y+h)); 
    clear=Image.new('RGBA',(N,h),(0,0,0,0)); slice_.paste(clear,(0,y))
    slice_.alpha_composite(band,(dx if dx>0 else 0,y),(0 if dx>0 else -dx,0,N if dx>0 else N,h)) if False else None
    tmp=Image.new('RGBA',(N,h),(0,0,0,0)); tmp.alpha_composite(band,(dx,0)) if dx>0 else tmp.alpha_composite(band.crop((-dx,0,N,h)),(0,0))
    slice_.alpha_composite(tmp,(0,y))
def ink(bg,speck):
    tile=Image.new('RGBA',(N,N),(0,0,0,0)); sq=Image.new('RGBA',(270,270),bg+(255,)); tile.alpha_composite(sq,(39,39))
    g=ImageOps.grayscale(m.convert('RGB')); g=ImageOps.autocontrast(g)
    dark=Image.new('RGBA',(N,N),(14,14,14,255))
    hi=Image.new('RGBA',(N,N),speck+(255,))
    mk=Image.composite(hi,dark,g.point(lambda v:255 if v>205 else 0))
    mk.putalpha(A); tile.alpha_composite(mk); return tile
yellow=ink((255,196,0),(235,235,235))
flash=ink((244,255,61),(244,255,61))
for n,im in [('yellow',yellow),('clean',clean),('split',split),('slice',slice_),('flash',flash)]: im.save(f'ag/v_{n}.png')
s=Image.new('RGBA',(N*5,N),(240,240,240,255))
for i,n in enumerate(['yellow','clean','split','slice','flash']): s.alpha_composite(Image.open(f'ag/v_{n}.png'),(i*N,0))
s.save('ag/ag_row.png')
