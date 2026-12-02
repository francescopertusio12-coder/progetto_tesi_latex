import numpy as np
from PIL import Image
from cmap import colorbar, to_value_norm
T,B,L,R=0.84,0.26,0.45,1.35          # margini in corde locali (sopra/sotto il LE, a monte/a valle)
for f,LE,TE,out in [('mach05.png',(798,1229),(1983,1215.5),'fig_mach_eta0502.png'),
                    ('mach08.png',(821,1180),(1732,1144),'fig_mach_eta0846.png')]:
    a=np.asarray(Image.open(f)).astype(float)
    c=TE[0]-LE[0]
    x0=int(round(LE[0]-L*c)); x1=int(round(LE[0]+R*c)); y0=int(round(LE[1]-T*c)); y1=int(round(LE[1]+B*c))
    x1=min(x1,2400)
    crop=a[y0:y1,x0:x1]
    # fattore di illuminazione uniforme sul piano: stimato confrontando i colori con la barra
    cols,vals=colorbar(a.astype(np.uint8),598.5,1242,1.4,0.7)
    v,ang,k=to_value_norm(crop[::8,::8].astype(np.uint8),cols,vals)
    air=crop[::8,::8].sum(2)>=760
    kk=np.median(k[~air]); print(f,'crop',x0,x1,y0,y1,'size',x1-x0,y1-y0,'k',round(kk,4),'k spread',np.round(np.percentile(k[~air],[1,99]),3))
    corr=np.clip(crop/kk,0,255)
    corr[crop.sum(2)>=760]=255   # profilo bianco
    Image.fromarray(corr.astype(np.uint8)).save(out, optimize=True)
