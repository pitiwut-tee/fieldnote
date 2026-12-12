"""Shared helpers for the paper/iPad "ชุดเขียน" worksheets (A4, write-on PDF)."""
import math, os, re, subprocess

FONTDIR = '/home/claude/work/paper/node_modules/@fontsource/sarabun/files'


def fontcss():
    css = ''
    for w in (400, 700):
        for sub, rng in (('thai', 'U+0E01-0E5B,U+200C-200D,U+25CC'), ('latin', 'U+0000-00FF,U+2000-206F,U+2190-22FF')):
            css += (f"@font-face{{font-family:Sarabun;font-weight:{w};src:url('file://{FONTDIR}/sarabun-{sub}-{w}-normal.woff2')"
                    f" format('woff2');unicode-range:{rng}}}")
    return css


CSS = """
@page { size: A4; margin: 13mm 14mm 13mm 14mm; }
body { font-family: Sarabun, Loma, sans-serif; font-size: 13.5pt; line-height: 1.6; color: #000; margin: 0; }
.page { page-break-after: always; position: relative; } .page:last-child { page-break-after: auto; }
.hdr { display: flex; justify-content: space-between; font-size: 10pt; color: #444; border-bottom: 1px solid #999; margin-bottom: 3mm; }
h1 { font-size: 19pt; margin: 0 0 2mm; } h2 { font-size: 15pt; margin: 3mm 0 2mm; }
.box { border: 1.6px solid #000; border-radius: 3mm; padding: 2.5mm 4mm; margin: 2.5mm 0; }
.idea { background: #f1f6ff; border-color: #2b5cb8; }
.start { background: #fff8e6; border-color: #b8860b; }
.trap { background: #fff0f0; border-color: #c0392b; }
.q { margin: 2mm 0; } .q b.n { font-size: 15pt; }
table.t { border-collapse: collapse; margin: 2mm 0; } table.t td, table.t th { border: 1.2px solid #000; padding: 1mm 3mm; text-align: center; }
table.pf { border-collapse: collapse; width: 100%; margin: 2mm 0; }
table.pf td { padding: 1.6mm 2mm; vertical-align: bottom; border-bottom: 1px dotted #666; }
table.pf td.w { width: 16mm; border-bottom: none; font-weight: 700; } table.pf th { text-align: left; font-size: 11pt; color: #444; }
.step { margin: 1mm 0 1mm 4mm; } .ans { font-weight: 700; }
.blank { display: inline-block; min-width: 22mm; border-bottom: 1.4px solid #000; height: 1.1em; vertical-align: bottom; }
.blank.l { min-width: 55mm; }
.space { margin: 2mm 0; overflow: hidden; }
/* 12 Dec 2026 (father, photo of a PDF): ruled lines drawn as a CSS gradient came out uneven in PDF viewers, and the dashed box
   around them looked odd. Now a write-in area is plain lines only: real elements, 11 mm apart, #888, like the feedback page
   she liked. space(mm, draw=True) is still a dashed blank box for drawing a figure; td.wr cells get the same real lines. */
.rl div, td.wr div.rl1 { height: 11mm; border-bottom: 1px solid #888; }
.space.draw { border: 1.2px dashed #888; border-radius: 2mm; }
.feel { font-size: 12pt; margin-top: 1.5mm; } .small { font-size: 11pt; color: #333; }
.fig { margin: 1mm 0; } .fig svg { width: 80mm; height: auto; }
.timebox { display: inline-block; border: 1.4px solid #000; width: 30mm; height: 9mm; vertical-align: middle; margin: 0 3mm; }
.lines div { border-bottom: 1px solid #888; height: 11mm; }
.k { font-size: 11.5pt; line-height: 1.5; } .k h2 { font-size: 13.5pt; border-bottom: 1px solid #000; }
"""

FEEL = '<div class="feel">ข้อนี้ฉันรู้สึกว่า (วงหรือขีดเส้นใต้ 1 คำ): เข้าใจ · ไม่แน่ใจ · ไม่รู้จะเริ่มยังไง</div>'

START = ('<div class="box start"><b>เริ่มเขียนได้ทันที 4 อย่าง (คิดไม่ออกก็เขียน 4 อย่างนี้ก่อน ได้คะแนนบางส่วนแน่นอน ห้ามปล่อยว่าง)</b><br>'
         '① เขียนสิ่งที่โจทย์ให้ พร้อมหน่วย &nbsp; ② วาดรูปหรือทำตาราง &nbsp; ③ เขียนว่าโจทย์ถามอะไร &nbsp; '
         '④ เขียนกฎหรือสูตรที่เกี่ยวข้อง</div>')


def page(hdr, body):
    return f'<div class="page"><div class="hdr"><span>{hdr[0]}</span><span>{hdr[1]}</span></div>{body}</div>'


