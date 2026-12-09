"""ชุดเขียน ค1 ตอนที่ 1 (เติมเหตุผล) และ ตอนที่ 2 (เขียนพิสูจน์ทั้งข้อ): ความเท่ากันทุกประการ
ในรูปแบบที่สมุดของโรงเรียนใช้ (ข้อเรียงเลข 1. 2. 3. ข้อความ (เหตุผล)) · own questions and figures."""
from lib import *
from geo import *
import lib

lib.CSS += HAT_CSS
B = '<span class="blank"></span>'
BL = '<span class="blank l"></span>'


def prf(rows, start=1):
    """school proof lines: number · statement · (reason). None = an empty line to write on."""
    out = ''
    for i, r in enumerate(rows):
        s, why = r if r else ('', '')
        out += (f'<tr style="height:{0 if r else 10}mm"><td class="n">{start + i}.</td><td class="s">{s}</td>'
                f'<td class="r">( {why if why else "&nbsp;" * 40} )</td></tr>')
    return f'<table class="prf">{out}</table>'


def head(given, want):
    g = ''.join(f'<div>{i + 1}. {x}</div>' for i, x in enumerate(given)) if isinstance(given, list) else given
    return (f'<table class="prf"><tr><td class="lab">วิธีทำ จากรูป กำหนดให้</td><td>{g}</td></tr>'
            f'<tr><td class="lab">ต้องการพิสูจน์ว่า</td><td>{want}</td></tr></table>')


REASONS = f"""<div class="box idea"><b>คำเหตุผลที่ใช้ได้ (เขียนในวงเล็บท้ายบรรทัด)</b>
<table class="t" style="width:100%;font-size:11.5pt;text-align:left">
<tr><th>เหตุผล</th><th>ใช้เมื่อ</th></tr>
<tr><td>กำหนดให้</td><td>โจทย์บอกมาตรงๆ (รวมถึง "O เป็นจุดกึ่งกลาง" "AD ⊥ BC" ที่โจทย์ให้)</td></tr>
<tr><td>ด้านร่วมกัน</td><td>สามเหลี่ยมสองรูปใช้ด้านเดียวกัน เช่น PR = PR</td></tr>
<tr><td>มุมร่วมกัน</td><td>สามเหลี่ยมสองรูปใช้มุมเดียวกัน</td></tr>
<tr><td>มุมตรงข้าม</td><td>เส้นตรงสองเส้นตัดกันเป็นตัว X มุมที่หันหน้าเข้าหากันเท่ากัน</td></tr>
<tr><td>มุมฉาก (ขนาด 90°)</td><td>โจทย์บอกว่าตั้งฉาก หรือมีเครื่องหมาย ⌐ ในรูป</td></tr>
<tr><td>มุมแย้ง (เพราะ … ∥ …)</td><td>มีเส้นขนาน มุมตัว Z เท่ากัน (จากชุด ค2)</td></tr>
<tr><td>มีความสัมพันธ์แบบ ด.ม.ด. / ม.ด.ม. / ด.ด.ด. / ฉ.ด.ด.</td><td>บรรทัดที่สรุปว่า △… ≅ △…</td></tr>
<tr><td>ด้านคู่ที่สมนัยกัน · มุมคู่ที่สมนัยกัน</td><td>บรรทัดหลังจากรู้แล้วว่า ≅ ใช้หาด้านหรือมุมที่โจทย์ถาม</td></tr></table></div>"""

CONDS = """<div class="box start"><b>4 แบบที่ใช้สรุปว่าเท่ากันทุกประการได้</b> (ด = ด้าน · ม = มุม · ฉ = มุมฉาก)
<table class="t" style="width:100%;font-size:11.5pt;text-align:left">
<tr><td><b>ด.ม.ด.</b></td><td>ด้าน 2 คู่ และ <b>มุมที่อยู่ระหว่างสองด้านนั้น</b></td></tr>
<tr><td><b>ม.ด.ม.</b></td><td>มุม 2 คู่ และ <b>ด้านที่อยู่ระหว่างสองมุมนั้น</b></td></tr>
<tr><td><b>ด.ด.ด.</b></td><td>ด้าน 3 คู่</td></tr>
<tr><td><b>ฉ.ด.ด.</b></td><td>สามเหลี่ยมมุมฉากทั้งคู่ ด้านตรงข้ามมุมฉากเท่ากัน และด้านประกอบมุมฉากอีก 1 คู่เท่ากัน</td></tr></table>
<span class="small">⚠ ด้าน 2 คู่ กับมุมที่<b>ไม่ได้</b>อยู่ระหว่างสองด้าน (ด.ด.ม.) <b>สรุปไม่ได้</b> · เขียนชื่อสามเหลี่ยมให้ตัวอักษรตรงกันทีละตัว
เช่น △PQR ≅ △PSR แปลว่า P คู่กับ P · Q คู่กับ S · R คู่กับ R</span></div>"""

# ---------- figures ----------

def fig_kite():  # model: PQ = PS, QR = SR, PR common
    Pp, Q, R, S = P(70, 120), P(200, 40), P(330, 120), P(200, 200)
    b = poly(Pp, Q, R, S) + seg(Pp, R)
    b += ticks(Pp, Q) + ticks(Pp, S) + ticks(Q, R, 2) + ticks(S, R, 2)
    b += lab(Pp, 'P', -12) + lab(Q, 'Q', 0, -14) + lab(R, 'R', 13) + lab(S, 'S', 0, 15)
    return fig(400, 225, b)


