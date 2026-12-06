# Midterm plan (school midterm 21–25 Dec 2026, given by the father on 18 Nov; the school has not confirmed)

Made 18 Nov 2026. The father's status doc has the same plan in Thai (tab "แผนสู่กลางภาค") and keeps the queue rows.

## Scope (confirmed by the father and by the school booklet's cover/pages seen 18 Nov)
- **Math:** the school's booklet "statistics 2 + congruence + geometric reasoning (1)". Statistics is already taught at
  school; congruence is being taught now. The booklet also has (a) written proofs in the given / to prove / reason
  format (AAS, isosceles triangles), (b) compass-and-straightedge constructions each followed by a "why it works" column
  (copy an angle, bisect an angle), (c) parallelogram proofs (diagonals bisect each other; a midpoint-built quadrilateral
  is a parallelogram). The booklet photos stop at the midterm; the Jan–Feb part has not been supplied.
- **Science:** the school's five midterm documents, solutions then separation of mixtures (read 12 Nov).
- Exam spells in `calendar.json`: m22, m16, m15, s4, s3.

## What the bank has (lesson sets only, counted by qtags on 18 Nov)
m22 (excluding m22.1, m22.2, m22.10) 73 items · m16 21 · m15 32 · s4 72 · s3 37. Thin: m22.9 range 3, s3.4 extraction and
steam distillation 3, s3.7 3, s4.8 3. Missing: construction-reasoning items; figures in sets 040–041 and in math-stats-3/5.

## Lesson order (calendar.lessonQueue, one lesson a day, math and science alternating)
19 Nov fix-math-1 · 20 sci-separation-3 · 21 math-parallel-1 · 22 fix-sci-1 · 23 math-congruence-1 · 24 sci-separation-4 ·
25 math-congruence-2 · 26 sci-solution-3 · 27 math-stats-5 · 28 sci-solution-4 · 29 math-stats-6 · 30 sci-separation-2 ·
1 Dec math-georeason-1 · 2 sci-solution-5 · 3 math-parallel-2 · 4 meaning-sci-1 · 5 construction-reasoning lesson (TO WRITE,
insert before meaning-math-1) · 6 Dec checkpoint cp-1 (replaces the lesson) · 7 meaning-math-1 · 8 tool-ratio-table-1 ·
9–11 spare days for lessons she missed · 12 Dec mock-midterm checkpoint (TO WRITE) · 13 Dec read results and repair ·
14–20 Dec prep week (the app already turns slot 1 into a 10-question review; no new lessons) · 21–25 Dec exams.
Exam-gap lessons (ratio, number theory, motion, body) are queued after the midterm.
**19 Nov shift:** math-stats-1 was served again on 19 Nov (its 4 Nov record was wiped from her device at the 5 Nov fresh
start), so every lesson above moves one day later: 20 fix-math-1 · 21 sci-separation-3 · … · 5 Dec meaning-sci-1; the
construction lesson and meaning-math-1 / tool-ratio-table-1 take 7–9 Dec; spare day 10–11 Dec.
If she falls behind, drop in this order: tool-ratio-table-1, meaning-math-1, math-parallel-2, sci-solution-5.

