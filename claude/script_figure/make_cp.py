import numpy as np
from PIL import Image
from scipy import ndimage
a=np.asarray(Image.open('cp_alto.png')).copy()
nw=(a.astype(int).sum(2)<750)
lab,n=ndimage.label(nw)
sizes=ndimage.sum(nw,lab,range(1,n+1))
big=np.argmax(sizes)+1
print('components',n,'largest',sizes.max(), 'next', sorted(sizes)[-3:])
keep=ndimage.binary_dilation(lab==big, iterations=3)
out=a.copy(); out[~keep]=255
# crop
x0,x1,y0,y1=172,2326,336,1332
out=out[y0:y1,x0:x1]
Image.fromarray(out).save('fig_cp_contour_alto.png', optimize=True)
H,W=out.shape[:2]; print('crop size',W,H)
# station lines in normalised coordinates of the crop
s=33.0494; c0=108.066; r0=1319.5
st={0.201:(27.3544,37.5179),0.283:(29.1898,37.9440),0.502:(34.0894,40.3987),0.603:(36.3492,41.9321),0.846:(41.7857,45.6211),0.950:(44.1125,47.2001)}
for eta,(xl,xt) in st.items():
    r=r0-eta*29.3815*s
    u=lambda x:(c0+s*x-x0)/W
    v=1-(r-y0)/H
    print(f'{eta:.3f}: ({u(xl):.4f},{v:.4f}) -- ({u(xt):.4f},{v:.4f})')