def fig_x():  # ex1: AE and BD cross at C, AC = EC, BC = DC
    A, E, Bp, D = P(60, 50), P(320, 190), P(80, 190), P(300, 50)
    C = P(190, 120)
    # make C the midpoint of both
    A, E = P(70, 55), P(310, 185); Bp, D = P(90, 185), P(290, 55); C = P(190, 120)
    b = seg(A, E) + seg(Bp, D) + seg(A, Bp) + seg(D, E)
    b += ticks(A, C) + ticks(C, E) + ticks(Bp, C, 2) + ticks(C, D, 2)
    b += lab(A, 'A', -12, -4) + lab(E, 'E', 12, 4) + lab(Bp, 'B', -12, 4) + lab(D, 'D', 12, -4) + lab(C, 'C', 16, 0)
    return fig(380, 215, b)


def fig_par():  # ex2: ABCD with AB ∥ DC, AD ∥ BC, diagonal AC
    A, Bp, C, D = P(110, 50), P(340, 50), P(280, 180), P(50, 180)
    b = poly(A, Bp, C, D) + seg(A, C)
    b += parmark(A, Bp) + parmark(D, C) + parmark(D, A, 2) + parmark(C, Bp, 2)
    b += lab(A, 'A', -6, -14) + lab(Bp, 'B', 8, -14) + lab(C, 'C', 10, 14) + lab(D, 'D', -10, 14)
    return fig(400, 210, b)


def fig_iso():  # ex3: AB = AC, AD ⊥ BC
    A, Bp, C = P(190, 30), P(70, 190), P(310, 190); D = P(190, 190)
    b = poly(A, Bp, C) + seg(A, D) + right(D, A, C) + ticks(A, Bp) + ticks(A, C)
    b += lab(A, 'A', 0, -14) + lab(Bp, 'B', -12, 6) + lab(C, 'C', 12, 6) + lab(D, 'D', 0, 18)
    return fig(380, 220, b)


def fig_share():  # ex4: angle A shared; D on AB, E on AC; AD = AE, AB = AC; BE and CD
    A = P(60, 120); Bp = P(330, 40); C = P(330, 200)
    import math
    D = P(A[0] + (Bp[0] - A[0]) * 0.5, A[1] + (Bp[1] - A[1]) * 0.5); E = P(A[0] + (C[0] - A[0]) * 0.5, A[1] + (C[1] - A[1]) * 0.5)
    b = seg(A, Bp) + seg(A, C) + seg(Bp, E) + seg(C, D)
    b += ticks(A, D) + ticks(A, E) + ticks(D, Bp, 2) + ticks(E, C, 2)
    b += lab(A, 'A', -12) + lab(Bp, 'B', 12, -4) + lab(C, 'C', 12, 4) + lab(D, 'D', -2, -16) + lab(E, 'E', -2, 16)
    return fig(380, 230, b)


def fig_ssa():  # ex5a: AB = DE, BC = EF, angle C = angle F (not between) -> two different triangles (the SSA trap)
    import math
    Bp, C = P(95, 40), P(225, 170); c = 150; dx = math.sqrt(c * c - 130 * 130)
    A = P(95 - dx, 170)                       # wide triangle (A left of B)
    E, F = P(335, 40), P(465, 170); D = P(335 + dx, 170)   # narrow triangle: same AB, BC and angle C, other position of A
    b = poly(A, Bp, C) + poly(D, E, F)
    b += ticks(A, Bp) + ticks(D, E) + ticks(Bp, C, 2) + ticks(E, F, 2)
    b += angmark(C, Bp, A, 22) + angmark(F, E, D, 22)
    b += lab(A, 'A', -10, 6) + lab(Bp, 'B', 0, -14) + lab(C, 'C', 10, 6) + lab(D, 'D', -6, 8) + lab(E, 'E', 0, -14) + lab(F, 'F', 10, 6)
    return fig(500, 205, b)


def fig_sas2():  # ex5b: AB = DE, angle B = angle E, BC = EF
    A, Bp, C = P(40, 160), P(110, 50), P(190, 160)
    D, E, F = P(230, 160), P(300, 50), P(380, 160)
    b = poly(A, Bp, C) + poly(D, E, F)
    b += ticks(A, Bp) + ticks(D, E) + ticks(Bp, C, 2) + ticks(E, F, 2)
    b += angmark(Bp, A, C, 20) + angmark(E, D, F, 20)
    b += lab(A, 'A', -10, 6) + lab(Bp, 'B', 0, -14) + lab(C, 'C', 10, 6) + lab(D, 'D', -10, 6) + lab(E, 'E', 0, -14) + lab(F, 'F', 10, 6)
    return fig(420, 190, b)


def fig_friend():  # ex6: AB = CB, AD = CD, BD common
    A, Bp, C, D = P(190, 30), P(60, 120), P(190, 210), P(330, 120)
    A, Bp, C, D = P(70, 120), P(190, 40), P(310, 120), P(190, 200)
    b = poly(A, Bp, C, D) + seg(Bp, D)
    b += ticks(A, Bp) + ticks(C, Bp) + ticks(A, D, 2) + ticks(C, D, 2)
    b += lab(A, 'A', -12) + lab(Bp, 'B', 0, -14) + lab(C, 'C', 12) + lab(D, 'D', 0, 16)
    return fig(380, 225, b)


