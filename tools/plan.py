#!/usr/bin/env python3
"""Living midterm plan (father's request, 30 Nov 2026): which midterm topics are taught, when each remaining lesson will be
served, and where each is tested. Output = Thai markdown for the status-doc tab "แผนสู่กลางภาค"; the nightly run pastes it.

Usage (repo root):
  python3 tools/plan.py --done sci-solution-3=2026-11-28 math-stats-5=2026-11-29 ... [--from 2026-12-01] [--today 2026-11-30]
  --done   lessons she has finished (id=YYYY-MM-DD from the parent db, record endedAt in Bangkok time; a bare id = date unknown).
           Records before calendar.startDay are not on her device (CLAUDE.md 19 Nov), so do not pass them.
  --from   first day to project (default: the day after --today; the nightly runs after her evening session).
  --today  default: today in Bangkok.
  --json   machine-readable output instead of markdown.

The projection mirrors the app's day rules (src/app.html planToday / progressOf), so keep it in step when those change:
  exam days (calendar.schoolExams from..to) = no lesson · prep days (prepDays before from) = review, no lesson ·
  a checkpoint day (calendar.checkpoints: short = in-app set, full = printed paper) = no lesson ·
  a school Friday = repair set, no lesson, unless the date is in calendar.lessonDays ·
  every other day = the first lessonQueue lesson not done yet (one a day).
It assumes she does a full day every day from --from on; a minimum day or a skipped day pushes everything one slot later,
which is exactly what the "ถ้าพลาดอีกวัน" section shows.
"""
import json, sys, os, datetime as dt

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
J = lambda p: json.load(open(os.path.join(ROOT, p), encoding="utf-8"))
D = lambda s: dt.date.fromisoformat(s)
TH_DOW = ["จ", "อ", "พ", "พฤ", "ศ", "ส", "อา"]
TH_MON = ["", "ม.ค.", "ก.พ.", "มี.ค.", "เม.ย.", "พ.ค.", "มิ.ย.", "ก.ค.", "ส.ค.", "ก.ย.", "ต.ค.", "พ.ย.", "ธ.ค."]
def th(d, dow=True): return (f"{TH_DOW[d.weekday()]} " if dow else "") + f"{d.day} {TH_MON[d.month]}"

# Midterm events that are not app days (father's plan, content/midterm-plan.md "26 Nov: checkpoint 1 = paper midterm mock").
REPAIR_CHECK = D("2026-12-10")          # ด่านเช็กซ่อม (printed or in-app, written by front-page queue 3)
LAST_MIDTERM_LESSON = "math-parallel-2"  # the last lessonQueue entry the father dated before the midterm (29 Nov)
# School headings (the school's midterm topic list, 26 Nov) for each midterm lesson.
HEAD = {
  "math-dotplot-1": ("คณิต", "สถิติ"), "math-stats-4": ("คณิต", "สถิติ"), "math-stats-3": ("คณิต", "สถิติ"),
  "math-stats-1": ("คณิต", "สถิติ"), "fix-math-1": ("คณิต", "สถิติ + เส้นขนาน (บทจับจุดพลาด)"), "math-stats-5": ("คณิต", "สถิติ"),
  "math-stats-6": ("คณิต", "สถิติ"), "math-congruence-1": ("คณิต", "ความเท่ากันทุกประการ"),
  "math-congruence-2": ("คณิต", "ความเท่ากันทุกประการ"), "math-parallel-1": ("คณิต", "การให้เหตุผลทางเรขาคณิต"),
  "math-georeason-1": ("คณิต", "การให้เหตุผลทางเรขาคณิต"), "math-parallel-2": ("คณิต", "การให้เหตุผลทางเรขาคณิต"),
  "sci-solution-1": ("วิทย์", "สารละลาย: องค์ประกอบ"), "sci-solution-2": ("วิทย์", "สารละลาย: สภาพละลายได้"),
  "sci-solution-7": ("วิทย์", "สารละลาย: ความเข้มข้น"), "fix-sci-1": ("วิทย์", "สารละลาย (บทจับจุดพลาด)"),
  "sci-solution-3": ("วิทย์", "สารละลาย: ความเข้มข้น"), "sci-solution-4": ("วิทย์", "สารละลาย: สภาพละลายได้"),
  "sci-solution-5": ("วิทย์", "สารละลาย: โจทย์รวม"), "sci-solution-8": ("วิทย์", "สารละลาย: การใช้สารละลาย"),
  "sci-solution-6": ("วิทย์", "สารละลาย: ความเข้มข้น (ppm) และการเตรียม"),
  "sci-separation-1": ("วิทย์", "การแยกสารผสม"), "sci-separation-3": ("วิทย์", "การแยกสารผสม"),
  "sci-separation-4": ("วิทย์", "การแยกสารผสม"), "sci-separation-2": ("วิทย์", "การแยกสารผสม"),
}
# names the father uses on the front page where the set's own topic is misleading (sci-solution-8's topic says "สารละลาย 6")
NAME = {"sci-solution-8": "สารละลาย 8: สารละลายรอบตัว การใช้และความเข้มข้นบนฉลาก"}
def nm(sets, lid): return NAME.get(lid) or sets[lid].get("topic", lid)
SUBJ_SPELLS = {"วิทย์": {"s3", "s4"}, "คณิต": {"m15", "m16", "m22"}}

