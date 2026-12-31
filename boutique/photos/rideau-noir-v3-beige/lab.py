import numpy as np
from PIL import Image
M=np.array([[.4124564,.3575761,.1804375],[.2126729,.7151522,.0721750],[.0193339,.1191920,.9503041]]);W=np.array([.95047,1,1.08883])
def lab(a):
    c=a.astype(np.float32)/255;c=np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4);x=(c@M.T.astype(np.float32))/W.astype(np.float32)
    f=np.where(x>.008856,np.cbrt(x),7.787*x+16/116);return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
def rgb(l):
    fy=(l[...,0]+16)/116;f=np.stack([fy+l[...,1]/500,fy,fy-l[...,2]/200],-1);x=np.where(f**3>.008856,f**3,(f-16/116)/7.787)*W
    c=x@np.linalg.inv(M).T;c=np.where(c<=.0031308,12.92*c,1.055*np.clip(c,0,None)**(1/2.4)-.055);return (c.clip(0,1)*255)
def stat(im):
    l=lab(np.asarray(im.convert('RGB').resize((300,300))));c=np.hypot(l[...,1],l[...,2]);h=np.degrees(np.arctan2(l[...,2],l[...,1]));m=(l[...,0]>45)&(l[...,0]<93)
    return dict(clarte=round(float(np.median(l[...,0][m]))),saturation=round(float(np.median(c[m]))),teinte=round(float(np.median(h[m]))))