# ---------- part 1 pages ----------
H1 = ('ชุดเขียน ค1 ตอนที่ 1 · เติมเหตุผลการพิสูจน์', 'คณิต · ความเท่ากันทุกประการ')

a1 = page(H1, f"""
<h1>ชุดเขียน ค1 ตอนที่ 1: เขียนพิสูจน์แบบสมุดโรงเรียน</h1>
<div class="small">เวลาเริ่ม <span class="timebox"></span> เวลาเสร็จ <span class="timebox"></span> · หน้า 1–2 อ่านกับพ่อ · หน้า 3–7 ทำเอง (ข้อ 1–6) ราว 45 นาที</div>
<h2>ตัวอย่าง (เขียนเหมือนในสมุดของเธอ)</h2>
<div class="q">จากรูป กำหนดให้ PQ = PS และ QR = SR จงพิสูจน์ว่า {ang('QPR')} = {ang('SPR')}</div>
{fig_kite()}
{head(['PQ = PS', 'QR = SR'], ang('QPR') + ' = ' + ang('SPR'))}
<table class="prf"><tr><td class="lab">พิสูจน์</td><td></td></tr></table>
{prf([('PQ = PS', 'กำหนดให้'), ('QR = SR', 'กำหนดให้'), ('PR = PR', 'ด้านร่วมกัน'),
      (tri('PQR') + ' ≅ ' + tri('PSR'), 'มีความสัมพันธ์แบบ ด.ด.ด.'), (ang('QPR') + ' = ' + ang('SPR'), 'มุมคู่ที่สมนัยกัน')])}
""")

a2 = page(H1, f"""
<h2>อ่านตัวอย่างทีละบรรทัด</h2>
<div class="box idea">
<b>บรรทัด 1–3:</b> หาของที่เท่ากัน <b>3 คู่</b> ของสามเหลี่ยมสองรูป (PQR กับ PSR) ทุกบรรทัดมีเหตุผลในวงเล็บ<br>
<b>บรรทัด 3:</b> PR เป็นด้านของทั้งสองรูป จึงเขียน PR = PR (ด้านร่วมกัน) ต้องเป็นด้าน<b>เดียวกัน</b>ทั้งสองข้าง<br>
<b>บรรทัด 4:</b> สรุป ≅ และบอกแบบ ได้ ด้าน 3 คู่ จึงเป็น ด.ด.ด.<br>
<b>บรรทัด 5:</b> โจทย์ถามมุม จึงต้องมีบรรทัดนี้ บรรทัดสุดท้ายต้องเหมือนกับ "ต้องการพิสูจน์ว่า" เสมอ</div>
{CONDS}
{REASONS}
""")

a3 = page(H1, f"""
<h2>เติมเหตุผลในวงเล็บ (ข้อ 1–2)</h2>
<div class="q"><b class="n">1.</b> จากรูป AE ตัดกับ BD ที่จุด C กำหนดให้ AC = EC และ BC = DC จงพิสูจน์ว่า {tri('ABC')} ≅ {tri('EDC')}</div>
{fig_x()}
{prf([('AC = EC', ''), (ang('ACB') + ' = ' + ang('ECD'), ''), ('BC = DC', ''), (tri('ABC') + ' ≅ ' + tri('EDC'), 'มีความสัมพันธ์แบบ ' + B)])}
{FEEL}
<div class="q" style="margin-top:3mm"><b class="n">2.</b> จากรูป ABCD มี AB ∥ DC และ AD ∥ BC มี AC เป็นเส้นทแยงมุม จงพิสูจน์ว่า {tri('ABC')} ≅ {tri('CDA')}</div>
{fig_par()}
{prf([(ang('BAC') + ' = ' + ang('DCA'), ''), ('AC = CA', ''), (ang('BCA') + ' = ' + ang('DAC'), ''), (tri('ABC') + ' ≅ ' + tri('CDA'), 'มีความสัมพันธ์แบบ ' + B)])}
{FEEL}
""")

a4 = page(H1, f"""
<h2>เติมทั้งข้อความและเหตุผลที่เว้นไว้ (ข้อ 3–4)</h2>
<div class="q"><b class="n">3.</b> จากรูป {tri('ABC')} มี AB = AC และ AD ⊥ BC ที่จุด D จงพิสูจน์ว่า BD = CD</div>
{fig_iso()}
{head(['AB = AC', 'AD ⊥ BC'], 'BD = CD')}
{prf([(ang('ADB') + ' = ' + ang('ADC') + ' = 90°', BL), ('AB = ' + B, 'กำหนดให้'), (B + ' = ' + B, 'ด้านร่วมกัน'),
      (tri('ABD') + ' ≅ ' + tri('ACD'), 'มีความสัมพันธ์แบบ ' + B), ('BD = CD', BL)])}
{FEEL}
""")

