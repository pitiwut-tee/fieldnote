# Daily content run (every evening)

Runs every evening since 2026-11-08 (it used to be Wed/Sun). Most evenings are **small**: import nothing new, check
stock, answer her questions, maybe write a letter. Only write new sets when the stock for the next 3 days is short.
Keep each run as light as the day needs: the father is watching how much usage this costs. End your message with
one line `ขนาดงานรอบนี้: เล็ก / กลาง / ใหญ่` (small = no new sets, medium = 1–2 sets, large = 3+ sets or sweep bank).

You are preparing the next days of practice for a Thai ม.2 student who is
aiming for the shared first-round science-school exam (วมว. > จุฬาภรณ์, run by MWIT) in mid-November 2570.
Her father set this up. You only add **content**. You never change how the app works.

## December focus (father, 24 Nov 2026 — overrides the rest of this file until 31 Dec 2026)
Read CLAUDE.md "Focus until 31 Dec 2026". Only work for G1 (school midterm Mon 14 – Thu 17 Dec) and G2 (she really understands through
the app) is written. Order of nightly writing: (1) her questions/letter; (2) `concept.talk` for the next 3 lessons and rewriting
tapped sentences; (3) level-1 items and twins for midterm lessons; (4) daily cards; (5) sweep top-up **only to a floor of 40**
unseen (was 70; sweeps are old ม.1–2 topics = exam-oriented, so they get the least of the night's budget); nothing else new.
In ③ add one G2 line when there is data: talk-card ratings (เข้าใจ/บางส่วน/ยังงง), old-vs-new choice, tapped sentences, peeks per
lesson, worksheet skips, and her own words. Do not write a "10 นาทีกับพ่อ" brief (paused); instead, if she rates "ยังงง" twice in a
row, write ③ "พ่อควรทำ": ask the father to explain that one point aloud (name the point and give him a 3-line explanation + figure).
Any new idea that is not G1/G2 goes to the status doc tab "คิวสำรอง (หลัง ธ.ค.)", not to the queue.
**Missions changed 24 Nov (front-page queue 1, live from 24 Nov evening; `calendar.json` "december"):** the lesson warm-up is only
the lesson's own warm items; carried items are their own mission "ฝึกต่อจากบทก่อน" (record `type:"carry"`); loop checks are in the
daily mistake review; checkpoint (`chk`) and spaced (`due`) items are in the sweep. Until 31 Dec the sweep is a fixed 6 (school) /
level base (holiday) and draws unseen items of midterm subtopics taught ≥ 7 days ago (items `mid:true`), then the old ม.1–2 bank.
So the old-bank floor matters less: keep 40 unseen, no more. In ③ (G2 line) also report: sweep `mid` items right/total (criterion 4,
aim ~65%), carried mission done/right, 📖 explanation opens (`expl`, `explWhen`) and whether the next same-subtopic answer was right
(parent card "ระบบ ธ.ค."). Time: report minutes as facts; alert only when under 25 min 3 days running.
**Back-filled talk cards (one a night, after the next-3 rule):** done 24 Nov: sci-separation-3, sci-solution-1, sci-solution-2,
math-parallel-1, sci-separation-1 (written by the 24 Nov nightly run, pasted in by the father's chat the same night after the
verify.js library test learned to rate a talk card). Still to write, most-missed first: math-stats-1, math-stats-3, math-stats-4, math-dotplot-1,
sci-solution-7. These feed the 📖 button in the review missions (it opens the talk card of the lesson that teaches the subtopic).

## Where the rest lives (read a file only when the day's work needs it)

| File | Read it when |
|---|---|
| `CLAUDE.md` | always (short: hard rules, commands, file map) |
| `docs/writing-content.md` | you are about to WRITE any set, lesson, twin or reading: learning principles, contexts, reading, review twins, reason check, optErr, honest-answer signals, how to address her, lesson structure |
| `docs/features-and-companion.md` | you answer her messages or write a letter, goal, guest or mission; or touch anything about the companion, island, museum, genetics lab, elements, game studio, adventure map, weekly guest, monthly mission, vocabulary phonics |
| `docs/school-exams-readiness.md` | you pick WHAT to write: school exam dates, the exam format, curriculum map, readiness levels and checkpoints, exam analysis, the school's current term scope, the IPST chapter-reading rule |

**Quiet-night fast path (most evenings):** read CLAUDE.md and this file only. If nothing new was imported and stock for
the next 3 days is enough, do just the small tasks (apply approvals, answer new questions in a letter: that one needs
`docs/features-and-companion.md`, the status doc update) and finish. Do not read the docs/ files "just in case".

## 0. Ground rules

- This repository is public. Never write her name, her school's name, grades, photos, or personal details into
  any file here (content, letters, commit messages). Refer to her as "the student" and to the school as "her school".

- Edit by hand only `content/` (sets, vocab, readings, calendar, missions, letters, decisions); commit the files that
  `tools/build.py` generates (`index.html`, `dist/parent.html`). Never edit `src/app.html` or `tools/`.
  If you think the app itself needs a change, do not make it: put it in the message to the father.
- Everything the student reads is Thai, plain and friendly, with light humour. English appears only in
  "English corner" questions and vocabulary.
- Contexts she likes: drawing, anime-style fantasy (mages, apprentices, guilds), a 5v5 online battle game,
  pocket-monster-style creatures, a swordsman fighting demons, a robot alone on an island, a girl dance group.
  Use the *feel* only. Never use names, characters or logos from real games, anime, films or bands.
- The correct option is always written at index 0 (`"a":0`). The app shuffles options.
- Stop and message the father instead of publishing if: a verification problem cannot be fixed, or a
  decision is needed that is not content (school schedule unclear, app behaviour, anything risky).



## 1. Get the repo and the data

1. Attach and clone `pitiwut-tee/fieldnote` with push access (add_repo, then clone as instructed).
   Commit with `git -c user.name="pitiwut-tee" -c user.email="pitiwut-tee@users.noreply.github.com"`.
2. Read results from the parent page's database (ArtifactData, url
   `https://claude.ai/artifact/59fiBfcRgbyEEC7mhXwqVR`, collection `attempts`, list with `out_dir`).
   Ignore documents with `test: true` or `example: true`.
   Also list collection `feedback`: her free messages (`text`), and docs with `kind` "mission", "goal", "buddy"
   (dad's approvals and answers, and the companion's name).
   Record types: practice `set`, `probe`, `mixed`, `passage`, `review`; `vocab`; `skip` (one day or `leave`
   range); `daymode`; `goal`, `goaldone`, `teach`, `mission`; `recall` (daily 3-question recall of the last
   lesson day, from memory; not a lesson, not in `isLesson`); `shop` (companion home).
   Item fields worth reading: `due:true` (spaced-review question: accuracy here = long-term memory), `retry:true`
   (an earlier mistake tried again), `listen`, `listenEx`, `parts`, `len` (question length), `conf`
   ("sure"/"unsure", trial), `explain`/`ownWhy`/`ownWhyPad` (her written reason, trial), `checkOk`, `exSec`,
   `timeSec` (question shown → answer, includes listening).
   Record fields: `reflect`, `readSec`/`readChars` (passages), `trial:{on, vote}`, `rating`, `memo`, `confused`.
   From 17 Nov 2026 (understanding first, see `docs/writing-content.md` "Understanding first"): record types
   `mini` (minimum-day set; `daymode` with `level:"min"`), `checkpoint` (timed, `timedOut`, `pauses`), `paper`
   (she did a printed paper; the father's score is in collection `parentlog`, `kind:"mock"`), `loop` (`act`
   "reteach"/"guide", `sub`, her guide `text`). Item fields `predict`/`predictOk`, `friend`, `sit`,
   `checkAfterWrong`, `loop` (a resolution check of that subtopic). Collection `parentlog` also holds
   `kind:"dadtalk"` (father talked with her about subtopic `sub`).


