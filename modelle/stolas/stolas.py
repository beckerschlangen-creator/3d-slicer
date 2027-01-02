#!/usr/bin/env python3
"""Stolas, 36. Geist der Ars Goetia: erzeugt die druckbare Statue als STL.

Aufruf:  python3 stolas.py [Voxel in mm] [Ausgabe.stl]
Braucht: numpy scipy scikit-image trimesh pillow manifold3d
Maße in mm, Z oben, Vorderseite zeigt nach -Y.
"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.interpolate import PchipInterpolator as P
from scipy.ndimage import map_coordinates, gaussian_filter
from skimage.measure import marching_cubes
import trimesh

VOX = float(sys.argv[1]) if len(sys.argv) > 1 else 0.4
OUT = sys.argv[2] if len(sys.argv) > 2 else "stolas.stl"
LO, HI = np.array([-52., -52., -1.5]), np.array([52., 52., 196.])
N = np.ceil((HI - LO) / VOX).astype(int) + 1
AX = [(LO[i] + VOX * np.arange(N[i])).astype(np.float32) for i in range(3)]
F = np.full(N, 9., np.float32)
rng = np.random.default_rng(36)


# ---------- Werkzeuge ----------
def smin(a, b, k):
    if k <= 0:
        return np.minimum(a, b)
    h = np.maximum(k - np.abs(a - b), 0) / k
    return np.minimum(a, b) - h * h * k * .25


def smax(a, b, k):
    return -smin(-a, -b, k)


def region(lo, hi, pad):
    sl = []
    for i in range(3):
        a = max(0, int((lo[i] - pad - LO[i]) / VOX))
        b = min(N[i], int((hi[i] + pad - LO[i]) / VOX) + 2)
        sl.append(slice(a, b))
    return tuple(sl), np.meshgrid(*[AX[i][sl[i]] for i in range(3)], indexing="ij", sparse=True)


def put(fn, lo, hi, k=0., cut=False):
    sl, (x, y, z) = region(lo, hi, k + 2)
    d = fn(x, y, z)
    F[sl] = smax(F[sl], -d, k) if cut else smin(F[sl], d, k)


def ell(c, r, k=0., cut=False):
    c, r = np.array(c, float), np.array(r, float)

    def fn(x, y, z):
        a, b, e = x - c[0], y - c[1], z - c[2]
        k0 = np.sqrt((a / r[0])**2 + (b / r[1])**2 + (e / r[2])**2)
        k1 = np.sqrt((a / r[0]**2)**2 + (b / r[1]**2)**2 + (e / r[2]**2)**2) + 1e-6
        return k0 * (k0 - 1) / k1
    put(fn, c - r, c + r, k, cut)


def tube(pts, rad, k=0., ks=0., cut=False, n=0):
    """Schlauch mit wechselndem Radius; n > 0 glättet die Punkte zur Kurve."""
    pts, rad = np.array(pts, float), np.array(rad, float)
    if n:
        t = np.linspace(0, 1, len(pts))
        q = np.linspace(0, 1, n)
        pts, rad = P(t, pts)(q), P(t, rad)(q)
    m = rad.max()

    def fn(x, y, z):
        d = np.float32(99)
        for a, b, ra, rb in zip(pts[:-1], pts[1:], rad[:-1], rad[1:]):
            v = b - a
            t = np.clip(((x - a[0]) * v[0] + (y - a[1]) * v[1] + (z - a[2]) * v[2]) / (v @ v + 1e-9), 0, 1)
            e = np.sqrt((x - a[0] - t * v[0])**2 + (y - a[1] - t * v[1])**2 + (z - a[2] - t * v[2])**2)
            d = smin(d, e - (ra + t * (rb - ra)), ks) if np.ndim(d) else e - (ra + t * (rb - ra))
        return d
    put(fn, pts.min(0) - m, pts.max(0) + m, k, cut)


def both(fn):
    for s in (-1, 1):
        fn(s)


# ---------- Federkarten: Höhe über (Bogenlänge u, Höhe z) ----------
RES = .2


class Feathers:
    def __init__(self, u0, u1, z0, z1):
        self.u0, self.z0 = u0, z0
        self.u = np.arange(u0, u1, RES)
        self.z = np.arange(z0, z1, RES)
        self.h = np.zeros((len(self.u), len(self.z)), np.float32)

    def row(self, tip, L, W, H, shift=0., barb=.22, curve=None):
        step = 1.55 * W
        for n, c in enumerate(np.arange(self.u[0] - W + shift * step, self.u[-1] + W, step)):
            zt = tip + (curve(c) if curve else 0) + rng.uniform(-.06, .06) * W
            iu = (self.u > c - W) & (self.u < c + W)
            iz = (self.z > zt) & (self.z < zt + L)
            if not iu.any() or not iz.any():
                continue
            x = (self.u[iu] - c)[:, None]
            s = (self.z[iz] - zt)[None]
            w = W * np.minimum(1, s / (1.25 * W))**.55
            q = np.abs(x) / np.maximum(w, 1e-3)
            f = H * (1 - s / L) - .38 * H * q**2 - (.22 * H if n % 2 else 0)
            f = f + .32 * np.exp(-(x / .42)**2)
            f = f - barb * (.5 + .5 * np.cos((s - 1.3 * np.abs(x)) * 2 * np.pi / 1.7)) * np.minimum(1, np.abs(x) / .8)
            f = np.where(q < 1, f, 0)
            ix = np.ix_(iu, iz)
            self.h[ix] = np.maximum(self.h[ix], f)

    def __call__(self, u, z):
        u, z = np.broadcast_arrays(u, z)
        return map_coordinates(self.h, [(u - self.u0) / RES, (z - self.z0) / RES], order=1, mode="nearest")


# ---------- 1. Flügelmantel ----------
wa = P([0, 14, 50, 90, 125, 165, 200], [43, 41, 35, 33, 35, 39, 40])
wb = P([0, 14, 50, 90, 125, 165, 200], [37, 35, 29, 25.5, 25, 27, 28])
ztop = P([0, 20, 42, 66, 84, 96, 112, 180], [116, 118, 130, 151, 161, 158, 138, 90])   # Oberkante über Winkel
tedge = P([0, 14, 60, 100, 135, 162, 200], [120, 120, 116, 111, 105, 97, 90])            # Vorderkante über Höhe
CY = 2.
wing = Feathers(-2, 78, 8, 170)
bow = lambda u: 5 * np.cos(u / 36 * 2.2) - 3
for i, (tip, L, W, H) in enumerate([
        (12, 52, 5.2, 2.5), (31, 48, 5.2, 2.5), (49, 42, 4.9, 2.4), (65, 34, 4.5, 2.2), (79, 27, 4.1, 2.),
        (91, 21, 3.7, 1.8), (101, 17, 3.3, 1.6), (109.5, 14, 3., 1.5), (117, 13, 2.8, 1.4), (124, 12, 2.7, 1.3),
        (130.5, 11, 2.6, 1.3), (137, 11, 2.5, 1.2), (143, 10, 2.4, 1.2), (149, 10, 2.3, 1.1)]):
    wing.row(tip, L, W, H, shift=.5 * (i % 2), curve=bow)
inner = Feathers(-2, 78, 8, 170)
for i, (tip, L, W, H) in enumerate([(10, 70, 4.6, 1.7), (44, 60, 4.4, 1.5), (78, 50, 4., 1.3), (104, 40, 3.6, 1.1)]):
    inner.row(tip, L, W, H, shift=.5 * (i % 2), curve=bow)


def wingsdf(x, y, z):
    yy = y - CY
    th = np.degrees(np.arctan2(np.abs(x), yy))
    r = np.sqrt(x * x + yy * yy)
    a, b = wa(z), wb(z)
    t = np.radians(th)
    rs = 1 / np.sqrt((np.sin(t) / a)**2 + (np.cos(t) / b)**2)
    u = th * .62
    edge = (th - tedge(z)) * r * np.pi / 180
    top = z - ztop(th)
    fade = np.clip(-edge / 3, 0, 1) * np.clip(-top / 3, 0, 1)
    out = (r - rs) - 1.7 - wing(u, z) * fade
    inn = (rs - r) - 1.7 - inner(u, z) * .75 * fade
    return smax(smax(smax(out, inn, .6), edge, 1.5), top * .75, 1.5) * .85


put(wingsdf, (-46, -24, 9), (46, 42, 166), .5)


def onwing(th, z, s, off=0.):
    t = np.radians(th)
    r = 1 / np.sqrt((np.sin(t) / wa(z))**2 + (np.cos(t) / wb(z))**2) + off
    return [s * r * np.sin(t), CY + r * np.cos(t), z]


def wingarm(s):
    top = [onwing(t, float(ztop(t)) - 1.5, s) for t in (8, 24, 42, 60, 76, 86)]
    tube(top, [3.2, 3.6, 3.7, 3.6, 3.9, 4.6], 1.5, n=26)
    front = [onwing(float(tedge(z)) - 2, z, s) for z in (158, 140, 115, 85, 55, 30, 12)]
    tube([top[-1]] + front, [4.6, 4.2, 3.3, 2.9, 2.6, 2.4, 2.3, 2.3], 1.2, n=40)
    w = np.array(top[-1])
    # Daumenkralle am Flügelbug, steigt steil an und bleibt so druckbar
    tube([w + [0, 0, 1], w + [s * 2.6, -1, 8], w + [s * 2.2, -3, 15], w + [-s * .8, -5.5, 21]], [4.4, 3.1, 1.9, .7], 1.5, n=16)


both(wingarm)

# ---------- 2. Körper ----------
br = P([38, 50, 60, 70, 82, 96, 108, 118, 126, 136], [1, 7, 14.5, 20.5, 23.3, 23.5, 21.5, 19, 18, 17])
bc = P([38, 60, 75, 96, 112, 136], [15, 7, 1.5, -1, -1, -1.5])
body = Feathers(-60, 60, 20, 165)
for i, tip in enumerate(np.arange(44, 132, 4.6)):
    body.row(tip, 10.5, 3.1, 1.6, shift=.5 * (i % 2), barb=.16, curve=lambda u: .008 * u * u)


# Halskrause aus langen Federn, verdeckt den Übergang zum Kopf
for i, (tip, L, W, H) in enumerate([(111.5, 20, 3.3, 3.), (117, 18, 3., 3.), (122, 16, 2.7, 2.7)]):
    body.row(tip, L, W, H, shift=.5 * (i % 2), barb=.25, curve=lambda u: .012 * u * u)


def bodysdf(x, y, z):
    yy = (y - bc(z)) / .92
    r = np.sqrt(x * x + yy * yy)
    th = np.arctan2(x, -yy)
    return ((r - br(z)) * .8 - body(th * 18, z)) * .85


def bodycap(x, y, z):
    return smax(bodysdf(x, y, z), z - 133, 1)


def shoulder(s):
    c, r = (s * 20, 6, 108), (11, 12, 17)

    def fn(x, y, z):
        a, b, e = (x - c[0]) / r[0], (y - c[1]) / r[1], (z - c[2]) / r[2]
        k0 = np.sqrt(a * a + b * b + e * e)
        k1 = np.sqrt((a / r[0])**2 + (b / r[1])**2 + (e / r[2])**2) + 1e-6
        th = np.arctan2(x - c[0] * .5, -(y - 2))
        return k0 * (k0 - 1) / k1 - body(th * 18, z)
    put(fn, np.array(c) - 20, np.array(c) + 20, 2.5)


put(bodycap, (-28, -28, 39), (28, 26, 133), 1.5)
both(shoulder)           # Schultern, verbinden Körper und Flügel
# Schwanzfächer hinter den Beinen: trägt den Körper beim Drucken
for a in (-2, -1, 0, 1, 2):
    tube([(a * 2.2, 15, 66), (a * 3.6, 18, 40), (a * 5.2, 21, 10)], [5.5, 5.2, 5.6], .7)
    tube([(a * 3.3, 13, 46), (a * 5.2, 15.3, 10)], [.9, .8], .6)


# ---------- 3. Beine und Krallen ----------
legmap = Feathers(-28, 28, 30, 90)
for i, tip in enumerate(np.arange(40.5, 80, 4.2)):
    legmap.row(tip, 10, 2.3, 1.5, shift=.5 * (i % 2), barb=.14)


def leg(s):
    hip, knee, heel = np.array([s * 9.5, -5, 74]), np.array([s * 10.5, -9, 46]), np.array([s * 11, -14, 21])
    lr = P([40, 43, 46, 54, 64, 76], [3.4, 4.6, 5.4, 7.2, 9.8, 11.5])

    def thigh(x, y, z):
        t = (z - 46) / 28
        px, py = x - (knee[0] + t * (hip[0] - knee[0])), y - (knee[1] + t * (hip[1] - knee[1]))
        zz = np.clip(z, 38, 78)
        d = np.sqrt(px * px + py * py) - lr(zz) - legmap(np.arctan2(px, -py) * 8, z) * np.clip((80 - z) / 6, 0, 1)
        return smax(smax(d, 41 - z, .5), z - 78, 3) * .8
    put(thigh, (min(hip[0], knee[0]) - 15, -24, 40), (max(hip[0], knee[0]) + 15, 12, 79), 2)
    tube([knee, heel, (heel[0], heel[1], 15)], [3.9, 3.7, 4.6], 1.2)
    for z0 in np.arange(22, 45, 2.7):                              # Hornschilde
        c = heel + (knee - heel) * (z0 - 21) / 25
        ell(c, (4.45, 4.45, 1.25), .5)
    for ang, L in ((-34, 15), (0, 17), (34, 15), (180, 10)):
        t = np.radians(ang + s * 9)
        o = np.array([np.sin(t), -np.cos(t), 0])
        b = np.array([heel[0], heel[1], 0])
        q = lambda d, z: b + o * d + [0, 0, z]
        tube([q(0, 19), q(L * .35, 20), q(L * .72, 18), q(L * .9, 16.5)], [3.6, 3.2, 2.9, 2.6], 1., n=12)
        for d in (.32, .52, .72):
            ell(q(L * d, 20.3 - 3 * d), (2.9, 2.9, 2.5), .6)
        tube([q(L * .88, 17.5), q(L * 1.1, 18.2), q(L * 1.3, 16), q(L * 1.38, 12.5)], [2.5, 2.1, 1.4, .8], .3, n=12)


both(leg)

# ---------- 4. Kopf ----------
HC = np.array([0, -2, 141.])
head = Feathers(-70, 70, 110, 175)
for i, tip in enumerate(np.arange(118, 160, 3.4)):
    head.row(tip, 7.5, 2.3, 1.1, shift=.5 * (i % 2), barb=.1)


def headsdf(x, y, z):
    r = np.array([21., 18.5, 17.5])
    a, b, e = x / r[0], (y - HC[1]) / r[1], (z - HC[2]) / r[2]
    k0 = np.sqrt(a * a + b * b + e * e)
    k1 = np.sqrt((a / r[0])**2 + (b / r[1])**2 + (e / r[2])**2) + 1e-6
    th = np.arctan2(x, -(y - HC[1]))
    m = np.clip(np.clip((np.abs(th) - .95) / .15, 0, 1) + np.clip((z - 149) / 2, 0, 1), 0, 1) * np.clip((158 - z) / 3, 0, 1)
    return k0 * (k0 - 1) / k1 - head(th * 19, z) * m


put(headsdf, HC - 22, HC + 22, 3)


def disc(s):
    """Gesichtsschleier: flache Schale mit Strahlen und Federkranz."""
    c = np.array([s * 8.8, -17.2, 140.5])
    n = np.array([s * .36, -.92, -.06]); n /= np.linalg.norm(n)
    ux = np.cross([0, 0, 1], n); ux /= np.linalg.norm(ux)
    uz = np.cross(n, ux)

    def fn(x, y, z):
        px, py, pz = x - c[0], y - c[1], z - c[2]
        d = px * n[0] + py * n[1] + pz * n[2]
        a = px * ux[0] + py * ux[1] + pz * ux[2]
        b = px * uz[0] + py * uz[1] + pz * uz[2]
        rr, an = np.sqrt(a * a + (b * .9)**2), np.arctan2(b, a)
        ray = .5 * np.cos(an * 26) * np.clip((rr - 4.5) / 3, 0, 1)
        rim = 1.5 * np.exp(-((rr - 10.8) / 1.5)**2) * (1 + .35 * np.cos(an * 26))
        surf = .9 - 2.2 * np.clip(1 - rr / 11, 0, 1)**1.3 + rim + ray * .7
        return smax(smax(d - surf, -d - 7, .5), rr - 12.2, 1.2) * .75
    put(fn, c - 15, c + 15, .8)
    e = c + n * .1
    ell(e, (5.3, 5.3, 5.3), .3)                                     # Auge
    # Iris-Ring und Pupille
    f = e + n * 5.3
    ring = [e + 5.3 * (np.cos(.62) * n + np.sin(.62) * (np.cos(t) * ux + np.sin(t) * uz)) for t in np.linspace(0, 2 * np.pi, 41)]
    tube(ring, [.45] * 41, .15, cut=True)
    tube([f + uz * 2.1 - n * .5, f, f - uz * 2.1 - n * .5], [.35, .95, .35], .1, cut=True)


both(disc)


def brow(s):
    """Zornige Braue, die in ein gedrehtes Federhorn ausläuft."""
    p = [(s * 2, -25, 140.3), (s * 8, -24.2, 145), (s * 14.5, -18.8, 151.5), (s * 19, -11, 160),
         (s * 23, -5.5, 170), (s * 23.5, -3.5, 180), (s * 20, -4.5, 190)]
    tube(p, [2, 2.8, 3.8, 4.7, 3.9, 2.5, .7], 1., n=90)
    q = P(np.linspace(0, 1, 7), np.array(p))
    rq = P(np.linspace(0, 1, 7), [1.9, 2.9, 4, 4.7, 3.9, 2.5, .7])
    for t in np.linspace(.44, .93, 13):                            # Wülste am Horn
        a, b = q(t - .012), q(t + .012)
        tube([a, b], [rq(t) + .75] * 2, .35)
    for i in range(3):                                            # Brauenfedern
        a = np.array(p[1]) * (1 - i * .4) + np.array(p[2]) * i * .4
        tube([a + [0, 0, .5], a + [s * 3.5, -1.0, 3.2], a + [s * 7.5, 1.5, 7.5]], [2.1, 1.5, .6], .5)


both(brow)
# Schnabel
tube([(0, -18, 142), (0, -24, 140.5), (0, -27.6, 136.2), (0, -27.4, 131.5), (0, -25.6, 127.8)], [3.6, 3.8, 3.1, 1.9, .7], 1., n=20)
tube([(0, -18, 133), (0, -23.3, 131), (0, -24.3, 129)], [3.4, 2.1, 1.2], .8)
both(lambda s: tube([(s * 2.6, -28.3, 139.6), (s * 3.4, -26, 140.4)], [.7, .7], .2, cut=True))
# ---------- 5. Krone ----------
KC = np.array([0, .5, 155.])


def crown(x, y, z):
    px, py, h = x - KC[0], y - KC[1], z - KC[2]
    r, an = np.sqrt(px * px + py * py), np.arctan2(px, -py)
    rs = 11.2 + .14 * np.clip(h, 0, 30) + .012 * np.clip(h, 0, 30)**2
    w = np.abs(((an * 8 / (2 * np.pi) + .5) % 1) - .5) * 2             # 0 = Zackenmitte
    top = 7 + 12 * (1 - w)**1.5
    band = .8 * np.exp(-((h - 1.5) / 1.2)**4) + .6 * np.exp(-((h - 6.6) / .8)**4)
    return smax(smax(np.abs(r - rs) - 1.35 - band, h - top, .5), -h - 6, .5) * .7


put(crown, KC - [19, 19, 6], KC + [19, 19, 22], .5)
ell(KC + [0, 0, -1], (11.5, 11.5, 5), 1)
for i in range(8):
    t = i * np.pi / 4
    o = np.array([np.sin(t), -np.cos(t), 0])
    ell(KC + o * 17.7 + [0, 0, 18.6], (2.1, 2.1, 2.3), .5)
    ell(KC + o * 13.3 + [0, 0, 4.2], (1.7, 1.7, 2), .2)


# ---------- 6. Sternamulett ----------
def star(px, pz, R, n=8, q=.42):
    an = np.arctan2(px, pz)
    r = np.sqrt(px * px + pz * pz)
    w = np.abs(((an * n / (2 * np.pi) + .5) % 1) - .5) * 2
    return r - R * (1 - (1 - q) * w**.7), w, r


def amulet(x, y, z):
    px, pz = x, z - 100
    d, w, r = star(px, pz, 9.)
    face = -26.5 - 1.6 * np.clip(1 - r / 9, 0, 1) - .9 * (1 - w)
    return smax(smax(d * .6, face - y, .4), y + 20, .4) * .8


put(amulet, (-10, -31, 90), (10, -19, 110), .3)
ell((0, -28.6, 100), (2.3, 2, 2.3), .2)
for s in (-1, 1):
    for t in np.linspace(0, 1, 13):
        th = t * 1.25
        zz = 108 + 13 * t**1.3
        rr = float(br(zz)) / .8 * .8 + 2.1
        ell((s * rr * np.sin(th), float(bc(zz)) - .92 * rr * np.cos(th), zz), (1.35, 1.35, 1.35), .3)

# ---------- 7. Sockel ----------
RB, HB = 47., 13.
SC = 12
W_, H_ = int(2 * np.pi * RB * SC), int(9 * SC)
im = Image.new("L", (W_, H_), 0)
dr = ImageDraw.Draw(im)
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", int(8.2 * SC))


def spaced(txt, cx, gap):
    w = [dr.textlength(c, font=font) for c in txt]
    x = cx - (sum(w) + gap * (len(txt) - 1)) / 2
    for c, l in zip(txt, w):
        dr.text((x, H_ / 2), c, font=font, fill=255, anchor="lm")
        x += l + gap


def drawstar(cx, R, n):
    a = np.arange(2 * n) * np.pi / n
    r = np.where(np.arange(2 * n) % 2, R * .42, R)
    dr.polygon([(cx + q * np.sin(t), H_ / 2 - q * np.cos(t)) for q, t in zip(r, a)], fill=255)


mm = lambda deg: W_ / 2 + deg / 360 * W_
spaced("STOLAS", mm(0), 1.6 * SC)
for s in (-1, 1):
    drawstar(mm(s * 37), 3.6 * SC, 8)
# Mondphasen rundum, hinten der Vollmond
for i, d in enumerate(np.arange(56, 181, 31)):
    for s in (-1, 1):
        cx, R, c = mm(s * d) % W_, 3.5 * SC, H_ / 2
        for w in (0, W_, -W_):
            dr.ellipse((cx + w - R, c - R, cx + w + R, c + R), fill=255)
            if i < 4:
                o = s * R * (.55 + .42 * i)
                dr.ellipse((cx + w - R + o, c - R, cx + w + R + o, c + R), fill=0)
        if i < 4:
            drawstar(mm(s * (d + 15.5)), 1.9 * SC, 4)
relief = gaussian_filter(np.asarray(im, np.float32) / 255, .12 * SC)
g = np.random.default_rng(7)
waves = [(g.uniform(.12, .55, 2) * g.choice([-1, 1], 2), g.uniform(0, 6.3)) for _ in range(9)]


def base(x, y, z):
    r, an = np.sqrt(x * x + y * y), np.arctan2(x, -y)
    col = (an / (2 * np.pi) + .5) * (W_ - 1)
    row = (HB / 2 - z + 4.5) * SC
    c2, r2 = np.broadcast_arrays(col, row)
    h = map_coordinates(relief, [r2, c2], order=1, mode="constant")
    lip = 1.3 * np.clip((np.abs(z - HB / 2) - 4.5) / .9, 0, 1)
    side = r - (RB - 1.3) - np.maximum(lip, h * 1.)
    cyl = smax(smax(side, z - HB, .8), -z, .5)
    # Felsiger Hügel
    nse = sum(np.abs(np.sin(x * w[0] + y * w[1] + p)) for w, p in waves) / 9
    top = HB - .5 + 4.6 * np.clip(1 - (r / 43.5)**3, 0, 1) * (.35 + nse)
    rock = smax((z - top) * .75, r - 43.5, .8)
    return smin(cyl, smax(rock, 5 - z, 0), .4)


put(base, (-49, -49, -1), (49, 49, 22), .8)

# ---------- Netz ----------
if "--raster" in sys.argv:
    np.save("raster.npy", F < 0)
F[:, :, AX[2] < 0] = np.maximum(F[:, :, AX[2] < 0], .3)
F[:, :, 0] = 1
v, f, _, _ = marching_cubes(F, 0., spacing=(VOX,) * 3)
m = trimesh.Trimesh(v + LO, f[:, ::-1])
if m.volume < 0:
    m.invert()
parts = m.split(only_watertight=False)
parts = sorted(parts, key=lambda p: -abs(p.volume))
print("Teile:", len(parts), [(round(p.volume, 1), p.bounds.round(0).tolist()) for p in parts[1:8]])
m = parts[0]
m.vertices[:, 2] = np.maximum(m.vertices[:, 2], 0)
m.vertices[:, 2] -= m.vertices[:, 2].min()
if "--roh" not in sys.argv:
    import manifold3d as mf
    M = mf.Manifold(mf.Mesh(np.asarray(m.vertices, np.float32), np.asarray(m.faces, np.uint32)))
    print("Manifold:", M.status())
    for tol in (.02, .03, .04, .05, .06, .08):                    # bis das Netz handlich ist
        Q = M.simplify(tol)
        if Q.num_tri() < 600000:
            break
    print("Toleranz", tol, Q.status())
    o = Q.to_mesh()
    m = trimesh.Trimesh(o.vert_properties[:, :3], o.tri_verts, process=False)
print("Dreiecke", len(m.faces), "dicht", m.is_watertight, "Größe", m.extents.round(1), "cm3", round(m.volume / 1000, 1))
m.export(OUT)