## Why this order
- Lessons not yet rewritten "meaning first" (sci-solution-3/4/5, sci-separation-2, math-stats-5) sit late so they can be
  retrofitted before they are served (deadlines in the father's front-page queue). math-congruence-1/2 got their figures on 18 Nov (plus trap-pair item cg2p9).
- Everything the Dec 6 checkpoint covers is taught by 29 Nov (7 days earlier); everything the 12 Dec mock covers is taught by 5 Dec.

## Work to write (each needs the independent blind check, hard rule 5)
1. Figures for 040–041 by 22 Nov (DONE 18 Nov). 2. Retrofit sci-solution-3 (by 25 Nov; DONE 19 Nov), sci-solution-4 (27 Nov; DONE 20 Nov), math-stats-5 with
histogram/table figures (26 Nov; DONE 19 Nov, incl. class boundaries/width/midpoint, missing value from a mean, combine group
means), sci-separation-2 (29 Nov; DONE 20 Nov), sci-solution-5 (1 Dec; DONE 20 Nov). 3. Construction-reasoning lesson
(choose the reason, never draw) + two printed proof sheets, by 3 Dec. 4. Mock-midterm set (~28 items, school style, tags
"taught / not taught", fill-in proofs as pick-the-reason), by 10 Dec.

## Limits to say out loud (hard rule 6)
The mock is our own question set: it shows a trend, not readiness for the school's paper. The app cannot check
handwritten proofs or real compass work; two printed proof sheets a week, marked by the father in the "10 minutes" talk,
cover that. The school's real paper style is unseen: ask the teacher for the scope sheet and last year's midterm.

## Old-topic sweep ("ย้อนคาถาเก่า"): decisions of 18 Nov (father approved)
Why: 5 a day (10 on holidays) gives a trend, not per-spell readiness (~13 items per spell by 6 Feb), and the optional-button
idea was rejected because the student does not press optional things (e.g. secret missions). So no opt-in.
- **Size is set by the day, not by a button.** App change (queue item, Opus): when she starts the sweep, sum the time she spent
  that day on the other missions (record start–end) and compare with the day's target. Gap > 10 min → 10 items; gap 5–10 → 8;
  else 5. Holiday base 10, up to 15. Min-day stays 0. Numbers are tunable (father said "ตามนี้").
- **Locked until the other daily missions are done** (lesson, vocab, probe, extra; use the existing `noVocabToday`-style guards
  so a mission with nothing to serve never blocks it). Shown as "ปลดล็อกหลังภารกิจอื่นเสร็จ". Check the sheet at src/app.html
  "ไม่มีข้อค้างให้ทบทวน" (offers startSweep) so it cannot bypass the lock. Prep-week behaviour must be written down in the same change.
- Never tell her it grew because of low time (hard rule 7, no guilt). The parent page shows base size, served size and the time gap.
- **Pick items for information:** prefer spells with the fewest answers or an unclear record; skip spells already right on
  several days; spells in the repeated-error loop are not re-measured.
- Expected ~7–8 items a day → ~450–550 served by 6 Feb across 26 spells (≈17–21 per spell). Still a trend (hard rule 6).
- **Bank refill (each blind-checked; warn the father about usage before every round):** now 82 items. Round 1 by 30 Nov: ~60
  new items (spells the exam asks most often first). Round 2 by 20 Dec: situation twins of the 82 originals (reuse only
  after ≥ 3 weeks) + ~30 new. Round 3 by 10 Jan: ~60 new. Round 4 by 31 Jan: 30–50 new, sized by what is left. Round 1 must
  precede the app change so the bank does not run dry in week one. After round 1 the father reads Settings > Usage and we resize.
- Per-spell old-knowledge coverage also rides on cp-2 / cp-3 and the full papers (2–3 items per old spell per checkpoint).
- 13 Dec: per-spell readiness summary from sweep data with the item count per spell shown; trend only.

## School math booklet read in full, 18 Nov (34 photos in the folder, not 37; booklet pp. 1–25 + 3 proof/construction chapters)
Booklet = "สถิติ 2 · ความเท่ากันทุกประการ · การให้เหตุผลทางเรขาคณิต (1)". Nothing contradicts the plan; what it adds:
- **Statistics (6 practice sheets + end-of-chapter):** dot plot, stem-and-leaf (incl. back-to-back for two groups), frequency table with
  tally, **class boundaries (ขอบล่าง–ขอบบน), class width, class midpoint**, histogram read/drawn, percent of the class, range, mean from
  a list and from a frequency table, **a missing value from a given mean (also mean = median)**, combining group means (6 boys + 4 girls →
  total → the girls' mean), mean of 5 semesters' GPA with credits shown, median (odd/even N, frequency table, with an unknown x),
  mode (none / more than one), "equal 5 classes" histogram of 45 scores. Bank check: the words ขอบบน/ขอบชั้น/class midpoint appear in
  no set and อันตรภาคชั้น in only 2 places → **math-stats-5 must carry class boundaries, width and midpoint** (retrofit item).
- **Congruence:** naming corresponding parts, proofs written as *given / to prove / steps with a reason in brackets* and "with the
  relation ด-ม-ด / ม-ด-ม / ด-ด-ด / ม-ม-ด / ฉาก-ด-ด"; end-of-chapter: square diagonal, kite, "are these two triangles congruent, and
  why?" (a trap pair that may NOT be congruent), overlapping triangles ART/PIC. The school writes the criterion names as relation names:
  our proof items must show the same layout (pick the reason from 3 for the bracket).
- **Geometric reasoning (1):** proofs with parallel lines (angle sums, three parallel lines), the **six basic constructions with the
  reasoning table** (copy a segment, bisect a segment, copy an angle, bisect an angle, perpendicular from an outside point, perpendicular
  at a point on the line), "analyse the problem" (given / to prove) for isosceles pairs, equal altitudes (CD = BE, AD = AE), and
  **parallelogram proofs** (diagonals bisect each other; midpoints of two sides make DFBE a parallelogram).
- Impact on the plan: (1) the construction-reasoning lesson (queue 5) must cover all six constructions, each with "why it works" as
  congruent triangles; (2) the mock-midterm (queue 8) uses this booklet's layout: ~8 proof-completion items, ~4 construction-reason items,
  ~8 statistics items, the rest congruence; (3) the retrofit of math-stats-5 adds class boundaries/midpoint/width and the
  "missing value from a mean" and "combine group means" items; (4) add one "not necessarily congruent" trap pair to the congruence sets.
- The photos contain the student's handwriting and name: never copied into the repo; nothing personal is stored.

## 19 Nov evening: built early, and the volume raised (father's decision)
The father saw the sweep unlocked and the days running short (lessons take her ~12 min, a full school day was ~20–25 min
against 45–60) and asked to raise daily volume now, not after cp-1. Built in `src/app.html` (rules from 20 Nov,
`DAY_RULES_FROM`): the lock, the time-gap size (school 5/8/10 vs 45 min; full holiday 10/12/15 vs 75 min; mid/light
holiday 5/8/10), and a **daily mistake review** of 6 items (holiday 8) from `reviewPool` when it has ≥ 3, not on Friday
repair days, exam weeks, checkpoint/paper or minimum days. Expected school day ≈ 30–35 min. Prep week: no sweep and no
daily review (slot 1 is the 10-question exam review). Still open: info-based picking (queue 22, after the midterm).
**Bank consequence:** at up to 10–15 a day the sweep needs ~60 new items a week, so refills become weekly (front-page
queue 1 = 1A by 22 Nov, 7 = 1B by 30 Nov, 10 = round 2 with situation twins by 7 Dec, 14 = round 3 by 20 Dec, then
weekly from 28 Dec). On 19 Nov about 35 unseen items were left over 25 spells. A day where the bank runs short serves
fewer items; the parent page shows "served" next to the planned size.
cp-1 (6 Dec, queue 9) now decides only whether to add a second lesson a day, using two weeks of the new mission.

## Midterm coverage check, 21 Nov (front-page queue 4, part 1 of 2)
Done from the notes of the full reads already made (school math booklet 18 Nov, the five science documents 12 Nov,
IPST ch.1–4) against every set item (`sub` or `qtags`) plus a keyword scan of question text. The chat could not open the
father's folders (folder access was refused in that chat), so no school file was re-read; part 2 = re-read the five
science documents (text PDFs, cheap) to confirm, once he adds the folder in the desktop app. Items per subtopic (lesson
sets / checkpoint / twins), 21 Nov before the fill: m22.3 8 · m22.4 9 · m22.5 11 · m22.6 14 · m22.7 20 · m22.8 11 · m22.9 4 ·
m22.11 14 · m16.1–4 6/8/8/6 · m15.1 1 · m15.2 17 · m15.3 10 · m15.4 12 · s4.1 13 · s4.2 25 · s4.3 9 · s4.4 17 · s4.5 3 · s4.6 24 ·
s4.7 2 · s4.8 4 · s4.9 0 (solid/gas items of sci-solution-7 are tagged s4.1) · s3.1 6 · s3.2 8 · s3.3 9 (+6 twins) · s3.4 6 ·
s3.5 7 · s3.6 10 · s3.7 4.
**Gaps found (school scope, 0–1 questions) and filled the same day, 12 items, blind-checked 12/12 main + 6/6 reasons:**
tally into a frequency table (st6p9), mode with two values / no mode (st6p10, her marked "mode = frequency" error is a
distractor), back-to-back stem-and-leaf (st6p11), what a range says (st6p12, `ask:meaning`) → math-stats-6 now 12 practice;
proof "diagonals of a parallelogram bisect each other" in the booklet's given / to prove / reason layout (gr1p10),
"midpoints of opposite sides make a parallelogram" (gr1p11), three parallel lines with a bent path (gr1p12) →
math-georeason-1 now 12; simple distillation needs a large boiling-point gap, ~30 °C as the school's rough rule (sp4p13),
why a crude-oil column separates (sp4p14, `ask:meaning`) → sci-separation-4 14; hexane extraction, why the solvent is easy
to remove (sp2p14) → sci-separation-2 14; brass as a solid solution (ss3p10) and the two solvent rules for gas/liquid
solutions (ss3p11) → sci-solution-3 11 (still under 12; the nightly run may extend it).
**Still thin but left on purpose:** s4.5 ppm (3) and s4.7 energy of dissolving (2) are not in the school's midterm documents as
recorded (they come from ID-Book 3122); m22.1/m22.2/m22.10 are not in the booklet; compass constructions (m14) wait for
queue 5. Not checkable from the notes: the exact drill types of the school's nine concentration problems and nothing else
(the "missing" science unit 2 does not exist: father checked 23 Nov).

## Midterm coverage check, 22 Nov (front-page queue 4, part 2 of 2)
Re-read the five science midterm documents from the father's folder (text of the three short ones; the 110-page
"หน่วย 1 สารละลาย ม.2" by contact sheets plus full-size pages 78–81; the two handwritten pages at its end were not
read or recorded). They match the 12 Nov notes. Findings:
- **sci-solution-6 (ppm, energy of dissolving, preparing) was NOT in `lessonQueue`**, so it would have been served only
  after the queue ran out (~end of Dec), yet the school document has ppm (a worked example with 0.05 mg in 100 g and a
  practice item) and preparation. Fixed: `sci-solution-6` now follows `sci-solution-5` in `lessonQueue`
  (everything after it moves one day later; spare days 9–11 Dec absorb it). Correction to part 1: ppm IS in the school's documents.
- Gaps filled in sci-solution-6 (now 14 practice items, blind-checked 6/6): ppm when the sample is not 1 kg (ss6p9),
  what "3 ppm" means (ss6p10, `ask:meaning`), solubility level by g per 100 g with the school's thresholds
  (>1 good · 0.1–1 slight · <0.1 insoluble) and scaling a 10 g sample to 100 g (ss6p11, ss6p12), organic vs inorganic
  solvent (ss6p13), supersaturated (ss6p14).
- Textbook error to avoid: the school's page lists น้ำมันเบนซิน as an inorganic solvent; petrol is organic. Do not write
  items on that example; tell the father if she asks.
- Already covered, no gap: solute/solvent rules and tables, alloys and gas mixtures, saturated/unsaturated, factors
  (temperature, pressure, particle size, stirring), %v/v, %w/w, %w/v with density, dilution, evaporation, solubility
  curves, separation methods and Rf. Daily-life uses (thinner, pesticide dilution) are only a few items; left on purpose.
- Still not checkable: the exact exam wording.
- **Science unit 2, closed 23 Nov 2026:** the father checked the school's documents and there is no unit 2 (the numbering
  skips it); nothing is missing from what we read, so no extra reading (front-page queue 24 removed).

