"""Exact geometry diagrams for the Theorem of the day.

Build a figure with computed coordinates (so every concurrency/concyclicity in the
picture is genuinely true), then call fig.svg() to get an inline SVG string.

    from geo_svg import *
    A,B,C = P(0,3), P(-2.6,-1), P(3,-1)
    f = Fig()
    f.poly([A,B,C]); f.circle(circum(A,B,C), accent=True)
    f.pt(A,'A','n'); ...
    svg = f.svg(width=360)

Colours: ink = currentColor (works in light and dark), accent = clay, soft = grey.
"""
import math

class P(tuple):
    def __new__(cls, x, y): return tuple.__new__(cls, (float(x), float(y)))
    x = property(lambda s: s[0]); y = property(lambda s: s[1])
    def __add__(s, o): return P(s[0]+o[0], s[1]+o[1])
    def __sub__(s, o): return P(s[0]-o[0], s[1]-o[1])
    def __mul__(s, k): return P(s[0]*k, s[1]*k)
    __rmul__ = __mul__

def dist(a, b): return math.hypot(a[0]-b[0], a[1]-b[1])
def mid(a, b): return P((a[0]+b[0])/2, (a[1]+b[1])/2)
def lerp(a, b, t): return P(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t)
def cross(a, b): return a[0]*b[1]-a[1]*b[0]

def meet(a, b, c, d):
    """Intersection of lines ab and cd."""
    r, s = b-a, d-c
    den = cross(r, s)
    t = cross(c-a, s)/den
    return a + r*t

def foot(p, a, b):
    d = b-a; t = ((p[0]-a[0])*d[0]+(p[1]-a[1])*d[1])/(d[0]**2+d[1]**2)
    return a + d*t

def reflect(p, a, b): f = foot(p, a, b); return P(2*f[0]-p[0], 2*f[1]-p[1])

def circum(a, b, c):
    """Circle through a, b, c as (centre, radius)."""
    ax, ay = a; bx, by = b; cx, cy = c
    d = 2*(ax*(by-cy)+bx*(cy-ay)+cx*(ay-by))
    ux = ((ax*ax+ay*ay)*(by-cy)+(bx*bx+by*by)*(cy-ay)+(cx*cx+cy*cy)*(ay-by))/d
    uy = ((ax*ax+ay*ay)*(cx-bx)+(bx*bx+by*by)*(ax-cx)+(cx*cx+cy*cy)*(bx-ax))/d
    o = P(ux, uy); return (o, dist(o, a))

def incircle(a, b, c):
    la, lb, lc = dist(b, c), dist(c, a), dist(a, b); s = la+lb+lc
    i = P((la*a[0]+lb*b[0]+lc*c[0])/s, (la*a[1]+lb*b[1]+lc*c[1])/s)
    return (i, dist(i, foot(i, b, c)))

def excentre(a, b, c):
    """Excentre opposite a."""
    la, lb, lc = dist(b, c), dist(c, a), dist(a, b); s = -la+lb+lc
    return P((-la*a[0]+lb*b[0]+lc*c[0])/s, (-la*a[1]+lb*b[1]+lc*c[1])/s)

def orthocentre(a, b, c):
    return meet(a, foot(a, b, c), b, foot(b, c, a))

def line_circle(a, b, circ):
    """Both intersections of line ab with circle (o, r), nearest-to-a first."""
    o, r = circ; d = b-a; f = a-o
    A_ = d[0]**2+d[1]**2; B_ = 2*(f[0]*d[0]+f[1]*d[1]); C_ = f[0]**2+f[1]**2-r*r
    disc = math.sqrt(max(B_*B_-4*A_*C_, 0))
    ts = sorted([(-B_-disc)/(2*A_), (-B_+disc)/(2*A_)], key=abs)
    return [a + d*t for t in ts]

def second(a, b, circ):
    """Second intersection of line ab with a circle through a."""
    pts = line_circle(a, b, circ); return max(pts, key=lambda p: dist(p, a))

def circles_meet(c1, c2):
    (o1, r1), (o2, r2) = c1, c2; d = dist(o1, o2)
    a = (r1*r1-r2*r2+d*d)/(2*d); h = math.sqrt(max(r1*r1-a*a, 0))
    m = o1 + (o2-o1)*(a/d); n = P(-(o2[1]-o1[1])/d, (o2[0]-o1[0])/d)
    return [m + n*h, m - n*h]

def other_meet(c1, c2, known):
    pts = circles_meet(c1, c2); return max(pts, key=lambda p: dist(p, known))

def on_circle(circ, deg):
    o, r = circ; t = math.radians(deg); return P(o[0]+r*math.cos(t), o[1]+r*math.sin(t))

def tangent_meet(circ, p, q):
    """Intersection of tangents at p and q to the circle."""
    o, _ = circ
    return meet(p, p + P(-(p[1]-o[1]), p[0]-o[0]), q, q + P(-(q[1]-o[1]), q[0]-o[0]))

INK, ACC, SOFT, FILL = 'currentColor', '#C6613F', '#9A988E', 'rgba(198,97,63,.10)'