a4b = page(H1, f"""
<div class="q"><b class="n">4.</b> จากรูป D อยู่บน AB และ E อยู่บน AC กำหนดให้ AB = AC และ AD = AE จงพิสูจน์ว่า BE = CD</div>
{fig_share()}
{prf([('AB = AC', 'กำหนดให้'), (BL, 'มุมร่วมกัน'), ('AE = AD', 'กำหนดให้'), (BL, 'มีความสัมพันธ์แบบ ด.ม.ด.'), (BL, 'ด้านคู่ที่สมนัยกัน')])}
<div class="small">ช่วยคิด: BE อยู่ในสามเหลี่ยมรูปไหน CD อยู่ในสามเหลี่ยมรูปไหน (ระบายสีสองรูปนั้นในรูปก่อนก็ได้)</div>
{FEEL}
""")

a5 = page(H1, f"""
<h2>ตัดสินใจ และหาที่ผิด (ข้อ 5–6)</h2>
<div class="q"><b class="n">5.</b> แต่ละข้อ สรุปว่า {tri('ABC')} ≅ {tri('DEF')} ได้หรือไม่ ถ้าได้ บอกแบบ ถ้าไม่ได้ บอกเหตุผล</div>
<div class="q">(ก) AB = DE · BC = EF · {ang('BCA')} = {ang('EFD')}</div>
{fig_ssa()}
<div class="q">ได้ / ไม่ได้ เพราะ {BL}{BL}</div>
<div class="q">(ข) AB = DE · {ang('ABC')} = {ang('DEF')} · BC = EF</div>
{fig_sas2()}
<div class="q">ได้ / ไม่ได้ เพราะ {BL}{BL}</div>
{FEEL}
""")

a5b = page(H1, f"""
<div class="q"><b class="n">6.</b> เพื่อนพิสูจน์ข้อนี้: จากรูป กำหนดให้ AB = CB และ AD = CD จงพิสูจน์ว่า {ang('ABD')} = {ang('CBD')}
<br>มี <b>2 บรรทัดที่ผิด</b> วงบรรทัดนั้น แล้วเขียนบรรทัดที่ถูกลงในช่องข้างล่าง</div>
{fig_friend()}
{prf([('AB = CB', 'กำหนดให้'), ('AD = CD', 'กำหนดให้'), ('AB = BD', 'ด้านร่วมกัน'), (tri('ABD') + ' ≅ ' + tri('CBD'), 'มีความสัมพันธ์แบบ ด.ด.ด.'),
      (tri('ABD') + ' = ' + tri('CBD'), 'มุมคู่ที่สมนัยกัน')])}
<div class="q">บรรทัดที่ {B} ที่ถูกคือ {BL}</div>
<div class="q">บรรทัดที่ {B} ที่ถูกคือ {BL}</div>
{FEEL}
<div class="q">ข้อไหนยังงง งงตรงไหน (ไม่งงเลย เขียนว่า "ไม่งง")</div><div class="lines"><div></div></div>
""")

