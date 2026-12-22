"""Vectorise le logo de l'associé (fond ivoire) en 2 calques, noir et doré, et écrit les SVG."""
import numpy as np, potrace
from PIL import Image, ImageFilter
E = 8
im = np.asarray(Image.open("src.jpg").convert("RGB")).astype(float)
fond = np.array([248.9, 248.4, 243.2])
def couverture(encre):                      # part d'encre dans chaque pixel (0 à 1)
    v = fond - np.array(encre); return np.clip(((fond - im) @ v) / (v @ v), 0, 1)
noir, dore = couverture([20, 20, 20]), couverture([189, 151, 86])
zone = np.zeros(noir.shape, bool); zone[552:588, 262:366] = True; zone[552:588, 656:762] = True
noir[zone] = 0; dore[~zone] = 0
cadre = np.zeros(noir.shape, bool); cadre[425:600, 228:796] = True; noir[~cadre] = 0
def trace(a, x0=0, y0=0):
    h, w = a.shape
    g = np.asarray(Image.fromarray((a * 255).astype("uint8")).resize((w * E, h * E), Image.LANCZOS).filter(ImageFilter.GaussianBlur(3))) <= 127  # potracer trace les zones fausses
    d = []
    for c in potrace.Bitmap(g).trace(turdsize=60, alphamax=1.0, opttolerance=0.4):
        f = lambda p: f"{p.x / E + x0:.2f} {p.y / E + y0:.2f}"
        d.append("M" + f(c.start_point))
        for s in c.segments:
            d.append(f"L{f(s.c)}L{f(s.end_point)}" if s.is_corner else f"C{f(s.c1)} {f(s.c2)} {f(s.end_point)}")
        d.append("Z")
    return "".join(d)
Y0, Y1, X0, X1 = 425, 600, 228, 796
ronds = ""
for a, b in ((343, 362), (660, 677)):
    m = dore[555:585, a:b]; yy, xx = np.mgrid[555:585, a:b]; t = m.sum()
    ronds += f'<circle fill="#B89658" cx="{(m*xx).sum()/t:.2f}" cy="{(m*yy).sum()/t:.2f}" r="{(t/np.pi)**.5:.2f}"/>'; dore[555:585, a:b] = 0
print(ronds)
pn, pd = trace(noir[Y0:Y1, X0:X1], X0, Y0), trace(dore[Y0:Y1, X0:X1], X0, Y0)
r = noir[425:535, 232:321]; pr = trace(r, 232, 425)
ys, xs = np.where(r > .5); rx, ry, rw, rh = xs.min() + 232, ys.min() + 425, np.ptp(xs) + 1, np.ptp(ys) + 1
vb = "233 429 558 166"
svg = lambda t, extra="": f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{extra}<path fill="{t}" fill-rule="evenodd" d="{pn}"/><path fill="#B89658" fill-rule="evenodd" d="{pd}"/>{ronds}</svg>'
open("logo-fonce.svg", "w").write(svg("#181715")); open("logo-clair.svg", "w").write(svg("#F7F5F0"))
c = max(rw, rh) / .62; vx, vy = rx + rw / 2 - c / 2, ry + rh / 2 - c / 2
open("favicon.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vx:.1f} {vy:.1f} {c:.1f} {c:.1f}"><rect x="{vx:.1f}" y="{vy:.1f}" width="{c:.1f}" height="{c:.1f}" fill="#181715"/><path fill="#F7F5F0" fill-rule="evenodd" d="{pr}"/></svg>')
print("R :", rx, ry, rw, rh, "| tailles SVG :", len(pn), len(pd))