## 24 Nov: midterm moved to Mon 14 – Thu 17 Dec (school schedule; final Tue 23 – Fri 26 Feb 2027)
`calendar.json` updated the same evening (`estimated:false`). With `examPrepDays` 7 the prep week now starts **Mon 7 Dec**,
so the old buffer (spare days 9–11 Dec, mock 12 Dec, prep 14–20 Dec) is gone.
**Lesson slots left** after math-congruence-1 (24 Nov): school Fridays 27 Nov and 4 Dec are repair days (no lesson),
Sun 6 Dec is cp-1, so with prep from 7 Dec only **9 slots**: 25, 26, 28, 29, 30 Nov, 1, 2, 3, 5 Dec.
**Lessons still queued for the midterm:** 11 written (sci-separation-4, math-congruence-2, sci-solution-3, math-stats-5,
sci-solution-4, math-stats-6, sci-separation-2, math-georeason-1, sci-solution-5, sci-solution-6, math-parallel-2) + the
construction lesson (not written) + meaning-sci-1, meaning-math-1, tool-ratio-table-1. Short by 3 (core) to 6 (all).
Options put to the father (front page ④ ฉ). **Father chose ก, 24 Nov 19:33 (built the same evening, see below).**
- **ก (recommended): prep week 5 days (`examPrepDays` 5 → prep Wed 9 – Sun 13 Dec)** → +2 slots (Mon 7 holiday, Tue 8) = 11:
  25 sep-4 · 26 cong-2 · 28 sol-3 · 29 stats-5 · 30 sol-4 · 1 stats-6 · 2 sep-2 · 3 georeason-1 · 5 sol-5 · 7 sol-6 ·
  8 construction (only if the school teaches it before the exam; otherwise math-parallel-2 takes the slot).
  math-parallel-2 (if not used), meaning-sci-1, meaning-math-1, tool-ratio-table-1 move after the midterm.
  cp-1 stays Sun 6 Dec; the mock moves to **Thu 10 Dec** (Constitution Day holiday), repair Fri 11 – Sun 13 Dec.
  Queue deadlines: construction lesson before 6 Dec; mock written before 8 Dec; mock read 10–11 Dec.
  Cost: lessons of 7–8 Dec get only 5–6 days before the exam and no ≥ 7-day check; no spare day (if she misses a day,
  drop in this order: math-parallel-2/construction, sci-solution-5).
