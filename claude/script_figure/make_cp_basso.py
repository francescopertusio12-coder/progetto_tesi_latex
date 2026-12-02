"""Ventre: specchiato (muso a sinistra) e riportato alla stessa scala e inquadratura del dorso."""
import numpy as np
from PIL import Image
from scipy import ndimage
a = np.asarray(Image.open('cp_basso.png'))[:, ::-1].copy()
nw = (a.astype(int).sum(2) < 750)
lab, n = ndimage.label(nw); sizes = ndimage.sum(nw, lab, range(1, n + 1))
keep = ndimage.binary_dilation(lab == np.argmax(sizes) + 1, iterations=3)
a[~keep] = 255
# mappature pixel -> metri (bordi dei pixel), ricavate dai LE/TE delle sei stazioni
sU, cU, rU = 33.0494, 108.066, 1319.5      # dorso
sL, cL, rL = 24.2569, 339.34, 1226.5       # ventre specchiato
x0, x1, y0, y1 = 172, 2326, 336, 1332      # stessa finestra del dorso
k = sL / sU
# pixel di uscita (i, j) -> coordinata del dorso (x0 + i, y0 + j) -> metri -> pixel del ventre
A = k; C = cL + k * (x0 - cU)
E = k; F = rL - k * (rU - y0)
out = Image.fromarray(a).transform((x1 - x0, y1 - y0), Image.AFFINE, (A, 0, C, 0, E, F),
                                   resample=Image.BICUBIC, fillcolor=(255, 255, 255))
out.save('fig_cp_contour_basso.png', optimize=True)
print(out.size)
