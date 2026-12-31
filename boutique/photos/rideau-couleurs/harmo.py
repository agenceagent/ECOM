import sys
from lab import *
from PIL import ImageFilter
n=sys.argv[1];X=b'''<?xpacket begin="\xef\xbb\xbf" id="W5M0MpCehiHzreSzNTczkc9d"?><x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"><rdf:Description rdf:about="" xmlns:Iptc4xmpExt="http://iptc.org/std/Iptc4xmpExt/2008-02-29/" Iptc4xmpExt:DigitalSourceType="http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia"/></rdf:RDF></x:xmpmeta><?xpacket end="w"?>'''
g=Image.open('g_fenetre.png').convert('RGB').resize((720,720),Image.LANCZOS);L=lab(np.asarray(g))
m=(L[...,0]<26).astype('uint8')*255
b=np.zeros((720,720),'uint8');b[30:625,120:325]=1;b[30:625,395:595]=1
M=Image.fromarray(m*b).filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MaxFilter(3)).resize((2880,2880),Image.BICUBIC).filter(ImageFilter.GaussianBlur(5))
i=Image.open(n+'.png').convert('RGB');l=lab(np.asarray(i)).astype('float32');h=np.clip(1-np.asarray(M).astype('float32')/255,0,1)
G=lab(np.asarray(Image.open('g_fenetre.png').convert('RGB').resize((360,360),Image.BOX)));S=lab(np.asarray(i.resize((360,360),Image.BOX)))
z=np.asarray(Image.fromarray((h*255).astype('uint8')).resize((360,360)))>250
z&=(G[...,0]>45)&(G[...,0]<88)&(np.hypot(G[...,1],G[...,2])<24)
av=float(np.abs(S-G)[z].mean());d=np.median((G-S)[z],0)
w=h*np.clip(l[...,0]/45,0,1)*np.clip((100-l[...,0])/12,0,1)
for c in range(3):l[...,c]+=d[c]*w
o=Image.fromarray(rgb(l).round().clip(0,255).astype('uint8'));o.save('h_'+n+'.png');f=f'rideaux-occultants-aspect-lin-{n}.jpg';o.save(f,quality=92,xmp=X)
S2=lab(np.asarray(o.resize((360,360),Image.BOX)));print(n,'correction',d.round(1),'ecart decor',round(av,2),'->',round(float(np.abs(S2-G)[z].mean()),2),stat(o),flush=True)
if n=='jaune':Image.fromarray((255-h*255).astype('uint8')).resize((600,600)).save('masque.png')
