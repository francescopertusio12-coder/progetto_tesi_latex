import numpy as np
from PIL import Image
def colorbar(a, r_top, r_bot, v_top, v_bot, col=70):
    rows=np.arange(int(np.ceil(r_top))+1, int(np.floor(r_bot)))
    cols=a[rows, col-8:col+8].astype(float).mean(1)
    vals=v_top+(rows-r_top)/(r_bot-r_top)*(v_bot-v_top)
    return cols, vals
def to_value(img, cols, vals, chunk=200000):
    flat=img.reshape(-1,3).astype(float); out=np.empty(len(flat)); dist=np.empty(len(flat))
    for i in range(0,len(flat),chunk):
        d=((flat[i:i+chunk,None,:]-cols[None,:,:])**2).sum(2)
        k=d.argmin(1); out[i:i+chunk]=vals[k]; dist[i:i+chunk]=np.sqrt(d[np.arange(len(k)),k])
    return out.reshape(img.shape[:2]), dist.reshape(img.shape[:2])
def to_value_norm(img, cols, vals, chunk=100000):
    flat=img.reshape(-1,3).astype(float)+1; C=cols+1
    fn=flat/np.linalg.norm(flat,axis=1,keepdims=True); cn=C/np.linalg.norm(C,axis=1,keepdims=True)
    out=np.empty(len(flat)); ang=np.empty(len(flat)); k_=np.empty(len(flat))
    for i in range(0,len(flat),chunk):
        dot=fn[i:i+chunk]@cn.T; k=dot.argmax(1); out[i:i+chunk]=vals[k]; ang[i:i+chunk]=np.degrees(np.arccos(np.clip(dot[np.arange(len(k)),k],-1,1)))
        k_[i:i+chunk]=np.linalg.norm(flat[i:i+chunk],axis=1)/np.linalg.norm(C[k],axis=1)
    return out.reshape(img.shape[:2]), ang.reshape(img.shape[:2]), k_.reshape(img.shape[:2])