K1 = ('เฉลย ชุดเขียน ค1 ตอนที่ 1 (สำหรับพ่อ)', 'คณิต · ความเท่ากันทุกประการ')
key1 = page(K1, f"""<div class="k">
<h1 style="font-size:16pt">เฉลยและเกณฑ์ ชุดเขียน ค1 ตอนที่ 1</h1>
<p>วิธีใช้: หน้า 1–2 อ่านกับน้อง ให้น้องชี้ในรูปเองว่าด้านไหนเท่ากัน (ขีดเท่ากัน) และอ่านบรรทัด 5 ให้ชัดว่า "บรรทัดสุดท้ายต้องเหมือนสิ่งที่ต้องการพิสูจน์"
· ในสมุดของน้อง ครูกากบาทบ่อยที่: เขียนด้านร่วมผิดคู่ (HI = FG) · บรรทัดสุดท้ายเขียน △ = △ ซ้ำ แทนด้าน/มุมที่โจทย์ถาม · ตัวอักษรของสามเหลี่ยมไม่เรียงตามคู่ ชุดนี้ฝึกตรงนั้น
· ให้คะแนนเหตุผลเมื่อความหมายถูก ไม่ต้องตรงคำ (เช่น "ด้านร่วม" = "ด้านร่วมกัน", "ด.ม.ด." = "ด้าน-มุม-ด้าน")</p>
<h2>ข้อ 1 (4 คะแนน)</h2><p>1 กำหนดให้ · 2 มุมตรงข้าม · 3 กำหนดให้ · 4 ด.ม.ด. (ข้อละ 1)<br>ดู: บรรทัด 2 ถ้าน้องเขียน "กำหนดให้" = ยังไม่เห็นว่ามุมคู่นี้มาจากเส้นตัดกันเป็นตัว X</p>
<h2>ข้อ 2 (4 คะแนน)</h2><p>1 มุมแย้ง เพราะ AB ∥ DC · 2 ด้านร่วมกัน · 3 มุมแย้ง เพราะ AD ∥ BC · 4 ม.ด.ม. (ข้อละ 1; มุมแย้งที่ไม่บอกเส้นขนานคู่ไหน ให้ครึ่งคะแนน)<br>
ดู: ถ้าตอบ ด.ม.ด. = ยังนับว่าอะไรคือด้าน อะไรคือมุมไม่คล่อง (ที่นี่มีมุม 2 ด้าน 1 และด้าน AC อยู่ระหว่างสองมุม)</p>
<h2>ข้อ 3 (5 คะแนน)</h2><p>1 AD ⊥ BC (กำหนดให้) หรือ "มุมฉาก" · 2 AB = <b>AC</b> · 3 <b>AD = AD</b> · 4 <b>ฉ.ด.ด.</b> · 5 ด้านคู่ที่สมนัยกัน (ข้อละ 1)<br>
ดู: ถ้าบรรทัด 4 ตอบ ด.ด.ม. หรือ ด.ม.ด. = ยังไม่รู้จักแบบ ฉ.ด.ด. (AB, AC เป็นด้านตรงข้ามมุมฉาก)</p>
<h2>ข้อ 4 (5 คะแนน)</h2><p>2 <b>{ang('BAE')} = {ang('CAD')}</b> (ชื่ออื่นของมุม A ก็ถูก เช่น {ang('DAE')} = {ang('EAD')}, Â = Â) · 4 <b>{tri('ABE')} ≅ {tri('ACD')}</b> (ลำดับตัวอักษร: A คู่ A · B คู่ C · E คู่ D; △AEB ≅ △ADC ก็ถูก) · 5 <b>BE = CD</b> (ข้อละ 1.5, เขียนตัวอักษรไม่ตรงคู่ เช่น △ABE ≅ △ADC ให้ครึ่ง) · +0.5 ถ้าระบายสีหรือชี้สองรูปถูก</p>
<h2>ข้อ 5 (4 คะแนน)</h2><p>(ก) <b>ไม่ได้</b> เพราะมุมที่เท่ากัน (มุม C, มุม F) ไม่ได้อยู่ระหว่างด้านสองคู่ที่เท่ากัน เป็นแบบ ด.ด.ม. ซึ่งใช้สรุปไม่ได้ (2)<br>
เหตุผลสั้นๆ "เป็น ด.ด.ม." หรือ "มุม C ไม่อยู่ระหว่าง AB กับ BC" ให้เต็ม<br>(ข) <b>ได้</b> แบบ ด.ม.ด. เพราะมุม B อยู่ระหว่าง AB กับ BC (2)<br>ดู: ข้อ (ก) คือเรื่องที่น้องผิดซ้ำหลายครั้งในแอปและในด่าน 1 · ในรูปข้อ 4 ขีด DB = EC มาจาก AB = AC กับ AD = AE ถ้าน้องเขียน DB = EC (กำหนดให้) ไม่ต้องหักคะแนน</p>
<h2>ข้อ 6 (4 คะแนน)</h2><p>บรรทัด 3 ผิด → <b>BD = BD (ด้านร่วมกัน)</b> (2) · บรรทัด 5 ผิด → <b>{ang('ABD')} = {ang('CBD')} (มุมคู่ที่สมนัยกัน)</b> (2)<br>
สองที่ผิดนี้คือแบบเดียวกับที่ครูกากบาทในสมุดของน้อง ถ้าน้องหาเจอเอง ชมได้เต็มที่</p>
<p><b>รวม 26 คะแนน</b> · ถ้าน้องติดข้อไหนนานเกิน 5 นาที ให้ไปข้อถัดไปก่อน</p></div>""")

# ---------- part 2 ----------
H2 = ('ชุดเขียน ค1 ตอนที่ 2 · เขียนพิสูจน์ทั้งข้อ', 'คณิต · ความเท่ากันทุกประการ')


def fig_mid():  # model: AB and CD cross at O, O midpoint of both
    A, Bp, C, D = P(60, 60), P(320, 180), P(110, 180), P(270, 60); O = P(190, 120)
    b = seg(A, Bp) + seg(C, D) + seg(A, C) + seg(D, Bp)
    b += ticks(A, O) + ticks(O, Bp) + ticks(C, O, 2) + ticks(O, D, 2)
    b += lab(A, 'A', -12, -4) + lab(Bp, 'B', 12, 4) + lab(C, 'C', -12, 4) + lab(D, 'D', 12, -4) + lab(O, 'O', 0, -18)
    return fig(380, 210, b)


def fig_isomid():  # page 2 no.1: AB = AC, M midpoint of BC
    A, Bp, C = P(190, 30), P(70, 190), P(310, 190); M = P(190, 190)
    b = poly(A, Bp, C) + seg(A, M) + ticks(A, Bp) + ticks(A, C) + ticks(Bp, M, 2) + ticks(M, C, 2)
    b += lab(A, 'A', 0, -14) + lab(Bp, 'B', -12, 6) + lab(C, 'C', 12, 6) + lab(M, 'M', 0, 18)
    return fig(380, 220, b, note=True)


def fig_pdiag():  # page 2 no.2: AB ∥ DC, AB = DC, diagonal BD
    A, Bp, C, D = P(70, 50), P(270, 50), P(330, 180), P(130, 180)
    b = poly(A, Bp, C, D) + seg(Bp, D) + parmark(A, Bp) + parmark(D, C) + ticks(A, Bp, 2, gap=5) + ticks(D, C, 2, gap=5)
    b += lab(A, 'A', -10, -12) + lab(Bp, 'B', 8, -12) + lab(C, 'C', 10, 14) + lab(D, 'D', -10, 14)
    return fig(460, 225, b)


