#!/usr/bin/env python3
"""Build the printed checkpoint paper from content/paper/<id>.json.

  python3 tools/paper.py content/paper/cp1.json OUTDIR [--pdf]

Writes OUTDIR/<set id>.html (the student's paper: cover, Part A multiple choice, answer grid, Part B one item per page,
reflection page; optional per-set 'extra' cover bullets, optional paper 'keynote' for the key's first line) and OUTDIR/<paper id>-key.html (teacher key: printed letter, level, subtopic, days since taught, why each
wrong option is tempting, written answers and marking guide). With --pdf also prints both to A4 PDF with Playwright
(node module `playwright`; fonts: Sarabun from the npm package @fontsource/sarabun if found next to OUTDIR or in
/home/claude/work/paper, else the system Thai font). PDFs are never committed (repo rule): send them to the father.

The correct option is stored first (CLAUDE.md rule 8). The printed order is shuffled ONCE here with a fixed seed, and the
answer letters are spread evenly over ก ข ค ง; re-running gives the same paper.
"""
import json, os, random, sys, datetime as dt, subprocess

L = 'กขคง'
LEVEL = {1: 'ระดับ 1 พื้นฐาน', 2: 'ระดับ 2 มาตรฐานโรงเรียน', 3: 'ระดับ 3 แบบฝึกหัด สสวท.', 4: 'ระดับ 4 บอส'}


def order(paper):
    """fixed printed order per MC item: perm[i] = index in file order shown at printed position i"""
    out = {}
    for S in paper['sets']:
        rnd = random.Random(paper['id'] + S['id'])
        mcs = [it for it in S['items'] if not it.get('written')]
        pos = [k % 4 for k in range(len(mcs))]; rnd.shuffle(pos)
        for it, p in zip(mcs, pos):
            rest = [1, 2, 3]; rnd.shuffle(rest)
            perm = rest[:p] + [0] + rest[p:]
            out[(S['id'], it['n'])] = perm
    return out


CSS = """
@page { size: A4; margin: 14mm 14mm 14mm 16mm; }
body { font-family: Sarabun, Loma, sans-serif; font-size: 12.5pt; line-height: 1.55; color: #000; }
h1 { font-size: 19pt; margin: 0 0 4mm; } h2 { font-size: 14pt; margin: 4mm 0 2mm; border-bottom: 1.5px solid #000; }
.page { page-break-after: always; } .page:last-child { page-break-after: auto; }
.hdr { display: flex; justify-content: space-between; font-size: 10pt; border-bottom: 1px solid #999; margin-bottom: 3mm; }
.code { font-size: 22pt; font-weight: 700; border: 2px solid #000; padding: 0 3mm; }
.item { break-inside: avoid; page-break-inside: avoid; margin: 0 0 3mm; padding-top: 2.5mm; }
.q b.n { display: inline-block; min-width: 8mm; }
.opts { margin: 1.2mm 0 0 8mm; } .opt { margin: .4mm 0; }
.work { font-size: 9pt; color: #666; margin-left: 8mm; }
table.dt { border-collapse: collapse; margin: 2mm 0 2mm 8mm; } table.dt td, table.dt th { border: 1px solid #000; padding: 1mm 3mm; text-align: center; }
table.sl { border-collapse: collapse; margin: 2mm 0 2mm 14mm; font-size: 13pt; } table.sl td { padding: .5mm 4mm; } table.sl td:first-child { border-right: 1.5px solid #000; text-align: right; }
table.sl td:last-child { letter-spacing: 2mm; }
.fig { margin: 2mm 0 1mm 8mm; } .fig svg { max-width: 100%; height: auto; }
.box { border: 1.5px solid #000; padding: 3mm 4mm; margin: 3mm 0; }
.timebox { display: inline-block; border: 1.5px solid #000; width: 32mm; height: 10mm; vertical-align: middle; margin: 0 4mm; }
.grid { border-collapse: collapse; width: 100%; font-size: 12pt; } .grid td, .grid th { border: 1px solid #000; padding: 1.2mm 2mm; text-align: center; }
.grid td.c { font-size: 13pt; letter-spacing: 1mm; }
.space { border: 1px dashed #aaa; background-image: repeating-linear-gradient(to bottom, transparent 0, transparent calc(9mm - 0.9px), #a8a8a8 calc(9mm - 0.9px), #a8a8a8 9mm); -webkit-print-color-adjust: exact; print-color-adjust: exact; } /* 9 Dec 2026: ruled write-in space (father) */ .feel { margin-top: 2mm; font-size: 11.5pt; }
.lines div { border-bottom: 1px solid #888; height: 10mm; }
.k { font-size: 10.5pt; line-height: 1.45; } .k .item { margin-bottom: 3mm; border-bottom: 1px solid #ccc; padding-bottom: 2mm; }
.ans { font-weight: 700; font-size: 13pt; } .meta { color: #333; font-size: 9.5pt; } ul { margin: 1mm 0 1mm 5mm; padding-left: 4mm; }
"""


