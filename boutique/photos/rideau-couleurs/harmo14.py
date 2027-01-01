# Salons : aligne les murs et le decor sur la photo noire validee, sans toucher au tissu. Tissus : export simple.
import sys
from lab import *
from PIL import ImageFilter
src=open('../coul7/harmo.py').read();X=eval(src[src.index("X=b'''")+2:src.index("'''",src.index("X=b'''")+6)+3])
k,c=sys.argv[1].split('-');f=f'rideaux-occultants-aspect-lin-{k}-{c}.jpg';i=Image.open(f'{k}-{c}.png').convert('RGB')
if k=='tissu':
    i.save(f,quality=92,xmp=X);a=lab(np.asarray(i.resize((200,200),Image.BOX)))[60:90,:20].reshape(-1,3).mean(0);b=lab(np.asarray(Image.open('g_tissu.png').convert('RGB').resize((200,200),Image.BOX)))[60:90,:20].reshape(-1,3).mean(0)
    print(k,c,i.size,'fond',a.round(),'noir',b.round());sys.exit()
g=Image.open('g_salon.png').convert('RGB');L=lab(np.asarray(g.resize((720,720),Image.LANCZOS)))
m=(L[...,0]<28).astype('uint8')*255;b=np.zeros((720,720),'uint8');b[40:640,110:335]=1;b[40:640,405:640]=1
M=Image.fromarray(m*b).filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MaxFilter(3)).resize(i.size,Image.BICUBIC).filter(ImageFilter.GaussianBlur(5))
l=lab(np.asarray(i)).astype('float32');h=np.clip(1-np.asarray(M).astype('float32')/255,0,1)
G=lab(np.asarray(g.resize((360,360),Image.BOX)));S=lab(np.asarray(i.resize((360,360),Image.BOX)))
z=np.asarray(Image.fromarray((h*255).astype('uint8')).resize((360,360)))>250
z&=(G[...,0]>45)&(G[...,0]<88)&(np.hypot(G[...,1],G[...,2])<24)
av=float(np.abs(S-G)[z].mean());d=np.median((G-S)[z],0);w=h*np.clip(l[...,0]/45,0,1)*np.clip((100-l[...,0])/12,0,1)
for q in range(3):l[...,q]+=d[q]*w
o=Image.fromarray(rgb(l).round().clip(0,255).astype('uint8'));o.save(f'h_{c}.png',compress_level=1);o.save(f,quality=92,xmp=X)
S2=lab(np.asarray(o.resize((360,360),Image.BOX)));print(k,c,o.size,'correction',d.round(1),'ecart',round(av,2),'->',round(float(np.abs(S2-G)[z].mean()),2),stat(o))
if c=='beige':Image.fromarray((255-h*255).astype('uint8')).resize((500,500)).save('masque.png')