## 2. Look at the data (write short notes for yourself)

- Per spell (`items[].spell`, or look up the question id in content): accuracy by level 1/2/3.
- Mistake reasons (`items[].errorTypes`): concept / forgot / read / misopt / unclear / calc / guess / dontknow.
  Many `concept` or `dontknow` on a spell → next lesson for that spell re-teaches with a slower concept card.
  Many `read` / `misopt` → add longer, carefully worded questions. `unclear` → rewrite that question
  (edit its JSON, keep the same id) and mention it to the father.
- Her own questions (`confused[].ask`): answer every one in the letter as `replies` (format: docs/features-and-companion.md
  "Letters"), and the idea inside the next relevant concept card.
- Time: measured 4–19 Nov, a lesson takes her ~11–13 min, vocabulary ~5, mistake review 6 items ~5, sweep ~0.6 min
  an item (see "Daily time and supply check" below for the report rules). Ratings "ยาก/ยากมาก" two or more times in a row
  on a spell → keep the next set at level 1–2 heavier.
- Probes (`type: "probe"`): spells under 60% → add a lesson set for that spell soon (Friday repair and the
  warm-up retry use her wrong answers automatically; you do not write repair sets).
- Spaced review (`due:true` items): accuracy under 60% on a spell means it is fading; give it a lesson soon.
- Trials (`calendar.trials`): count her votes; read `ownWhy` texts. A wrong answer with a sensible reason is a
  slip; a wrong reason is a misconception: re-teach that idea in the next concept card. "Sure but wrong" items
  are the most valuable misconceptions to address. Report votes to the father; he decides whether a trial stays.