def esc_opts(it, perm):
    return [it['opts'][j] for j in perm]


def figure(it):
    return f'<div class="fig">{it["figSvg"]}</div>' if it.get('figSvg') else ''


def student(paper, S, perm):
    code = S['code']; mcs = [i for i in S['items'] if not i.get('written')]; ws = [i for i in S['items'] if i.get('written')]
    p = []
    # cover
    p.append(f'''<div class="page"><h1>{S["title"]}</h1>
<p>เวลา <b>{S["mins"]} นาที</b> · ตอนที่ 1 ปรนัย {len(mcs)} ข้อ · ตอนที่ 2 เขียนแสดงวิธีทำ {len(ws)} ข้อ</p>
<div class="box">เวลาเริ่ม <span class="timebox"></span> เวลาทำตอนที่ 1 เสร็จ <span class="timebox"></span><br><br>เวลาส่ง <span class="timebox"></span></div>
<h2>ก่อนเริ่ม อ่านสักนิด</h2>
<ul>
<li>ทำข้อไหนก่อนก็ได้ ข้อที่ยังคิดไม่ออก ข้ามไปก่อนแล้วค่อยกลับมา</li>
<li>ตอนที่ 1 วงคำตอบในหน้า <b>กระดาษคำตอบ</b> และวงว่า <b>มั่นใจ / ไม่แน่ใจ / เดา</b> ทุกข้อ ข้อที่ไม่ได้ทำ ใส่ขีด –</li>
<li>เขียนวิธีคิดข้างโจทย์ปรนัยได้เลย (ช่วยให้รู้ว่าคิดถูกตรงไหน)</li>
<li>ถ้าจะเปลี่ยนคำตอบ ขีดฆ่าเส้นเดียว ไม่ต้องลบ</li>
<li>ข้อท้ายๆ ของแต่ละเรื่องยากกว่าข้อสอบโรงเรียน ข้อที่เขียนว่า <b>บอส</b> ยากที่สุด ทำไม่ได้ไม่เป็นไร ด่านนี้ใช้หาว่าเรื่องไหนพร้อมแล้ว เรื่องไหนต้องซ่อมก่อนสอบจริง</li>
<li>ใช้เครื่องคิดเลขไม่ได้ (เหมือนสอบจริง)</li>{''.join(f'<li>{x}</li>' for x in S.get('extra', []))}
</ul></div>''')
    # part A
    body = [f'<div class="hdr"><span>{S["title"]}</span><span>ตอนที่ 1 ปรนัย</span></div>']
    for it in mcs:
        opts = esc_opts(it, perm[(S['id'], it['n'])])
        o = ''.join(f'<div class="opt">{L[k]}. {t}</div>' for k, t in enumerate(opts))
        body.append(f'<div class="item"><div class="q"><b class="n">{it["n"]}.</b>{it["q"]}</div>{figure(it)}<div class="opts">{o}</div></div>')
    p.append('<div class="page">' + ''.join(body) + '</div>')
    # answer grid
    rows = ''.join(f'<tr><td>{it["n"]}</td><td class="c">ก &nbsp; ข &nbsp; ค &nbsp; ง</td><td>มั่นใจ · ไม่แน่ใจ · เดา</td></tr>' for it in mcs)
    p.append(f'''<div class="page"><div class="hdr"><span>{S["title"]}</span><span>กระดาษคำตอบ ตอนที่ 1</span></div>
<h2>กระดาษคำตอบ ตอนที่ 1 (วงคำตอบ 1 ตัว และวงความมั่นใจ 1 คำ)</h2>
<table class="grid"><tr><th>ข้อ</th><th>คำตอบ</th><th>ความมั่นใจ</th></tr>{rows}</table>
<p style="margin-top:4mm">ทำตอนที่ 1 เสร็จแล้ว เขียนเวลาในหน้าแรกด้วยนะ</p></div>''')
    # part B
    for it in ws:
        tag = ' · <b>บอส</b>' if it.get('boss') else ''
        parts = ''.join(f'<div style="margin:1mm 0 0 8mm">{x}</div>' for x in it['parts'])
        note = f'<div style="margin:1mm 0 0 8mm"><i>{it["note"]}</i></div>' if it.get('note') else ''
        proof = ''
        if it.get('proof'):
            proof = ('<div style="margin-top:2mm">กำหนดให้ .................................................... ต้องพิสูจน์ ..........................................</div>'
                     '<table class="grid" style="margin-top:2mm"><tr><th style="width:12mm">ขั้น</th><th>ข้อความ</th><th style="width:62mm">เหตุผล</th></tr>' +
                     ''.join(f'<tr><td>{k}</td><td style="height:9.5mm"></td><td></td></tr>' for k in range(1, 7)) + '</table>')
        if it.get('proof') == 'school':  # 10 Dec 2026: the school's notebook format (numbered lines, reason in brackets)
            proof = ('<div style="margin-top:2mm">กำหนดให้ <span style="display:inline-block;width:150mm;border-bottom:1px dotted #000"></span></div>'
                     '<div style="margin-top:2mm">ต้องการพิสูจน์ว่า <span style="display:inline-block;width:130mm;border-bottom:1px dotted #000"></span></div>'
                     '<div style="margin-top:2mm"><b>พิสูจน์</b> <span style="font-size:10.5pt">(เขียนแบบในสมุด: 1. ข้อความ (เหตุผล) 2. … บรรทัดละข้อ)</span></div>')
        h = 160 - 11 * len(it['parts']) - (50 if it.get('figSvg') else 0) - (28 if '<table' in it['q'] else 0) - len(it['q']) // 25
        if it.get('proof') is True: h = 22
        if it.get('proof') == 'school': h = 98
        p.append(f'''<div class="page"><div class="hdr"><span>{S["title"]} · ตอนที่ 2{tag}</span><span class="code">{code}-{it["n"]}</span></div>
<div class="q">{it["q"]}</div>{figure(it)}{parts}{note}{proof}
<div class="space" style="height:{h}mm;margin-top:3mm"></div>
<div class="feel">ข้อนี้ฉันรู้สึกว่า (วง 1 คำ): &nbsp; เข้าใจ &nbsp; · &nbsp; ไม่แน่ใจ &nbsp; · &nbsp; ไม่รู้จะเริ่มยังไง</div></div>''')
    # reflection
    p.append(f'''<div class="page"><div class="hdr"><span>{S["title"]}</span><span>หน้าสุดท้าย</span></div>
<h2>เขียนสั้นๆ ด้วยคำของเธอเอง</h2>
<p>1) ข้อไหนยากที่สุด และยากตรงไหน</p><div class="lines"><div></div><div></div><div></div></div>
<p style="margin-top:6mm">2) เรื่องไหนที่รู้สึกว่าพร้อมสอบแล้ว เรื่องไหนอยากให้ช่วยซ่อม</p><div class="lines"><div></div><div></div><div></div></div>
<p style="margin-top:8mm">เก่งมากที่ทำจนจบ พักก่อนได้เลย</p></div>''')
    return f'<!DOCTYPE html><html lang="th"><head><meta charset="utf-8"><title>{S["title"]}</title><style>{FONTCSS}{CSS}</style></head><body>{"".join(p)}</body></html>'


