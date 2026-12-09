"""Solubility-curve figure (straight segments between table points, so values read exactly at the grid)."""
from lib import svgw, text, line


def curve(pts, name, ymax=None, xs=(0, 20, 40, 60, 80, 100), mark=None, cls='m'):
    """pts: [(°C, g per 100 g water)], drawn on a grid; mark: (°C, g) dot with dashed guides."""
    ymax = ymax or (max(y for _, y in pts) // 20 + 1) * 20
    W, H, L, B, R, T = 460, 330, 62, 290, 440, 20
    X = lambda c: L + (c - xs[0]) / (xs[-1] - xs[0]) * (R - L)
    Y = lambda g: B - g / ymax * (B - T)
    s = ''
    for g in range(0, ymax + 1, 10):
        s += line(L, Y(g), R, Y(g), 0.5 if g % 20 else 0.9) + (text(L - 8, Y(g) + 5, str(g), 13, 'end') if g % 20 == 0 else '')
    for c in range(xs[0], xs[-1] + 1, 10):
        s += line(X(c), T, X(c), B, 0.5 if c % 20 else 0.9) + (text(X(c), B + 18, str(c), 13) if c % 20 == 0 else '')
    s = s.replace('stroke="#000" stroke-width="0.5"', 'stroke="#bbb" stroke-width="0.5"').replace('stroke="#000" stroke-width="0.9"', 'stroke="#888" stroke-width="0.9"')
    s += line(L, B, R, B, 1.6) + line(L, B, L, T, 1.6)
    d = ' '.join(f'{"M" if i == 0 else "L"}{X(c):.1f},{Y(g):.1f}' for i, (c, g) in enumerate(pts))
    s += f'<path d="{d}" fill="none" stroke="#1f4fa8" stroke-width="3"/>'
    for c, g in pts:
        s += f'<circle cx="{X(c):.1f}" cy="{Y(g):.1f}" r="3.5" fill="#1f4fa8"/>'
    lc, lg = pts[-1]
    s += text(X(lc) - 6, Y(lg) - 10, name, 15, 'end', True)
    if mark:
        c, g = mark
        s += line(L, Y(g), X(c), Y(g), 1.2, '5,4') + line(X(c), Y(g), X(c), B, 1.2, '5,4') + f'<circle cx="{X(c):.1f}" cy="{Y(g):.1f}" r="5" fill="#c0392b"/>'
    s += text((L + R) / 2, B + 36, 'อุณหภูมิ (°C)', 13)
    s += f'<text x="16" y="{(T + B) / 2:.0f}" font-size="13" text-anchor="middle" transform="rotate(-90 16 {(T + B) / 2:.0f})">กรัม ต่อน้ำ 100 g</text>'
    return svgw(W, H + 12, s, cls)