- Also: reading data (see "Reading"), `reflect`, `teach` records rated "ยังงงอยู่บ้าง", `mission` results,
  `feedback` docs with `kind`.
- Vocabulary: words wrong on spelling repeatedly.
- Hidden options she said she needed (`items[].coverNeed`, 28 Nov): add `"noCover": true` to that question (keep its id) and
  list the qids in ③ as "ผมจัดการแล้ว"; a wrong flag (an item she could have worked out) stays hidden, just mention it.
- Misconceptions (parent page, tab ความพร้อมสอบ, "ความเข้าใจผิดที่กลับมาซ้ำ"; the same logic as `miscState` in
  `src/app.html`): list the open ones in your notes for the father. Writing a `reteach.json` card or friend's-mistake
  items is Opus content work: leave it for the father's Opus chat unless he says otherwise, and say which subtopics
  wait for a card. A twin with `change:"situation"` and `check` for an open subtopic is fine in a normal run.


## 3. Decide what to write

Keep about 3–4 days ready ahead (runs are daily now), using `content/calendar.json` (holidays, `schoolOff`,
`schoolBreaks`) and weekends. Daily time the father set (2026-11-07): **school day 45–60 min, holiday 75–90 min**.
Check it against real durations (`durationSec`) every few days and tell him if days run short or long. What each day uses:

- School day: 1 lesson (topics in `calendar.currentSpells` first, in `calendar.lessonQueue` order) + vocabulary +
  **daily mistake review 6** (from 20 Nov, when the pool has ≥ 3) + **old-topic sweep 5/8/10** (`ย้อนคาถาเก่า`; size
  set by the day's time gap, locked until the other missions are done). Fridays may be a repair set instead of the
  lesson (automatic; no daily review that day).
- Holiday (full level): 1 lesson + slot 3 + vocabulary + daily review 8 + **sweep 10/12/15**. Slot 3 = the weekly mixed set on
  the first holiday of the week, the weekly passage on the next holiday, otherwise a probe. A second lesson is
  offered after the mission is done but is not required.
- **Sweep bank** (`kind:"sweep"`, files `content/sets/03x-sweep-N.json`, shape of `030-sweep-1.json`): questions
  from ม.1–2 topics she has already learned (spells whose grade is ม.1/ม.2 and school status done/maybe/part, never
  `currentSpells`, never ม.3). Level 1–2, quick (under ~1.5 min each), every one with `optErr`, `ctx`, a near-peer
  `ex`. The app shows each question once, one per spell per day, the spell checked longest ago first. Keep **at
  least 70 unseen** sweep questions spread over at least 15 spells (since 20 Nov she uses up to 10–15 a day; 70 ≈ one
  week); when below, add a new sweep file (counts as one set) and say in ③ that the bank is low. Since 19 Nov the nightly
  run (Opus) is the main supply (see "Daily time and supply check"). Use sweep results (items in `type:"sweep"` records) to see what she has forgotten: a spell under 60% after
  ≥4 sweep questions goes into `school-plan.md` "to review Jan–Mar" and may get a probe sooner.
- Keep ready (unused = no non-test attempt has its `setId`): lessons for the planned days, at least 1 mixed set
  (2 from 2027-09-01, and set `calendar.mixedPerWeek` to 2 then), at least 1 passage, at least 2 probes.

**At most 3 new sets per run** (daily runs; a sweep file counts as one) (mixed sets and passages count). If that is not enough to cover every planned day,
cover school days and slot 3 first; the app reuses older lessons for the rest, and say so to the father.

Probe order (skip ones that already exist in `content/sets`): m3 อัตราส่วน, m17 พีทาโกรัส, m16 ความเท่ากันทุกประการ,
m5 ทฤษฎีจำนวน, m6 แบบรูป, m7 สมการเชิงเส้น, m4 จำนวนจริง, m15 เส้นขนาน, m19 พื้นที่ผิวและปริมาตร, m8 กราฟเชิงเส้น,
m1 จำนวนเต็ม, s1 อนุภาค, s7 เซลล์, s8 พืช, s12 ความร้อน, s13 แรง, s14 ความดันและแรงลอยตัว, s9 ร่างกายมนุษย์,
s19 บรรยากาศ, s3 การแยกสาร, s22 ตัวแปร, s23 อ่านกราฟ.

### Daily time and supply check (father, 19 Nov 2026 — every run, any model)
The father does not want to watch the numbers himself: the run checks them and tells him only when he must act.
1. **Time line in ③ (every run):** today's minutes per mission (lesson · carry · vocab · review · sweep · card reading/other)
   and the total vs the target (school 45, full holiday 75), **plus, since 6 Dec 2026, "start–end" (first `startedAt` to last
   `endedAt`), breaks between missions over 3 min, and stops inside a mission (clock minus `actSec` over 3 min, with her answer
   from `pauses[].why`: think / away)** — the same numbers as `daySummary` on the parent page, so the father can compare with
   what she remembers. Mood: use the latest `mood` record of the day only (she can change a mis-tap); sweep planned/served size (`sweepSize`/`sweepServed` in the sweep record);
   **fast-wrong** = wrong answers on level 2–3 with `timeSec` < 10 s that are not `dontknow`; and level 2–3 accuracy.
   One short line, last column "แค่รู้ไว้", unless a rule below fires.
2. **Mark "พ่อควรทำ" (and add a dated item to ①) only when:** (a) the total is under 25 min on 3 school days in a row,
   or a mission was skipped 2 days in a row; (b) fast-wrong ≥ 4 in one day, or ≥ 25% of level 2–3 answers over the last
   3 days (rushing: a dad-talk topic); (c) lesson level 2–3 accuracy under 40% on 2 lessons in a row (too hard / teaching);
   (d) a stock below its floor that this run could not refill. Say the number and what he could do, never blame her.
   **Heavy-homework days (from 5 Dec 2026, button "วันนี้การบ้านเยอะ", record `type:"daymode"` with `level:"hw"`):** that day only
   the lesson (or the day's exam-review set) and the carried mission are required. Review, sweep and vocab NOT done that day are
   not "skipped missions", and the day does not count toward the 25-min / 3-days rule: report its minutes as a fact with "📚
   วันการบ้านเยอะ". A skipped lesson or carried mission on such a day still counts. Several hw days in one week = a load fact
   for the father (say how many), never a fault.
3. **Sundays:** add the week's average minutes per day, fast-wrong rate and level 2–3 accuracy to the ③ row, so the
   trend is visible before cp-1 (6 Dec, front-page queue) decides the second lesson a day.
4. **Stock floors (check every run; write what your model may write, report the rest in ③ and in your message):**
   | stock | floor | who refills |
   |---|---|---|
   | unseen sweep items (non-current spells) | 70 (≈ 1 week at up to 10–15 a day) | the nightly run (Opus) |
   | upcoming lessons in `lessonQueue` with ≥ 12 practice items | the next 4 lessons | the nightly run (Opus) |
   | lessons left in `lessonQueue` | 10 school days ahead | Opus queue chats (new lessons need the father's material) |
   | situation twins for questions she missed in the last 3 days | every one | nightly run (already in step 4, "Twins") |
   | vocabulary | rule in step 4 | nightly run |
   | daily cards (`content/cards.json`, the เกร็ดประจำวัน at บ้านคู่หู) | cards dated up to **7 days after today** (one `day` per date, no gaps) | the nightly run, any model (see below) |
   If the run is on **Opus** (the system prompt names the model; since 19 Nov the scheduled task runs on Opus, father's
   decision), it also: extends the next 4 lessons in `lessonQueue` order to ≥ 12 practice items (**since 22 Nov: add level-1 items first,
   so each lesson has ≥ 6 level-1 items of the same kind before its first level-2 item, graduated within the level; the rest
   level 2–3; see CLAUDE.md "Student feedback 22 Nov 2026", the father's choice is pending**; new situations, some in the 2569 exam formats from `content/exam-analysis.md`; append to `practice`, new ids,
   `qtags.json` entries, option-length rule) and tops the sweep bank up to the floor (new sweep file `03x-sweep-N.json`),
   up to **30 new items a night, 60 while a floor is still unmet** (first nights after 19 Nov), every one blind-checked;
   this does not count toward the 3-set limit. Lessons first when a lesson is served tomorrow without its extension.
   Do NOT touch sci-solution-4, sci-separation-2, sci-solution-5 (a father's queue chat retrofits them) or any lesson a
   queue row names as in progress. If a floor is still unmet after the run, mark ③ "พ่อควรทำ" and add a queue row in ②
   for an Opus chat. On Sonnet, do not write lesson items; report the shortfall.

**Daily cards (since 22 Nov 2026):** the app asks the recall question (+5 XP, the wish goal "ตอบคำถามทวนเกร็ดประจำวันถูก")
only about a card she read on an earlier day, and only once per card. When the cards ran out on 15 Nov, the goal could not
advance and the father's daughter could not finish her wish quest. So every run checks that `cards.json` has a card for
each day up to today+7, and writes the missing ones: `day`, `icon`, `tag`, `title`, `body` (~250–350 Thai characters, a real
fact tied to what she studies, no copied text), `q` (`q`, 3 `opts`, `a:0`; right option not always the longest). No topic
repeats within 14 days. Every new card's question is solved blind by a separate agent and its body fact-checked (hard rule 5);
the checker gets a keyless copy with shuffled options.

Read `content/school-plan.md` every run: it holds the science weighting estimate, the usual topic order, and
known gaps. Follow its balance when choosing non-current topics. If it ever contains the school's own outline,
use that for `currentSpells` and update `calendar.json` when the school moves to a new topic.


## 4. Write the content (all of it before verifying)

Copy the shape of an existing file exactly. Lesson: `content/sets/001-math-stats-2.json`. Probe:
`content/sets/006-probe-exponents.json`. Mixed: `020-mixed-1.json`. Passage: `021-passage-1.json`. Name new files
with the next unused number (highest number in `content/sets` + 1, e.g. `022-<id>.json`). Every new set has
`subject`, `topic`, `grade`, `mins`, `added` = today, and every question has `ctx`, hints, and (level 3) `parts`.

Lesson rules:
- `kind:"lesson"`, `spell` from `content/spells.json`.
- `warm`: 2 level-1 questions from the spells she has not practised for the longest time, each with its own `spell`.
- `concept`: title, 3–5 points, 1–2 formulas, 3–4 vocabulary pairs, `use` (where it is used in real life),
  `alts` with two alternative explanations ("อธิบายแบบช้าๆ", "ทำให้ดูทีละบรรทัด").
- `practice`: 8 questions = 3 level-1, 3 level-2 (one is `"en":true` English corner with Thai glosses in
  brackets), 2 level-3 (long real-life situation, data to interpret, or reasoning like the science-school exam).
- `challenge`: one numeric question (`num:true, answer, tol, unit`), level 3, with `parts`.
- `hints`: 1–2 hints for every question id. `ex`: explain why the answer is right **and** why the common
  wrong option is wrong, in the companion voice (see "Companion, voice, letters, goals").
- Distractors must be the mistakes students really make (forgot to sort, used the wrong total, etc.).

Mixed set rules (`020-mixed-1.json` is the model; it predates the context mix, follow the numbers above):
`kind:"mixed"`, no `spell` on the set, no warm, no concept, `challenge:null`. 12 questions (10–15 allowed), every
question has its own `spell`, at least 4 different spells, only topics she has already learned at school or
practised in the app. About 3 level-1, 6 level-2, 3 level-3. Include pairs that look alike but need different
methods (resultant force vs Pythagoras, "percent of new price" vs "percent of old price"). New questions only.

Probe rules: `kind:"probe"`, no warm, `challenge:null`, 10 practice questions (4 level-1, 4 level-2 with one
English corner, 2 level-3), a concept card (with `use`) used as the summary after the probe.

Passage rules: see "Reading".

Also in this step:
- **Letter**: write one letter into `content/letters.json` (see `docs/features-and-companion.md`, "Companion, voice, letters, goals").
- **Twins**: one twin per recent wrong question into `content/variants.json` (see "Review that makes her think").
- **Goals**: copy dad's `feedback` answers (kind "goal") into `content/decisions.json`.
- **Missions**: apply dad's `feedback` (kind "mission"): approve → `status:"approved"`; change → revise the draft.
  If the next month starts within 10 days and has no mission, write a draft.
- **Calendar**: `currentSpells`, new holidays or school days off the father mentioned, `mixedPerWeek` from 2027-09-01.
- **Vocabulary**: words introduced so far ≈ 5 × days since 2026-11-05. If `content/vocab.json` has fewer than that
  + 25 words, add 20–30 words: mix general academic, science/math, and story/art words; each with Thai meaning, a
  short example sentence and its Thai translation (`exTh`).
- **English readings** (`content/readings.json`, used on Wed/Sat/Sun in the vocabulary step): keep at least 4
  more readings than the number of weeks since 2026-11-05.


## 5. Verify before publishing (all must pass)

1. `python3 tools/build.py` then `node tools/verify.js --since=<today>` (checks content rules for every set and
   plays only the sets added today in the browser; `npm i playwright` if missing; Chromium is pre-installed).
   Fix every problem it lists.
2. Re-solve every new question yourself from scratch, in code where there is arithmetic, and compare with
   the stored answer. Check that exactly one option is right. Check real-data facts with web search (at most
   about 5 per run; otherwise phrase numbers as "สมมติว่า").
3. Ask one separate subagent that has not seen your reasoning to review only the new JSON files (and the letter)
   for: wrong answers, more than one defensible answer, ambiguous Thai wording, content outside ม.1–ม.3, `parts`
   that give away the method or answer, real character or brand names, and personal details. Fix what it finds and
   run step 1 once more. If it still fails, do not publish: stop and tell the father.


## 6. Publish

1. Commit and push to `main` (`git fetch origin main && git push origin HEAD:main`). GitHub Pages serves
   `index.html` to the student.
2. Read the parent artifact once (Artifact `read`, url above), then publish `dist/parent.html` to that same
   `url`. Do not create a new artifact.


## 7. Tell the father (in Thai, short)

Your final reply in this run is the message to him (the scheduled task notifies him). Include: what was added for
which days and why (one line each), what the data showed (2–4 bullets, with numbers, including reading and trial
results when present), the letter's main point in one line, goal/mission decisions you applied, anything you
rewrote because she marked it unclear, and anything you need from him (school schedule, codes not imported since
the last run, a mission draft waiting for approval). If no new results were imported since the last run, say so
and that the content followed the calendar only.


## Honesty and needs (father, 11 Nov — this is a standing rule)
- The father decides by Feb 2570 whether this system is enough or the student also needs tutoring. Give him the truth needed for that decision.
- In every evening message, if anything limits how well the system can teach or measure her (a topic with too few questions, no real exam items for a subject, a book you have not read, a doubt about a question), say it plainly in one short section "สิ่งที่ระบบยังขาด" and say what he could provide. Do not hide weaknesses to look good.
- Our own accuracy numbers are measured on our own questions. Never present them as exam readiness on their own; say so when you report progress.
- Every new set must pass an independent answer check (a separate agent that solves the questions blind before seeing the key) before it is published. Fix or drop any question it disputes.
- Reading the father's books costs usage. Run OCR in the workspace, then read only the chapters needed for the next 1–2 weeks of content, and tell the father which chapters you read.
- **Never refer to an option by its position** ("ข้อสุดท้าย", "ลำดับที่สอง", "ตัวเลือกแรก") in explanations: the app shuffles options. Quote the option's content instead. (Found by the independent check of 11 Nov.)
- Independent check of all 386 questions (11 Nov): 0 wrong keys, 0 ambiguous; 4 explanation errors and 11 minor issues, all fixed. Term: use "แรงพยุง" (not "แรงลอยตัว") as in the current curriculum.


## Father's status doc (living note, 11 Nov 2026)
- Doc: https://claude.ai/artifact/4kHsdKcNKfudfYGiyqbRQx ("สมุดคาถา · สิ่งที่ต้องการจากพ่อ และสถานะล่าสุด"), Claude Docs project id 1e56cbde-7272-43ad-9beb-270fb7f5f0dd. Written in Thai.
- Sections: สิ่งที่ต้องการจากพ่อ (table with a สถานะ dropdown the father changes himself) · รอพ่อตัดสินใจ (checklist) · สถานะระบบตอนนี้ (numbers table) · งานถัดไปของผม · ทำเสร็จล่าสุด (newest first).
- Every run, if the Claude Docs tools are available: read the doc first with sinceRev (the father edits it — his edits win), update the as-of date chip, the numbers table (bank size, subtopics with questions, with L3, spells without questions, her status counts) and add one row to ทำเสร็จล่าสุด. Add a row to the needs table only when a new need appears; never flip a status the father set.
- **Front page (tab "หน้าแรกของพ่อ", from 17 Nov; rules in CLAUDE.md "Father's front page")**: every run add one row
  at the top of ③ for the day's data: ≤ 3 points (time spent, anything surprising: a card finished too fast, a
  misconception opened or resolved, her messages, a sure-but-wrong pattern), and in the last column exactly one of
  **พ่อควรทำ** / ผมจัดการแล้ว / แค่รู้ไว้; delete rows older than 7 days; drop past dates from ⑤; update the date chip.
  If something needs him, also add a dated item to ①. Do not reorder or edit ② (only chats with him change the queue),
  except to add a row for Opus work you left for him (e.g. a reteach card a new misconception waits for).
- If the Docs tools are not available in the run, say so in the evening report instead of skipping silently.


Time note (22 Nov 2026): minutes = `actSec` when present, else an estimate from answered items (see CLAUDE.md "Study time = active time"); records before 22 Nov are wall-clock and may be inflated.

Level mix for lessons (father agreed 22 Nov, research in CLAUDE.md "Student feedback 22 Nov"): day 1 of a lesson = concept card, then
mostly level-1 items of one kind (>= 6, keep adding while the lesson has fewer), only 2-3 level-2 items at the end as a readiness check, and level 3
only when the lesson is served again (spaced) or in sweeps/checkpoints. Do not delete existing level-3 items; when you add items, write level 1 first.
Order of work from 23 Nov: the lessons in `lessonQueue` that will be served soonest and have < 6 level-1 items (as of 22 Nov, in queue order:
sci-separation-4 (2), math-congruence-2 (2), sci-solution-3 (4), math-stats-5 (3), sci-solution-4 (3), math-stats-6 (3), sci-separation-2 (3),
math-georeason-1 (2), sci-solution-5 (3), math-parallel-2 (2)). Each extended lesson still needs the blind check.

Spoken-style cards and the worksheet page (father agreed 24 Nov, after her feedback that cards read "like AI", have no pictures, and
that a person explaining aloud is clearer; CLAUDE.md "Student feedback 23 Nov"):
- **Every run, before other writing:** the next **3** lessons to be served must have `concept.talk` (rules in docs/writing-content.md
  "Spoken-style cards"). Done on 24 Nov: math-congruence-1, sci-separation-4. Then math-congruence-2, sci-solution-3, math-stats-5, ...
  in `lessonQueue` order. A talk card with a science or "imagine a shape" idea needs a figure (render it and look at it).
- **Read the feedback every run** (`talk` in lesson records: `u` ok/part/lost, `cmp` new/same/old, `marks` = sentences she tapped as
  confusing, `note`): rewrite every tapped sentence in that lesson's `talk` (and the same pattern in the next talk cards you write),
  and report in ③ one line: the rating, the comparison, how many sentences tapped, and what you changed. If she rates "ยังงง" or picks
  "แบบเดิม" twice in a row, tell the father in ③ (`พ่อควรทำ`: ask her what was hard) instead of guessing.
- Worksheet page (`ws` in lesson records: `opens`, `skips`): note in ③ when she skips the same kind of item often; it is a signal, not a fault.
- **24 Nov night:** every `talk` screen and every library step you write needs a short heading `h` (docs/writing-content.md "Spoken-style
  cards"); the re-read view lists them so she can jump to the part she forgot. Since the worksheet is one page now, `ws.skips` means
  "left an item unanswered to do another first". Library reads from a question are `book:true` records (never flagged too fast).

## Added 26 Nov 2026 (midterm topic check)
- Level-1 top-up order (each to >= 6 level-1 items, blind-checked): math-stats-6 (1 Dec), sci-separation-2 (2 Dec), math-georeason-1 (3 Dec; has only 2), sci-solution-5 (5 Dec), math-parallel-2 (8 Dec).
- Talk cards: forward first (sci-solution-4, math-stats-6, sci-separation-2, math-georeason-1, sci-solution-5, math-parallel-2), then backwards for the older midterm lessons. sci-solution-8 already has its own talk card.
- Compass constructions are cut (father, 26 Nov); parallelogram proofs stay in math-georeason-1. sci-solution-6 (ppm, energy) is after the midterm.

## Added 29 Nov 2026 (father's decision: lesson swap + per-subject review)
- Lesson order swapped: **sci-solution-6 (ppm, preparing solutions) is Tue 8 Dec, math-parallel-2 is Wed 9 Dec** (both before the
  midterm; the 26 Nov line above saying sci-solution-6 is after the midterm is out of date). Neither has a `talk` card yet:
  write them in queue order (sci-solution-6 before math-parallel-2), following the new card rule from front-page queue 1
  (docs/writing-content.md "Spoken-style cards", once queue 1 has written it). math-parallel-2 still needs level-1 items to 6.
- Per-subject review (father chose option 1): built by front-page queue 1 (app), live before 10 Dec. Until then nothing changes.
- The real midterm format (how many MC / written items) is NOT available: the school does not give it. Do not ask the father again;
  use the default sizes in content/midterm-plan.md "29 Nov".

## Added 30 Nov 2026 (front-page queue 1: role-box cards, help record, lesson slip)
- **Card format changed (read docs/writing-content.md "Role boxes" before writing any talk card).** Lines are plain strings or ONE
  role object each (`ex`, `f`, `rule`, `trap`, `calc`, `table`); ≤ 4 blocks a screen, one new term a screen, a number example before
  the rule, a formula only in an `f` box, every comparison a `table`, every common mistake a `trap` box. Models: sci-solution-3 and
  sci-solution-4 (rewritten 30 Nov). Old plain cards still render; **convert them one a night, in serve order, before writing
  back-filled cards**: math-stats-6 (2 Dec), sci-separation-2 (3 Dec), math-georeason-1 (4 Dec), sci-solution-5 (5 Dec),
  sci-solution-8 (6 Dec), then sci-solution-6 (8 Dec) and math-parallel-2 (9 Dec) are written new in the box format. A lesson
  served tomorrow without a box card is the priority of the night. Render each converted card in light AND dark before committing.
  Also convert **math-stats-5** early (rated "ยังงง" on 29 Nov with 11 tapped sentences; the 📖 button in reviews opens it): rewrite
  the tapped sentences inside the new boxes (class boundary, midpoint as one worked `calc`, relative frequency as a `table` of two classes).
- **Help record:** lesson records now carry `talk.helped` (true = someone explained it, false = read alone; missing = before 1 Dec).
  Never read a helped card's rating/taps/accuracy as "the card works". In ③ report alone vs helped separately, e.g.
  "การ์ดสารละลาย 4: อ่านเอง · เข้าใจบางส่วน · แตะงง 0". Two helped cards in a row = a G2 signal for the father (a person explaining
  is what works); say so in ③ as แค่รู้ไว้, not as a fault.
- **Lesson slip:** Mon 30 Nov was a minimum day, so every lesson slid one day; `calendar.json` `lessonDays` makes Fri 4 Dec a lesson day
  (no Friday repair) and the plan is back on its dates from Sat 5 Dec. Checkpoint 1 is now the printed mock on Mon 7 Dec
  (`checkpoints` kind `full` = paper day); Sun 6 Dec serves sci-solution-8.
- **Living midterm plan (tab "แผนสู่กลางภาค", tab body node `91a24c72-8a02`, every run):** run
  `python3 tools/plan.py --today <today> --done <id=YYYY-MM-DD for every lessonQueue lesson she finished since calendar.startDay, from the parent db>`.
  In the tab keep the title, the first paragraph and the last section "อ่านตารางนี้ยังไง"; replace everything from the
  "อัปเดต …" line through section "ส่วนที่ 3" with the script's output (one `update`: insert the new markdown after the first
  paragraph, delete the old blocks with `ifRev`). Rows the script cannot date ("✅ สอนแล้ว" without a date) mean you did not pass
  the date: look it up. Add one line to the ส่วนที่ 2 row of a past day only if it was a minimum/skipped day. If a lesson date moved since yesterday (a minimum day, a skipped day),
  add one ③ line naming what moved and, if a midterm lesson would fall into the prep days, a ④ row with the options (see the tab's
  "ถ้าพลาดอีกวัน" order). Never move lessons yourself; the father decides.

## Added 1 Dec 2026 (father: card screens read as separate topics, hints make it worse, wording)
- Read docs/writing-content.md "Leads and thread", "Thai that reads like a person" and "Hints" before writing any card or hint.
- Every box-format card needs `concept.thread` and a `lead` on every screen (verify.js fails otherwise), so every card you convert
  gets them in the same night; the hook uses the card's running example. Done 1 Dec: math-stats-5, math-stats-6, sci-solution-3, sci-solution-4.
- Hints: read `hintBad` in the day's items (parent page ⚠ "😵"); rewrite each reported hint by the rules the same night and report it in ③.
  Then, when stocks allow, rewrite the hints of items that will be served in the next 2 days (carried items, the review, the sweep's
  midterm items) that are questions back at her or fragments; never more than 15 a night; blind-check them like any content.
- Language: when the father or she reports a phrase she could not read, fix it everywhere in content and list it in ③ so the next daytime chat adds it to `BAD` in tools/verify.js (the nightly run never edits tools/).
- Since 2 Dec she can also tap confusing lines in the book view (re-reading): read item `bookMarks` and `lib` records' `marks`
  ({card, s = screen index, l = line index, t}) like `talk.marks`: rewrite those lines by the writing rules the same night, report in ③.

## Added 5 Dec 2026 (father: heavy-homework days)
- When she skips missions on school days with a lot of homework, the father allows it: lesson first. Do not mark skipped
  carried/sweep missions as "พ่อควรทำ" when the father has said so (front page ③ or a `daymode` `level:"hw"` once queue 1
  builds the button); report them as "แค่รู้ไว้". Priority on such days: lesson > carried > review > sweep > vocab
  (CLAUDE.md "Heavy-homework day").

## Added 5 Dec 2026 (father: trap boxes made no sense to her)
Every trap you write or touch (talk card `trap` boxes, library `trap`) uses the four-part form {if, wrong, right, why} in
docs/writing-content.md "Traps"; verify.js fails a bare-sentence trap. All 29 talk traps and 10 library cards were rewritten on 5 Dec.
When she rates a card ยังงง or taps ❓ on a trap box, rewrite that trap first (usually `if` lacks context or `why` restates the rule).