def key(paper, perm):
    day = dt.date.fromisoformat(paper['date'])
    out = [f'<h1>เฉลยและคู่มือตรวจ · {paper["id"]} ({paper["date"]})</h1>',
           '<p class="meta">' + paper.get('keynote', 'สำหรับพ่อ ไม่ให้น้องเห็นก่อนทำ · ระดับไม่ได้พิมพ์บนกระดาษของน้อง · ข้อของเราเอง บอกแนวโน้ม ไม่ใช่ความพร้อมสอบจริง · '
           'ส่งผลกลับในแชท: พิมพ์บรรทัดเดียวต่อวิชา เช่น <b>ว 1ก 2ข? 3ค! 4- …</b> (? = ไม่แน่ใจ, ! = เดา, - = ไม่ได้ทำ) + เวลาที่ทำตอนที่ 1 เสร็จ และถ่ายรูปทุกหน้าตอนที่ 2 กับหน้าปรนัยที่มีวิธีคิด หน้าละ 1 รูป ตั้งตรง') + '</p>']
    for S in paper['sets']:
        mcs = [i for i in S['items'] if not i.get('written')]
        line = ' '.join(f'{it["n"]}{L[perm[(S["id"], it["n"])].index(0)]}' for it in mcs)
        lv = {}
        for it in S['items']: lv[it['level']] = lv.get(it['level'], 0) + 1
        out.append(f'<h2>{S["subject"]} · {S["mins"]} นาที</h2><p class="ans">คำตอบปรนัย: {line}</p>'
                   f'<p class="meta">จำนวนข้อตามระดับ (รวมตอนที่ 2): ' + ' · '.join(f'L{k} {v}' for k, v in sorted(lv.items())) + '</p>')
        for it in S['items']:
            taught = ' · '.join(f'{l} ({(day - dt.date.fromisoformat(d)).days} วัน)' for l, d in it['taught'].items())
            subs = ', '.join(it.get('subs', [it['sub']]))
            meta = f'<div class="meta">{LEVEL[it["level"]]} · เรื่องย่อย {subs} · สอนใน: {taught}' + (f' · ใช้ข้อ {it["reuse"]} เดิม (ด่าน cp-1 ที่พักไว้ น้องยังไม่เคยเห็น)' if it.get('reuse') else '') + '</div>'
            if it.get('written'):
                a = ''.join(f'<li>{x}</li>' for x in it['answer']); r = ''.join(f'<li>{x}</li>' for x in it['rubric'])
                out.append(f'<div class="item"><b>{S["code"]}-{it["n"]}</b> ({it["points"]} คะแนน){meta}<div>{it["q"]}</div><b>คำตอบ</b><ul>{a}</ul><b>เกณฑ์ตรวจ</b><ul>{r}</ul></div>')
            else:
                pm = perm[(S['id'], it['n'])]; right = L[pm.index(0)]
                errs = ''.join(f'<li>{L[k]}: {it["optErr"][j]}</li>' for k, j in enumerate(pm) if j != 0)
                out.append(f'<div class="item"><b>{S["code"]} ข้อ {it["n"]}</b> · ตอบ <span class="ans">{right}</span>{meta}<div>{it["ex"]}</div><div class="meta">ตัวลวง (รหัสความเข้าใจผิด):</div><ul class="meta">{errs}</ul></div>')
    return f'<!DOCTYPE html><html lang="th"><head><meta charset="utf-8"><title>เฉลย {paper["id"]}</title><style>{FONTCSS}{CSS}</style></head><body class="k">{"".join(out)}</body></html>'