- **ข: keep 7 prep days** (prep 7–13 Dec) → 9 slots: drop construction and math-parallel-2 (and one more if she misses a
  day); mock Thu 10 Dec inside the prep week. More review time, fewer topics taught by the app.
- **ค: a second lesson on Sat/Sun** (28–29 Nov, 5 Dec): fits everything, but it is the parked "second lesson a day" and
  goes against her 22–23 Nov feedback (too fast, too thin) and G2. Not recommended.
Nothing changes before Mon 7 Dec under any option (the first 9 lessons are the same), so the choice is needed only by ~1 Dec
(the construction lesson must be written before 6 Dec if kept). Unknown that decides construction: whether the school
reaches constructions / parallelogram proofs before 14 Dec (ask the teacher for the scope sheet).
Note: the verify.js December test failed twice at ~19:20 on "no 📖 อ่านคำอธิบาย after a wrong sweep answer" (also on the
unchanged 8a4b98a) and passed at ~19:45 with no related change: it looks time-dependent or flaky; check it in the next app chat.
**Built for ก (24 Nov evening):** `schoolExams[0].prepDays` 5 (app: `examAt` uses `x.prepDays||CAL.examPrepDays||7`, so the
final keeps 7); prep = Wed 9 – Sun 13 Dec. `lessonQueue` order unchanged (sol-6 then math-parallel-2 …); the construction
lesson chat (front-page queue 2) must insert its set id right before math-parallel-2 (verify.js fails on unknown ids, so no
placeholder). Mock: the queue-4 chat writes it before 8 Dec and adds it to `checkpoints` for Thu 10 Dec.