def _wr(m):
    h = re.search(r'height:\s*(\d+)mm', m.group(1) or '')
    n = max(1, int(h.group(1)) // 11) if h else 2
    return f'<td class="wr"{m.group(1) or ""}>' + '<div class="rl1"></div>' * n + '</td>'


def doc(title, pages):
    body = re.sub(r'<td class="wr"((?: style="[^"]*")?)></td>', _wr, "".join(pages))
    return (f'<!DOCTYPE html><html lang="th"><head><meta charset="utf-8"><title>{title}</title>'
            f'<style>{fontcss()}{CSS}</style></head><body>{body}</body></html>')


def space(mm, draw=False):
    """write-in area = plain ruled lines 11 mm apart (no box); draw=True = dashed blank box for drawing a figure"""
    if draw:
        return f'<div class="space draw" style="height:{mm}mm"></div>'
    return f'<div class="space rl">' + '<div></div>' * max(1, int(mm // 11)) + '</div>'


def to_pdf(files):
    js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
          "for(const f of process.argv.slice(1)){await p.goto('file://'+f);await p.waitForTimeout(500);"
          "await p.pdf({path:f.replace(/\\.html$/,'.pdf'),format:'A4',preferCSSPageSize:true});}await b.close();})();")
    subprocess.run(['node', '-e', js] + [os.path.abspath(x) for x in files], check=True, cwd=os.path.dirname(os.path.abspath(__file__)))


# ---------- geometry figures (screen coords, y down) ----------
def _pt(cx, cy, r, deg):  # deg: math angle, counter-clockwise, y up
    a = math.radians(deg); return cx + r * math.cos(a), cy - r * math.sin(a)


def arc(cx, cy, r, a1, a2, label=None, lr=None, fs=15, dbl=False):
    """angle arc from math angle a1 to a2 (counter-clockwise)."""
    x1, y1 = _pt(cx, cy, r, a1); x2, y2 = _pt(cx, cy, r, a2)
    large = 1 if (a2 - a1) % 360 > 180 else 0
    s = f'<path d="M{x1:.1f},{y1:.1f} A{r},{r} 0 {large} 0 {x2:.1f},{y2:.1f}" fill="none" stroke="#000" stroke-width="1.3"/>'
    if label:
        mid = a1 + ((a2 - a1) % 360) / 2; lx, ly = _pt(cx, cy, lr or r + 17, mid)
        s += f'<text x="{lx:.1f}" y="{ly + 5:.1f}" text-anchor="middle" font-size="{fs}">{label}</text>'
    return s


def line(x1, y1, x2, y2, w=1.8, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#000" stroke-width="{w}"{d}/>'


def arrow_mark(x, y):  # parallel arrow head pointing right
    return line(x - 8, y - 5, x, y, 1.4) + line(x - 8, y + 5, x, y, 1.4)


def text(x, y, s, fs=15, anchor='middle', bold=False):
    b = ' font-weight="700"' if bold else ''
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{fs}"{b}>{s}</text>'


def svg(w, h, body, note=True):
    n = text(w - 6, h - 6, 'รูปไม่ได้วาดตามสเกล', 11, 'end') if note else ''
    return (f'<div class="fig"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'style="font-family:Sarabun,sans-serif">{body}{n}</svg></div>')


# ---------- added 9 Dec 2026: card-style blocks (one example through, question before the new word) ----------
CSS2 = """
.say { border-left: 4px solid #2b5cb8; padding: 1mm 0 1mm 4mm; margin: 2.5mm 0; }
.ask { border-left: 4px solid #b8860b; background: #fff8e6; padding: 1mm 3mm 1mm 4mm; margin: 2.5mm 0; }
.if { border-left: 4px solid #c0392b; background: #fff0f0; padding: 1mm 3mm 1mm 4mm; margin: 2.5mm 0; font-size: 12.5pt; }
.new { background: #eef9ee; border-color: #2e8b57; }
.calc { border-collapse: collapse; margin: 1.5mm 0 1.5mm 4mm; } .calc td { padding: 0.6mm 3mm; border-bottom: 1px dotted #999; }
.calc td.s { color: #555; font-size: 11pt; width: 26mm; white-space: nowrap; }
.min { font-size: 10.5pt; color: #555; float: right; }
.fig.w svg { width: 150mm; } .fig.m svg { width: 105mm; }
table.plan { border-collapse: collapse; width: 100%; margin: 2mm 0; font-size: 12.5pt; }
table.plan td, table.plan th { border: 1.2px solid #000; padding: 1.2mm 2mm; vertical-align: top; }
table.plan th { background: #f3f3f3; }
.mc { margin: 1.5mm 0 1.5mm 6mm; } .mc span { display: inline-block; min-width: 40mm; margin-right: 4mm; }
"""
_doc0 = doc


def doc(title, pages):  # noqa: F811  (same page format, plus the card-style blocks)
    return _doc0(title, pages).replace('</style>', CSS2 + '</style>', 1)


def svgw(w, h, body, cls='w', note=False):
    return svg(w, h, body, note).replace('class="fig"', f'class="fig {cls}"', 1)


def calc(rows):
    return '<table class="calc">' + ''.join(f'<tr><td class="s">{a}</td><td>{b}</td></tr>' for a, b in rows) + '</table>'
