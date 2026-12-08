"""Small geometry drawing helpers for proof worksheets (screen coords, y down)."""
import math
from lib import line, text, svg

HAT_CSS = (".h{position:relative;display:inline-block}.h::before{content:'^';position:absolute;left:0;right:0;"
           "text-align:center;top:-.62em;font-size:.85em;font-weight:400}"
           "table.prf{border-collapse:collapse;margin:1mm 0 2mm 0;width:100%}table.prf td{padding:1.2mm 1.5mm;vertical-align:bottom}"
           "table.prf td.n{width:7mm;text-align:right;font-weight:700}table.prf td.s{width:40%;border-bottom:1px dotted #777}"
           "table.prf td.r{border-bottom:1px dotted #777}table.prf td.lab{width:46mm;white-space:nowrap;font-weight:700;vertical-align:top}"
           ".call{font-size:10.5pt;color:#2b5cb8}.fill{color:#1a5e20;font-weight:700}")


def ang(s):
    """angle name with a hat on the middle letter, as the school writes it: ang('ABC') -> AB̂C"""
    return f'{s[0]}<span class="h">{s[1]}</span>{s[2]}'


def tri(s):
    return '△' + s


def P(x, y):
    return (float(x), float(y))


def seg(a, b, w=1.8, dash=None):
    return line(a[0], a[1], b[0], b[1], w, dash)


def poly(*pts, close=True):
    s = ''.join(seg(pts[i], pts[i + 1]) for i in range(len(pts) - 1))
    return s + (seg(pts[-1], pts[0]) if close else '')


def lab(p, s, dx=0, dy=0, fs=15):
    return text(p[0] + dx, p[1] + dy + 5, s, fs)


def ticks(a, b, n=1, size=7, gap=4):
    """n equal-length tick marks across the middle of segment ab"""
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; nx, ny = -uy, ux
    out = ''
    for k in range(n):
        o = (k - (n - 1) / 2) * gap
        cx, cy = mx + ux * o, my + uy * o
        out += line(cx - nx * size, cy - ny * size, cx + nx * size, cy + ny * size, 1.4)
    return out


def _dir(v, p):
    return math.atan2(-(p[1] - v[1]), p[0] - v[0])  # math angle (y up)


def angmark(v, p1, p2, r=18, n=1, label=None, lr=None, fs=14):
    """arc(s) at vertex v between rays v->p1 and v->p2 (the smaller angle)"""
    a1, a2 = _dir(v, p1), _dir(v, p2)
    d = (a2 - a1) % (2 * math.pi)
    if d > math.pi:
        a1, a2 = a2, a1; d = 2 * math.pi - d
    out = ''
    for k in range(n):
        rr = r + 4 * k
        x1, y1 = v[0] + rr * math.cos(a1), v[1] - rr * math.sin(a1)
        x2, y2 = v[0] + rr * math.cos(a1 + d), v[1] - rr * math.sin(a1 + d)
        out += f'<path d="M{x1:.1f},{y1:.1f} A{rr},{rr} 0 0 0 {x2:.1f},{y2:.1f}" fill="none" stroke="#000" stroke-width="1.3"/>'
    if label:
        m = a1 + d / 2; R = lr or r + 16
        out += text(v[0] + R * math.cos(m), v[1] - R * math.sin(m) + 5, label, fs)
    return out


def right(v, p1, p2, s=10):
    """right-angle square at v"""
    def u(p):
        dx, dy = p[0] - v[0], p[1] - v[1]; L = math.hypot(dx, dy); return dx / L, dy / L
    (ax, ay), (bx, by) = u(p1), u(p2)
    q1 = (v[0] + ax * s, v[1] + ay * s); q2 = (v[0] + ax * s + bx * s, v[1] + ay * s + by * s); q3 = (v[0] + bx * s, v[1] + by * s)
    return f'<path d="M{q1[0]:.1f},{q1[1]:.1f} L{q2[0]:.1f},{q2[1]:.1f} L{q3[0]:.1f},{q3[1]:.1f}" fill="none" stroke="#000" stroke-width="1.3"/>'


def carc(c, r, through, span=22, w=1.2):
    """a short construction arc of circle (c, r) centred on the direction of point `through` (span degrees each side)"""
    a = math.degrees(_dir(c, through))
    a1, a2 = math.radians(a - span), math.radians(a + span)
    x1, y1 = c[0] + r * math.cos(a1), c[1] - r * math.sin(a1)
    x2, y2 = c[0] + r * math.cos(a2), c[1] - r * math.sin(a2)
    return f'<path d="M{x1:.1f},{y1:.1f} A{r:.1f},{r:.1f} 0 0 0 {x2:.1f},{y2:.1f}" fill="none" stroke="#555" stroke-width="{w}"/>'


def dist(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


def onray(v, p, r):
    dx, dy = p[0] - v[0], p[1] - v[1]; L = math.hypot(dx, dy); return (v[0] + dx / L * r, v[1] + dy / L * r)


def circ_int(c1, r1, c2, r2, pick='up'):
    """intersection of two circles; pick 'up' (smaller y) / 'down' / 'left' / 'right'"""
    d = dist(c1, c2); a = (r1 * r1 - r2 * r2 + d * d) / (2 * d); h = math.sqrt(max(r1 * r1 - a * a, 0))
    xm = c1[0] + a * (c2[0] - c1[0]) / d; ym = c1[1] + a * (c2[1] - c1[1]) / d
    p1 = (xm + h * (c2[1] - c1[1]) / d, ym - h * (c2[0] - c1[0]) / d)
    p2 = (xm - h * (c2[1] - c1[1]) / d, ym + h * (c2[0] - c1[0]) / d)
    key = {'up': lambda p: p[1], 'down': lambda p: -p[1], 'left': lambda p: p[0], 'right': lambda p: -p[0]}[pick]
    return min((p1, p2), key=key)


def dot(p, r=2.6):
    return f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{r}" fill="#000"/>'


def ray(a, b, ext=1.0):
    """segment from a through b, extended by ext * |ab| past b, with an arrow head"""
    dx, dy = b[0] - a[0], b[1] - a[1]; e = (b[0] + dx * ext, b[1] + dy * ext)
    L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
    h = line(e[0], e[1], e[0] - ux * 9 + uy * 5, e[1] - uy * 9 - ux * 5, 1.4) + line(e[0], e[1], e[0] - ux * 9 - uy * 5, e[1] - uy * 9 + ux * 5, 1.4)
    return seg(a, e) + h, e


def parmark(a, b, n=1):
    """parallel arrow(s) at the middle of ab, pointing a->b"""
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
    out = ''
    for k in range(n):
        cx, cy = mx + ux * 6 * k, my + uy * 6 * k
        out += line(cx - ux * 8 + uy * 5, cy - uy * 8 - ux * 5, cx, cy, 1.4) + line(cx - ux * 8 - uy * 5, cy - uy * 8 + ux * 5, cx, cy, 1.4)
    return out


def fig(w, h, body, note=True):
    return svg(w, h, body, note)