## 26 Nov: the school's midterm topic list (given by the father) checked against the plan
List: science = solutions (components, solubility, concentration, uses of solutions) + separation (evaporation to dryness,
crystallisation, chromatography, distillation, solvent extraction); math = statistics, congruence, geometric reasoning.
Result: same five exam spells as before (s4, s3, m22, m16, m15), so lesson order and dates do NOT change.
- **Thin: "uses of solutions".** No subtopic or lesson of its own (s4.9 has 2 items; dilution s4.6 has 25; ss6p13 organic/inorganic
  solvent). The 21 Nov note left daily-life uses out on purpose, but the school now names it as a heading. Proposed (waits for the
  father): ~6–8 own items (choose a solvent for a job, dilute a cleaner / pesticide / saline, read a label concentration) added to
  sci-solution-5 (5 Dec) or sci-solution-6 (7 Dec); ask the father for the section's page headings first (never copy text).
- **Not on his list but in our lessons:** ppm and energy of dissolving (sci-solution-6, 7 Dec; ppm is in the school's documents),
  filtering / sublimation / separating funnel / magnet (sci-separation-2, 2 Dec; she asked about the funnel on 25 Nov), quartiles
  (m22.10, not served). Keep; if a slot is lost, cut sci-solution-6 ppm/energy items before anything on his list.
- **Constructions / parallelogram proofs:** the list gives chapter titles only, so it does not settle whether they are tested.
  The teacher question (by 1 Dec) stays; math-parallel-2 is still the fallback for the 8 Dec slot.
- **Readiness of the remaining lessons (26 Nov):** level-1 items below the gate's 6 in math-stats-6 (3), sci-separation-2 (3),
  math-georeason-1 (2), sci-solution-5 (3), math-parallel-2 (2); they would run the old thin way unless topped up before
  1 / 2 / 3 / 5 / 8 Dec. Talk cards missing for sol-4 (30 Nov), stats-6, sep-2, georeason-1, sol-5, sol-6, parallel-2 and, backwards,
  dotplot-1, stats-1, stats-3, stats-4, sol-7: 12 cards in ~11 nights, so the nightly run should write forward cards first
  (a lesson served without one is the thin case), backward cards after.

## 26 Nov (later): father's answers and what changed
- **Constructions cut:** father expects compass constructions are not tested (he will say if that changes). No construction lesson, no
  construction-reason items in the mock. **Parallelogram proofs stay** (math-georeason-1: gr1p10, gr1p11); it still needs level-1 top-ups (2 now).
  8 Dec slot = math-parallel-2.
- **"Uses of solutions" added** from the school's own file (science `สารละลาย.pdf` pp. 10–11, "การใช้สารละลายในชีวิตประจำวัน": vinegar, rubbing
  alcohol, nail-polish remover, thinner, saline, cooking gas, cleaners, pesticide: solvent/solute, concentration on the label, dilute or use low
  concentration for hazards, choose the solvent for the job). New set `056-sci-solution-8` (7 warm 2 + 14 practice, 7 at level 1, + challenge, spoken
  card of 6 screens, table figure, tagged s4.9/s4.4/s4.6), blind-checked 17/17 and the card fact-checked. It takes the **7 Dec** slot;
  **sci-solution-6 moved to after math-parallel-2 (post-midterm)**. Trade-off: ppm is in the school's documents but not on the father's topic list.
  Left out on purpose: the school slide's "15% w/v saline as a laxative" (unsafe to drink; not taught) and its 70:30 propane:butane (the item says
  "ตัวเลขสมมติ", real LPG ratios vary).