def load():
    cal = J("content/calendar.json"); sets = {}
    for f in sorted(os.listdir(os.path.join(ROOT, "content/sets"))):
        if f.endswith(".json"):
            s = J("content/sets/" + f); sets[s["id"]] = s
    return cal, sets

def day_kind(cal, d):
    ds = d.isoformat()
    if ds in (cal.get("holidays") or {}): return "holiday", cal["holidays"][ds]
    if ds in (cal.get("schoolOff") or {}): return "holiday", cal["schoolOff"][ds]
    for b in cal.get("schoolBreaks") or []:
        if b["from"] <= ds <= b["to"]: return "holiday", b.get("name", "")
    if d.weekday() >= 5: return "holiday", "วันเสาร์" if d.weekday() == 5 else "วันอาทิตย์"
    return "school", "วันไปโรงเรียน"

def exam_phase(cal, d):
    ds = d.isoformat(); prep = None
    for x in cal.get("schoolExams") or []:
        if x.get("days"):   # per-day plan (app examAt, 30 Nov): only listed dates belong to the exam
            c = x["days"].get(ds)
            if c: return ("during" if c["kind"] == "during" else "prep", {**x, "_day": c})
            continue
        if x["from"] <= ds <= x["to"]: return ("during", x)
        start = D(x["from"]) - dt.timedelta(days=x.get("prepDays") or cal.get("examPrepDays") or 7)
        if start <= d < D(x["from"]) and prep is None: prep = ("prep", x)
    return prep

def slot(cal, d):
    """What the app serves on day d: ('lesson', None) or (kind, label) with no lesson."""
    ex = exam_phase(cal, d)
    if ex and ex[0] == "during": c = ex[1].get("_day") or {}; return ("exam", (c.get("label") or ex[1]["name"]) + (" (วันนี้ไม่มีภารกิจบังคับ)" if c.get("rest") else ""))
    for c in cal.get("checkpoints") or []:
        if c.get("date") == d.isoformat():
            return ("paper", "ด่านบนกระดาษ: " + c.get("subject", "")) if c["kind"] == "full" else ("cp", "ด่านประเมินในแอป " + c.get("setId", ""))
    if ex and ex[0] == "prep":
        c = ex[1].get("_day")
        if c: return ("prep", "ทบทวน " + " + ".join(x for x in [f"วิทย์ {c['sci']} ข้อ" if c.get("sci") else "", f"คณิต {c['math']} ข้อ" if c.get("math") else ""] if x) + (" แบบเบาๆ" if c.get("light") else ""))
        return ("prep", "ทบทวนก่อน" + ex[1]["name"])
    kind, _ = day_kind(cal, d)
    if kind == "school" and d.weekday() == 4 and d.isoformat() not in (cal.get("lessonDays") or {}): return ("repair", "ชุดซ่อมวันศุกร์")
    return ("lesson", None)

