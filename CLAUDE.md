# สมุดคาถา — project memory (read this first, in every session)

A daily science/math practice web app a Thai father built with Claude for his daughter (ม.2), to prepare for the
first-round exam of the shared science-school admission (วมว./MWIT/PCSHS), mid-November 2570 (2027).
The father talks to Claude in **Thai**. Reply to him in Thai.

This file is the long-term memory. Chats are disposable; this repo and the status doc are not.

## Hard rules (never break; they come from the father)
1. **This repo is public.** Never write her name or nickname, her school, her grades, photos or any personal detail
   into any file or commit message. Say "the student" / "her school". (Nickname is typed on her own device; texts use `{name}`.)
2. **Never copy copyrighted questions** (tutor books, textbooks, school workbooks, recalled past papers). Write own
   questions; topics and style only. Never put PDFs or scans in the repo. Recalled exam papers stay on the father's
   computer and are used only as a printed, timed external mock; only scores enter the system.
3. The chemistry e-books (ID-Book 3121/3122/3123, from a course the student took) carry the student's name as a diagonal
   watermark. Father clarified 19 Nov 2026: reading these files is ALLOWED (topics, problem styles, difficulty); what is
   forbidden is writing that name, or any trace of it, into the public repo, a commit or a figure. Rule 2 still applies
   (no copied questions). Never use real character, brand, game or band names (use the feel only).
4. Do not circumvent DRM or blocked sites. If a site is refused, say so and ask the father for the file.
5. **Every new question set gets an independent blind answer check** (a separate agent solves it before seeing the
   key) before it is committed. It caught a wrong key on 12 Nov; never skip it.
6. **Never present our own question-bank accuracy as exam readiness.** Be honest about what the system cannot yet
   measure (the father decides in February whether tutoring is also needed).
7. XP never buys random outcomes; no guilt mechanics; animals are welfare-safe; enemies are pollution monsters,
   nobody gets hurt. Never call her "หนู"; use `{name}` or "เธอ". Father approves missions and guests.
8. The correct option is written at index 0 (`"a":0`); the app shuffles. Never refer to an option by position.
9. Be detailed and honest with the father about capability, limits and needs. Warn before heavy usage; read
   books in portions and ask permission before big reads (scans cost ~10x a text PDF per page).