- The school's science files are text PDFs except the 48 MB unit (scan); `สารละลาย.pdf` is the teacher's slide deck.

## 26 Nov (later): sci-solution-6 back before the midterm
Re-read the teacher's 52-slide unit-1 deck (หน่วยที่1 สารละลาย) as images. It has: ppm as one "Know it" slide (tap water chlorine <= 0.2 ppm, 1 L has <= 0.2 mg) with no ppm exercises; concentration only as % w/w, % w/v-style and % v/v with 9 exercises; saturation and solubility curves; uses in daily life (saline, thinner, pesticide, hydroponics). Energy of dissolving was not in it (the larger 48 MB deck "หน่วย 1 สารละลาย ม.2" was not read).
Father's decision: teach sci-solution-6 whole before the midterm and shorten prep. Queue order unchanged (math-parallel-2 8 Dec, sci-solution-6 9 Dec); midterm `prepDays` 5 -> 4 (prep Thu 10 - Sun 13 Dec; mock still Thu 10 Dec). Nightly: sci-solution-6 needs level-1 top-up (check count) and a talk card; ppm items must match the school's depth (what it means, conversion from mg per kg or L), energy-of-dissolving items stay light.

## 26 Nov: checkpoint 1 = paper midterm mock, Mon 7 Dec (design agreed in chat; father confirms the final numbers)
Father: printer at home; exam ratio of MC to written unknown; ignore the school's paper layout, focus on content; he types the MC
answers into the chat and sends photos of the written pages; I analyse her working (photos never enter the repo, rule 1).
**Scope:** taught by Sun 6 Dec only (stats 1–6, congruence 1–2, parallel-1, georeason-1, solutions 1–5, 7, 8, separation 1–4).
math-parallel-2 (8 Dec) and sci-solution-6 (9 Dec) go to the 10 Dec repair check. Every item tagged with days since taught.
**Ladder (4 levels; level is in the key, never on her paper):** L1 one idea, school floor (define, read, one step) · L2 school
standard (2 steps, table/graph) · L3 IPST-exercise level (conditions, combine ideas, converse, real situations; own questions in
that style, never copied) · L4 hardest IPST style. Purpose: a ceiling per topic (where she stops), not one total score.
**Per subject, 60 min (father 26 Nov: L3–L4 only ~25–30%, not 40%, to protect confidence a week before the exam):**
20 items = L1 6 (30%) · L2 9 (45%) · L3 4 (20%) · L4 1 (5%); may add one L3 MC (→ 30%) if a topic has no L3 item.
Part A 16 MC (~25–30 min) = L1 6 · L2 7 · L3 3, in topic blocks, each block L1 → L3. Part B 4 written (~25–30 min), one per page
= L2 2 (school-standard show-your-work) · L3 1 · L4 1 (last, marked "บอส").
Science A: solutions 8 (L1 3 / L2 4 / L3 1), separation 8 (3 / 3 / 2). B: L2 concentration + dilution with steps · L2 solubility
curve, mass that crystallises · L3 plan a separation with reasons in order · L4 data item (Rf / distillation).
Math A: stats 6 (2 / 3 / 1), congruence 4 (2 / 1 / 1), parallel + reasoning 6 (2 / 3 / 1). B: L2 missing / combined mean with
working · L2 angles with parallel lines with reasons · L3 congruence proof (given / to prove / reasons) · L4 a data set meeting
conditions or a parallelogram proof. Trade-off: one L3 MC per topic, so the IPST-depth ceiling is read more coarsely.
Reuse cp-1's 13 midterm items where they fit; the rest new; blind check all.
Solutions depth reference: IPST ม.2 เล่ม 1 unit 2 สารละลาย, **DONE 27 Nov (queue 2ก)**: the father photographed only the end-of-chapter
and end-of-unit exercises (6 pages, enough); notes and what they mean for 2ข in content/school-plan.md "IPST วิทย์ ม.2 เล่ม 1, unit 2".
**Paper:** cover (start/end time boxes, rules: any order, cross out with one line, never erase, write working beside MC too);
MC items with fixed printed order ก–ง (shuffled once at build, key kept in a separate teacher file); one answer grid page per
subject: item · ก ข ค ง · มั่นใจ / ไม่แน่ใจ / เดา, "–" = not done; written pages with a large code (ว-W1 … ค-W4) in the header,
a blank work area and a feeling line (เข้าใจ / ไม่แน่ใจ / ไม่รู้จะเริ่มยังไง); last page: 2 lines in her words (hardest item and
why; which topic she feels ready for). Tell her before: the last items of each topic are "บอส" above the school level.
**Return (no app build needed):** father types one line per subject, e.g. `ว 1ก 2ข? 3ค! 4- …` (? unsure, ! guess, - not done),
plus the finish time of Part A; photos: every written page + MC pages where she wrote working, one upright photo per page.
The analysis chat scores, writes per-item results to the parent db (`parentlog`, kind `mock`), classifies written errors
(concept / method right but slip / could not start / misread / right answer, reasoning gap), gives a green / yellow / red
map per subtopic with its ceiling level, then plans 8–9 Dec repair and writes the 10 Dec check.
**Suggested day:** science ~09:00, math after lunch (≥ 1 h break), no other missions except vocabulary.
Reading (hard rule 6): our own items = a trend. L3 reached on a topic = the app took her to IPST depth there; L1–L2 only =
school floor reached, depth not yet. Entrance-exam meaning is read only in the late-December decision.