def project(cal, sets, done, start, end):
    queue = [i for i in cal["lessonQueue"] if i in sets and sets[i].get("kind") == "lesson"]
    todo = [i for i in queue if i not in done]; out = []; d = start
    while d <= end:
        k, lab = slot(cal, d)
        if k == "lesson":
            lid = todo.pop(0) if todo else None
            out.append((d, "lesson", lid))
        else: out.append((d, k, lab))
        d += dt.timedelta(days=1)
    return out

def midterm_lessons(cal):
    q = cal["lessonQueue"]; last = q.index(LAST_MIDTERM_LESSON)
    return [i for i in q[: last + 1] if i in HEAD]

def exam_for(cal, lid):
    """(exam, date of this subject's paper)"""
    subj = HEAD[lid][0]; spells = SUBJ_SPELLS[subj]
    for x in cal.get("schoolExams") or []:
        if set(x.get("spells") or []) & spells and x["to"] >= "2026-11-01":
            for ds, c in sorted((x.get("days") or {}).items()):
                if c["kind"] == "during" and subj in (c.get("label") or ""): return x, D(ds)
            return x, D(x["from"])
    return None, None

def build(args):
    cal, sets = load()
    today = D(args.get("today") or dt.datetime.now(dt.timezone(dt.timedelta(hours=7))).date().isoformat())
    start = D(args["from"]) if args.get("from") else today + dt.timedelta(days=1)
    done = args["done"]
    mids = midterm_lessons(cal)
    exams = [x for x in cal.get("schoolExams") or [] if x["to"] >= today.isoformat()]
    end = max(D(x["to"]) for x in exams if D(x["to"]) <= today + dt.timedelta(days=40)) if exams else today + dt.timedelta(days=21)
    proj = project(cal, sets, done, start, end)
    when = {lid: d for d, k, lid in proj if k == "lesson" and lid}
    mock = next((D(c["date"]) for c in cal.get("checkpoints") or [] if c["kind"] == "full" and D(c["date"]) >= today - dt.timedelta(days=7)), None)
    rows = []
    for lid in mids:
        subj, head = HEAD[lid]; s = sets.get(lid, {}); x, exd = exam_for(cal, lid); exd = exd or end
        if lid in done:
            td = done[lid]; st = f"✅ สอนแล้ว {th(td, False)}" if td else "✅ สอนแล้ว"
        elif lid in when:
            td = when[lid]; st = f"📅 {th(td)}" + (" ⚠️ หลังวันสอบ" if td >= exd else "")
        else:
            td = None; st = "⚠️ ไม่ทันก่อนสอบ (ตกไปช่วงทบทวน)"
        tests = []
        if td:
            if mock and td < mock: tests.append(f"ด่าน {th(mock, False)}")
            elif mock and td < REPAIR_CHECK: tests.append(f"ด่านเช็กซ่อม {th(REPAIR_CHECK, False)}")
            sw = td + dt.timedelta(days=7)
            if sw < exd: tests.append(f"ย้อนคาถา ตั้งแต่ {th(sw, False)}")
            else: tests.append("ทบทวนก่อนสอบ (สอนไม่ถึง 7 วันก่อนสอบ)")
        elif lid in done: tests.append("ด่าน / ย้อนคาถา")
        rows.append({"id": lid, "subject": subj, "head": head, "topic": nm(sets, lid), "status": st, "tests": tests,
                     "date": td.isoformat() if td else None, "exam": exd.isoformat()})
    # what one more lost day would do: re-project from start+1 with the same done list
    lost = project(cal, sets, done, start + dt.timedelta(days=1), end)
    lost_when = {lid: d for d, k, lid in lost if k == "lesson" and lid}
    falls = [lid for lid in mids if lid not in done and lid in when and lid not in lost_when]
    return {"today": today.isoformat(), "from": start.isoformat(), "proj": proj, "rows": rows, "falls": falls, "sets": sets, "mock": mock}