FONTCSS = ''


def fontcss(outdir):
    for base in (outdir, '/home/claude/work/paper'):
        d = os.path.join(base, 'node_modules/@fontsource/sarabun/files')
        if os.path.isdir(d):
            css = ''
            for w in (400, 700):
                for sub, rng in (('thai', 'U+0E01-0E5B,U+200C-200D,U+25CC'), ('latin', 'U+0000-00FF,U+2000-206F,U+2190-22FF')):
                    css += f"@font-face{{font-family:Sarabun;font-weight:{w};src:url('file://{d}/sarabun-{sub}-{w}-normal.woff2') format('woff2');unicode-range:{rng}}}"
            return css
    return ''


def main(argv):
    global FONTCSS
    src, outdir = argv[0], argv[1]; pdf = '--pdf' in argv
    paper = json.load(open(src, encoding='utf-8')); os.makedirs(outdir, exist_ok=True)
    FONTCSS = fontcss(outdir); perm = order(paper); files = []
    for S in paper['sets']:
        f = os.path.join(outdir, S['id'] + '.html'); open(f, 'w', encoding='utf-8').write(student(paper, S, perm)); files.append(f)
    f = os.path.join(outdir, paper['id'] + '-key.html'); open(f, 'w', encoding='utf-8').write(key(paper, perm)); files.append(f)
    if pdf:
        js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();"
              "for(const f of process.argv.slice(1)){await p.goto('file://'+f);await p.waitForTimeout(400);"
              "await p.pdf({path:f.replace(/\\.html$/,'.pdf'),format:'A4',preferCSSPageSize:true});}await b.close();})();")
        subprocess.run(['node', '-e', js] + [os.path.abspath(x) for x in files], check=True, cwd=os.path.dirname(os.path.abspath(__file__)))
    print('\n'.join(files))


if __name__ == '__main__':
    main(sys.argv[1:])