**Queue split, 26 Nov (father agreed): front-page queue 2 = 2ก + 2ข.** 2ก (Sat 28 – Mon 30 Nov, Opus, computer needed): read the IPST ม.2 เล่ม 1
solutions chapter, notes to content/school-plan.md; no dependence on her data. 2ข (Tue 1 Dec after queue 1, latest Wed 2 Dec morning; Opus, no
computer): write the two paper sets, blind check, printable files + separate key pages, calendar.json dates; father imports her file first.
**Blueprint comes from the school scope + the ladder above, NOT from her weak spots** (the mock measures: a tilted paper biases the green/yellow/red map,
lowers confidence a week before the exam and spoils the 7 → 10 Dec comparison; weak spots are served by the 10 Dec repair check). Her data is used for
only three things: (1) never reuse an item she has already answered (check the parent db / bank "seen" list, and re-check against lesson items the nightly
run adds after 1 Dec); (2) L2–L3 distractors and situations built from her real misconceptions; (3) lessons of 3–6 Dec have no data, write from the lesson sets.

## 29 Nov: science 14 Dec 50 min, math 17 Dec 70 min (father got the school's per-subject schedule)
Facts: science exam Mon 14 Dec, 50 min; math exam Thu 17 Dec, 70 min. Other subjects' days (15–16 Dec) not known yet.
What it changes:
1. **Checkpoint 1 (paper mock, Mon 7 Dec) uses the real lengths, science first** (queue 2ข writes it): science **50 min** (was 60),
   math **70 min** (was 60). Default sizes at ~3 min an item, same ladder shares (L3–L4 ~25–30%): science ~16 items =
   Part A 13 MC (L1 4 · L2 6 · L3 3) + Part B 3 written (L2 1 · L3 1 · L4 1); math ~23 items = Part A 18 MC (L1 6 · L2 8 · L3 4)
   + Part B 5 written (L2 2 · L3 2 · L4 1). Real MC/written split still unknown: if the father learns it before 1 Dec, follow it.
2. **The app's exam mode is one block today** (`schoolExams` midterm 14–17 Dec, `prepDays` 4): 10–13 Dec review mixes all midterm
   spells; 14–17 Dec = "during" = vocabulary only. So **15–16 Dec (the two days before math) would have no math review**. Proposed
   (front page ④ ฉ, father decides; an app change, so not built yet): split the midterm into a science exam (14 Dec, spells s4 s3)
   and a math exam (17 Dec, spells m22 m16 m15): 10–12 Dec review both, science-weighted; Sun 13 Dec science only; 14 Dec evening
   nothing required; 15–16 Dec math review ~20 min (light, other exams those days); 17 Dec nothing. Small app change in
   `examAt`/`startExamReview` + calendar.json; needs to be live before 10 Dec.
3. Optional swap: sci-solution-6 (9 Dec) ↔ math-parallel-2 (8 Dec), so the last new science lesson is 6 days before its exam
   instead of 5, math still 9 days before. Both stay in the 10 Dec repair check. Father decides (④ ฉ).