def fig_xpar():  # page 3 no.3: AB ∥ DC, AC and BD cross at E, E midpoint of AC
    A, Bp, C, D = P(60, 50), P(250, 50), P(330, 190), P(140, 190)
    # E = intersection of AC and BD; in a parallelogram it is the midpoint of both
    E = P((A[0] + C[0]) / 2, (A[1] + C[1]) / 2)
    b = seg(A, Bp) + seg(D, C) + seg(A, C) + seg(Bp, D) + parmark(A, Bp) + parmark(D, C) + ticks(A, E) + ticks(E, C)
    b += lab(A, 'A', -10, -12) + lab(Bp, 'B', 8, -12) + lab(C, 'C', 10, 14) + lab(D, 'D', -10, 14) + lab(E, 'E', 0, -20)
    return fig(460, 230, b)


THINK = """<div class="box start"><b>คิดก่อนเขียน 4 ขั้น</b><br>
① อ่าน "ต้องการพิสูจน์ว่า" แล้วถามว่า <b>ด้าน/มุมนั้นอยู่ในสามเหลี่ยมรูปไหน</b> (ต้องได้ 2 รูป) ระบายสีสองรูปนั้น<br>
② หาของที่เท่ากัน <b>3 คู่</b> จาก: กำหนดให้ · ด้านร่วม · มุมร่วม · มุมตรงข้าม (ตัว X) · มุมฉาก · มุมแย้ง (มีเส้นขนาน)<br>
③ ดูว่า 3 คู่เรียงเป็นแบบไหน: ด.ม.ด. · ม.ด.ม. · ด.ด.ด. · ฉ.ด.ด.<br>
④ เขียนบรรทัดเรียงเลข แล้วปิดด้วย "ด้านคู่ที่สมนัยกัน" หรือ "มุมคู่ที่สมนัยกัน" ให้ตรงกับสิ่งที่ต้องการพิสูจน์<br>
<span class="small">คิดไม่ออก ห้ามปล่อยว่าง: วาดรูป เขียนกำหนดให้ และต้องการพิสูจน์ว่า ก็ได้คะแนนบางส่วนแล้ว</span></div>"""

b1 = page(H2, f"""
<h1>ชุดเขียน ค1 ตอนที่ 2: เขียนพิสูจน์เองทั้งข้อ</h1>
<div class="small">หน้า 1–2 อ่านกับพ่อ (คืนวันศุกร์) · <b>หน้า 3–4</b> (ข้อ 1–2) ทำต่อคืนวันศุกร์ · <b>หน้า 5–6</b> (ข้อ 3–4) ทำเองคนเดียว วันอังคาร ราว 30 นาที<br>
ข้อ 1–2 เวลาเริ่ม <span class="timebox"></span> เสร็จ <span class="timebox"></span></div>
<h2>ตัวอย่าง: โจทย์ที่ไม่มีรูปให้</h2>
<div class="q">ส่วนของเส้นตรง AB และ CD ตัดกันที่จุด O โดยที่ O เป็นจุดกึ่งกลางของ AB และเป็นจุดกึ่งกลางของ CD จงพิสูจน์ว่า AC = BD</div>
<table class="prf"><tr><td class="lab">วาดรูปจากสิ่งที่โจทย์กำหนด</td><td>{fig_mid()}</td></tr></table>
<table class="prf"><tr><td class="lab">วิเคราะห์โจทย์ กำหนดให้</td><td>AB และ CD ตัดกันที่ O · AO = BO · CO = DO</td></tr>
<tr><td class="lab">ต้องการพิสูจน์ว่า</td><td>AC = BD</td></tr></table>
<div class="call">คิด ①: AC อยู่ใน {tri('AOC')} · BD อยู่ใน {tri('BOD')} → ต้องพิสูจน์ {tri('AOC')} ≅ {tri('BOD')} ก่อน &nbsp; คิด ②: AO = BO · CO = DO · มุมที่ O เป็นตัว X</div>
<table class="prf"><tr><td class="lab">พิสูจน์</td><td></td></tr></table>
{prf([('AO = BO', 'O เป็นจุดกึ่งกลางของ AB (กำหนดให้)'), (ang('AOC') + ' = ' + ang('BOD'), 'มุมตรงข้าม'), ('CO = DO', 'O เป็นจุดกึ่งกลางของ CD (กำหนดให้)'),
      (tri('AOC') + ' ≅ ' + tri('BOD'), 'มีความสัมพันธ์แบบ ด.ม.ด.'), ('AC = BD', 'ด้านคู่ที่สมนัยกัน')])}
<div class="call">คิด ③: มุม O อยู่ระหว่าง AO กับ CO จึงเป็น ด.ม.ด. (ไม่ใช่ ด.ด.ม.) &nbsp; คิด ④: บรรทัด 5 = AC = BD ตรงกับที่ต้องการพิสูจน์ ✓</div>
""")

b1b = page(H2, f"""
<h2>หน้า 2 สรุปวิธีคิด (อ่านกับพ่อต่อ)</h2>
{THINK}
<div class="box trap"><b>ที่ครูกากบาทบ่อยในสมุดของเธอ</b><br>
❌ ด้านร่วมเขียนคนละด้าน เช่น HI = FG &nbsp; ✅ ด้านร่วมต้องเป็นด้านเดียวกัน เช่น HI = HI<br>
❌ บรรทัดสุดท้ายเขียน △ = △ ซ้ำ &nbsp; ✅ บรรทัดสุดท้ายคือด้านหรือมุมที่โจทย์ถาม<br>
❌ เขียนตัวอักษรสลับคู่ &nbsp; ✅ ตัวที่ 1 คู่ตัวที่ 1 · ตัวที่ 2 คู่ตัวที่ 2 · ตัวที่ 3 คู่ตัวที่ 3</div>
""")

