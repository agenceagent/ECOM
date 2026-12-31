import sys
from lab import *
def cale(src,dst,teinte=79,sat=13.5,clair=None):
    i=Image.open(src).convert('RGB')
    if i.size[0]>2880:i=i.resize((2880,2880),Image.LANCZOS)
    s=stat(i);l=lab(np.asarray(i)).astype('float32');r=np.radians(max(-12,min(12,teinte-s['teinte'])));g=min(1.25,max(.8,sat/max(s['saturation'],1)))
    a,b=l[...,1].copy(),l[...,2].copy();C=np.hypot(a,b)
    w=np.clip((l[...,0]-20)/20,0,1)                       # le tissu noir n'est pas touché
    k=w*np.clip((34-C)/14,.35,1)                           # bois, laiton et peau restent vivants
    rr=r*k;gg=1+(g-1)*k
    l[...,1]=(a*np.cos(rr)-b*np.sin(rr))*gg;l[...,2]=(a*np.sin(rr)+b*np.cos(rr))*gg
    n=1-np.clip((l[...,0]-14)/14,0,1);l[...,1]*=1-.7*n;l[...,2]*=1-.7*n   # noir neutre
    if clair:l[...,0]+=(clair-s['clarte'])*4*(l[...,0]/100)*(1-l[...,0]/100)*w
    o=Image.fromarray(rgb(l).round().clip(0,255).astype('uint8'));o.save(dst);print(dst,s,'->',stat(o),flush=True)
if __name__=='__main__':cale(sys.argv[1],sys.argv[2],clair=float(sys.argv[3]) if len(sys.argv)>3 else None)