**Father's decision 29 Nov 14:10:** option (1) split review by subject (app change in front-page queue 1, live before 10 Dec) and
the swap: sci-solution-6 Tue 8 Dec, math-parallel-2 Wed 9 Dec (done in `calendar.json` the same chat). The school gives no
MC/written split: use the default sizes in point 1. The 10 Dec repair check still covers both lessons.

## 2 Dec: checkpoint 1 paper WRITTEN (front-page queue 1, was "2ข")
Files: `content/paper/cp1.json` (source: items, correct option first, `optErr`, level, subtopics, lessons + dates taught, written answers and
marking guide) and `tools/paper.py` (builds the student papers and the father's key as HTML, `--pdf` prints A4; the printed option order is
shuffled once with a fixed seed and the answer letters spread over ก ข ค ง, so re-running gives the same paper). PDFs are sent to the father,
never committed. Figure generator kept outside the repo (approach: compute points, assert the stated angles); every figure was rendered and looked at.
- **Science 50 min:** Part A 13 MC = solutions 7 (s4.1, s4.8, s4.4, s4.2 ×2, s4.6, s4.9) + separation 6 (s3.7, s3.5 funnel, s3.1, s3.2 condenser,
  s3.4 extraction, s3.3 Rf with unequal solvent fronts); levels L1 4 · L2 6 · L3 3. Part B: W1 L2 dilute a 25% w/v cleaner to 2% (10 g, 40 cm³,
  460 cm³) · W2 L3 separate sand + salt + naphthalene with reasons in order · W3 L4 boss: two-solute solubility table, crystals on cooling,
  evaporate-to-dryness vs crystallise, how much water may be evaporated before the second solute crystallises.
- **Math 70 min:** Part A 18 MC = statistics 7 (median, dot-plot mode, stem-and-leaf, class boundaries, mean from a frequency table, median class
  from a histogram, comparing spread) + congruence 5 (corresponding parts, ด.ม.ด., the SSA trap, isosceles bisector, kite by ด.ด.ด.) + parallel
  lines and reasoning 6 (alternate angles, converse, co-interior with algebra, zigzag reversed, converse test for parallel, counterexample);
  levels L1 6 · L2 8 · L3 4. Part B: W1 L2 missing value + combined mean · W2 L2 angles of a triangle between parallels with reasons ·
  W3 L3 proof BE = CD (overlapping triangles, ด.ม.ด.) · W4 L3 parallelogram proof AE = CF · W5 L4 boss: 5 scores with mean 6, median 7,
  single mode 8 (3 sets; range 5 → 3, 4, 7, 8, 8).
- Reused from the parked cp-1 (she has never seen them): cp1-03, cp1-05, cp1-14 (the last two turned into MC). All other items new; contexts
  checked against the bank for repeats (item ว10 moved from copper sulphate to alum because sep-1 has a copper-sulphate crystal item).
- Items on lessons of 3–6 Dec (sep-2, georeason-1, sol-5, sol-8) are written from the lesson sets; if she misses one of those days, the key's
  "สอนใน" line shows which items were not yet taught: score them apart ("not taught yet" vs "taught but wrong").
- **Blind check:** a separate agent solved all 39 items from the printed papers without the key: 31/31 MC and 8/8 written agree. Fixed after
  it: zigzag figure (P too close to m, labels overlapping), z label in W2, bottles renamed 1/2/3 in ว6 (they clashed with option letters),
  a nonsense distractor in ค10, three options that gave the answer away by length, histogram margin in ค6, and key notes (cold surface for
  sublimation not required; second congruence route accepted in W4; P starts crystallising during evaporation in ว-W3). Two items lean slightly
  above the ม.2 core (ว-W2 sublimation, ค18 isosceles-trapezoid diagonals): the key says not to read a single miss there as weakness.
- Day plan unchanged: Mon 7 Dec science ~09:00 (50 min), math after lunch (70 min), ≥ 1 h break, only vocabulary in the app that day.
  Return format and the analysis plan: section "26 Nov: checkpoint 1 = paper midterm mock" above (front-page queue 2 reads it).

## 6 Dec: teacher's science summary compared with the plan
Scope confirmed (separation + solutions, same headings). Gaps and fixes in CLAUDE.md "Teacher's science midterm summary checked";
new items are `057-sweep-mid-sci` + ss6p15–17, served first in the science review 10–13 Dec (`boost`). The teacher's written-part
style = name the separation method for an everyday mixture (and, in our items, say why): her weak point on 3 Dec (knew names,
could not tie a method to the property it uses) and the carried separation-4 level-3 items (0/10).