b2 = page(H2, f"""
<h2>หน้า 3–4 เติมให้ครบ (คืนวันศุกร์)</h2>
<div class="q"><b class="n">1.</b> {tri('ABC')} มี AB = AC และ M เป็นจุดกึ่งกลางของ BC ลาก AM จงพิสูจน์ว่า {ang('ABM')} = {ang('ACM')}</div>
{fig_isomid()}
<table class="prf"><tr><td class="lab">กำหนดให้</td><td>AB = AC · M เป็นจุดกึ่งกลางของ BC</td></tr>
<tr><td class="lab">ต้องการพิสูจน์ว่า</td><td>{BL}</td></tr><tr><td class="lab">พิสูจน์</td><td></td></tr></table>
{prf([('AB = AC', 'กำหนดให้'), ('BM = ' + B, BL), ('AM = AM', BL), (tri('ABM') + ' ≅ ' + tri('ACM'), 'มีความสัมพันธ์แบบ ' + B), (BL, 'มุมคู่ที่สมนัยกัน')])}
{FEEL}
""")

b2b = page(H2, f"""
<div class="q"><b class="n">2.</b> จากรูป ABCD มี AB ∥ DC และ AB = DC มี BD เป็นเส้นทแยงมุม จงพิสูจน์ว่า AD = CB</div>
{fig_pdiag()}
<table class="prf"><tr><td class="lab">กำหนดให้</td><td>{BL}</td></tr><tr><td class="lab">ต้องการพิสูจน์ว่า</td><td>{BL}</td></tr><tr><td class="lab">พิสูจน์</td><td></td></tr></table>
{prf([None, None, None, None, None])}
<div class="small">ช่วยคิด: มีเส้นขนาน จึงมีมุมแย้ง 1 คู่ (เส้นตัดคือ BD) · AD อยู่ในสามเหลี่ยมรูปไหน CB อยู่ในรูปไหน</div>
{FEEL}
""")

b3 = page(H2, f"""
<h2>หน้า 5–6 ทำเองทั้งข้อ (วันอังคาร ทำคนเดียว)</h2>
<div class="small">เวลาเริ่ม <span class="timebox"></span> เสร็จ <span class="timebox"></span></div>
<div class="q"><b class="n">3.</b> จากรูป AC และ BD ตัดกันที่จุด E กำหนดให้ AB ∥ DC และ E เป็นจุดกึ่งกลางของ AC จงพิสูจน์ว่า BE = DE</div>
{fig_xpar()}
<table class="prf"><tr><td class="lab">กำหนดให้</td><td>{BL}</td></tr><tr><td class="lab">ต้องการพิสูจน์ว่า</td><td>{BL}</td></tr><tr><td class="lab">พิสูจน์</td><td></td></tr></table>
{prf([None, None, None, None, None])}
{FEEL}
""")

b3b = page(H2, f"""
<div class="q"><b class="n">4.</b> {tri('ABC')} มี AB = AC และ D เป็นจุดบน BC ที่ทำให้ {ang('BAD')} = {ang('CAD')} จงพิสูจน์ว่า BD = CD</div>
<table class="prf"><tr><td class="lab">วาดรูปจากสิ่งที่โจทย์กำหนด</td><td>{space(38, draw=True)}</td></tr>
<tr><td class="lab">กำหนดให้</td><td>{BL}</td></tr><tr><td class="lab">ต้องการพิสูจน์ว่า</td><td>{BL}</td></tr><tr><td class="lab">พิสูจน์</td><td></td></tr></table>
{prf([None, None, None, None, None])}
{FEEL}
<div class="q">ข้อไหนยังงง งงตรงไหน (ไม่งงเลย เขียนว่า "ไม่งง")</div><div class="lines"><div></div></div>
""")