class Fig:
    def __init__(self): self.items = []; self.pts = []
    def _c(self, accent, soft): return ACC if accent else (SOFT if soft else INK)
    def seg(self, a, b, accent=False, soft=False, dash=False, w=None):
        self.items.append(('seg', a, b, self._c(accent, soft), dash, w or (2.2 if accent else 1.4))); self.pts += [a, b]
    def line(self, a, b, ext=0.25, **k):
        d = b-a; self.seg(a - d*ext, b + d*ext, **k)
    def poly(self, ps, accent=False, soft=False, fill=False):
        self.items.append(('poly', list(ps), self._c(accent, soft), fill)); self.pts += list(ps)
    def circle(self, circ, accent=False, soft=False, dash=False, w=None):
        o, r = circ; self.items.append(('circ', o, r, self._c(accent, soft), dash, w or (2.2 if accent else 1.3)))
        self.pts += [P(o[0]-r, o[1]-r), P(o[0]+r, o[1]+r)]
    def pt(self, p, label='', pos='ne', accent=False, hollow=False):
        self.items.append(('pt', p, label, pos, ACC if accent else INK, hollow)); self.pts.append(p)
    def angle(self, v, a, b, r=0.35, accent=True):
        self.items.append(('ang', v, a, b, r, ACC if accent else SOFT))
    def text(self, p, s, accent=False):
        self.items.append(('txt', p, s, ACC if accent else SOFT))
    def svg(self, width=360, pad=0.45):
        xs = [p[0] for p in self.pts]; ys = [p[1] for p in self.pts]
        x0, x1, y0, y1 = min(xs)-pad, max(xs)+pad, min(ys)-pad, max(ys)+pad
        k = width/(x1-x0); H = (y1-y0)*k
        X = lambda p: (p[0]-x0)*k; Y = lambda p: (y1-p[1])*k
        f = lambda v: f'{v:.1f}'
        out = [f'<svg viewBox="0 0 {f(width)} {f(H)}" width="100%" style="max-width:{int(width*1.25)}px" xmlns="http://www.w3.org/2000/svg" font-family="Georgia,serif" font-style="italic" font-size="15">']
        for it in self.items:
            t = it[0]
            if t == 'seg':
                _, a, b, c, dash, w = it
                out.append(f'<line x1="{f(X(a))}" y1="{f(Y(a))}" x2="{f(X(b))}" y2="{f(Y(b))}" stroke="{c}" stroke-width="{w}"{" stroke-dasharray=\"5 4\"" if dash else ""} stroke-linecap="round"/>')
            elif t == 'poly':
                _, ps, c, fill = it
                out.append(f'<polygon points="{" ".join(f(X(p))+","+f(Y(p)) for p in ps)}" fill="{FILL if fill else "none"}" stroke="{c}" stroke-width="1.6" stroke-linejoin="round"/>')
            elif t == 'circ':
                _, o, r, c, dash, w = it
                out.append(f'<circle cx="{f(X(o))}" cy="{f(Y(o))}" r="{f(r*k)}" fill="none" stroke="{c}" stroke-width="{w}"{" stroke-dasharray=\"5 4\"" if dash else ""}/>')
            elif t == 'ang':
                _, v, a, b, r, c = it
                a1 = math.atan2(a[1]-v[1], a[0]-v[0]); b1 = math.atan2(b[1]-v[1], b[0]-v[0])
                d = (b1-a1) % (2*math.pi)
                if d > math.pi: a1, b1, d = b1, a1, 2*math.pi-d
                p1 = P(v[0]+r*math.cos(a1), v[1]+r*math.sin(a1)); p2 = P(v[0]+r*math.cos(a1+d), v[1]+r*math.sin(a1+d))
                out.append(f'<path d="M{f(X(p1))},{f(Y(p1))} A{f(r*k)},{f(r*k)} 0 0 0 {f(X(p2))},{f(Y(p2))}" fill="none" stroke="{c}" stroke-width="1.6"/>')
            elif t == 'txt':
                _, p, s, c = it
                out.append(f'<text x="{f(X(p))}" y="{f(Y(p))}" fill="{c}" font-size="13" text-anchor="middle">{s}</text>')
        for it in self.items:
            if it[0] != 'pt': continue
            _, p, label, pos, c, hollow = it
            out.append(f'<circle cx="{f(X(p))}" cy="{f(Y(p))}" r="3.2" fill="{"var(--bg,#fff)" if hollow else c}" stroke="{c}" stroke-width="1.4"/>')
            if label:
                dx, dy = {'n': (0, -9), 's': (0, 18), 'e': (9, 5), 'w': (-9, 5), 'ne': (7, -7), 'nw': (-7, -7), 'se': (7, 16), 'sw': (-7, 16)}[pos]
                anc = 'start' if 'e' in pos else ('end' if 'w' in pos else 'middle')
                sub = ''
                if '_' in label: label, sub = label.split('_', 1)
                lab = label + (f'<tspan font-size="10" dy="3">{sub}</tspan>' if sub else '')
                out.append(f'<text x="{f(X(p)+dx)}" y="{f(Y(p)+dy)}" fill="{c}" text-anchor="{anc}">{lab}</text>')
        out.append('</svg>')
        return ''.join(out)
