"""Statistics figures for the paper sheets and mocks (10 Dec 2026): histogram with class boundaries, dot plot."""
from lib import line, text


def hist(classes, freqs, xlab, ylab='ความถี่', W=440, Hh=290, ystep=2, svgwrap=True):
    """classes: list of (lo, hi) integer class limits, equal width; bars drawn from boundary to boundary.
    Returns an <svg> string (no wrapper div) unless svgwrap is False."""
    x0, y0, x1, y1 = 62, Hh - 52, W - 18, 22
    n = len(classes); top = max(freqs); top = top + (ystep - top % ystep) % ystep + ystep
    bw = (x1 - x0 - 10) / n; sy = (y0 - y1) / top
    b = line(x0, y0, x1, y0, 1.4) + line(x0, y0, x0, y1, 1.4)
    for v in range(0, top + 1, ystep):
        y = y0 - v * sy
        b += line(x0 - 5, y, x0, y, 1.2) + text(x0 - 9, y + 5, str(v), 13, 'end')
        if v: b += line(x0, y, x1 - 4, y, 0.5, '3,3')
    for i, ((lo, hi), f) in enumerate(zip(classes, freqs)):
        xa = x0 + 5 + i * bw
        b += (f'<rect x="{xa:.1f}" y="{y0 - f * sy:.1f}" width="{bw:.1f}" height="{f * sy:.1f}" fill="#d9e4f5" '
              f'stroke="#000" stroke-width="1.3"/>')
        b += text(xa + bw / 2, y0 + 19, f'{lo}–{hi}', 12.5)
    b += text((x0 + x1) / 2, y0 + 42, xlab, 13.5)
    b += (f'<text x="16" y="{(y0 + y1) / 2:.1f}" font-size="13.5" text-anchor="middle" '
          f'transform="rotate(-90 16 {(y0 + y1) / 2:.1f})">{ylab}</text>')
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {Hh}" width="{W}" height="{Hh}" '
         f'style="font-family:Sarabun,sans-serif;font-size:14px">{b}</svg>')
    return s


def dotplot(values, counts, xlab, W=420, Hh=230):
    x0, x1, y0 = 30, W - 20, Hh - 58
    step = (x1 - x0 - 30) / (len(values) - 1)
    b = line(x0 - 10, y0, x1, y0, 1.4)
    for i, (v, c) in enumerate(zip(values, counts)):
        x = x0 + 15 + i * step
        b += line(x, y0, x, y0 + 6, 1.2) + text(x, y0 + 24, str(v), 15)
        for k in range(c):
            b += f'<circle cx="{x:.1f}" cy="{y0 - 14 - 18 * k:.1f}" r="7" fill="#000"/>'
    b += text((x0 + x1) / 2, y0 + 48, xlab, 14)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {Hh}" width="{W}" height="{Hh}" '
            f'style="font-family:Sarabun,sans-serif;font-size:15px">{b}</svg>')