K2 = ('เฉลย ชุดเขียน ค1 ตอนที่ 2 (สำหรับพ่อ)', 'คณิต · ความเท่ากันทุกประการ')
key2 = page(K2, f"""<div class="k">
<h1 style="font-size:16pt">เฉลยและเกณฑ์ ชุดเขียน ค1 ตอนที่ 2</h1>
<p>วิธีใช้: คืนวันศุกร์ อ่านหน้า 1–2 กับน้อง ให้น้องพูด "คิด 4 ขั้น" ตามตัวอย่างเองก่อน แล้วทำหน้า 3–4 ตรวจตามนี้ทันที · หน้า 5–6 น้องทำเองวันอังคาร พ่อตรวจตอนค่ำ
· ให้คะแนนตามเกณฑ์แบบข้อสอบ: เขียนกำหนดให้/ต้องการพิสูจน์ถูกได้คะแนนบางส่วนเสมอ · ลำดับบรรทัด 1–3 สลับกันได้ · ใช้ "ดังนั้น … ∴ …" แทนเลข 4–5 ก็ถูก (ในสมุดน้องใช้ทั้งสองแบบ)</p>
<h2>ข้อ 1 (5 คะแนน)</h2><p>ต้องการพิสูจน์ว่า {ang('ABM')} = {ang('ACM')} (0.5) · 2 BM = <b>CM</b> (M เป็นจุดกึ่งกลางของ BC / กำหนดให้) (1) · 3 ด้านร่วมกัน (1) · 4 <b>ด.ด.ด.</b> (1) · 5 <b>{ang('ABM')} = {ang('ACM')}</b> (1.5)</p>
<h2>ข้อ 2 (6 คะแนน)</h2><p>กำหนดให้ AB ∥ DC, AB = DC (0.5) · ต้องการพิสูจน์ว่า AD = CB (0.5)<br>
1. AB = CD (กำหนดให้) · 2. {ang('ABD')} = {ang('CDB')} (มุมแย้ง เพราะ AB ∥ DC) · 3. BD = DB (ด้านร่วมกัน) · 4. {tri('ABD')} ≅ {tri('CDB')} (ด.ม.ด.) · 5. AD = CB (ด้านคู่ที่สมนัยกัน) (บรรทัดละ 1)<br>
ดู: มุมแย้งคู่นี้ต้องเป็นมุมที่ B กับมุมที่ D ซึ่งอยู่<b>ระหว่าง</b>ด้านคู่ AB, BD และ CD, DB จึงเป็น ด.ม.ด. · ถ้าน้องใช้ {ang('ADB')} กับ {ang('CBD')} เป็นมุมแย้ง = ผิด เพราะต้องใช้ AD ∥ BC ซึ่งโจทย์ไม่ได้ให้ ให้คะแนนบรรทัดที่ถูกเท่านั้น
· ตัวอักษร △ABD ≅ △CDB: A คู่ C · B คู่ D · D คู่ B</p>
<h2>ข้อ 3 (6 คะแนน)</h2><p>กำหนดให้ AB ∥ DC, AE = CE (0.5) · ต้องการพิสูจน์ว่า BE = DE (0.5)<br>
1. {ang('BAE')} = {ang('DCE')} (มุมแย้ง เพราะ AB ∥ DC) · 2. AE = CE (E เป็นจุดกึ่งกลางของ AC / กำหนดให้) · 3. {ang('AEB')} = {ang('CED')} (มุมตรงข้าม) · 4. {tri('ABE')} ≅ {tri('CDE')} (ม.ด.ม.) · 5. BE = DE (ด้านคู่ที่สมนัยกัน) (บรรทัดละ 1)<br>
ทางอื่นที่ถูก: ใช้ {ang('ABE')} = {ang('CDE')} (มุมแย้ง) แทนบรรทัด 3 จะได้แบบ มุม-มุม-ด้าน ซึ่งสมุดของน้องไม่ได้สอน ให้ 4.5 และบอกน้องว่าใช้มุมตรงข้ามจะได้ ม.ด.ม. ที่เรียนมา
· ดู: ข้อนี้ผสมเส้นขนาน (ค2) กับการพิสูจน์ ถ้าบรรทัด 1 ไม่มี "เพราะ AB ∥ DC" ให้ครึ่ง</p>
<h2>ข้อ 4 (6 คะแนน)</h2><p>รูป: สามเหลี่ยม ABC, D อยู่บน BC, ลาก AD, ขีด AB = AC และมุมที่ A สองส่วนเท่ากัน (1) · กำหนดให้ AB = AC, {ang('BAD')} = {ang('CAD')} · ต้องการพิสูจน์ว่า BD = CD (0.5)<br>
1. AB = AC (กำหนดให้) · 2. {ang('BAD')} = {ang('CAD')} (กำหนดให้) · 3. AD = AD (ด้านร่วมกัน) · 4. {tri('ABD')} ≅ {tri('ACD')} (ด.ม.ด.) · 5. BD = CD (ด้านคู่ที่สมนัยกัน) (บรรทัด 1–3 รวม 1.5 · 4 = 1.5 · 5 = 1.5)</p>
<p><b>รวม 23 คะแนน</b> (ข้อ 1–2 = 11 · ข้อ 3–4 = 12) · ข้อ 3–4 ใช้เทียบกับด่าน 1 ที่ข้อพิสูจน์ (W3 W4) ว่างทั้งสองข้อ: นับด้วยว่ามีข้อที่ปล่อยว่างกี่ข้อ</p></div>""")

if __name__ == '__main__':
    open('ws-k1a.html', 'w', encoding='utf-8').write(doc('ชุดเขียน ค1 ตอนที่ 1', [a1, a2, a3, a4, a4b, a5, a5b]))
    open('ws-k1a-key.html', 'w', encoding='utf-8').write(doc('เฉลย ชุดเขียน ค1 ตอนที่ 1', [key1]))
    open('ws-k1b.html', 'w', encoding='utf-8').write(doc('ชุดเขียน ค1 ตอนที่ 2', [b1, b1b, b2, b2b, b3, b3b]))
    open('ws-k1b-key.html', 'w', encoding='utf-8').write(doc('เฉลย ชุดเขียน ค1 ตอนที่ 2', [key2]))
    to_pdf(['ws-k1a.html', 'ws-k1a-key.html', 'ws-k1b.html', 'ws-k1b-key.html'])
    print('ok')