def md(r):
    sets = r["sets"]; out = []
    out.append(f"อัปเดต {th(D(r['today']))} · คำนวณจากกติกาแอปจริง โดยสมมติว่าตั้งแต่ {th(D(r['from']))} น้องทำครบทุกวัน")
    out.append("")
    out.append("## ส่วนที่ 1: หัวข้อที่โรงเรียนสอบ สอนแล้วหรือยัง และทดสอบที่ไหน")
    out.append("| วิชา | หัวข้อตามโรงเรียน | บทในแอป | สถานะ | ทดสอบที่ |")
    out.append("|---|---|---|---|---|")
    for x in sorted(r["rows"], key=lambda x: (x["subject"] != "วิทย์", x["head"], x["date"] or "9999")):
        out.append(f"| {x['subject']} | {x['head']} | {x['topic']} | {x['status']} | {' · '.join(x['tests']) or '–'} |")
    for sj in ("วิทย์", "คณิต"):
        rs = [x for x in r["rows"] if x["subject"] == sj]
        globals().setdefault("_sum", []).append(f"{sj}สอนแล้ว {sum(x['status'].startswith('✅') for x in rs)} จาก {len(rs)} บท")
    late = [x for x in r["rows"] if "⚠️" in x["status"]]
    out.append("")
    out.append("สรุป: " + " · ".join(globals().pop("_sum")) + (" · ⚠️ ไม่ทันก่อนสอบ " + str(len(late)) + " บท" if late else " · บทที่เหลือลงวันครบก่อนสอบ"))
    out.append("")
    out.append("## ส่วนที่ 2: ปฏิทินรายวันถึงวันสอบ")
    out.append("| วัน | ภารกิจหลัก |")
    out.append("|---|---|")
    for d, k, v in r["proj"]:
        if k == "lesson": txt = f"📘 บทใหม่: {nm(sets, v)}" if v else "ไม่มีบทใหม่ (คิวหมด)"
        elif k == "repair": txt = "🔧 ชุดซ่อมวันศุกร์ (ไม่มีบทใหม่)"
        elif k == "paper": txt = f"📝 {v} (ทำบนกระดาษ)"
        elif k == "prep": txt = f"🔁 {v} (ไม่มีบทใหม่)"
        elif k == "exam": txt = f"✏️ {v}"
        else: txt = v
        if d == REPAIR_CHECK: txt += " · ด่านเช็กซ่อม"
        out.append(f"| {th(d)} | {txt} |")
    out.append("")
    out.append("## ส่วนที่ 3: ถ้าพลาดอีกวัน (วันขั้นต่ำหรือไม่ได้ทำ)")
    if r["falls"]:
        out.append("ทุกบทจะเลื่อนไป 1 วัน และบทนี้จะไม่ทันก่อนสอบ: " + ", ".join(nm(sets, i) for i in r["falls"]))
        out.append("ทางเลือกที่ผมจะเสนอพ่อ (พ่อตัดสิน ผมไม่ย้ายเอง): ใช้วันศุกร์หรือวันด่านเช็กซ่อมสอนแทน หรือตัดบทที่สำคัญน้อยที่สุดก่อน "
                   "(ลำดับตัดที่ตกลงไว้: ppm ในสารละลาย 6 ก่อน แล้วโจทย์รวมสารละลาย 5)")
    else:
        out.append("พลาดอีก 1 วัน ยังสอนครบก่อนสอบ (บทเลื่อน 1 วัน ด่านและวันทบทวนเท่าเดิม)")
    return "\n".join(out)

def main(argv):
    args = {"done": {}}; i = 0; key = None
    while i < len(argv):
        a = argv[i]
        if a in ("--from", "--today"): args[a[2:]] = argv[i + 1]; i += 2; key = None; continue
        if a == "--json": args["json"] = True; i += 1; continue
        if a == "--done": key = "done"; i += 1; continue
        if key == "done":
            lid, _, ds = a.partition("="); args["done"][lid] = D(ds) if ds else None
        i += 1
    r = build(args)
    if args.get("json"):
        print(json.dumps({k: v for k, v in r.items() if k not in ("sets", "proj")} | {"proj": [(d.isoformat(), k, v) for d, k, v in r["proj"]]}, ensure_ascii=False, default=str, indent=1))
    else: print(md(r))

if __name__ == "__main__": main(sys.argv[1:])