## Focus until 31 Dec 2026 (father, 24 Nov 2026) — check EVERY decision against this, and warn him when a request drifts
Do not plan for the entrance exam yet. December is a trial to decide, in a first pass, whether this system really helps her learn.
Only two goals count until then:
- **G1 midterm:** she walks into the school midterm (**Mon 14 – Thu 17 Dec 2026**, school schedule the father got 24 Nov evening;
  was estimated 21–25 Dec; **per subject, father 29 Nov: science Mon 14 Dec, 50 min · math Thu 17 Dec, 70 min**, plan impact in
  content/midterm-plan.md "29 Nov: science 14 Dec 50 min, math 17 Dec 70 min"; **father 29 Nov 14:10: review split by subject
  (option 1, app change in front-page queue 1, live before 10 Dec) and lessons swapped: sci-solution-6 Tue 8 Dec, math-parallel-2
  Wed 9 Dec**; the school gives no MC/written split, so use the default sizes there and do not ask again) ready and confident, on the school's scope (content/midterm-plan.md, section "24 Nov: midterm moved").
  Final exam Tue 23 – Fri 26 Feb 2027.
  **Father chose plan ก (24 Nov 19:33):** lessons run to Wed 9 Dec (changed 26 Nov, father: sci-solution-6 with ppm / preparing solutions is taught before the midterm, 9 Dec, after math-parallel-2), prep Thu 10 – Sun 13 Dec (`prepDays` 4 on the midterm; was 5),
  cp-1 Sun 6 Dec, mock Thu 10 Dec (holiday), repair 11–13 Dec; **26 Nov (father): compass constructions are probably NOT tested, so no
  construction lesson (he will tell us if that changes); parallelogram proofs stay (math-georeason-1); 8 Dec = math-parallel-2;**
  **7 Dec = new sci-solution-8 (uses of solutions, from the school's own file); sci-solution-6 (ppm, energy, preparing) moved after the
  midterm**; meaning-sci-1, meaning-math-1, tool-ratio-table-1 after the midterm.
  **26 Nov (father agreed): checkpoint 1 becomes the midterm mock on Mon 7 Dec (holiday)**; sci-solution-8 moves to Sun 6 Dec;
  the separate 10 Dec mock is dropped and Thu 10 Dec becomes a short "ด่านเช็กซ่อม" (new items only on subtopics weak on 7 Dec +
  the 8–9 Dec lessons) so 7 → 10 Dec shows whether repair built understanding (G2). Mock content = the 5 midterm topics only
  (reuse cp-1's 13 midterm items; its 11 off-scope items go to a January checkpoint), every item tagged by days since taught
  (≥ 7 days feeds criterion 4), confidence taps on. Real exam (father): per subject ~50–60 min, multiple choice + written
  show-your-work. Agreed 26 Nov: printed paper, science and math as separate 60-min sets (≥ 1 h break), MC + written, a 4-level
  ladder up to IPST-exercise level (L3–L4 ~25–30% per father, not 40%; IPST ม.2 เล่ม 1 solutions exercises read 27 Nov in queue 2ก, notes in content/school-plan.md); father types MC answers into the chat and photographs written pages for my analysis (no app
  entry page). Full design: content/midterm-plan.md "26 Nov: checkpoint 1 = paper midterm mock". Front-page queue 2 writes it
  (by Fri 4 Dec, printable Sat 5 Dec); split 26 Nov into 2ก (read IPST chapter; DONE 27 Nov) and 2ข (write the sets, Tue 1 Dec; blueprint from school scope, her data only for no-repeat items and distractors: see midterm-plan.md "Queue split").
- **G2 real understanding:** find, by trying and measuring, how she learns well with the app, and adapt it so that understanding
  actually comes from using it (talk cards, worksheet page, level-1 gate, her taps and ratings, her own words).
Decision filter for any new work, request or nightly writing: does it serve G1 or G2 before 31 Dec? If not, it goes to the backup
tab "คิวสำรอง (หลัง ธ.ค.)" in the status doc, not into the queue. If the father asks for something exam-oriented, do it if he insists,
but first say in one line that it is outside the December focus. Evidence for G2 is her behaviour and words (ratings, taps, peeks,
cross-day retries on taught midterm topics, what she says), not our bank accuracy alone (hard rule 6); the school midterm is the
only outside measure. End-of-December first decision (queue row, ~26–31 Dec): go on / adapt / change method, judged against
criteria agreed in advance (draft on the front page ④, 24 Nov; once he approves, copy them here).
Backed up on 24 Nov (in the backup tab, with reasons): exam-source readings, ID-Books 3121/3123, post-midterm lesson writing, IPST
round 2 part 2, checkpoints 2–3, sweep low-data picking, second lesson a day, the final-term documents deadline, external exam
papers, P6 reading track, P7 voice, the Cloudflare move. **The weekly "10 minutes with dad" is paused** (father: she should first
learn through the new explanations); the tab stays. Fallback: if she rates a talk card "ยังงง" twice in a row, the nightly run asks
the father (front page ③ "พ่อควรทำ") to explain that one point aloud, since a person explaining is the channel she says works.
Six already-written post-midterm lessons stay at the end of `lessonQueue` (ratio ×3, number theory, motion, body), so a
"go on" decision in late December has ~6 school days of lessons before new writing is needed.
**Father's decisions 24 Nov 08:30.** (ก) APPROVED, front-page queue 1 (Opus): a "📖 อ่านคำอธิบาย" button that opens the
spoken-style `talk` card of the lesson teaching the item's subtopic (fallback: the current library/concept card) in carried
warm-ups, daily mistake review, repair sets and sweeps; shown after a wrong answer AND after a right answer that was guessed,
unsure, or had a wrong/own reason; before answering only on carried "ต่อจากบทก่อน" items (counted like `peek`: no คงทน credit);
sweeps and the mistake review stay answer-first (the unaided answer is the G2 evidence). Log the open and whether the next item
of the same subtopic is right. Also write `talk` cards backwards for the ~10 taught midterm lessons (math-dotplot-1,
sci-solution-1, math-stats-4, sci-solution-2, math-stats-3, sci-separation-1, sci-solution-7, math-stats-1, sci-separation-3,
math-parallel-1), most-missed subtopics first: 3–4 in that chat, then the nightly run one a night after its next-3 rule.
(ข) APPROVED end-of-December criteria, "go on" if most hold: (1) she says herself the new cards/system help her understand and
does not ask to go back to the book alone; (2) talk-card ratings in December: "เข้าใจ" ≥ half, "ยังงง" ≤ 1 in 5, new chosen over
old more often; (3) lesson level 2–3 accuracy since 23 Nov above the old 62/54% (aim ~70%); (4) midterm-topic items answered
≥ 7 days after teaching (cp-1, the mock, warm-ups/sweeps) right ≥ ~65%; (5) she says she walked into the midterm confident, plus
the real score when known (may come after December). Mixed reading: 3–4 pass but 1–2 fail = practice works but first teaching
should come from the book or a person (adapt toward P1/P3); 3–4 fail = change method or add a human explainer. Numbers 2–4 come
from our own questions: a learning trend, never exam readiness (hard rule 6).
**APPROVED 24 Nov 08:37 (front page ④ ง, จ; father: "ลุยเลย", then watch her feedback):** ง = one job per mission: lesson mission keeps only its own 2–3 warm items; carried items
become their own mission "ฝึกต่อจากบทก่อน"; the warm-up's retry-mistake and loop-check items move to the mistake review; the
warm-up's spaced/checkpoint items move into the sweep, which in December draws unseen items from midterm subtopics taught
≥ 7 days earlier (pool = lesson items the gate deferred/dropped, twins; no new writing at first). Answers the father's worry
that a midterm sweep repeats the mistake review: the review re-asks the exact missed items (fix), the sweep asks unseen items
(does understanding last). จ = keep the sweep lock; in December drop the time-gap size for a fixed size (school 6, holiday 10)
so weeks compare; days under 45 min are then reported as facts, alert only on < 25 min 3 days running. Build ก+ง+จ in ONE
chat = front-page queue 1 (Opus, no computer). Build notes: switch on by a date in `calendar.json` (a school day she has not
started; never mid-day), so verify.js can test both sides; keep each moved item's flags (`_chk`, `_loop`, `_retry`, `carry`)
so `spellStats`, `miscState`, `checkPlan`, `reviewPool` and the parent cards keep reading them; new mission key for the carried
items (home card, expedition stop, resume slot, flame/map-piece counting); the December sweep pool = midterm subtopics
(`currentSpells`) whose lesson she did ≥ 7 days ago, items she has never answered (gate-dropped/deferred lesson items, twins),
one per subtopic, oldest-taught first, fall back to the old sweep bank when short; the explanation button logs opens and the
next same-subtopic result; parent page shows both; publish the parent page; tell the father what she will see (one line for ③).
**BUILT 24 Nov 09:00 (front-page queue 1; father asked to switch on the SAME day, 24 Nov, because she only uses the app in the
evening):** `calendar.json` "december" {from 2026-11-24, to 2026-12-31, sweepSchool 6, minAge 7}; app.html `DEC`, `splitOn`, `decOn`.
(ง) `startSet` serves no due/chk/retry/loop/carry warm-up items from `DEC.from`; `startCarry` = mission key `carry` (record type
`carry`, in LESSON_TYPES, resume slot `carry`, home card `#carry-go`, expedition stop 🧩, flame via `carryOk`, not a lesson unit);
`startReview` (daily + repair) adds 1 `loopChecks` item; `reviewDueToday` also counts a due loop check. (จ) `sweepPlan` fixed size
in December (`fixed`, record `sweepFixed`, `sweepMid`); `decSweepSteps` = `checkPlan` ≤ 2 (chk) + `dueQuestions` 1 (due) +
`decSweepPool` (unseen items of lessons in `currentSpells` done ≥ minAge days ago, never her seen items or still-carried items,
one per subtopic, least recently swept then oldest taught, level 2 → 3 → 1; items `mid:true`) + old bank. (ก) `explSource`
(own lesson's talk card → a done lesson teaching the subtopic with a talk card → library → own lesson card), `explOn`
(review modes except comp, and carried steps), `explAfterHtml` (after wrong / guessed / unsure / wrong or own reason),
`explBefore` (carried items only, counts as `peek`), item fields `expl`, `explWhen`, `explSrc`. Parent card `decCard`
("ระบบ ธ.ค."): per day minutes (⚠ < 25), carried, loop checks, sweep (mid / chk), criterion 4, 📖 opens and the next
same-subtopic result vs wrong-without-opening. verify.js test "December: carried items are their own mission ...".
Talk cards written the same chat (most-missed midterm lessons from the parent db): sci-separation-3 (Rf, tower, steam, still),
sci-solution-1 (solvent: state first, then amount), sci-solution-2 (saturated, scaling by water, crystals in two steps),
math-parallel-1 (Z / C / F with 62°/118° figures, zigzag); remaining six are nightly, one a night (AUTOMATION.md).

## Commands (repo root)
- Build: `python3 tools/build.py` (makes `index.html` and `dist/parent.html` from `src/app.html` + `content/`)
- Verify: `node tools/verify.js` (must print "all checks passed")
- Commit: author `pitiwut-tee <pitiwut-tee@users.noreply.github.com>`, add the Co-Authored-By trailer for the model used
  and the `Claude-Session:` trailer given in the session.
- Push: `git fetch -q origin main && (git rebase -q origin/main || (python3 tools/build.py && git add index.html dist && git -c core.editor=true rebase --continue)); git push -q origin HEAD:main`
- Publish parent page: Artifact publish of `dist/parent.html` to https://claude.ai/artifact/59fiBfcRgbyEEC7mhXwqVR
  (read it first in a new session; if refused because the nightly run published a newer version, check that our build
  contains its content, then publish again). Its db may only use the collections declared on the artifact
  (`attempts`, `feedback`, `parentlog` since 17 Nov): a new collection needs `declare_capabilities` first, or writes fail.
  A db query's `limit()` must be 1..1000: above that the listener dies silently with `invalid_argument` and the page
  shows no history (happened 17 Nov with `limit(2000)`; the data was safe). The parent page now reads the newest 1000
  live and pages older records in 1000s; never raise a single limit above 1000.

## Map of the repo
- `src/app.html` the app (only edit when the father asks for an app change; the nightly run never edits it)
- `content/` everything the app teaches: `sets/*.json` (lessons, sweeps, mixed, passages, probes), `vocab.json`,
  `phonics.json`, `challenges.json`, `variants.json` (twin questions), `calendar.json` (`lessonQueue`, exam dates),
  `curriculum.json` (51 spells, ~243 subtopics) + `qtags.json` (every question id → subtopic; keep complete),
  `reteach.json` (repeated-error loop cards by subtopic), `library.json` (สมุดคาถา reading cards by subtopic + extra
  glossary `terms`)
- `tools/` build and verify (nightly run never edits)
- `content/paper/*.json` + `tools/paper.py` printed paper checkpoints (since 2 Dec: cp1 = midterm mock 7 Dec). Build:
  `python3 tools/paper.py content/paper/cp1.json OUTDIR --pdf` (needs `npm i @fontsource/sarabun` in OUTDIR or /home/claude/work/paper for the Thai font).
  PDFs go to the father, never into the repo. The key (printed letters, levels, days since taught) is in the `-key` file.
- `AUTOMATION.md` the lean nightly runbook; `docs/*.md` topic notes it points to (read only when needed)
- `content/school-plan.md`, `content/exam-analysis.md` what the school teaches now and what the real exam asks

## Where the live status is
- Father's status doc (Claude Docs, Thai): https://claude.ai/artifact/4kHsdKcNKfudfYGiyqbRQx
  (project id `1e56cbde-7272-43ad-9beb-270fb7f5f0dd`). Read it at the start of any session: it holds what the father
  must provide, decisions waiting, current numbers and the log of recent work. He edits it; his edits win.
  Tabs (17 Nov): **หน้าแรกของพ่อ** (first; his one-page dashboard, see "Father's front page" below) · สถานะและบันทึกงาน
  (needs table, numbers, decisions, log) · 10 นาทีกับพ่อ · ทดลองที่บ้าน N.
  Since 24 Nov also **คิวสำรอง (หลัง ธ.ค.)** (tab id `3eeff4a8-2539`): work parked by the December focus, with why and when.
  Since 12 Dec also **ทางเลือกโรงเรียน** (tab id `c1c707f2-3210`): backup-school research (entry rules, dates, effect on the
  plan, open decisions). School names and targets stay in that private tab, never in this public repo.
- Parent page (private artifact): https://claude.ai/artifact/59fiBfcRgbyEEC7mhXwqVR holds her results and his approvals.
- Student page: GitHub Pages of the repo `pitiwut-tee/fieldnote`.

## Starting a new chat (for any session that is not the nightly run)
1. Get the repo, in two steps (rule from 5 Dec 2026, below). **Read:** the repo is public, so for a plain question or
   discussion just `git clone --depth 1 https://github.com/pitiwut-tee/fieldnote /home/claude/fieldnote` and read this
   file; no `add_repo` needed. **Write:** when the father's message asks for work that commits (e.g. "ทำคิวที่ N"),
   `add_repo pitiwut-tee/fieldnote` (access push), register it, and work in that clone.
   Why: on 5 Dec the auto-mode safety check refused `add_repo` (push) when the only reason for it was the Project
   instructions and the father's first message was just a question; it allowed it once he typed "เชื่อม repo ได้เลย".
   The check wants push access to come from the father's own words in the chat, not from instructions in a file. So the
   standard opener is now only "ทำคิวที่ N ในหน้าแรกของพ่อ" (a work request). If `add_repo` is still refused, do not
   work around it: ask him in one line to type "เชื่อม repo ได้เลย", and keep reading meanwhile.
2. Read the status doc above. Do the task the father names. Do not re-explain the project to him.
   "ทำคิวที่ N ในหน้าแรกของพ่อ" = the row N of ② in tab หน้าแรกของพ่อ; its details are in "Build plan" below.
3. His folders on `D:\Krunee` and `D:\เตรียมม.ปลาย` are reachable only if the chat is linked to his computer.
   Most PDFs there are scans; view them as images. Staged copies are snapshots. Cheapest readable way (tested 19 Nov
   on ID-Book 3122): `pdftoppm -scale-to 1100 -jpeg`, paste two pages side by side into one image (~1550×1100), one
   Read per spread = half the images of page-by-page; Thai body text and tables stay readable. Keep working notes
   outside the repo (/home/claude/work), then write only the summary into the repo.
4. At the end: update the status doc (date chip, numbers, one row of "ทำเสร็จล่าสุด"), **and the front page**
   (rules below), and if you learned a new standing rule, write it into the right file here, not just into the chat.

## Father's front page (tab "หน้าแรกของพ่อ", made 17 Nov 2026 because he could no longer track work across chats)
One page he reads in ~2 minutes a day. Keep it short; history goes to the other tab, never here.
- ① พ่อทำอะไร เมื่อไร (since 7 Dec, father: the old checklist moved ticked items to the top and read as one block of text):
  ONE table in time order, columns เมื่อไร (day + moment, e.g. "อ 8 ธ.ค. ก่อนน้องเริ่ม") · พ่อทำ · ใช้อะไร (file / tab / chat) ·
  สถานะ (dropdown chip of enum "สถานะงานพ่อ" id 7ae0a22c-262d: ยังไม่ทำ / ทำแล้ว / ข้ามได้; he changes it, rows never move).
  Every chat / nightly run: delete rows whose day has passed, add rows for the next days from the plan, one line under the table
  for recurring habits. Keep it to what HE does; my work stays in ②.
  Name things so he can find them without decoding (father, 7 Dec evening: "ไฟล์ในแชทคิว 1 วันที่ 7 ธ.ค." confused him, because
  queue numbers shift): give the exact file name in quotes ("ชุดเขียน ว1 สำหรับน้อง.pdf") and name a chat by what happened in it
  and its date ("แชทที่พ่อส่งรูปด่าน 1 วันจันทร์ 7 ธ.ค.", "แชทที่เปิดเมื่อคืน อ 8"), never "แชทคิว N". A new chat is always opened
  with "ทำคิวที่ 1 ในหน้าแรกของพ่อ" (finished rows are deleted, so the next job is always row 1).
- ② คิวงานที่พ่อสั่งผม: one table, the ORDER he should open chats in (คิว · งาน · model · เปิดจากคอม · เมื่อไร) and ONE
  standard opener ending "ทำคิวที่ 1 ในหน้าแรกของพ่อ"; he changes only the number. When a chat finishes its queue item:
  delete that row and renumber; new work found in a chat is added as a row where it belongs and said in the reply.
  Never leave work only in a chat. Plain questions/discussion chats need no queue item.
- ③ ประเด็นน้องรายวัน: table วันที่ · เกิดอะไร · ใครต้องทำ (one of: **พ่อควรทำ** / ผมจัดการแล้ว / แค่รู้ไว้), newest
  first, ≤ 3 points a day, keep 7 days. The nightly run writes it. "พ่อควรทำ" rows also add an item to ①.
- ④ รอพ่อตัดสินใจ: **only items still waiting for him** (rule from 29 Nov: the old ④ had 18 items, 16 already decided, and he
  could not tell what was still his). One table row per open item: ด่วน (🔴 within 3 days · 🟡 within the week · ⚪ not urgent) ·
  เรื่อง · ตอบภายใน (the date, and why: which chat or app date needs it) · ทางเลือก (⭐ = my recommendation; short; details in
  CLAUDE.md / midterm-plan.md, not here) · ถ้ายังไม่ตอบ (what happens). None open → one row "ไม่มีเรื่องค้าง ✅". The moment he
  decides, in the same chat: delete the row and add ONE line to the table "บันทึกการตัดสินใจของพ่อ" in tab สถานะและบันทึกงาน
  (วันที่ · เรื่อง · พ่อตัดสินว่า · ทำแล้วหรือยัง, newest first). Never two items with the same letter. ①: drop items whose date
  has passed. · ⑤ วันสำคัญข้างหน้า (drop past dates) · ⑥ ของที่พ่อหามาให้ (one line; the
  full needs table stays in the other tab).
- Every chat and every nightly run updates the date chip at the top.
- Tab **แผนสู่กลางภาค** (since 30 Nov): the living midterm plan, generated by tools/plan.py and refreshed by the nightly run; the
  father asked for it to see, every day, what is taught, what is not, and which lesson falls on which date.

## Father's feedback 29 Nov 2026 on the talk cards (input for front-page queue 1, which he runs ~30 Nov night)
- She says clearly the new cards are better than the old ones. But on sci-solution-3 (28 Nov: % w/w, % v/v, % w/v) she understood
  almost nothing reading alone; the father opened the card screen by screen and explained each one aloud; only then she understood
  and did the practice (gate 6/6, L2 2/3).
- **The data hid it:** card passed in 18 s, no tapped sentence, rating "เข้าใจบางส่วน", 6/6. The 28 Nov nightly run read the 18 s as
  "barely read, maybe thought she knew it". Rule: when a person helped, ratings, taps and accuracy say nothing about the card; never
  read them as "the card works". We have no record of help yet: queue 1 adds one (e.g. a tap "มีคนช่วยอธิบาย" on the rating screen,
  record `talk.helped`), and criterion 2 of the December decision counts helped cards separately (a helped card is evidence for
  "a person explaining works", the P1/P3 reading). The "เข้าใจบางส่วน" 4 lessons in a row may partly be "understood after help".
- **Her words (father, 29 Nov 14:10):** she cannot point to one sentence; reading the whole card, everything blurred together. So the
  fix is the card's structure as a whole (roles, boxes, ≤ 4 lines, one term per screen), not rewording tapped sentences; do not ask
  the father for sentences again. Tap-to-mark misses this kind of confusion: a card can be "all confusing" with zero taps.
- What helps (father, from asking her): the spoken, told-as-a-story style helps; some wordings still confuse her; any long run of
  continuous text loses her; visual separation helps: boxes, colour-coded sections, bullets, space between lines.
- My read of the sci-solution-3 card (6 screens of 5–6 lines, every line the same plain style): rules, examples, traps and
  calculations look alike; the formula sits inside a sentence ("คิดจาก มวลตัวละลาย ÷ มวลสารละลาย × 100"); screen 4 brings two new
  names (v/v, w/v) and a three-way unit rule in ONE sentence (should be a 3-row table); abstract phrases ("ร้อยละถามคำถามเดียว",
  "100 ส่วน"); look-alike words (สารละลาย / ตัวละลาย / ตัวทำละลาย) side by side with nothing to tell them apart.
- Queue 1 does, besides the week review: (a) line roles in talk cards that render differently: idea (plain) · example box ·
  rule/formula box · trap box (warning colour) · comparison table · calculation one step per row; check dark mode; (b) writing
  rule in docs/writing-content.md "Spoken-style cards": ≤ 4 short lines per screen, one new term per screen, the three solution
  words always in their own fixed colour, every "A vs B vs C" as a table, a formula never inside a sentence, a worked number
  example before the rule; (c) rewrite the sci-solution-3 card first as the model (before/after shown to the father), then the
  next 3 lessons' cards; the nightly run follows the new rule; (d) the help record above. Ask the father which sentences
  confused her, if he remembers (her words beat my guesses).

## Front-page queue 1 DONE 30 Nov 2026 (week review + card structure + help record + split review)
- **Role-box talk cards** (app `talkLineHtml`, `TALK_ROLES`, `swWords`): a talk line is a plain string or one role object
  (`ex` `f` `rule` `trap` `calc` `table`), drawn as coloured boxes; ตัวละลาย / ตัวทำละลาย / สารละลาย always coloured (orange / blue /
  purple). Rules in docs/writing-content.md "Role boxes" (≤ 4 blocks a screen, one new term a screen, example before rule, formula
  only in an `f` box, every comparison a table, every common mistake a trap box). verify.js checks the shapes. Models:
  sci-solution-3 (rewritten, 10 screens) and sci-solution-4 (served 1 Dec). The nightly run converts the rest one a night in serve
  order (AUTOMATION.md "Added 30 Nov"). Old plain cards still render.
- **Help record:** the card rating screen requires "อ่านเองคนเดียว / มีคนช่วยอธิบาย" → `talk.helped`; parent card counts alone vs helped.
  A helped card's numbers never mean "the card works" (criterion 2 counts them apart).
- **Lesson slip rule:** Mon 30 Nov was a minimum day (homework), so the queue slid a day. Father chose (30 Nov): Fri 4 Dec serves the
  lesson instead of the Friday repair (`calendar.json` `lessonDays`, app `repairToday`). Any future slip: tools/plan.py section 3 shows
  what falls out; the father decides (④), never move lessons yourself.
- **Checkpoint 1** is the printed mock Mon 7 Dec as a `full` checkpoint (paper day: paper + vocab); `cp-1` set parked
  (`parkedCheckpoints`, verify accepts it); Sun 6 Dec serves sci-solution-8. (Queue 2 no longer needs to move app dates.)
- **Per-subject midterm review** (`schoolExams[0].days`, app `examAt`/`startExamReview`/`examBanner`): 10–12 Dec science 7 + math 3,
  13 Dec science 10, 14 Dec science exam = rest day (flame lit, nothing required), 15–16 Dec light math 8 (~12 min + vocab),
  17 Dec math exam = rest day. With `days`, only listed dates belong to the exam.
- **Living plan:** tools/plan.py (projected lesson dates from the app's day rules, scope table by school heading, "if another day is
  lost"); the status tab "แผนสู่กลางภาค" was rewritten from it 30 Nov and the nightly run refreshes it every night.
- **Week 24–30 Nov facts (our own items: a trend, never readiness):** active minutes 88/43/22/27/95/33/10 (mean ~45, very uneven);
  talk cards 5: เข้าใจ 0 · บางส่วน 4 · ยังงง 1 (math-stats-5, 29 Nov: 7.3 min on the card, 11 tapped sentences) and one known helped
  (sci-solution-3); gate passed in 6 level-1 items every lesson (L1 ~97%); day-1 level 2 11/16 = 69% (old 62%); carried level 2–3
  items 1–5 days later only 11/26 = 42% (29 Nov: 0/6 on separation-4 items) = the real gap: easy first items pass, harder items
  days later fail; midterm sweep items (criterion 4) 17/23 = 74%. Criterion 2 is failing on "เข้าใจ" so far.
- Not done in queue 1 (moved to the nightly run): box versions of math-stats-6, sci-separation-2, math-georeason-1, sci-solution-5,
  sci-solution-8, and math-stats-5 (rated ยังงง; its card opens from the 📖 button in reviews).

## Father's feedback 1 Dec 2026 (chat, not a queue item; queue 1 = checkpoint 1 still to run)
- She re-read math-stats-5 alone (library book view, 1 Dec, 10.5 min) and understood most of it; the father helped only a little.
  She says the box cards are much clearer. Evidence for G2 (a box card can teach alone), but one card, and the father helped a bit.
- (1) Screens read as separate topics (screen 8 "two classrooms": what is it about, is its table the earlier one?). Fixed: `lead` per
  screen + `thread` per card (app `leadHtml`, `threadHtml`; talk flow, book view, summary), one running example incl. the hook;
  verify.js requires them on box cards. Done for math-stats-5, math-stats-6, sci-solution-3, sci-solution-4.
- (2) "ที่ต้องแลก: … ไม่รู้คะแนนจริงทีละคนแล้ว": translated idiom + dangling "แล้ว". Rule "Thai that reads like a person"
  (docs/writing-content.md) + `BAD` phrase list in verify.js.
- (3) "อ่านคำใบ้แล้วยิ่งงง" (often; 1 Dec on pl1p9~v1, review, 2 hints, 141 s): the stem described a zigzag in words with no figure,
  and both hints were questions about that imagined figure. Measured: 1 in 8 first hints is a question back at her, most are
  telegraphic fragments. Fixed pl1p9 + pl1p9~v1 (figure, hints); hint rules in docs/writing-content.md "Hints"; app button
  "😵 อ่านแล้วงงกว่าเดิม" under each opened hint (`hintBad`, parent page alert); nightly rewrites reported hints and, slowly,
  the hints of items served next (AUTOMATION.md "Added 1 Dec").
- **Book-view marks BUILT 2 Dec (father: "เพิ่มได้เลย"):** in the book view of a talk card every line/box is tappable "❓ งง" (toggle;
  `bindBook(root,c,sink)`, `cardIdOf`): over a question (📖 peek / 📖 อ่านคำอธิบาย) the marks go to the item (`bookMarks:[{card,s,l,t}]`),
  in the library to the `lib` record (`marks`). Parent page alert "❓"; the nightly run rewrites those lines like talk.marks.

## Heavy-homework day (father, 5 Dec 2026; APPROVED, front-page queue 1, Opus, no computer)
On 2–4 Dec she had a lot of school homework; the father let her do only the lesson (plus vocab/review on 4 Dec) and skip the
carried mission and the sweep, and did NOT pick the 15-min minimum day because a minimum day has no lesson (30 Nov: every lesson
slid a day). That was right for G1. Standing priority on such days, cut from the end: **lesson > carried ("ฝึกต่อจากบทก่อน") >
daily mistake review > sweep > vocab** (carried = her weakest point, L2–3 days later ~42%, and it unlocks the sweep; carried items
drop after 14 days; sweep items wait, only criterion-4 data is lost; vocab is not on the midterm).
**Build (queue 1):** a home button "วันนี้การบ้านเยอะ" next to the minimum-day choice. Pressed → that day's required missions are
the lesson (or the day's exam-review set on review days) + the carried mission only; flame lit when both are done; review, sweep and
vocab stay available but optional; record `daymode` with `level:"hw"` (keep the `mini` flow untouched; never pull lessons forward;
on a paper/rest day the button is hidden). Parent page lists hw days like minimum days. Nightly run: an hw day is not a skipped
mission and not a < 25-min alert day (report its minutes as fact). verify.js test both sides. Tell the father/her in one line.
**BUILT 5 Dec 2026 (front-page queue 1):** `calendar.json` `hwDay.from` 2026-12-05; app `dayInfo` → `info.hw` (the day keeps its
normal level), `need` → `{units:1,hw:true}` (after the checkpoint/paper check, before exam prep, so on an exam-review day the
required set is the review), `isMet` hw = 1 unit + `carryOk`, `missionList` hw = lesson (+ carry when there are carried items);
`hwDayOn` (button `#dm-hw` → confirm `#dm-hwsave`, back `#dm-unhw`; hidden on min / checkpoint / paper / exam / rest days);
`hwOptionalHtml` offers vocab, the mistake review and the sweep (sweep still opens only after the required missions) as
"ไม่บังคับ". Parent page: section "📚 วันการบ้านเยอะ" next to the minimum days; the December card marks the day "📚" instead of ⚠.
Also fixed: the finish screen's "still to do" list had no names for `carry` / `review` (showed "undefined"). AUTOMATION.md rule
added. verify.js test "heavy-homework day ..." (note: the verify page clock is tomorrow, take times from the page's `Date.now()`).

## Trap boxes rewritten (father, 5 Dec 2026; DONE same day)
She told the father many times she did not understand the trap boxes at all ("อ่านแล้วไม่เข้าใจเลย"). He found them terse, as if a
point appeared from nowhere. Cause: one bare line with a wrong working but no question, no right answer and no reason; library cards
listed "(1) … (2) … (3) …" fragments. Fix: a trap is `{if, wrong, right, why}` (or a list), drawn as 🧩 โจทย์ / ❌ คิดแบบนี้ผิด /
✅ ที่ถูก / 💡 เพราะ (app `trapHtml`, `trapText`, `isTrapObj`; library book view and deck; talk box; read-aloud text). verify.js
`trapErr` rejects any other shape. All 29 talk traps (sets 009 015 016 017 024 042 052 056) and the 10 library cards with traps were
rewritten and independently checked (all numbers right; 12 wording gaps fixed). Rule: docs/writing-content.md "Traps"; nightly: AUTOMATION.md.

## Letters answer questions the student can still see (rule from 22 Nov 2026)
She does not remember which question she typed about (sweeps are 10–15 items, the letter comes the next day), so a
letter that only explains the idea leaves her unable to follow it. Every answer in a letter must carry, in the letter
text itself: the question stem (copy our own question text), her typed words in quotes, then the answer. Give the
final answer of a "try it yourself" item at the end of the letter. Find her questions in the parent db
(`attempts` docs, field `confused[]`: `qid`, `prompt`, `ask`) and answer every one; answer the typed `ask`, not a
nearby note (the first 22 Nov letter answered the "solvent" note from 20 Nov and missed the typed "ไม่รู้คำอังกฤษ" on
sepp5~v1). **Father approved 22 Nov ("ทำ") → front-page queue 3 (Opus, no computer, before 29 Nov):**
(1) letters may carry `replies:[{qid, ask?, text}]`; the app shows, per reply, the question stem + its figure (existing
`geo`/`svg` renderers) + her typed words above the answer (qid is looked up in sets, `variants.json`, sweeps; if not
found fall back to the plain `text`); keep the plain `text` field working for old letters. (2) a "คำถามของฉัน" page
(home entry like the library): lists every `confused[]` entry with an `ask` from her own progress, each with the
question, her words and the letter reply when one exists (match by qid + ask). **BUILT 24 Nov (queue 2):** `letterBody`/`replyHtml`
(`replies`, `end`; options shown in hashed order, never stored order), `renderMyQ` (view "myq"; entry on home under the library
line and inside the library list), matching by qid + ask (`replyFor`); letter 24 Nov rewritten in the new form; format rules in
docs/features-and-companion.md "Letters"; verify.js tests "letter replies ..." and "คำถามของฉัน ...". Parent page shows the
letters with their replies (no open-logging added).
**Tap-through fix 24 Nov (queue 2b):** after any sheet closes, clicks outside a sheet are ignored for 600 ms (`tapGuardUntil`,
`SHEET_GUARD_MS`); a sheet's backdrop ignores taps in its first 600 ms; "🤔 ยังคิดไม่ออก ดูเฉลย" tapped within 4 s of a question
appearing asks once more (`DK_CONFIRM_MS`, item `dkAsk`). verify.js sets `window.__noTapGuard` for the generic player and has its
own guard test. The 📖 / hints / "ยังคิดไม่ออก" are hidden during a predict step **by design** (predict = a gut guess before any
help); a line under the predict options now tells her they appear after she guesses. Add `tools/verify.js` checks (a reply with a qid renders the stem and figure;
unknown qid falls back); parent page change only if the page logs opens (optional).
**Added 22 Nov (father: the Z/C words alone were not visualisable, he and she were both lost):** a letter reply must be
able to carry a figure too (`fig` in the reply, same `geo`/`svg` kinds). Sample for the ladder question (fxmp6): `docs/zc-ladder.svg`
(Z = equal 65°/65°, C = 115° + 65° = 180°; Thai labels, rendered and looked at). Rule for letters: whenever an answer
says "imagine a shape" (Z, C, angle pairs, graphs), give a figure, never words alone; until queue 3 exists, send the
figure to the father as an image in the chat so he can show it to her.

## Student feedback 22 Nov 2026: "สมุดคาถา understands less than a textbook + exercises" (father: very important)
Said by the student unprompted; the father drew out two reasons. Treat as design evidence, not as a mood.
(1) **Too few basic items before the jump.** A new lesson = one concept card + ~3 level-1 items, then level 2 starts at
item 4 and level 3 by item 7–8 (measured 22 Nov over 37 lessons: median 8 practice items, median 3 level-1, level 2 at
item 4; even the 13–14-item retrofits kept 3 level-1 and added level 2–3). Her accuracy L1/L2/L3 = 85/62/54%. A book
gives a worked example then many graded drill items of one kind; we gave retrieval/spacing/understanding checks on top of
a thin first learning, and the retrieval layer has little to retrieve. Design error on our side (mine), not her effort.
(2) **No way back to the explanation while working.** In a question she has only hints; "📖 ไปอ่านเรื่องนี้" appears only
after a wrong answer, and only through the subtopic library card (fallback: lesson summary). She cannot open the formula or
the lesson card before answering, as she would flip back a page in a book.
Fixes proposed to the father (front page ④, waiting for his choice; do not build the big parts before he chooses):
(A) a "📖 ดูเนื้อหา/สูตร" button on every lesson question that opens the lesson's concept card as an overlay without
leaving the question, logs `peek`, never blocks; a peeked item still counts as practice but, like a hint, cannot resolve a
misconception or count toward "คงทน"; checkpoints and spaced checks keep it off. (B) acquisition before retrieval: every
lesson = concept card → 1–2 fully worked examples → **≥ 6 graded level-1 items of the same kind, answered with the card
one tap away** → level 2 → level 3, so level 2 starts at item ~8, not 4; the extra minutes (~4–6 per lesson) also close the
daily-time gap, so this replaces the "second lesson a day" idea (use depth, not breadth). (C) optional later: a mastery gate
("4 of the last 5 right") instead of a fixed count. Spacing, loop, sweep and checkpoints stay as the retention layer.
Interim rule (AUTOMATION.md, 22 Nov): until he chooses, the nightly run adds level-1 items first. This is also a data point
for the February "teaching method vs depth" decision: log what changes after (B).

**Father's decision 22 Nov 23:56 and the learning-science basis.** He agreed A+B and asked whether 6 level-1 items are enough and
whether level 2-3 should come on day 1. Research (Sweller/Kalyuga worked-example + expertise reversal; Rosenshine ~80% success in guided
practice; Wilson 2019 "85% rule", derived for machines/perception so only a hint for a child; Bjork desirable difficulties; mastery learning ~7
opportunities per skill on average, 3 in a row as a usual threshold) says: novices need examples and many successful easy items first; difficulty only
helps if she can overcome it (her L2/L3 = 62/54% is below the ~80-85% range); interleaving/spacing come after acquisition. So 6 is a floor, not a constant:
target = a mastery gate ("4 of the last 5 right", cap ~12 level-1 items), day 1 only 2-3 level-2 items as a readiness check, level 3 on later days
(spaced / sweeps / checkpoints). **Content side starts 23 Nov** (nightly writes level-1 first, see AUTOMATION.md; fix-sci-1 and math-congruence-1 already
have 6); **app side** (peek button, mastery gate) is a front-page queue row, not tied to 27 Nov. Measure after: level-1 items needed to reach the gate,
L2/L3 accuracy vs 62/54%, and whether peeks fall over time.
**App side BUILT 23 Nov (front-page queue 2, commit after 9d4b828):** settings in `calendar.json` `gate` (read as `GATE` in app.html).
(A) "📖 ดูเนื้อหา/สูตร" (`canPeek`, `peekCard`): only on a lesson's own practice items (phase "ฝึกทำ") before answering; overlay of the
concept summary (points + figs + formulas + vocab); item gets `peek:n`, record gets `peeks`; `chkOk`, `spellStats` and the
misconception check ignore peeked answers (no คงทน / tier / resolve credit); it still counts as practice and toward the gate.
(B) gate (`gateEligible`, `gateApply`): applies from 2026-11-23 to a lesson she has never done that has **>= 6 level-1 items**
(fewer → old behaviour; the nightly run is filling them in queue order). Practice is served level 1 first (stable sort); after each
level-1 answer: pass = >= 6 answered and 4 of the last 5 right (right = correct, not guessed, not full hint, not "don't know"); stop
also at 12 (cap) or when level 1 runs out. Then 3 level-2 items stay (2 if not passed); unused level-1 items are dropped; the other
level-2, every level-3 and a level-3 challenge are trimmed (`gated`) and listed in the record's `gate.deferred`. A moved explain step
goes to the last kept level-2 item. She sees one short note (no guilt). Deferred items come back as lesson warm-up "ต่อจากบทก่อน"
(`carryQuestions`, `dueIds` prefix `g:`, item `carry:true`, no peek), up to 6 a lesson day, oldest lesson first, lower level first,
dropped after 14 days (a lesson like fix-sci-1 defers 12, so not all come back: they stay in the bank for twins/sweeps).
Resume keeps the trimming. Parent page card "บทเรียนแบบพื้นฐานก่อน" (tab with the readiness pane): per lesson level-1 used,
result, day-1 level-2, peeks, deferred; level-2/3 accuracy since 23 Nov vs 62/54%; carried items done. verify.js test
"level-1 gate, carried items and the 📖 peek button". **Effect on time:** a gated day-1 lesson is shorter than the old full
lesson (e.g. fix-sci-1: 9 practice items instead of 20) while carried items add up to 6 to the next lessons' warm-ups; the nightly
time report must watch whether weekday minutes drop, and say so on the front page. Worked examples (B's "1–2 fully worked
examples") are content: not built in the app; the concept card/`ex` carry them for now.

## Student feedback 23 Nov 2026 (second round): "can I read the book and use the app only for exercises?" (WAITING for father)
She could not say why on her own; the father drew it out with yes/no questions, so treat each reason as a lead, not a finding.
Teaching text: (1) no pictures, she cannot see it in her head; (2) our wording "feels like AI" and is hard to read alone;
(3) she understands when a person explains aloud; read-aloud (TTS) does not help (not a human voice, just the text read out);
(4) long text on an iPad screen tires her more than a paper book. Practice: (5) 6 level-1 items still do not feel like
understanding; (6) a book shows the whole page of exercises and she chooses the order; the app forces one item at a time.
Father's dilemma: adapting fully may weaken reading further; not adapting leaves the system unfit.
Measured 23 Nov: concept `points` median 134 characters (max 319), several facts per point joined by "·"; median 4 `more`
analogies per card, each a different picture; 8 of 42 lessons have any concept figure, 2 of 17 science lessons.
Proposed principle (sent to the father in chat 23 Nov night): **adapt how we teach, not what she must read in the exam**.
First learning goes through her strong channel (paper book + spoken-style text with a figure, or the father/school);
exam-style stems stay long; reading is trained as its own measured track on paper. Proposals (none built, he chooses):
P1 book-first lessons: the lesson card points to pages of HER school book (page numbers only, never copied text) + a short
spoken-style summary with a figure; P2 worksheet view for lesson practice (whole page visible, any order, skip and come back,
level-2 section opens after the level-1 gate); P3 "ทำจากหนังสือ" log card (book, pages, done, wrong, the item she could not do
typed in her words → letter answers it; counts toward the day); P4 writing rule for every teaching text (one idea per screen,
short sentences, example before rule, one analogy not five, figure whenever she must imagine something, read it aloud: if
the father would say it differently, rewrite); P5 "แตะประโยคที่งง" on explanation screens so "AI language" becomes data;
P6 a separate reading track (10 min a day of a paper book she chooses, read aloud to him sometimes); P7 better voice later
(spoken-style script + the iPad's best Thai voice), low priority. Suggested first step: show her two versions of one card
(current vs rewritten with a figure) and let her choose: comparing is easier for her than explaining.
**Father's decision 24 Nov 00:16:** no big rebuild; adapt step by step and collect her feedback daily (she agreed: if the
adapted system still does not help, then switch method). Start with the two-version card + tap-to-mark (P5), P4 and P2.
**BUILT 24 Nov (commit 17ee09b, parent page published):** `concept.talk` spoken-style cards (`renderTalk`, rules in
docs/writing-content.md "Spoken-style cards"): hook → one screen per tap, every line tappable "งง" (`talk.marks`) → rating
screen (เข้าใจ/เข้าใจบางส่วน/ยังงง, open the old card, which is easier, optional note) → formulas + vocab; 📖 peek shows the talk
card; record `talk`; parent card "การ์ดอธิบายแบบภาษาพูด". Written for math-congruence-1 (24 Nov) and sci-separation-4 (25 Nov,
new crystallisation + distillation svg figures). Worksheet page (`renderWorksheet`, `wsPick`, `wsSkip`, `CAL.worksheet.from`
default 2026-11-24): practice items of a lesson as a page, pick any, "📄 ดูทั้งหน้า / ข้ามข้อนี้ไปก่อน" on each item, level 2
locked until the gate; picking swaps steps so gate/legs/explain still work; resume keeps `ord`, perms saved by `_k`; record `ws`.
verify.js tests for both. Nightly run (AUTOMATION.md, end): keep the next 3 lessons with `talk`, rewrite tapped sentences, report
the ratings in ③. Not built yet: P1 (book pages), P3 (book log), P6 reading track, P7 voice; P5 only on talk cards so far
(not yet on reteach/library cards).

## Father's feedback round 24 Nov 2026 night (first evening of the new system; BUILT the same night)
What she and he reported, and what was done (app.html; verify.js test "feedback 24 Nov night" + the rewritten worksheet/library tests):
- **Worksheet = one page.** Tapping into an item and back out felt odd, and item order moved after coming back (picking swapped steps).
  Now the lesson practice is ONE page in fixed order (ข้อ 1, 2, 3 … by `_n`): the current item is the full card in place, other items
  show stem/figure/options read-only (tap to do one next; an unanswered current item is logged in `ws.skips`), done items stay with
  their result and a folded explanation, level 2 locked until the gate (`wsPageHtml`, `bindWsPage`, `wsAll`; handlers scoped by `QA`).
- **Re-reading = a book, not a lesson.** In the carried mission she opened 📖 five times on one item (fxsp7, 6.5 min) and the library
  stepped her through the whole card each time; and the library showed the OLD summary even where a talk card exists (cg1p4/cg1p5 →
  concept:math-congruence-1). Now every re-read (📖 peek, 📖 อ่านคำอธิบาย, library from a question or the list) is one scrollable page:
  formula box, headings to jump to, numbered section boxes (`bookOf`, `bookHtml`, `bookSheet`, library mode "book"; try-it is an
  optional button). `libSource` prefers a talk card over the old summary. A library source from a question opens as an overlay
  and saves a `lib` record with `book:true` on close. First learning (lesson talk card) keeps its screen-per-tap flow (her taps and
  rating there are G2 evidence) but now shows each screen's heading `h`. Headings added to all 35 talk screens and 21 library steps.
- **Structured text** (`richText`) and worked solutions with every step visible at once (she opened all steps anyway; `exLeft` is off).
- **Dark theme** (she always uses iPad dark mode): the tapped-sentence mark was light yellow under white text (unreadable); now theme
  colours. SVG figures with fixed white/#333 paint are drawn on a light panel (`figlight`). Check every new colour in dark mode.
- **Small fixes:** own-reason button removed after a WRONG answer (it duplicated "พลาดเพราะอะไร → อื่นๆ"; kept after a right answer);
  "ขวด P: …" stem lines keep their label (`qLines`); vocab "sound is not playing" false alarm (short word ended before the 2.5 s check,
  iPad does not always fire onstart: any sign of life counts, help needs 2 misses; the new word is read out on entry and counts as heard);
  review: pd10 opened every review since 8 Nov (right 5 times, always by a fast uncover, so never cleared, and oldest first) → plainly
  right on 3 different days clears an item, and items served in the last review go to the back; parent page tab bars wrap instead of
  scrolling off-screen; a `lib` record no longer counts as the day's lesson unit (it did).
- **Daily volume:** 24 Nov (school day) was ~87 active min (lesson 43 incl. 16 on the card, carried 13, review 10, sweep 11.5, vocab 5.5,
  library ~4) against 45–60. calendar.json `december`: school days carry 4 (was 6), review 4 + 1 loop check (was 6), sweep 5 (was 6);
  holidays unchanged. Starting point, not final: judge with the first week's minutes (front-page queue 1).

## Empty "ด่านสำรวจ" stop on a holiday (29 Nov 2026, father reported: she could not go on, the page jumped to the top)
A full/mid day asked for a second unit that was always a probe, a weekly mixed set or a weekly passage. On Sun 29 Nov none was
left (4 probes, 2 mixed, 2 passages used; the week's passage done on Sat), so the stop showed only "เลือกชุด", which re-rendered the
page and scrolled to the top, and the day could not be completed. **Fixed 29 Nov (app.html `specialOn` in `progressOf`):** a day
needs 2 units only while a special set can be offered that day (same rules as `planToday`: any unused probe; an unused mixed /
passage under its weekly limit; or one already done that day); otherwise 1 unit and no probe stop in `missionList`. It is
evaluated per day, so past days keep their old result. Not a second lesson: queue lessons must not be pulled forward (the midterm
plan dates each one). New special sets (more mixed / passage) switch the second unit back on by themselves. The "เลือกชุด" button now
scrolls to the set list. verify.js test "holiday second unit ...".

## Hidden options vs "which conclusion" items (28 Nov 2026, father reported)
In a sweep the PM2.5 table item (sw-s23-2, "ข้อสรุปใดอ้างจากข้อมูลนี้ได้") was shown with hidden options; it cannot be answered
without seeing them, and her uncover was flagged "เปิดตัวเลือกเร็วไปนิด". Fixed: `recallize` hides options only when `coverable(q)`
(no `noCover`, stem not an option-picking one, `optPick`; 178 of 589 text-option items now always show options; they still clear
by the 3-different-days rule). Escape button "ข้อนี้ต้องเห็นตัวเลือกก่อนถึงจะตอบได้" → `coverNeed:true`, never fast; parent page 🙈
lists those qids: nightly run / next chat adds `noCover` to them. Rule: docs/writing-content.md "Hidden options only where …".
**Passage questions outside their passage (fixed 28 Nov, same night):** ps1-1 came back in a review with no text ("คำถามอะไร งง").
Now any question from a `kind:"passage"` set (or its twin) shows its passage open above the stem wherever it is served
(`passageSetOf`, `passageDetails(set,away)`), with read-aloud; such items are never `coverable`; letter replies fold the passage
under the stem. verify.js test "a passage question served in a review carries its passage".

## Reason check: "none of these fits" (22 Nov 2026, built)
After a right or wrong answer on an item with `check`, she can tap "✍️ วิธีคิดของฉันไม่ตรงกับข้อไหนเลย" and write her own
reason BEFORE the explanation shows (so it is not contaminated). Stored on the item as `checkNone:true` and `checkOwn`
(≤ 300 chars); never scored as a right/wrong option (`checkOk` stays unset), so it cannot resolve a misconception, and
the item comes back like a guess. The parent page shows her last three own reasons. Read them in every weekly brief and
nightly run: a recurring own reason means our option set is missing a real way of thinking, so add it to `check.opts`.

## Unfinished sessions (fixed 22 Nov 2026)
Only mode "set" (lessons, mixed, passages) was saved; sweep, daily review, repair, recall and mini (mode "review")
restarted from item 1 after a reload or a phone killing the tab. Now each kind has its own localStorage slot
(`fieldnote.inprogress.rv.<kind>`, same day only), a home card "ทำ … ค้างไว้" with ทำต่อ / เริ่มใหม่แทน, and starting that
mission again resumes it. The clock resumes from the time already spent, so hours away do not count as study time.
**Study time = active time (fixed 22 Nov 2026, father's request).** Wall-clock `now-start` counted hours when she swiped
Safari away or left a tab open. Now `ACT` clock in app.html: time counts only while the page is visible and was touched
(gaps capped at 5 min); `sessSec()`/`actNow()` replace wall-clock; resume restores elapsed active time (`el`);
new records carry `actSec`. Old records are wall-clock: `recSec(a)` uses `actSec`, else trims records whose duration
exceeds 2x the answered-items estimate (+180 s). Always read minutes through `recSec`, never raw `durationSec`.
Test: verify.js "study time is active time".
**Time audit, 6 Dec 2026 (father: the parent chart said 24 min, she said "about an hour").** Facts that day: active 30 min
(the chart lost the 6-min carried mission: `carry`, `lib` and `comp` were in no `DAY_GROUPS` group), 63 min from first start
to last end, a 26-min break between missions, and a 12-min stop on one explanation (she went to help carry things; 5 min of it
counted). Fixed: (1) `DAY_GROUPS` has carry and lib/comp; `STUDY_TYPES` / `NOT_STUDY` must cover every record type the app saves
(verify.js fails on a new type in neither list, so a new mission can never vanish from the chart again). (2) `daySummary(recs)`
= active minutes, first start, last end, breaks between missions (> 3 min) and stops inside a mission (clock minus active > 3 min);
the parent chart and the December table both use it and show one line per day. (3) Pause question: after a no-touch gap longer
than `ACT.cap` (5 min) inside a mission, the first touch back asks once "🤔 คิดหรือเขียนโจทย์อยู่ / 🚶 ไปทำอย่างอื่นมา" (think =
the gap counts up to 20 min, away = 0, no answer = old rule 5 min); saved on the record as `pauses:[{t,sec,why}]`.
Always report time as "active X min (start–end Y min, breaks Z)" so it can be compared with what she remembers.
**Same day, mission flow:** she goes mission to mission with the finish page's button and never opens home in between. The
finish page offered only vocab or a plain 5-item review (`startReview()` without the daily options), so after the review there
was no button and the sweep looked finished. Now one button "ต่อเลย: <next unfinished mission in missionList order>" presses the
home page's own start button (`MISSION_BTN`, `missionClick`, `goMission`; the map's "ไปต่อ" uses the same). Home cards are
numbered and ordered by `missionList` (`orderMissions`), like the map (before: 1, 3, 2, 4, 5 on carry days). Mood: the latest
choice of the day wins (`moodOfDay`) and "เปลี่ยน" lets her fix a mis-tap; the parent "เหนื่อย" alert counts days, not taps.
Tests: verify.js "every saved record type ...", "day summary ...", "finish page: 'ต่อเลย' ...", "mood: ...", "a long stop ...".
**Read-aloud off outside vocabulary (6 Dec 2026, student via father):** she never used 🔊 on questions, explanations, cards,
sheets or letters ("ฟังแล้วก็ไม่เข้าใจ"); the spoken-style cards helped instead. `READ_ALOUD=false` hides them all; vocabulary keeps
its listen buttons. Never write "กด 🔊 ฟัง" into new cards, letters or hints. **Spelling:** new words are typed in one box
(`SPELL_CHUNKS=false`); the written split (cas·tle) stays as the optional hint and in the feedback. New-word spelling was 45%
with chunk boxes (13 Nov–6 Dec) vs 48% before; most misses are vowel sounds (malody, dencer), which chunks do not address.
Test: verify.js "read-aloud only in vocabulary ...".
**Phonics cards, same night:** (1) bug: once all 16 cards had been seen (1 Dec), `cardForToday` kept picking the oldest-seen card
but the session skipped seen cards, so no card was shown from 2 Dec and "silente" was logged 4–6 Dec without being shown. Now a
card is shown unless already shown today (cards cycle, oldest first). (2) two new cards for her real misses: `shortae` (a = แอ /
e = เอะ in closed syllables: malody, dencer, prectice, pellet) and `erorar` (-er/-or/-ar all sound เออร์: vaper); placed in
`TIP_ORDER` (shortae last, before the schwa fallback). Test: verify.js "phonics: cards come back ...".

## Figures in questions (father approved 16 Nov 2026)
- **(1) DONE 18 Nov:** `geo` and `svg` fig kinds in `src/app.html` (`geoFig`, `svgFig`), `concept.figs` (a figure
  under a lesson point), checks in `tools/verify.js`; field reference in docs/writing-content.md "Figures".
  **(3) DONE 18 Nov:** sets 050–052 from IPST ม.2 เล่ม 2 ch.3–4, every question with a figure.
  **(2) DONE 18 Nov (front-page queue 1):** sets 040–041 have a figure on 19 questions and concept figs on 8 lesson
  points, plus a new trap-pair item `cg2p9` ("เท่ากันจริงไหม": equal-looking triangles, 7 cm side not corresponding;
  midterm-plan impact (4)). Generator kept outside the repo; approach = compute points, assert the stated angles.
  A circuit/optics kind may come later when those chapters come; until then science uses `svg`.
- Standing rules for every figure: render it to an image (playwright screenshot) and look at it before
  committing; the independent blind check gets the rendered figures too; write "รูปไม่ได้วาดตามสเกล" when it is
  not to scale; every figure has a short text description for read-aloud. Never copy a figure from a book.
  Sample of the agreed style: father saw three samples on 16 Nov (bridge-over-pond, isosceles roof, parallel circuit).

## Assessment and the father's weekly talk (discussed 16–17 Nov 2026)
- Agreed: decide on tutoring from pre-set criteria, not from one February test. Read the problem by kind:
  low time + good retention = load/motivation (fix the schedule first) · enough time + cross-day retry accuracy
  under ~60% = teaching method (add a human explainer) · time and retention fine but exam-style points lost on
  taught topics = depth/technique (targeted tutoring). Split external-mock points into "not taught yet" vs
  "taught but wrong".
- Agreed: a minimum day of ~15 min that still counts. Built 17 Nov (she picks "วันนี้ขอแบบขั้นต่ำ 15 นาที" with a
  reason; a 6–8 question `mini` set lights the flame; the parent page lists minimum days).
- Agreed: "10 minutes with dad" once a week. Each week write a brief in the status doc tab "10 นาทีกับพ่อ":
  at most 3 error patterns (evidence from repeated cross-day mistakes and `optErr`, a hypothesis, a hands-on
  or ask-her-to-explain activity, one check question with its answer), plus what NOT to discuss (untaught topics,
  patterns already improving, our own unclear questions). After he records the talk, give twin questions on those
  patterns 2–3 days later. First brief: 17 Nov. Once he has tried it, add a Sunday step to AUTOMATION.md.
  Brief-writing rules (father, 21 Nov): (i) never ask him or her to recall something from the data: quote her own
  words in the brief (player's guides are `type:"studio"`, `act:"rewrite"`, `answer`), with the date and question;
  (ii) "explain without the formula" questions are concrete situations she answers aloud ("pour 70 g into 100 g of
  water that holds 60 g at most: what do you see?"), never "what does the number 60 tell us?" (too open: he could
  not answer it himself); give the good answer and what a wrong answer reveals.
- Checkpoints (approved 17 Nov): short = 45–50 min, ~24 items (science 12 + math 12), on a Sunday in place of
  the lesson; our own unseen, timed, mixed questions on topics taught ≥ 7 days earlier, new contexts not new
  numbers, some "which reasoning is right" items. Full = a recalled paper, 90 min, printed. Dates (avoid school
  exam weeks; father's estimate: midterm 21–24 Dec, final 23–26 Feb): Sun 6 Dec short · Sat 2 Jan full math ·
  Sun 17 Jan short · Sun 31 Jan short · Sat 6 + Sun 7 Feb full science + math → decision ~8–10 Feb.
  Short checkpoints show trend, not readiness (hard rule 6). Science recalled papers: only 2; ask the father for
  more external science papers (O-NET ม.3 science re-send; commercial วมว./MWIT science mock books).
- Level names (approved 17 Nov): เริ่มแล้ว / เข้าใจ / **คงทน** (was "จำได้": understanding still there after
  ≥ 7 days) / ใช้เป็น / พร้อมสอบ. The goal is lasting understanding, never rote memory. Renamed in the app 17 Nov;
  the rule itself was NOT loosened (still checkpoint-right on 3 different days spanning ≥ 14 days, last 2 not missed).
- Understanding over drilling (approved 17 Nov, build all four): (1) "spot the friend's mistake" items built from
  her own wrong answers; (2) predict before computing ("bigger or smaller than before?"); (3) twin questions change
  the situation, not only the numbers; (4) the explain step becomes "pick the right reason from 3" plus a one-line
  own reason on some items only (data: she left the free-text box empty on almost every item).

## Build plan agreed 17 Nov 2026 (do in this order; each is one fresh Opus chat unless noted)
Also approved 17 Nov: (a) **repeated-error loop**: when she misses the same idea on 2 different days → a new
explanation in a different form (table/diagram/real situation, two contrasting cases side by side) → faded worked
examples (full, then last step blank, then two steps blank) → the item goes to the dad brief → she writes a player's
guide for it → "resolved" only after 2 correct answers in different situations ≥ 7 days apart with the right reason
picked. (b) a **misconception list** on the parent page (open / resolved, days open; > 3 weeks open = evidence for
the February decision). (c) the **ratio table** as one tool reused in science and math (scaling by amount, percent,
ratio sharing). (d) **"which method?" items** with no computing (GCD vs LCM, %w/w vs %w/v, mean vs median, …).
(e) a **monthly home experiment** sheet for the father (predict → try → explain), first: saturate salt in 50 g vs
100 g water, and density with a measuring jug.
1. **DONE 17 Nov — Chat "แชท 1" (app):** the four understanding-first changes, (a) loop logic, (b) list, 15-min minimum day,
   checkpoint mode (timed, no hints, results to the parent page), level rename จำได้ → คงทน. Roll out in two waves
   by a date in `calendar.json`: wave 1 at deploy (friend's-mistake, predict, situation-changing twins), wave 2 seven
   days later (pick-the-reason explain step). Update `tools/verify.js` for every new item field. Publish parent page.
   Built as: `calendar.json` `understand` {wave1 2026-11-17, wave2 2026-11-24}, `minDay`, `checkpoints` (setIds
   cp-1..cp-3); item fields `friend`, `predict`, `sit`, variant `change`/`sit`, `check` after wrong answers (wave 2);
   loop logic `miscState` (misses on 2 days, ignoring slip/read/misopt/calc/unclear) and the parent list (tab
   ความพร้อมสอบ); checkpoint mode (clock stops on pause, pauses recorded); parent form for printed-paper scores
   (db collection `parentlog`, kinds `mock`, `dadtalk`). Field reference: `docs/writing-content.md` "Understanding first".
   `tools/verify.js` now also plays each new feature on made-up test items in the browser (~4 min in total).
2. **DONE 17 Nov — Chat "แชท 2" (content):** built as: sets `044 tool-ratio-table-1` (ratio-table lesson, spell m3),
   `045 fix-sci-1`, `046 fix-math-1` (repair lessons: friend's-mistake, which-method, predict, 3-reason `check` with `sit`
   for every open subtopic), `047 cp-1` (checkpoint, 24 items, no `check`/hints so the loop never serves them early);
   `reteach.json` cards for the 9 subtopics open on 17 Nov (s4.2 s4.6 s4.1 s2.3 s2.2 s14.5 m22.7 m22.11 m15.2);
   12 situation twins (`added` 2026-11-17); home experiment sheet 1 = tab "ทดลองที่บ้าน 1" in the status doc (monthly
   sheets live there as new tabs, one per month). Original plan text: ratio-table concept card, friend's-mistake and which-method items from her current
   repeated errors, home experiment sheet 1, checkpoint 1 (24 items, Sun 6 Dec) — all with the blind answer check.
   Also, because the loop needs content to run: a `reteach.json` card for each open misconception on the parent page
   (they show "ยังไม่มีคำอธิบายแบบใหม่ในคลัง"), ≥ 2 questions with a 3-reason `check` in different situations (`sit`)
   for each open subtopic, situation twins (`change:"situation"`) for her repeated misses, a few `predict` items.
2b. **DONE 17 Nov — Chat "แชท 3" (app, from her feedback that day):** (i) **สมุดคาถา** library: "📖 ไปอ่านเรื่องนี้"
   on every wrong answer and a home entry; a card per subtopic in `content/library.json` (first: s3.3 Rf), fallback =
   the lesson's summary card; parent page logs what she opened and which subtopics still lack a card. (ii) "สอนใหม่อีกแบบ"
   shown one paragraph per screen with a tap per screen, then the whole card on one page. (iii) 2 **try-it** questions
   after every explanation (loop and library), score shown to her at once. Field reference: `docs/writing-content.md`.
   Agreed reasoning: chunk explanations (the goal is understanding), but never chunk exam-style questions or passages;
   train long reading separately and measure it (passage sets are still undone; item `len` is logged, so compare
   accuracy on long vs short items of the same topic before calling it a reading problem). Immediate try-it success
   is short-term; it never resolves a misconception (the ≥ 7-day checks still do).
2c. **Next content chat (Opus, no computer needed):** library cards for the subtopics she has missed (start from the
   parent page list "เรื่องที่น้องเปิดแต่ยังไม่มีการ์ดเฉพาะ" and the misconception list), `tap` on the paragraphs of the 9
   reteach cards, `opts` on every blank worked step, fix the glossary entry "ตำแหน่ง" (statistics meaning shows in
   science text); blind check for all of it.
2d. **Teaching audit, 17 Nov late (father asked after the Rf case; proposals WAIT for his choice in the status doc):**
   measured by scripts over `content/`: (1) the right option is the longest one in 92% of `check`
   reasons in sets and 95% in `variants.json` (chance 33%), 61% of text-option questions (chance 25%), 63% of reteach
   taps/blank steps, so "picked the right reason" (which the misconception "resolved" rule relies on) can be gamed by
   length; (2) 19 of 32 lessons (all written 4–12 Nov, no `hook`, no `more`) open with a formula or procedure before
   saying what the idea is for (e.g. 001 starts with "ตำแหน่งมัธยฐาน = (n+1)÷2"); density never had its own lesson;
   Rf was one clause of a 5-point card; (3) only ~1 in 10 question stems asks what a number means, why, or which
   method; (4) a reteach card (s2.2) was finished in 24 s with 3/3 blanks right: speed shows it was not read, and the
   blanks are recognisable. Proposed fixes (see the chat of 17 Nov late): balance option lengths + a verify.js rule;
   a "meaning" item and a "which method" item per formula subtopic, `ex` opens with what the number means; retrofit
   the 19 old lessons (hook, meaning point before the formula, `more`) by error priority; pair compute + meaning
   items so the parent page can flag "ใช้สูตรได้แต่ไม่เข้าใจ"; flag cards finished faster than they can be read;
   a "อธิบายโดยไม่ใช้สูตร" question in every dad brief. **Father approved all six, 17 Nov.**
   **DONE 17 Nov late (old คิว 1):** (1) option lengths rebalanced in all content + verify rule (docs/writing-content.md
   "Option length"); (2) `ask:"meaning"|"method"` items, sets 048 `meaning-sci-1` and 049 `meaning-math-1` (in
   `lessonQueue` after fix-math-1 and math-congruence-1); 2c: library cards for the 9 open subtopics, a `tap` on every
   reteach paragraph (blank steps already had `opts`), glossary "ตำแหน่ง" overridden in `library.json` terms.
   **DONE 18 Nov (old คิว 2, app):** (3) compute/meaning pair flag and (5) too-fast card flag; details in
   docs/writing-content.md ("ask" section and "Reading floor for cards"). Old reteach/library records are judged on
   their whole duration, so the 24 s s2.2 card of 17 Nov no longer counts (that episode is back at "reteach").
   **DONE 18 Nov (father's question about "คิดแล้ว ขอดูตัวเลือก"):** hidden options are the weakest review path (she
   can uncover at once; most past uncovers took 1–4 s), so an uncover faster than `coverFloor` no longer clears the
   mistake, she sees one neutral line, the parent page counts fast uncovers; and 15 situation twins were written for
   every question that had reached that path without a twin (blind-checked). Keep twins complete so the path is rare.
   Front-page queue after that (renumbered 18 Nov: คิว 1 dad-talk follow-up · คิว 2 รอบ 2 (since 18 Nov afternoon: part 2, see item 3 below) · คิว 3 retrofit · คิว 4 checkpoint 1 results).
   Old numbering, 17 Nov: คิว 1 = item 4 below (after his first dad talk; keep the
   "อธิบายโดยไม่ใช้สูตร" questions in every brief) · คิว 2 = app: (3) compute/meaning pair flag (pair by `sub`, meaning
   items carry `ask`) + (5) too-fast card flag · คิว 3 = item 3 (รอบ 2) · คิว 4 = (4) retrofit the 19 old lessons by
   error priority, adding meaning/method items for the formula subtopics still without them · คิว 5 = read
   checkpoint 1 results (6–7 Dec, Sonnet).
2e. **Midterm plan, 18 Nov (read `content/midterm-plan.md` first; it overrides the queue numbering above):** midterm 21–25 Dec,
   scope = school math booklet (statistics 2, congruence, geometric reasoning 1 incl. constructions and parallelogram proofs)
   + science solutions and separation. `lessonQueue` re-sorted so midterm lessons finish by 8 Dec; ratio / number theory /
   motion / body lessons come after. New front-page queue (18 Nov): 1 figures for sets 040–041 (before 22 Nov) · 2 dad-talk
   follow-up · 3 meaning-first retrofit of sci-solution-3/4/5, sci-separation-2, math-stats-5 (+ histogram figures) before they
   are served (**19 Nov: sci-solution-3 and math-stats-5 DONE**, blind-checked; sci-solution-4, sci-separation-2, sci-solution-5
   were front-page queue 2, **DONE 20 Nov** (13/13/14 practice items, blind-checked, plus 5 Rf/distillation twins for separation 3–4); recipe in docs/writing-content.md "Retrofitting an old lesson") · 4 construction-reasoning lesson + proof sheets (before 3 Dec) · 5 read checkpoint 1 · 6 mock-midterm set of
   ~28 items for 12 Dec (before 10 Dec) · 7 read the mock · 8 "รอบ 2 ส่วนที่ 2" in prep week 14–18 Dec · 9 retrofit the rest
   after the midterm · 10 the father's check of the missing science unit 2. Every new set still needs the blind check.
2f. **Sweep plan, 18 Nov (read the last section of `content/midterm-plan.md`):** sweep size follows the day's time gap (5/8/10,
   holiday up to 15), sweep locked until the other missions are done, items picked for information, bank refilled in 4 rounds
   (r1 ~60 new by 30 Nov, r2 twins + 30 by 20 Dec, r3 ~60 by 10 Jan, r4 30–50 by 31 Jan), each blind-checked. Front-page queue
   (18 Nov, final; คิว 1 figures 040–041 DONE 18 Nov, so every number below moves up by one on the front page): 1 figures 040–041 · 2 dad-talk follow-up · 3 retrofit · 4 refill r1 · 5 construction lesson + proof sheets ·
   6 app: adaptive sweep + lock + info-based picking · 7 read cp-1 · 8 mock-midterm set · 9 read mock · 10 รอบ 2 ส่วนที่ 2 ·
   11 refill r2 · 12 retrofit the rest · 13 refill r3 · 14 refill r4 · 15 father's science unit 2 check.
2g. **Father's three questions, 19 Nov evening (answered in chat; his choices go to the front page ④):**
   (1) **The sweep is not locked yet.** The lock is part of front-page queue 8 (adaptive sweep + lock + info picking,
   "before 5 Dec", after refill r1). The father thought it was already built; it is not. On 19 Nov she still did the
   sweep last (lesson 12:53–13:05, vocab, then sweep 13:10). Proposed: build the lock alone now (small app change, no
   bank needed); the adaptive size stays in queue 8 because it needs refill r1.
   (2) **math-stats-1 was served again on 19 Nov by mistake, not by design.** She did it on 4 Nov (the trial day, 7/10);
   the 5 Nov fresh start (`calendar.startDay`, START_DAY in app.html) cleared 4 Nov from her device, so `pickLesson`
   thought it was never done. The parent db still has the 4 Nov record, which is why the 18 Nov midterm plan dated
   fix-math-1 on 19 Nov. Only one lesson record predates 5 Nov, so nothing else will repeat. Effect: same 13 items,
   13/13 "ง่าย" in 11 min (a 15-day retest of identical items, so weak evidence); every queued lesson moves one day
   later (fix-math-1 20 Nov … meaning-sci-1 5 Dec); spare days 9–11 Dec absorb it; cp-1 still covers only topics taught
   ≥ 7 days earlier. **Rule:** when planning from the parent db, records before `calendar.startDay` are not on her device.
   (3) **Daily time runs short of the 45–60 min target.** Facts: lessons are labelled "30–40 นาที" but take her ~11–13 min
   (sep-1 12.6, sol-7 12.5, stats-1 11.4; only the first day was 25 min); vocab ~5, sweep 5 items ~3. A complete school day
   is ~20–25 min, so the target cannot be reached by the mission as built: our sizing error, not her slacking. The
   agreed adaptive sweep (queue 8) adds only ~3–6 min, so it does not close the gap. No earlier "collect data until date X"
   decision was recorded. Two kinds of "fast" must be told apart: fast-and-right (too easy / already known) vs
   fast-and-wrong on level 2–3 (rushing or giving up; e.g. 16 Nov sol-7: 3 wrong answers in 5–9 s). Proposed decision
   point: cp-1 (Sun 6 Dec, timed, unseen) read in queue 9 together with a fast-right / fast-wrong count over all records
   since 5 Nov. Outcomes: cp-1 good → speed is efficiency: lower the target to what the mission really takes and spend
   extra time on new subtopics (breadth: 114/243 covered), e.g. a second lesson as a holiday mission, not optional;
   cp-1 weak + many fast-wrong → rushing: wave 2 reason step (24 Nov) and the dad talk first; weak without rushing →
   teaching/content. More lessons per day also means a faster Opus writing pace (usage): say so before choosing.
   **Father's answer, 19 Nov 21:02:** do the lock now, and raise the daily volume now (not after cp-1); usage is fine;
   re-plan the whole queue. **DONE 19 Nov (commit 53f7bc4, parent page published):** lock + time-gap sweep size + daily
   mistake review, rules from 20 Nov (`DAY_RULES_FROM` in app.html; details in content/midterm-plan.md last section;
   verify.js has a test). cp-1 (queue 9) now decides only a second lesson a day. Queue re-planned the same evening
   (front page ②, 25 rows): sweep refills are weekly now (~60 items each), 1A first (by 22 Nov) because ~35 unseen
   items were left; AUTOMATION.md threshold raised to 70 unseen.
   **Same evening, second round (father agreed):** (a) lessons get +4–5 level 2–3 items each (target ≥ 12 practice; lessons
   had only 7–10 practice items and took ~12 min; her accuracy L1/L2/L3 = 85/62/54%); vocabulary stays as is (spelling
   5/10 on 19 Nov, spaced system); second lesson a day still waits for cp-1. (b) The daily review now counts toward the
   flame by itself (commit e982d9b). (c) Queue re-ranked by WHEN each output is used (front page ②, 30 rows): daily
   supply first (sweep 1A, lesson-items batch 1), then midterm quality (chemistry ID-Book 3122 = solutions/concentration,
   before the sol-4/sep-2/sol-5 retrofit; **3122 DONE 19 Nov late**, skill map + gaps + what each retrofit lesson takes in
   content/exam-analysis.md "Chemistry e-book ID-Book 3122"; 3121 = classification, before sweep 1B), midterm events, then the
   **post-midterm lesson pipeline** (the queue's lessons run out ~27 Dec: รอบ 2 part 2 moved up to before 5 Dec, two
   writing batches of ~8 lessons by 13 and 20 Dec; the father must supply the final-term math booklet and science
   documents by 5 Dec, front page ①), and only then the exam-source readings (Mock, 2569 folders 6–7, math books,
   past papers: they shape exam style, most useful once the midterm is past); ID-Book 3123 (chemical reactions, ม.3
   term 2) in Feb. cp-2/cp-3 writing rows added (by 10 / 24 Jan). (d) Nightly run: daily time report with alert rules
   and stock floors (AUTOMATION.md "Daily time and supply check"); it writes lesson items and big sweep top-ups only if
   it runs on Opus. **Father approved 19 Nov 22:21: the nightly scheduled task now runs on Opus** (model and prompt updated the same
   evening); it is the main daily supplier (sweep top-ups to 70, the next 4 lessons extended to ≥ 12 practice items,
   twins, vocabulary; up to 30 items a night, 60 while a floor is unmet). The queue rows for sweep refills and lesson-item
   batches were removed; the front-page queue is now 23 rows (reading, retrofit, new lessons, checkpoints, app).
2h. **Friday gap, 21 Nov (father asked why Fri 20 Nov was still ~20 min):** on a school Friday `repairToday` replaces
   the lesson with an 8-item repair set and drops the daily review, so Friday = repair ~7.5 + vocab ~4 + sweep 10 items
   (school cap) ~7.5 = 19 min. The 19 Nov "30–35 min" estimate forgot Fridays; she was not rushing (0 fast-wrong, own
   reasons typed on every miss). Options put to him (front page ④): A (recommended) Friday repair 14 items + Friday
   sweep cap 15 · B a lesson on Fridays too, repair replaces the review (queue runs out ~5 days sooner) · C keep it.
   Data note: her records reach the parent db only when the father imports her file, so a nightly run before the
   import sees "0 min" (20 Nov run did); judge a day only after its import.
   **Father's decision 21 Nov 02:07:** wait for real Sat/Sun 21–22 Nov numbers before choosing. Estimates (±5 min, from
   5–20 Nov records): Mon–Thu 30–35 (target 45) · Fri ~19 · Sat/Sun ~45–50 (target 75). Set A (no lesson cost): Fri
   repair+lesson, review 10/12, sweep 15 → ~38–42 / 43–47 / 50–55. Set B = A + 2nd lesson Sat/Sun (→ 65–70; queue of 22
   lessons then ends ~8–9 Dec, so lesson writing and the father's final-term documents are needed ~1 Dec). The
   "40–45 min" he remembered is NOT recorded in the repo (it says 30–35); Fridays were never counted. Next chat: import
   his file, then summarise the week (minutes per mission, skipped/light days) and propose A or B.
2i. **Midterm strategy, 21 Nov (father decided; supersedes any older "extra time" idea):** (1) coverage first: until ~8 Dec
   every midterm topic taught once, by lessons as queued; (2) from ~9 Dec to the exam (21–25 Dec) NO new lessons, the extra
   time goes to repair (open misconceptions, daily mistake review, mock 12 Dec, hand-written proof sheets marked by the
   father). Lessons for post-midterm topics (ratio, motion, body, ...) are NOT needed to be earlier, so Set B (2nd lesson
   Sat/Sun) is not needed for the midterm; the father leans to **Set A** (Friday repair 14 + sweep 15), final choice
   after the real Sat/Sun 21–22 Nov numbers (front-page queue 1). (3) The school announces exam scope only near the exam,
   and tests what has been taught, so scope = the school's textbooks/booklet. We have NOT read every page: front-page queue 4
   reads only the midterm parts, compares with `qtags.json`, fills thin subtopics (m22.9, s3.4, s3.7, s4.8); ask the father
   before the read (scan cost, hard rule 9). Do not claim "covered" before that check. (4) Twins are not made on the fly:
   they are written ahead (nightly Opus run, one per recent wrong question, `variants.json`) and served by the app when the
   question returns; they are scored like any answer by the loop (resolved only after the ≥ 7-day checks). Telling her:
   repair lessons "come back because we have not cleared this point yet", never guilt (hard rule 7).
   Queue after this decision (front page ②, 24 rows): 1 week summary + choose A/B · 2 app for the choice (before Fri 27 Nov)
   · 3 dad-talk follow-up · **4 midterm coverage check (new, before 29 Nov)** · 5 construction lesson · 6 รอบ 2 part 2
   · 7 after cp-1 (cut the 2nd-lesson idea to post-midterm only; plan repair for 9–20 Dec) · 8 mock-midterm · 9–11 …
   ID-Book 3121 moved to 26–31 Dec (midterm separation content already used 3122).
   **Queue 4 part 1 DONE 21 Nov:** coverage table from the notes + 12 gap items (blind-checked) in math-stats-6, math-georeason-1,
   sci-separation-4, sci-separation-2, sci-solution-3; details in content/midterm-plan.md "Midterm coverage check". Part 2 (re-read the
   five science text PDFs to confirm) needs the father to add `D:\เตรียมม.ปลาย` via the desktop app's "Add folder"
   (device_request_folder_access was refused in that chat; do not retry it, ask him).
   **Science unit 2 closed 23 Nov:** the father checked: the school has no science unit 2 (numbering skips it), so nothing is missing
   (old queue 24 / "15 father's science unit 2 check" done, no extra reading).
   **Father's clarification, 21 Nov 09:00 (read the old chat):** he had thought the 19 Nov volume increase already covered
   Fridays; it did not. What he wants for Friday is ONLY option ก (more items, NO lesson on Fridays, wait for cp-1 before any
   second lesson). My "Set A" lines above wrongly said "Fri repair+lesson": correct Set A = Friday repair 14 + Friday sweep
   up to 15, no lesson (≈ 28–30 min); Set B (extra lessons) stays undecided until cp-1. **DONE 21 Nov (app):** `REPAIR_FRIDAY=14`
   (was 8) and a school Friday with a repair set gets the holiday-style sweep size (15/12/base); verify passes. Sat/Sun numbers
   are still read after her 22 Nov file (queue 1) but no longer gate the Friday fix.
3. **Chat "รอบ 2" (needs the chat linked to his computer):** IPST ม.2 เล่ม 2 round 2 + geometry `fig` kind (plan above).
   **Part 1 DONE 18 Nov:** fig kinds + ch.3 เส้นขนาน + ch.4 ให้เหตุผลทางเรขาคณิต read (50 pp.) → sets 050–052 (blind-checked).
   **Part 2 = front-page queue item "รอบ 2 ส่วนที่ 2" (Opus, computer):** ch.5 แยกตัวประกอบ (13 pp.) + science unit 5
   งานและพลังงาน (26 pp.) + the school's "หน่วย 3 การเคลื่อนที่" contents/exercise pages, then figures for 040–041.
   Notes of what part 1 found: content/school-plan.md "Round 2".
4. **Sonnet chat after his first dad talk (~Sun 22 Nov):** read his notes in the "10 นาทีกับพ่อ" tab, twin questions
   for those patterns, week-2 brief, then add the Sunday dad-brief step to AUTOMATION.md.

## Which model for which work (agreed with the father, 12 Nov 2026, Pro plan = limited usage)
- **Opus** (newest) for: writing new sets with keys and explanations, reading books to decide what the exam needs,
  large changes to `src/app.html`. A wrong key or wrong explanation teaches her something false.
- **Sonnet** for routine: build/verify, small fixes, file inventory, publishing, status doc, reading text PDFs,
  the independent blind check. (The nightly run moved to Opus on 19 Nov 2026, father's decision, because it now writes
  the daily sweep items and lesson extensions.)
- Cost habits: open a fresh chat per work session (see below); do not re-read big files "just in case"; large
  reads and fan-outs need the father's OK first and a one-line cost warning.
- Check what a night cost: father's Settings > Usage. Anthropic publishes no per-model multiplier for Pro.

## Claude Project (made 18 Nov 2026)
The father's chats live in the Claude Project "สมุดคาถา" (https://claude.ai/project/01a1ee49-16dc-7164-99ce-2c3c844c6f72).
Its instructions only say: reply in Thai, get the repo (read clone always; push via `add_repo` only for work that
commits, see "Starting a new chat" step 1), read this file and the status doc, do the queue item. The father pastes
those instructions himself in the Project settings (Claude cannot edit them); text agreed 5 Dec 2026.
It is for grouping chats, not for memory: **this file and the status doc stay the only source of truth**. Do not
upload copies of repo files into the project's knowledge (they go stale), and do not use the project's GitHub
sync (it copies a snapshot); every chat attaches the repo itself with `add_repo`. The nightly scheduled task
("สมุดคาถา: เตรียมเนื้อหาทุกเย็น", 22:57 Bangkok) is an account-level task that starts a fresh session and attaches
the repo itself; it was NOT moved into the project and does not depend on it. Its prompt lives in the scheduled
task, not in this repo. Since 18 Nov (night) its step 1 says: if `add_repo` is unavailable or a clone already exists,
use that clone but first `git fetch origin main` and make sure HEAD matches origin/main (never write on a stale
checkout), and report which case happened (the 18 Nov run said "add_repo not found, repo already cloned"; it was a
quiet run that wrote nothing). If the task is ever recreated, keep that sentence.

## When the father should open a new chat
Not by topic. Every chat here is the same project, so open new chats from the Project page. Open a new one at a **handoff point**: the last thing he asked
for is finished, reported and committed, and the next thing is a new request. Rule of thumb: about one chat per
working session or per batch of requests, and always after the chat has been summarised once (the first lines of
the chat say "continued from a previous conversation"). Because state lives in this file and the status doc, a
fresh chat loses nothing. If a chat ever ends mid-task, the status doc's "งานถัดไปของผม" says where to resume.

## Teacher's science midterm summary checked against the bank (father, 6 Dec 2026; DONE same chat)
The father sent the teacher's 17-page science summary (pp. 32–48: separation of mixtures + solutions) and a "written part" guide
(a table: 10 everyday mixtures → separation method, from a commercial workbook key). Files stay with the father (school material,
never in the repo). All main headings were already covered. Gaps filled (own items, blind-checked 18/18, 10 checker fixes applied):
- `057-sweep-mid-sci` (kind sweep, 13 items, `boost:true`): method ↔ property matching with reasons (steam distillation, solvent
  extraction, chromatography, simple/fractional distillation, crystallisation, one "which pair is wrong" item), salt farm
  นาตาก → นาเชื้อ (gypsum) → นาปลง (NaCl, bittern drained), rock salt from salty soil (dissolve → filter → evaporate),
  chromatography stationary/mobile phase. Library cards `s3.6` (choose a method from the difference) and `s3.1` (salt farm, with an
  svg figure); a phase step in `s3.3`; glossary เฟสอยู่กับที่ / เฟสเคลื่อนที่ / น้ำขม.
- sci-solution-6 (Tue 8 Dec): + talk screens 7–8 (dissolving in 3 steps with an energy table; phase changes 80/540 cal/g and
  "ice melting is not dissolving"), later leads/thread renumbered; + ss6p15–17 (level 2, `boost:true`); 2 points added.
- App: `startExamReview` serves unseen `boost` items first, up to ~45% of a subject's slots a day (verify test extended), so
  10–13 Dec science review (7/7/7/10) serves all ~16 of them without pushing out her repeated mistakes. Do not add `boost` to
  other items without a reason; it only matters in exam-review days.
- Father's decision (6 Dec): the guide's key says sesame oil → "การกลั่นด้วยไอน้ำ" (scientifically wrong: non-volatile oil is
  pressed or solvent-extracted); for the school midterm she writes the teacher's answer, the father explains the real science at
  home; the app keeps teaching the correct science and does NOT mention the teacher's key. Ginger aroma: both steam distillation
  and solvent extraction are acceptable. Queue 1 (mock results) may reuse these items in the 10 Dec repair check.

## Checkpoint 1 (paper midterm mock) read 7 Dec 2026 (front-page queue 1; plan WAITING for the father)
Father's photos + notes (her answers, confidence circles, last-page words). Our own items: a trend, never readiness (rule 6).
Facts: MC 22/31 (L1 10/10, L2 10/14, L3 3/7); MC on topics taught ≥ 7 days 17/21 → criterion 4 cumulative ~42/60 = 70%.
Written ≈ 11/47 (science ≈ 3/19, math ≈ 8.5/28): proofs (math W3/W4), separation plan (sci W2), solubility boss (sci W3) blank
or wrong; she used 28/50 and 36/70 min and left items blank ("ไม่รู้จะเริ่มยังไง"). Math was done Sun 22:07 (fatigue confound).
Her words: "ไม่เคยพิสูจน์แบบนี้ ที่ รร. สอนอีกแบบ ในแอปก็ไม่ได้มีแบบนี้"; science: "อ่านโจทย์ไม่เข้าใจ"; did not understand the
phrase "ถือว่าปริมาตรรวมกันได้พอดี"; thought a sublimed solid "floats away, cannot be collected" (no cold-surface idea).
Reading (G2's most important evidence so far): the app builds recognition that lasts (L1 + ≥ 7-day MC fine) but NOT production
(writing a solution/proof/plan) nor choosing the rule when the stem does not name it. App practice is ~all MC; proofs only as
"pick the reason for this line". Confident-but-wrong = look-alike rules: co-interior set equal, bent-angle added, SSA as SAS,
"equal means → same", solubility "max" vs "actually present" (also on 17 Nov misconception list), median class "in the middle"
(her own 29 Nov guess). Red subtopics: s4.2 solubility/crystals, s3.6 separation planning, s4.9/s4.6 amount = % × volume,
m16.3 proof writing, m15.2 parallel angles with reasons, m22.5 median class, m16.2 SSA. Full table + 7–17 Dec plan draft in the
status doc tab "ผลด่าน 1 + แผนเฉพาะกิจ" (tab id f8f4871a-7c3a). Proposed: paper "ชุดเขียน" (worked model → faded → own, 4 starting
moves, exam-style rubric) ว1–ว3 / ค1–ค4, "ใช้กฎไหน" mixed boost sets in the exam-review days, vocab + sweep optional 8–17 Dec,
a paper-mission card in the app, recheck 10 (sci) / 15 (math), second mocks 13 / 16 Dec. After the midterm: every lesson ends
with one written item on paper; reviews always mix look-alike rules; L3 hints give the first move.
**Father answered 7 Dec 14:41 (plan GO):** (1) school math booklet photos are on his computer
`D:\เตรียมม.ปลาย\เนื้อหาที่เรียนที่โรงเรียน\ม.2 เทอม 2\คณิต` (35 photos, 5 Nov, blank pages; proofs on photos 25–34). School proof
format: "วาดรูปจากสิ่งที่โจทย์กำหนด · วิเคราะห์โจทย์ · กำหนดให้ · ต้องการพิสูจน์ว่า · พิสูจน์", each line starts เนื่องจาก / และ / ดังนั้น,
statement in the middle, reason on the right; early exercises give the statements and she fills only reasons; angles written with a
hat on the middle letter. The mock's "write the whole proof in a table, reasons in brackets" differed = her "รร. สอนอีกแบบ". Never
write the school's name (it is printed on every page). (2) holidays 3–4 h; Sat–Sun only Mon-14 subjects, Thu-17 subjects 15–16 Dec.
(3) he reads the model page with her and marks by the key. (4) she writes on the PDF on her iPad and he attaches the saved PDF in
chat (read it like the mock photos). **Built 7 Dec:** worksheets ว1 (solubility "จุ vs มี") and ค2 (parallel angles, school proof
format) as write-on PDFs, own items, blind-checked (fixes applied: ว1 10, ค2 9 incl. two figures redrawn to match their numbers);
builder `tools/worksheets/` (lib.py + one file per sheet; PDFs to the father only, never committed; since 7 Dec every sheet PDF, its key and checks are also written via the device bridge into his folder `D:\เตรียมม.ปลาย\ชุดเขียนก่อนสอบกลางภาค ธันวาคม` (needs access to `D:\เตรียมม.ปลาย`; a Windows folder name may not end with a dot, so never "ธ.ค." at the end), and front page ① names that folder + the exact file name). App: `calendar.json`
`examFocus` {from 2026-12-08, to 2026-12-16, days{iso:{id,name,subject,mins}}}: required = lesson or exam-review set + carried +
that day's worksheet (mission key `ws`, card with minutes + feeling, record type `ws`, chart group "ชุดเขียน"); vocab, review,
sweep optional (`focusOn`, `wsFor`, `hwOptionalHtml` reused). verify.js resets `CAL.examFocus` to null in `reset()` unless a test sets
`window.__keepFocus` (test "exam focus ..."). Each later chat that writes a sheet adds its day to `examFocus.days`. Plan, schedule
and remaining sheets: status tab "ผลด่าน 1 + แผนเฉพาะกิจ"; front-page queue 1–4.

## Schedule 8–17 Dec revised (father, 7 Dec 2026 night; APPROVED "ลุยได้เลย" 22:42)
Father's time: with her all day Thu 10 (out 17:00–20:30), Sat 12, Sun 13 (Sun night: rest early); only evenings Fri 11 and
Mon 14 – Wed 16 (he works 15–16 though she is off). Principle: parts that need a person (reading a sheet's model page together,
marking written work the same day) go where he is home; timed measures (science recheck, both round-2 mocks) she does ALONE.
Sat–Sun stay science + Mon-14 subjects (his rule). **The separate math recheck (15 Dec) is DROPPED**: the math round-2 mock vs the
7 Dec mock is the G2 comparison. Proofs are spread: ค1 part 1 Thu 10 → ค4 Thu 10 → ค1 part 2 Fri 11 night → page 3 Tue 15 → mock.
- Thu 10: 9:00 science recheck 30 min alone, he marks at once → ว2 · 11:00 ค1 part 1 · 13:30 ว3 · 14:30 ค4 + app · done ~15:30.
- Fri 11 night: ค1 part 2 (whole proof) model page with him + page 2 (~60 min). Sat 12: repair from the recheck, ว1 part 2, mixed
  written 3 timed (he marks at once), other Mon-14 subjects. Sun 13: science round-2 mock alone (morning) → review with him → rest early.
- Mon 14 night (≤ 45–60 min): ค3 model page + look at ค1 part 2 page 2. Tue 15 alone: ค1 part 2 page 3, ค3 pages 2–3, app; after
  lunch math round-2 mock 70 min alone; night with him: mark, repair, math done. Wed 16: other subjects + 8 light math items in the
  app + the items he circled + a one-page math reminder sheet; night: rest early.
- Queues (front page ②): 1 Tue 8 night = science recheck + ว2 + ว3 (needed Thu 9:00) · 2 **Wed 9 night** = ค1 part 1 + ค4 + ค1 part 2
  (needed Thu morning / Fri night) · 3 Thu 10 after 20:30 or Fri 11 = read the recheck + Thu sheets → Sat repair list, ว1 part 2, mixed
  written, science "ใช้กฎไหน" app set, science round-2 mock · 4 Sat 12–Sun 13 = ค3, math round-2 mock, math "ใช้กฎไหน" set, one-page
  math reminder (needed Mon 14 evening / Tue 15).
- App: Thu 10 has several sheets but `examFocus.days[iso]` holds one sheet; queue 2 must make the day's card cover all of that day's
  sheets (e.g. one combined entry "ชุดเขียนวันพฤหัส: ว2 · ค1 ตอนที่ 1 · ว3 · ค4", or allow a list) and add Fri 11 and Tue 15. 14 and 17
  stay rest days; 16 keeps the light math review (8).
- File names (so the father finds them without decoding): `<ชื่อชุด> สำหรับน้อง.pdf` and `เฉลย <ชื่อชุด> สำหรับพ่อ.pdf`, e.g.
  "ชุดเขียน ว2 สำหรับน้อง.pdf", "ด่านเช็กซ่อมวิทย์ สำหรับน้อง.pdf", "กลางภาคจำลองวิทย์ รอบ 2 สำหรับน้อง.pdf", "ใบเตือนคณิต สำหรับน้อง.pdf",
  all in `D:\เตรียมม.ปลาย\ชุดเขียนก่อนสอบกลางภาค ธันวาคม`.
- **Display rule (father, same night: he worries about missing things spread over many places):** the ONE day-by-day schedule
  lives in front page ① (columns วัน · เวลา | น้องทำ | พ่อทำ | ไฟล์ | สถานะ; a bold day line with who is home; every row says the file
  by its short name, the folder named once above the table). The plan tab "ผลด่าน 1 + แผนเฉพาะกิจ" keeps the reasons and results
  but no second schedule; it only points to ①. Any chat that changes the plan edits ① (never a copy elsewhere); past days are
  deleted, rows never move.

## Father's talks 7–8 Dec 2026 and front-page queue 1 of 9 Dec (DONE 9 Dec 00:10–02:00)
Decisions (also in the status tab "บันทึกการตัดสินใจของพ่อ"):
- **7 Dec 21:42:** the repeated-error loop card "สอนใหม่อีกแบบ" (9 first-generation reteach cards; she found them confusing) is paused
  until after the midterm; the whole system is reviewed in the end-of-December decision (queue "หลังกลางภาค"), which decides what stays.
  **Built 9 Dec:** `calendar.json` `loopOff` {from 2026-12-09, to 2026-12-31}; app `loopOffOn()`, `loopTodo` returns null while it covers
  today (no reteach / player's-guide card; loop checks of cards already read still run). verify.js `reset()` nulls `CAL.loopOff` unless a
  test sets `window.__keepLoopOff`; test "loop paused ...". If the December review keeps the loop, delete or move `loopOff`.
- **8 Dec (chat about the new plan):** she had heavy school homework and did not do ว1 on Tue 8; she said the sci-solution-6 (ppm) card
  was unreadable, even asking to stop science in the app. Measured: science cards are ~2× the length of math cards; the ppm card held 3
  topics in 12 screens and new words came before she knew the point. The ❓งง tap missed because her finger hit a coloured word (fix in
  queue "ค1/ค5"). Father decided: ว1 moves to Wed 9 night (with him), ค2 to Thu 10, ค4 goes into the app ("ใช้กฎไหน" math set), new ค5
  (write reasons for a construction, figure given, no compass); **until the midterm she learns science through the father + PDFs**; the
  science cards are rewritten after the exam (one topic per card; cut topics, not explanation steps). The school's proofs in the
  congruence chapter use numbered statements "1. … (reason)" (her notebook), so ค1 follows that layout. Exam timetable + topics: status tab
  "ตารางสอบกลางภาค ธ.ค.".
- **Worksheet style from 8 Dec (science and math sheets, the ppm script):** like the math box cards: ONE worked example carried through
  the model pages (ว3 = the same 20 g of salt in a bottle, a jug and a tank; ว2 = sand + salt + camphor), a figure, the question first
  and every new word only after the question and the example, ≤ 4 short lines a box, traps as 🧩/❌/✅/💡. Helpers in
  `tools/worksheets/lib.py` (`CSS2`, `calc`, `svgw`); sheets `ppm_talk.py`, `recheck_sci.py`, `v2.py`, `v3.py`.
Queue 1 output (all own items, blind-checked: checker matched every answer; fixes applied: ว2 trap box was wrong about camphor
staying in the brine (it stays on the filter with the sand), steam-distillation row + boiling-gap examples, ว3 "ทั้งหมด = whole solution,
not the water" + the mg/L ≈ ppm line, a hint in ว3 item 2 that pointed away from the answer, recheck item 8 option no longer copies ว2's
caption, recheck 11 key accepts decanting and "nearly pure ethanol", the start-moves defined on the recheck): "บทพูด ppm สำหรับพ่อ.pdf"
(Wed night, ~10 min, ask-first script on her two 8 Dec misses: 0.2% → 2,000 ppm, vinegar 5% 100 → 250 cm³ = 2%), "ด่านเช็กซ่อมวิทย์"
(Thu 9:00, 30 min alone: MC 9 + written 2, same format as the 7 Dec mock; key tags red/yellow subtopic and which items count for
criterion 4), "ชุดเขียน ว2" (plan a multi-step separation), "ชุดเขียน ว3" (amount of solute, %, ppm, dilution, mixing). Student and
father PDFs are in his folder `D:\เตรียมม.ปลาย\ชุดเขียนก่อนสอบกลางภาค ธันวาคม` (written via the device bridge), never in the repo.
The recheck results (Thu 10) are read in the queue "อ่านผล พฤ 10".
## Front-page queue 2 DONE 9 Dec 2026 (ค1 ตอนที่ 1–2, ค5, several sheets a day, ❓ on coloured words)
- **School proof format, read from the father's filled school notebook** (`D:\เตรียมม.ปลาย\เนื้อหาที่เรียนที่โรงเรียน\ม.2 เทอม 2\คณิต\
  หนังสือเรียนคณิต ใหม่.pdf`, 18 scanned pages; the school's name is printed on it, never write it): congruence chapter =
  "วิธีทำ จากรูป กำหนดให้ 1. … 2. … / ต้องการพิสูจน์ว่า … / พิสูจน์ 1. statement (reason) …", the ≅ line on its own number
  ("(มีความสัมพันธ์แบบ ด.ม.ด.)"), then "(มุมคู่ที่สมนัยกัน)" / "(ด้านคู่ที่สมนัยกัน)"; handwritten pages also use "ดังนั้น … ∴ …".
  Conditions taught: ด.ม.ด. · ม.ด.ม. · ด.ด.ด. · ฉ.ด.ด. (no ม.ม.ด.). Word problems add "วาดรูปจากสิ่งที่โจทย์กำหนด · วิเคราะห์โจทย์".
  Constructions (แบบฝึกหัดที่ 2): six basic constructions in a table "การสร้างพื้นฐาน | การให้เหตุผล", reasons "จากการสร้าง",
  often two congruence rounds. Where the teacher crossed her work: common side written as two different sides (HI = FG), last line
  repeating △ = △ instead of the asked side/angle, vertex letters not matched. (The parallel-lines proof sheets of 7 Dec use the
  other school format "เนื่องจาก / และ / ดังนั้น"; both appear in her books.)
- **Sheets** (builder `tools/worksheets/k1.py` = ค1 ตอนที่ 1 + 2, `k5.py` = ค5, shared `geo.py`: hat-angle names `ang()`, ticks,
  angle marks, construction arcs; own items and figures, blind-checked: checker matched all 13 items before seeing the keys, 6
  wording/key fixes applied). PDFs in the father's folder: "ชุดเขียน ค1 ตอนที่ 1 สำหรับน้อง.pdf" (7 pp: model + reasons table,
  ข้อ 1–6 fill reasons / statements, SSA trap with two visibly different triangles, a friend's proof with the two notebook mistakes),
  "ชุดเขียน ค1 ตอนที่ 2 สำหรับน้อง.pdf" (pp 1–2 model + 4 thinking steps, Fri 11 night pp 3–4 = ข้อ 1–2 faded, Tue 15 alone pp 5–6
  = ข้อ 3–4 whole proofs, one with no figure), "ชุดเขียน ค5 สำหรับน้อง.pdf" (model perpendicular bisector in two rounds, copy an
  angle, bisect an angle, perpendicular at a point incl. "มุมบนเส้นตรงรวมกัน 180°"), each with "เฉลย … สำหรับพ่อ.pdf".
- **App:** `CAL.examFocus.days[iso]` may now be a list of sheets (`wsList`); one card shows each sheet with its own minutes,
  feeling and "⏭️ วันนี้ไม่ได้ทำ" (record `moved:true`, 0 min); the mission is done when every sheet is saved or moved (`wsMet`).
  Days set: 9 Dec ว1 · 10 Dec ด่านเช็กซ่อมวิทย์, ว2, ค1 ตอนที่ 1, ว3, ค2 · 11 Dec ค1 ตอนที่ 2 (pp 1–4) · 15 Dec ค1 ตอนที่ 2 (pp 5–6),
  ค5 (8 Dec entry dropped: the father moved ว1/ค2). Queues 5–6 add their own sheets (Sat 12, Sun 13, Mon 14, Tue 15: ค3 + mock) to
  the same list. ❓ งง: a tap on a dotted glossary word (`.term`) used to swallow the tap (book view had no handler at all); now it
  marks the line (never un-marks; mark carries `w:1`) and, in the book view, shows the word's meaning under the line.
- verify.js: exam-focus test covers a two-sheet day; book-view test covers a tap on a glossary word. Still failing on main as well
  (test clock = 10 Dec, an exam-review day; front-page queue 10): sweep lock, heavy-homework, December carried, holiday second unit,
  lessonDays Friday.

## Ruled write-in boxes on every worksheet (father, 9 Dec 2026 10:55; DONE same chat)
She said that in a blank write-in box she writes slanted, so she wants ruled lines. `tools/worksheets/lib.py`: `.space` and every
empty cell of `table.plan` / `table.t` now draw grey lines 9 mm apart (`print-color-adjust: exact`, so they print without
`printBackground`); `space(mm, draw=True)` keeps a box blank for drawing a figure (used for "วาดรูปจากสิ่งที่โจทย์กำหนด" in ค1).
**Rule for every later sheet, mock and paper checkpoint (ค3, mocks round 2, ใบเตือนคณิต, tools/paper.py): every place she writes
her own answer has lines; only figure-drawing boxes stay blank.** **Exception (father, 9 Dec 11:28): small table cells (one short answer, about
one line high, e.g. the ว1 "มี / จุ / เทียบ / ผลึก" table) get NO lines; only big write-in cells (2+ lines) get lines, via `<td class="wr">`
(v2 plan table). Already-sent PDFs stay as they are.** Rebuilt and replaced in his folder 9 Dec: "ชุดเขียน ว1/ว2/ว3/ค2
สำหรับน้อง.pdf" and "ด่านเช็กซ่อมวิทย์ สำหรับน้อง.pdf" (keys unchanged). ค1 ตอนที่ 1–2 and ค5 were already lined (proof lines),
so unchanged. Build note: Playwright must use the global install (`NODE_PATH=$(npm root -g)`) if the local one has no browser.


## Other-subject midterm review sheets (front-page queue 1, 9 Dec 2026; Thai literature + the local-studies subject)
Outside the December science/math focus but the father asked for them (G1 = she walks into the whole midterm calm). Built from the
school files in `D:\เตรียมม.ปลาย\เนื้อหาที่เรียนที่โรงเรียน\ม.2 เทอม 2\` (Thai poem textbook pages = 13 scanned pages; local-studies
handouts = text PDFs). Rules learned:
- **Never commit these builders or their content.** The local-studies subject is about the school's own district, so its name or facts
  would point to her school (hard rule 1). Builders live in `/home/claude/work/q1/` (common.py reuses `tools/worksheets/lib.py`);
  in the repo call it only "the local-studies subject". PDFs go to `D:\เตรียมม.ปลาย\ชุดทบทวนวิชาอื่น กลางภาค\` (keys in its `เฉลย` subfolder),
  next to the 5 Dec review sets, named `<วิชา รหัส เรื่อง> สำหรับน้อง.pdf` / `เฉลย <…> สำหรับพ่อ.pdf`.
- Literature: do not copy the poem (its date is uncertain and the textbook prose is copyrighted). Refer to stanzas by the number printed
  in her book and their 4-word opening; she reads the sheet next to her book. Summaries and questions are our own; blind check as usual.
- The second Thai work of the exam (a กาพย์ห่อโคลง) has no pages yet: its own queue row once the father sends them.

## Chinese practice page (father, 9 Dec 2026 night; DONE same chat)
The student asked for Chinese practice "like the English vocabulary in the app". Built as a SEPARATE page `chinese.html` (repo root,
served by GitHub Pages next to the app; `src/app.html` untouched, not in build.py/verify.js, no parent-page records, no flame).
Scope: the school's Chinese midterm Unit 10–11 (HSK 1 lessons 10 我能坐这儿吗 / 11 现在几点), the time worksheet words (刻 半 差,
凌晨…晚上) and the Christmas word set. **No pinyin in questions** (student: the school exam gives none); pinyin shows after each
answer and on flashcards; a home toggle can turn it on. Modes: mixed round (~16: meaning, Thai→characters, fill-in, tile sentences,
time say/read/build, one listening item if the iPad has a Chinese voice, else one tone item), time only, write on paper + self-check,
flashcards, missed words (localStorage `zhpractice.v1`). Time phrases are generated (`timeForms`: 两点, 零X分, 刻/半/差, period
word first; 早上 or 上午 both accepted at 8, 晚上 or 下午 at 18). Content is our own (word list + own sentences); never write the
school's name or the course code into it (the notebook scans carry the school's name). Blind check 9 Dec: all fill-in answers matched;
fixes applied (C15 standard order 我给妈妈写圣诞卡, 七点五分 / 差十五分 accepted, 6–7 早上 only, 花环 meaning, lowercase pinyin).

## Front-page queue 1 DONE 10 Dec 2026 (science written-ahead set for 12–13 Dec)
All own items, blind-checked (a separate agent solved all 15 + 3 mock items, 16 app items, 4 + 3 sheet items before seeing keys:
matched every answer; 2 wording fixes applied: mixed item 2 now says no other solvent is available (steam distillation is the one
answer), mock 13 asks "สมเหตุสมผลที่สุด"). PDFs (student + "เฉลย … สำหรับพ่อ.pdf") in `D:\เตรียมม.ปลาย\ชุดเขียนก่อนสอบกลางภาค ธันวาคม`.
- **"กลางภาคจำลองวิทย์ รอบ 2"** (Sun 13 morning, 50 min alone) = `content/paper/cp2s.json` via tools/paper.py: items 1–13 and W1–W3
  mirror checkpoint 1 science item by item (same subtopic + level, new situation/numbers), so 7 Dec vs 13 Dec compares directly;
  + 14 (ppm → %, s4.5) and 15 (endothermic dissolving, s4.7), both taught 8 Dec. W1 = v/v dilution (volume rule written as a plain
  sentence, not "ปริมาตรรวมกันได้พอดี"), W2 = oil + brine + sand → 4 products, W3 boss = evaporate then cool, and "how much water to
  evaporate for 30 g of crystals". paper.py gained optional set `extra` (cover bullets: start moves, check habits) and paper `keynote`.
- **"ชุดเขียน ว1 ตอนที่ 2"** (Sat 12 morning with the father; `tools/worksheets/v1b.py`, figure helper `curve.py`): one bottle of S
  carried through: saturated or not → cooling → crystals start on the curve → water evaporates (จุ falls, มี stays); fill-in with a
  table, own items read the curve.
- **"ข้อเขียนวิทย์ผสม"** (Sat 12 afternoon, 30 min timed; `mix_sci.py`): curve + จุ/มี, choose a separation (steam distillation +
  separating funnel), mixing two unequal volumes (why averaging % is wrong). The sheet never names the rule.
- **App "ใช้กฎไหน" (mix):** set `058-mix-sci` (16 items rx1–rx16, kind sweep, `mix:true`, look-alike rules side by side). App
  `startExamReview`: unseen `mix` items first up to ~45% of a subject's slots, unseen `boost` items fill up to ~75% together, the rest
  her repeated mistakes (7-slot science day = 4 mix + 2 boost + 1). verify test updated. **Math "ใช้กฎไหน" (queue 2) only needs
  `mix:true` on its items.** `examFocus.days` now has 12 Dec (ว1 ตอนที่ 2, ข้อเขียนวิทย์ผสม) and 13 Dec (กลางภาคจำลองวิทย์ รอบ 2).
- The queue that reads Thu 10 results may change these sheets; Sat's repair list is still that queue's job.

## Front-page queue 1 DONE 10 Dec 2026 00:00 (math written-ahead set for 14–16 Dec)
All own items, blind-checked (a separate agent solved all 16 app items, 18 MC + 5 written mock items and the ค3 sheet before seeing keys:
matched every answer; fixes applied: mock 4 context "อายุ (ปีเต็ม)" made the 25/30 boundary defensible → integer scores; ค3 item 1 table
header; ค3 item 1 data changed so the "average the midpoints" mistake gives 20.5 vs the right 24.5; figure fixes on mock 12, W2, W3, app mx7).
- **"ชุดเขียน ค3"** (`tools/worksheets/k3.py`, histogram/dot-plot helper `statfig.py`; never name a helper `stat.py`, it shadows the
  stdlib module that `os` imports): one 30-student grouped table carried through the model page: median class by cumulative frequency
  (traps: middle class, tallest bar), mean with class midpoints × frequency, then range + "ทุก / เสมอ / ทั้งหมด → find one
  counterexample" (her 7 Dec item 7). Mon 14 night with the father = page 1 + the top box of page 2; Tue 15 alone = rest of p2, p3–p4.
- **"กลางภาคจำลองคณิต รอบ 2"** (Tue 15 afternoon, 70 min alone) = `content/paper/cp2m.json`, generated by `tools/worksheets/cp2m.py`
  (asserts every item mirrors cp1 math item by item: same subtopic + level; figures computed there). W3–W4 proofs use the school
  notebook format: `tools/paper.py` item `"proof":"school"` (กำหนดให้ / ต้องการพิสูจน์ว่า / พิสูจน์ + ruled lines); `"proof":true` keeps the
  old table.
- **App "ใช้กฎไหน" math** (includes the planned ค4): set `059-mix-math` (mx1–mx16, `mix:true`, spells m16/m15/m22, geo figures):
  congruence condition (SAS / SSA / ASA / RHS / AAA / common side; no ม.ม.ด., the school does not teach it), alternate / co-interior /
  corresponding / exterior same side / bent angle, median class, weighted mean, which average, combined mean. Served first in the math
  slots of 10–12 Dec (3 a day) and 15–16 Dec (8 a day). Builder kept outside the repo (/home/claude/work/mixmath.py).
- `examFocus.days["2026-12-15"]` adds ws-k3 and cp2m (14 Dec is a rest day: the ค3 model page has no card).
- PDFs: the computer went offline at the end of the chat, so the four PDFs were sent in the chat; the next chat with the computer
  connected copies them into `D:\เตรียมม.ปลาย\ชุดเขียนก่อนสอบกลางภาค ธันวาคม` if the father has not.
- verify.js: the exam-focus test now also fails when the page clock is 11 Dec (passed at 10 Dec clock with the same content): date
  dependence like the other five, for front-page queue "แก้ชุดทดสอบแอป".

## Front-page queue 1 DONE 10 Dec 2026 night (read Thu 10 sheets → Sat repair, proof start card)
Father's notes with the files: recheck 3 and 10 wrong because she ignored the 50 g of water (fixed with him after re-reading);
6, 7 (ppm) re-explained, then right; 11 not understood how to write, taught through ว2 the same day; ค1 ตอนที่ 1 and ค2: she
understands the idea but cannot START writing a proof; most written lines came after he guided the start; ว3 moved to Fri 11
night with ค1 ตอนที่ 2 (his call: enough time).
- **Recheck (10:03–10:26, alone):** MC 6/9 (wrong 3 = 18, forgot to scale to 100 g, circled "มั่นใจ"; 6 = 50,000 ppm; 7 = 24 ppm,
  multiplied instead of divided); 6–9 all circled "ไม่แน่ใจ" (8, 9 right). W10: E 60 − 30 = 30 (no water scaling) and "F dissolves
  all" (it gives 3 g: second-substance check missing too); (ข) 100 g. W11: wrote given/asked, filter then fractional distillation,
  no products/properties columns.
- **Key reading (G2):** ว1 the night before was all right WITH the template (fill-ins said "น้ำ 50 g จุได้ครึ่ง"); her own item 3(ข)
  even scaled 40 g. Next morning alone she skipped the scaling twice. So the step lives in the template, not yet in her habit;
  the repair is an opening question ("น้ำกี่กรัม?") rehearsed cold, not more explanation.
- ว2: fine (separating funnel, evaporate, distillation, chromatography, 4-step plan) except item 2: "ตกผลึก" to get pure water back
  (answer: distil). ค1 ตอนที่ 1: right conditions and corresponding letters (△CAD ≅ △BAE matched); 5(ก) reason was "AC ≠ DF" from
  the picture, not "angle not between = ด.ด.ม.". ค2: 1, 2 right; 3 x = 35, A = 65 but B = 105 (115; no sum check); 4 y = 62 right but
  the Z step missing; 5 content right but written "เนื่องจาก <the thing to prove>"; her note: "ไม่งง แต่ไม่รู้จะเขียนพิสูจน์ยังไง".
- **Built (tools/worksheets/fix10.py; own items, blind-checked: checker matched all answers; fixes: D2 figure ticks on the halves
  of AB/AC read as midpoints → removed, key accepts decanting and simple distillation):** "ซ่อมวิทย์ เสาร์ 12" (Sat morning ~20 min
  alone then checked: 2-substance crystals in 25 g water, solubility from leftover in 40 g, 2 × %→ppm, mg/L → ppm, recheck 11
  redone in the method/product/property table) and "บัตรเริ่มพิสูจน์" (p1 a fixed opening: copy givens as lines → copy to-prove →
  write the LAST line first → the ≅ line → hunt the missing pair with 4 questions; ค2 opener "เนื่องจาก <parallel lines> มี … เป็น
  เส้นตัด"; pp2–4 four start-only drills, RHS / ASA / alternate / draw-it-yourself SAS, deliberately unlike ค1 ตอนที่ 2 items 3–4 so
  Tue 15 still measures starting alone). Use: Fri 11 read p1 before ค1 ตอนที่ 2 pp 3–4 (father points to the card instead of
  giving the first line); Mon 14 night drills ~10–15 min; Tue 15 card beside her.
- App: `examFocus.days` 10 Dec drops ws-v3; 11 Dec = [ws-v3, ws-k1b-p2]; 12 Dec starts with ws-fix-sci12. verify: the same 5
  date-dependent failures as before (queue 5), nothing new.
- **Rule learned:** a filled-in template proves the step can be done, not that she starts it alone. For any skill the father
  reports as "she understands but cannot start", give a fixed opening routine she can do without understanding the whole
  problem, and measure it on items that differ from the next solo measure.
- **Plain words on sheets (father, 10 Dec 21:46):** she asked him what "ท่า" means ("ท่าเริ่ม 4 ท่า", "เริ่มพิสูจน์ 5 ท่า"), and he
  found the first card hard to follow himself. Fixed the same night: "ท่า" removed from every sheet still to come (lib.START →
  "เริ่มเขียนได้ทันที 4 อย่าง"; cp2s/cp2m cover lines; ค3 "วิธีอ่านตัวเลือก"); "บัตรเริ่มพิสูจน์" p1 rewritten as ONE worked example in a
  table (ขั้น · ทำอะไร · ในตัวอย่างเขียนว่า), steps called "ขั้น 1–5", the ค2 box shows her own ค2 item 5 with "บรรทัดแรก = ของที่โจทย์ให้ ·
  บรรทัดท้าย = ของที่ต้องพิสูจน์". Rebuilt and replaced in his folder: บัตรเริ่มพิสูจน์, ข้อเขียนวิทย์ผสม, ชุดเขียน ค3, both round-2 mocks
  (items unchanged, so no new blind check). Rule in docs/writing-content.md "Plain words".
- **Day folders (father, 10 Dec 22:08: the flat folder of sheets + keys was too hard to follow):** inside
  `D:\เตรียมม.ปลาย\ชุดเขียนก่อนสอบกลางภาค ธันวาคม` every sheet now sits in a folder per day of use, `<date> <weekday>` (e.g. "12 เสาร์";
  never a dot at the end), files named `<order> <ชื่อชุด> สำหรับน้อง.pdf` and `<order> เฉลย <ชื่อชุด> สำหรับพ่อ.pdf` (same number = same
  set), plus "0 อ่านก่อน วิธีใช้โฟลเดอร์นี้.txt" at the top. A sheet used over two days is split into page ranges when its parts are
  separate ("ค1 ตอนที่ 2 หน้า 1-4" Fri, "หน้า 5-6" Tue); a sheet she continues writing in (ค3 Mon → Tue) lives only in its first day's
  folder; a read-only card (บัตรเริ่มพิสูจน์) is copied into each day that uses it. Front page ① file column = "<day folder> / <number>
  <name>". The bridge cannot move or delete, so loose old files stay until the father moves them into "ไฟล์เก่า ไม่ต้องใช้แล้ว".
  **Every later chat that writes a sheet puts it in its day folder this way.** Same night: "บัตรเริ่มพิสูจน์" (2 pp: step table +
  "เขียนเสร็จแล้วหน้าตาแบบนี้" = the full school-format proof with a column saying which step wrote each line, + the ค2 box) and
  "ฝึกเริ่มพิสูจน์" (the 4 drills, Mon 14, with its own key) are separate files (fix10.py).
- **Other-subject sets by subject, for her to open alone (father, 10 Dec 22:20; he will share the folder with her):** new folders
  `D:\เตรียมม.ปลาย\ฝึกวิชาอื่น กลางภาค สำหรับน้อง` (student files only, one subfolder per subject named "สอบ <date> <วิชา> <code>",
  e.g. "สอบ 14 ไทย ท22102", files "<n> <วิชา> <topic>.pdf", + "0 อ่านก่อน.txt") and `D:\เตรียมม.ปลาย\ฝึกวิชาอื่น กลางภาค เฉลยสำหรับพ่อ`
  (same subfolders, "<n> เฉลย …"), so sharing her folder never shares keys. Copied from "ชุดทบทวนวิชาอื่น กลางภาค" (old folder left as is;
  he may delete it). The teacher's science summary sits in "สอบ 14 วิทยาศาสตร์". Front-page queue 2 (Fri 11 night): put the school
  books he brings home into the same subject folders (subfolder "หนังสือเรียน"); new other-subject sets go there too.

## Google Drive folder for the student (father, 10 Dec 2026 night; DONE same chat)
His PC folders cannot be shared with her, so her files also live in his Google Drive (connector "Google Drive", acts as his
account). Root "สมุดคาถา กลางภาค ธันวาคม" (id 1AILYxtScPOYhvqI7cUFzWiQRTRHyWwL4), inside the parent folder he chose
(1FBkka6PHyAsrcPAY7UjODltUn97Lv0Oy): "1 ชุดเขียนรายวัน" (13qqslPF17KolZSL5zA5cY0N1Iu4RCMRH; day folders like the PC, file names
without "สำหรับน้อง"), "2 ฝึกวิชาอื่น" (170FqfEnIb6yq_yHAjZzd0GnwIDzneHoO; one subfolder per exam subject, same names as the PC),
"3 ส่งงาน" (1CLTYuM6VIdl8HiFlvE-eaF2KpAkPCECV; she saves written work here, name starts with the date, e.g. "11 ว3.pdf").
Rules: **keys never go to Drive** (they stay on the PC folders); he shares only the root with her; checking her work is NOT
automatic: when he orders a checking queue row, read the files from "3 ส่งงาน" (no need for him to attach). Every new sheet for
her goes to BOTH the PC day/subject folder and the Drive folder. The connector can only edit files it created; never touch his
other Drive folders. Upload: `create_file` with `base64Content "sha256:<hex>:<abs path>"`, `disableConversionToGoogleType:true`.

## Re-plan 12–17 Dec + English page (father, 12 Dec 2026 00:19–01:30; chat "แชทวางแผนใหม่ เสาร์ 12 ธ.ค. ตีหนึ่ง")
- **New facts from the father:** science midterm has only ONE written item (separation of mixtures), the rest MC → solution sheets
  are done answer-only (ว3 pp 1–3, ว1 ตอนที่ 2 pp 1–3 oral), ข้อเขียนวิทย์ผสม item 2 written in full, mock round 2 = MC + W2 first,
  W1/W3 only if time is left. English 4 (exam Thu 17) scope changed by the teacher: Future (will / be going to), Present Perfect,
  Past Perfect (the old "อังกฤษ Grammar Review" sheet is obsolete except its Future part). English reading-writing (exam Mon 14) =
  vocab cloze with a word bank on the class stories (Units 6–8; class quiz = a retold paragraph with 10 blanks + bank). Fri 11 she
  did only บัตรเริ่มพิสูจน์ + ค1 ตอนที่ 2; ว3 and the app were skipped (not made up).
- **One folder per day (father: easier to track):** `D:\เตรียมม.ปลาย\แผนรายวัน 12-17 ธันวาคม\<dd weekday>\` holds EVERY subject of that day,
  numbered in order of use, keys beside them (`<n> เฉลย …`), plus `0 <day> ทำอะไรบ้าง.pdf` (her checklist: what, how, minutes, with whom).
  Drive mirror without keys: "สมุดคาถา กลางภาค ธันวาคม" > "1 แผนรายวัน 12-17 ธันวาคม" (id 1BauzkAV-JdRMV8HKH08bvjb61379VxYF; day folders
  12 1Ek1qOVVnfdwHp5iVpvGUsH9BdISJY-4u · 13 1Oraqe1GzWroLKcvUW3gX6_MX3Oe2eGlm · 14 1GwJ0mt1JTtyk67ahYosTz_7pnyo4gVhk ·
  15 1kZXcG6YaYWAPk-nK9ykRp2zvox2S1AJC · 16 1U0vvxpfab9xAQZD9vf2rqqRCzRcfKBcX); old Drive folder renamed "9 ไฟล์เก่า ไม่ต้องใช้แล้ว";
  old PC folder "ชุดเขียนก่อนสอบกลางภาค ธันวาคม" retired. Builder (outside the repo): /home/claude/work/plan/plan.py + build.py
  (the day table is data; rebuild, then commit changed files and replace the Drive copy). Every new set goes into its day folder this way.
- **Results loop for the weekend:** she saves written work to Drive "3 ส่งงาน" as "<dd> <n> <set>.pdf"; the father types
  "ส่งผล 12/1" (+ notes) in the chat; I read it from Drive, analyse, and put a repair set into the next day's folder.
- **english.html (repo root, like chinese.html):** tabs อ่านเขียน (Units 6–8 words, own sentences, retold-story cloze with bank,
  spelling, flashcards, missed words) and อังกฤษ 4 (will/going to, Present/Past Perfect, choose-the-tense, irregular verbs typed
  V2/V3); "📋 คัดลอกผล" copies a text summary for the father to paste in chat. Data builder outside the repo
  (/home/claude/work/eng/*.py). Blind-checked (all answers matched; 12 wording fixes). Her own irregular-verb table had 4 slips the
  teacher did not mark (feel→flew, learn→leaned, make→make, become pp became): told the father.
- **New sheets 12 Dec (own items, blind-checked, all answers matched):** คณิตสากล Angles and Transversals (book's exercise types:
  vertex/arms, 4 names, types, complement/supplement with a sum check (her 180 − 81 = 59 slip), linear pair, vertical, pair table,
  "show your solution" algebra incl. same-side → sum 180), อังกฤษอ่านเขียน paper (word tables + 2 retold passages + Unit 8 bank),
  ไทย กาพย์ห่อโคลงประพาสธารทองแดง (summary, techniques, animals, glossary, 16 MC, 3 short; poem not copied, stanzas by opening words;
  checker fixes: งูเขียว "ล้วงตับกิน" not "กลืนกิน", ลิงค่าง "ข่ม", เลียงผา reason). The local-studies and school-specific builders stay out of the repo.
- **อังกฤษ 4 summary DONE 12 Dec 02:00** (5 pp: timeline of the 3 tenses, will vs going to, Present Perfect for/since/ever/never/just/yet
  vs Past Simple trap, Past Perfect with when/before/after/by the time, correct V1–V3 table with her 4 slips shaded, 10 check items;
  blind-checked, 7 fixes) in 14 จันทร์ / 4 (Drive uploaded; the PC copy was sent in chat because the bridge's commit tool was gone).
- Still to do: ใบเตือนคณิต after the math mock · Unit 8 retold-story cloze DONE 12 Dec 10:40 (english.html passage 3 + sheet
  13 อาทิตย์/7, blind-checked).
- **อังกฤษนอกเวลา (exam Thu 17) = The Canterville Ghost, a graded-reader adaptation (40 pp + GLOSSARY; father's scan has the
  glossary only A–L, he was asked for the rest).** Her recalled format: a story word put in a NEW unrelated sentence, choose its
  meaning (Thai or English options, unsure). Plan agreed 12 Dec: vocab first (own new-context sentences, both option kinds,
  glossary + hard story words) + ~20% own Thai chapter summary; new tab in english.html for Tue–Wed. Never copy the book's text.
  **DONE 12 Dec 11:10:** full glossary (49 words, father sent p.42), english.html tab "นอกเวลา" (meaning of the word in 2 own new
  sentences each, Thai or own English-definition options with same-part-of-speech distractors; own 6-chapter Thai summary; 12 own
  story questions; flashcards; missed words), paper "8 อังกฤษนอกเวลา The Canterville Ghost" in 16 พุธ (PC + Drive). Blind check:
  100/100 items and 12/12 story answers matched; 4 definition fixes (duke vs Lord overlap). Builder /home/claude/work/eng/cg_*.py.
  Scanned pages may be upside down or sideways: rotate them in code, the father need not fix them.
- **Ruled lines 11 mm (father, 12 Dec 14:58):** she found the 9 mm grey lines too tight; she likes the feedback-page lines
  (`.lines div`, 11 mm, #888). `lib.py` `.space`/`td.wr` and `paper.py` `.space`/`.lines` now rule at 11 mm #888 (fix10 proof rows
  11 mm). Rebuilt (text unchanged) and replaced on PC + Drive: cp2s (13/1), ค3 (14/1), ฝึกเริ่มพิสูจน์ (14/2), ค1 ตอนที่ 2 หน้า 5-6
  (15/1), ค5 (15/2), cp2m (15/4). NOT rebuilt: today's 12 เสาร์ files (she may have written on them) and the other-subject sheets
  of 5/9 Dec (their builders in /home/claude/work/q1 were lost with that container), which keep 9 mm lines.
  **Same day 15:04 (father's photo):** the gradient lines came out uneven in his PDF viewer and the dashed box looked odd. Now a
  write-in area is plain real lines, no box: `space(mm)` = stacked 11 mm divs with a bottom border; `td.wr` cells get the same
  lines (injected in `doc()`); `paper.py` `.space` likewise; `space(mm, draw=True)` stays a dashed blank box for figures. Never
  draw ruled lines with a CSS gradient again. The six files above were rebuilt again and replaced on PC + Drive.
- **english.html answer leak fixed (father, 12 Dec 16:44):** some Thai meanings carry an English note ("ลงถึงพื้น ลงจอด (land →
  landed)", "(อดีต threw)"), and spelling / Thai→English / meaning items showed it, giving the answer away. `thQ()` strips any bracket
  holding Latin letters wherever a Thai meaning is part of a question; the full note still shows after answering and on flashcards.
  Rule: never put the English answer (or its base form) inside a Thai gloss that a question displays. Note: another chat extended
  english.html the same day (commit 3e7f5b8); the old builder in /home/claude/work/eng is stale, so edit the committed file directly.
- **Sat 12 Dec results read (father "ส่งผล 12", 17:43; files from Drive "3 ส่งงาน", 6 sheets). Our own items: a trend, not readiness.**
  Science: the 10 Dec habit is fixed: she scaled "จุ" to the water in every item (ซ่อมวิทย์ 1ก both substances, ข้อเขียนผสม 1 ก–ค all
  right incl. crystals start ~50 °C, ว1 ตอนที่ 2 p3 all right), %→ppm right, separation plan right (filter → fractional distillation),
  ข้อเขียนผสม 2 right (steam distillation, separating funnel, why not boil dry). Still wrong: mg in N litres → ppm (twice: 10 mg/5 L → "10";
  1.2 mg/2 L → "100000"), "add how much water" answered with the total (75 not 50), solubility from leftover scaled ×2 not ×2.5 (24 not 30),
  mixing: 30 g + 8 g written as "8 g" → 1.6% (process right, slip), mixing (ค) left blank. ข้อเขียนผสม took 11:57–14:38 with a 70-min lunch.
  → "8 ซ่อมวิทย์ อาทิตย์ 13" (tools/worksheets/fix12.py, 5 items, one trap box per miss; blind-checked, all answers matched; numbers
  changed so no item repeats a box's answer; 13 อาทิตย์ folder + Drive). คณิตสากล: all items right except vertex written "m∠K" (should be K)
  and B1 ∠3/∠6 named alternate interior but marked supplementary (should be congruent); B2.1–2.4 all right in 5 steps. Thai กาพย์ห่อโคลง
  MC 14/16 (5: picked the generic นิราศ reason; 7: กระจง ↔ แพะ, mixed with เลียงผา), short answers 17–19 left blank. English spelling
  in the page: 12 rounds 5/10 → 10/10 in 25 min; never right: natural (nature / national); also inspiration, instructor, appetite,
  government, celebrities, tradition; many answers stopped after 1–2 letters. The Mon exam is a word-bank cloze, so spelling is
  secondary to choosing the word in context.

## Paper sets inside the practice pages + Chinese stroke writing (father, 12 Dec 2026 16:25; chat "ย้ายแบบฝึกจีน อังกฤษ เข้าแอป")
The student prefers practising in the app to PDFs. For Chinese and English every paper item now also runs in the pages
(`chinese.html`, `english.html`; still separate from `src/app.html`, no parent-page records). Paper items keep their wording and
key (they were blind-checked when the PDFs were made); items written in this chat are marked `src:"new"` and were blind-checked here.
- **english.html** tab อ่านเขียน: card "ทักษะอ่าน" (data `RS`): 📘 tips page (`rsTips`), 📄 the 5 Dec "Reading Skills" paper in
  order (`rspdf`: 2 passages, 5 context, 8-blank cloze, 6 fact/opinion + opinion writing), 🔄 mixed round (`rsmix`: one passage,
  least-practised first, + 4 context + 4 F/O + one cloze; new passage p3, 5 context, cloze c2, 6 F/O), ✍️ opinion writing
  (`rsopn`). Item type `free` = textarea, self-check list + sample, not scored; the text goes into "📋 คัดลอกผล" (`rec.txt`).
  The Unit 6–8 word paper needed nothing: the page already had all its words, sentences and passages.
  Tab อังกฤษ 4: 📄 the 10 check items of the 3-tense summary (`g4chk`) and ⌨️ typed blanks (`g4type`, 22 items, `RS.G4T`,
  several accepted forms each). Keys in localStorage stats: `r:` reading, `t:` typed tense.
- **chinese.html:** card "📄 ชุดกระดาษในแอป": Unit 10–11 paper 41 items in order (`pz`: items 34–39 as time tiles, 40–41 written
  on paper + sample), Christmas paper 17 items (`px`), 💬 dialogues (`dlg`: the paper's dialogue + 2 new). Card "✍️ ฝึกเขียนตัวจีน":
  stroke-by-stroke writing with Hanzi Writer (`hwStart`/`hwShow`): from memory (`hw`, 8 words weighted by misses in `DB.hw`; right =
  ≤ 2 stroke mistakes and no 💡/outline), tracing (`hwtrace`, not scored), missed words (`hwmiss`). Wrong words come back once.
  The app checks stroke order, direction and shape, not neatness. Files in `zh/` (library MIT, stroke data Arphic PL, see
  zh/README.md); `zh/strokes.json` holds only the 144 characters the page uses: a new Chinese word needs its characters added
  there (the writing mode skips words whose characters are missing). Needs http(s) (GitHub Pages), not file://.
- Blind check 12 Dec (a separate agent, 137 keyed items incl. the paper items re-typed into the pages): every multiple-choice
  answer matched. Applied: new F/O item reworded (it mixed a fact and an opinion), typed tense items accept more right forms
  (`is going to be`, `are watching`, `didn't eat`), and typed answers accept contractions both ways (`norm()` expands 'll 'd 've
  're n't won't and 's going/been/just). Kept 一个电脑 (the class's HSK 1 textbook uses 个).
- **Listen + reading for vocabulary (father, 12 Dec 16:35):** english.html: 🔊 (iPad English voice, `sayEn`, a capture-phase click
  handler so a flashcard does not flip) and a rough Thai reading (`READ`, e.g. wealthy = เวล-ธี) on flashcards, word-meaning items,
  every answer screen of a vocabulary item (`word` field) and the "ทวนอีกนิด" list; spelling items show them only after answering.
  New vocabulary words need a `READ` entry. chinese.html: 🔊 now shows whenever the browser can speak (before: only when a Chinese
  voice was found at render time), also on flashcard fronts, meaning items and the writing screen; the listening item still needs
  a found Chinese voice. Pinyin stays hidden in questions (the exam has none) and shows after answering. This fits the 6 Dec rule:
  read-aloud is off in the app, vocabulary keeps its listen buttons.
- **Thai exam is multiple choice (student via father, 12 Dec 21:43):** short-answer items are not her school's format, so Thai
  practice is MC only. "9 ไทย ปรนัยเพิ่ม" (13 อาทิตย์, PC + Drive): 31 new MC (กาพย์ห่อโคลง 15 · ดอกสร้อย 8 · คำยืม 8), blind-checked
  (all matched; 3 stems reworded). Builder outside the repo (/home/claude/work/th/th2.py). Also: "m∠3" = the size of ∠3 in degrees;
  a vertex is a point (write K, never m∠K): she had copied the m from the worked example.

- **New words first in english.html / chinese.html (father, 12 Dec 23:26; Mon 14 exam leaves only Sun 13 to practise):** the
  old weighted pick (unseen 2, right-once 0.5, missed 1+2w) did not guarantee coverage: simulated ~11 mixed rounds to meet all
  51 Unit 6–8 words, ~27 for the 64 Chinese words (8 words a round). Now `wpick` takes words never answered (`seenK` / `seenW`:
  any r or w on the word's stats key, any mode counts) first, one item per word in a round (the English mixed round shares one
  avoid set between the 7 sentence and 9 word items = 16 different words), keeping up to 2 slots for missed words; when nothing is
  new the old weighting decides. Chinese mixed round now 11 words (5 meaning, 5 Thai→characters, 1 listen/tone; ~19 items). Home
  shows "👀 เจอแล้ว X/Y คำ" (English อ่านเขียน for the ticked units, นอกเวลา, Chinese for the ticked groups). Measured in the browser:
  English 4 rounds to all 51 (16/32/45/51), นอกเวลา 5, spelling-only 6, Chinese 7. Stats are per device + browser (localStorage);
  "📋 คัดลอกผล" never feeds the pick. Pages are not in verify.js; test by playing rounds in Playwright.
- **Cloze answer leak fixed (father, 13 Dec 15:48):** in english.html reading-skills cloze items (`mkRsCloze`), the answer screen of
  ONE blank showed the whole story with every blank filled (`full`), so she saw the rest of the answers. Now `clozeSent(c,j)` shows only
  the sentence holding that blank; other blanks in it stay "(n) ____". Rule: an answer screen reveals only the item just answered.
- **Sun 13 Dec results read (Drive "3 ส่งงาน", 4 files; our own items: a trend, never readiness).** Science round-2 mock (alone,
  13:41–15:07 = 86 min vs 50): MC 14/15 (only 14 wrong: 250 ppm → "2.5%", divided by 100); written ≈ 15/19 vs ≈ 3/19 on 7 Dec:
  W1 (ก) 266 ✓, (ข) 380 × 95 ÷ 100 (should be 266 × 100 ÷ 95 = 280; father explained afterwards), (ค) follows through; W2 filter ✓,
  separating funnel ✓, step 3 "ตกผลึก" again for pure water (same as ว2 on 10 Dec: needs distillation); W3 boss 7/7 ((ค) with the
  father guiding the idea, her own working). Confidence: 1–10 "มั่นใจ" all right; her words: ready = separation/concentration MC,
  repair = Rf, ppm, the written items the father helped with. Thai: ปรนัยเพิ่ม 23/31 in 6 min (rushed: "มัจฉา = ลิง"); ดอกสร้อย ตอน ก
  9/18, matching ~10/10, short answers blank; คำยืม 16/18 + reading 12/12, grouping swapped จมูก / ปัญญา / ฤดู. Weak: who-did-what
  (เสฐียรโกเศศ, นาคะประทีป, นายตำรา ณ เมืองใต้, ศรีปราชญ์), Pali/Sanskrit/Khmer markers. Built (blind-checked, all matched):
  "10 ซ่อมก่อนสอบวิทย์" (tools/worksheets/fix13.py: ppm↔%, stock volume, distil for pure water, Rf) and "11 ไทย ซ่อมก่อนสอบ"
  (outside the repo, /home/claude/work/th/th3.py: 3 tables + 15 new MC), both in 13 อาทิตย์ (PC + Drive).
- **science.html, "ทวนวิทย์ก่อนสอบ" (father, 13 Dec 16:22; DONE same day):** a separate page like english.html (repo root, GitHub
  Pages, no parent-page records). 25 items, one key idea each, in midterm order (solutions → solubility / จุ-มี / crystals →
  concentration % / ppm / dilution / stock volume / mixing → energy → every separation method → a written separation plan with a
  model table to self-check); answer shows ✅ + 💡 หลักสำคัญ + working at once; ⚠️ "เคยพลาด" tags quote her real slips of 7–13 Dec
  without blame; end page lists the wrong items' key ideas, "📋 คัดลอกผล", and a one-page "หลักสำคัญทั้งหมด" for the exam morning.
  Own items, blind-checked (24/24 MC + plan matched; 4 wording fixes). It replaces sheet "10 ซ่อมก่อนสอบวิทย์" (she may skip it).


## Practice pages 15 Dec 2026 (father, night before the Thu 17 exams)
- **social.html** (repo root, like science.html; localStorage `socreview.v1`): 6 topics with a summary + MC each (geography skills,
  Europe ×3, Buddhism, the Christian liturgical year from this term's worksheet); 🎲 random 30, ❌ missed. Blind-checked. Her
  Christian-studies worksheet (she asked an AI, then wrote) was checked: 20/20 right. Never write the school, teacher or her name.
- **chinese.html writing:** no stroke-order checking (the exam does not check it). Free canvas with the faint character behind from
  the start (`HW_GHOST`), hide/show, undo, clear; no score; she judges herself.
- **english.html นอกเวลา:** the exam asks about the STORY in English (MC + short written answers), not word meanings. Story bank:
  `D.CG_Q` 54 MC [q, opts, thai, chapter] and `D.CG_W` 15 written [q, sample, thai, [[point, regex]], chapter]; modes cgmix2
  (12 MC + 3 written, main), cgstory (random 15), cgall (by chapter), cgwrite (8 written). A `free` item with `points` shows key
  points + sample instead of the opinion checklist. Vocabulary modes stay as secondary. Blind check 15 Dec: 54/54 matched.
- **Tue 15 Dec work read (Drive "3 ส่งงาน", 5 files; our own items: a trend, never readiness).** Math round-2 mock: MC 14/18 in
  14 min (7 Dec math MC was weaker on the same subtopics); wrong 4 (midpoint 27.5 from 25 + 30), 6 (tallest bar, after writing the
  cumulative counts), 10 (SSA, picked ม.ด.ม.), 14 (converse taken as true); written: W1 (ก) right, (ข) total of 3 not found; W2 values
  right, no reasons; W3 only givens; W4–W5 blank; no end time. ค1 ตอนที่ 2: item 4 full proof right; item 3 used "BE = DE (E is the
  midpoint)" = the thing to prove, no alternate angle. ฝึกเริ่มพิสูจน์: 1 right (ฉ.ด.ด.), 2 stopped before the common angle, 3–4 blank.
  ค3: item 1 all right; item 2 (ข) averaged the 5 midpoints again (25.5, right 17.5); item 3 range = last − first of the unsorted list.
  Buddhism sheet MC 9/24 (chant ↔ name, ปัญญา 3, sitting posture). Built "9 ชุดซ่อมคณิต" + "10 ใบเตือนคณิต" (tools/worksheets/fix15.py,
  blind-checked: all answers matched; fixes: W2 figure added to item 10, step order in the trap box, tick marks) in 16 พุธ (PC + Drive).
- **english.html tense items no longer name the tense in the header (father, 16 Dec 13:17: it gave the answer away).** `mkG` kind is
  "เลือกคำที่ถูก"; the group goes to `grp` (result records) and to the explanation after answering ("เรื่อง: …"). Rule for every
  practice page: the header above a question may say the item TYPE, never the rule or topic that decides the answer.
- **math.html, "ทวนคณิตก่อนสอบ" (father, 16 Dec 13:57; DONE same day):** same engine as science.html, generated by
  `tools/worksheets/mathpage.py` (edit the generator, not the page; it reads science.html as the template). 27 MC + 1 written proof
  (school format, model table + self-check) in 5 sections (central values/range, grouped tables, parallel lines, congruence,
  reasoning); ⚠️ tags quote her real slips of 7–15 Dec; "ในห้องสอบ" tips on the key-ideas page (match the answer-sheet box to the
  item number: in the 15 Dec mock she knew MC 4–14 but marked wrong boxes, father 16 Dec). Blind check: 27/27 matched; 3 wording fixes.
- **scienceword.html, "ศัพท์วิทย์สากล" (father, 16 Dec 14:35; exam Thu 17 10:35):** fast vocabulary drill for the English-medium
  science subject (Basic Science Unit 3 The Solar System + who proposed each model), built by `tools/isci/build.py` from
  `tools/isci/words.py` (75 words with a rough Thai reading, 34 English fact clues → planet / dwarf planet / person / object).
  Modes: ⚡ 15 words EN→TH and TH→EN (new words first, a wrong item comes back at the end of the round), 🪐 12 fact clues,
  🃏 flashcards with 🔊, missed items; localStorage `isciword.v1`. Distractors never come from a near-synonym group (`SIM`).
  Blind check: 34/34 clues matched; fixes: meteoroid clue (asteroid also fitted), mantle and phases glosses, SIM groups.
  **Same day 14:40 (her idea, via the father):** 🎯 "ทายคำ": the English word, then ONE shared bank of every Thai meaning (75) +
  15 Thai science decoys (`DECOY`) as tappable chips, sorted in Thai order; typing Thai letters filters the bank (substring match).
  Same scoring and end-of-round retry as ⚡. No new questions, so no new blind check (decoys are not any word's meaning).
  **15:24 (father: 75 meanings at once was too many):** a guess round is now 10 random words (new first) and its bank is only
  those 10 meanings + 3 random decoys (13 chips, `R.bank`).
