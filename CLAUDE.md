# CLAUDE.md — Tawjihi advanced mathematics practice site (2008 generation)

A static React + Vite site (deployed to GitHub Pages from `main`) where Jordanian Tawjihi students practise the
ministry mathematics exam: per-unit tests, full mock papers that simulate the ministry paper, and a comprehensive
random exam. **The goal of every question is to simulate the next ministry paper.** Students' progress lives in
their browser, so published content must stay stable (see "Invariants").

## Layout

```
src/
  global/                      shared by everything
    main.tsx App.tsx theme.ts components/ pages/ lib/
    data/                      types.ts, index.ts (units from all semesters), mocks.ts (mock sets)
    question-bank/             qb.py (verification framework), explain_common.py, run.py (runs generators)
  semesters/
    index.ts                   list of semesters
    semester-N/
      index.ts                 the semester's units + mock set
      unit-M/                  uM.py (questions) · explain_uM.py (explanations) · uM.ts (GENERATED) · fig/
                               (unit-5: exams 5–10 in u5_exams_5_10.py, exams 11–20 in u5_exams_11_13.py,
                               u5_exams_14_17.py, u5_exams_18_20.py, helpers in u5_helpers.py, explanations split
                               into explain_u5_e5…e20.py with shared wording in explain_u5_common.py;
                               units 6 and 7 the same: exams 4–8 in uN_exams_4_8.py, helpers and figure
                               drawers in uN_helpers.py, explain_uN_e4…e8.py + explain_uN_common.py;
                               units 1–4 the same: added exams in uN_exams_a_b.py, with helpers and drawers from
                               mock-exams/s1_helpers.py, explain_uN_eK.py + explain_uN_common.py)
      mock-exams/              mock_sN.py (entry) · sN_papers_*.py · sN_helpers.py · explain_sN*.py · sN.ts (GENERATED) · fig/
      previous-ministry/       official past papers (PDF), the semester's student book (student-book-2025-semesterN.pdf),
                               README.md index, ANALYSIS.md (ministry item analysis)
  full-year/
    index.ts                   the full-year mock set (both semesters in one paper, as the ministry paper since 2026)
    mock-exams/                mock_fy.py (entry) · fy_p<k>_a.py (items 1–25) · fy_p<k>_b.py (items 26–50) · fy_helpers.py ·
                               explain_fy_p<k>_a/b.py · fy.ts (GENERATED) · fig/ · PAPERS.md (item → model, generated) ·
                               BOOK_GAPS.md (book ideas papers 1–30 do not ask, each with the item of papers 31–40 that asks it;
                               then the second reading: the ideas no question asked before papers 41–44, each with its item)
                               (papers 21–44: fy_p<k>_a/b.py only join the parts fy_p<k>_a1.py (U1, U2, U4), _a2.py (U3),
                               _b1.py (U5), _b2.py (U6, U7), each with its explain_fy_p<k>_<part>.py)
    ministry-papers/           original ministry papers as timed exams: mock_ministry.py (entry) · ministry_2026.py (the 50 items
                               as printed) · ministry_2027_01.py (the supplementary paper of 2 January 2027, our wording) · explain_ministry.py +
                               explain_ministry_2026_a/b.py, explain_ministry_2027_01.py · ministry.ts (GENERATED) · fig/
    recall-map/                the recall map of the last days (page `map`, print page `map/print`): recall_map.py (entry, exam-management text) ·
                               map_laws_s1/s2.py (81 laws, book page in comments) · map_ideas_s1/s2.py (62 "when you see … start with …") ·
                               map_more_s1/s2.py (second edition, 2027-01-01: 19 laws and 59 ideas, marked `new`) · map_sheets.py (one summary per
                               unit, lesson by lesson, each card under its lesson) · map_mistakes.py (22 slips) · map_helpers.py (checks, typesetting, `refs`) · map.ts (GENERATED)
```

Nothing content-related lives outside `src/` (only `public/favicon.svg`). `previous-ministry/` PDFs are reference
material; the site never imports them.

## Commands

```bash
npm run dev | npm run lint | npm run build          # lint + build must pass (CI runs both)
python3 -m venv .venv && .venv/bin/pip install sympy "antlr4-python3-runtime==4.11" matplotlib numpy
.venv/bin/python src/global/question-bank/run.py u3        # one generator (writes u3.ts + fig/ next to u3.py)
.venv/bin/python src/global/question-bank/run.py mock_s1   # mock papers (mock_s2; mock_fy = the full-year papers)
.venv/bin/python src/global/question-bank/run.py mock_ministry   # the original ministry papers
.venv/bin/python src/global/question-bank/run.py recall_map      # the recall map (reads mock-exams/fy.ts for the printed item numbers)
.venv/bin/python src/global/question-bank/run.py all
```

Never edit generated `uN.ts` / `sN.ts` by hand. Regenerating rewrites SVGs with new metadata only — if you did not
change a figure, restore it with `git checkout -- <svg>` so diffs stay clean.

## Invariants (do not break students' saved data)

- Question ids, exam ids, paper ids, routes and localStorage keys never change once published.
- Mock answer positions come from a seeded RNG consumed paper by paper (`build_mock`; seed 2026 for s1, 2027 for s2,
  2028 for the full-year set fy). **New papers are
  appended after existing ones; never insert, reorder or remove a published paper**, and never change a published
  question's options — a saved attempt stores the chosen option index. Before committing, confirm the old papers in
  the generated `sN.ts` are byte-identical to the previous commit.
- Mock papers print the lessons of each unit mixed, as the ministry paper does (units in fixed ranges, unit 7 in lesson
  order; the user's request on 2026-12-04): `printed_paper` in `qb.py`, seeded by the paper id, after the answer
  positions. A ❖ stem stays with its items (their numbers in it are rewritten) and the `i` note moves to the first item of
  unit 4. The order follows from each item's lesson, answer and lead, so a published paper keeps it; generator files stay
  lesson by lesson. Saved answers are by printed position: those saved before the mix are carried over once at start-up
  (`carryOverWrittenOrder` in `mockStore.ts`, from `sourceOrder`; new sessions carry `mixed`).
- The original ministry paper (`ministry-2026`, added 2026-12-25 at the user's request) is a transcription, not a model:
  wording, item order, option order and items per page stay as the ministry printed them (`build_mock(…, as_printed=True)`: no
  seeded positions, no lesson mixing). Never "improve" its text or balance its key. Options are written in the printed order
  a–d with the key in `KEY`; explanations key the wrong options by their printed letters. No official key came with the paper:
  the answers are ours, computed by the generator. It is a separate set (`ministrySet`), not one of the 44 papers.
- The second original paper (`ministry-2027-01`, added 2027-01-02, the day the student sat it, at the user's request) has the data, the options and
  the order of model 1, but our own short stems (`official.reworded`: the paper was read on a news site only and is not in the project). `marks: 175`
  makes the result page show the mark out of 175, every item weighing 3.5 (an assumption, stated there). She enters the answers she gave in the hall:
  never change its order or options. When the ministry publishes its key, compare it with `KEY` in `ministry_2027_01.py`; if an answer changes, fix
  the item and its explanation (saved answers stay valid, the mark is computed again when the page opens) and say so on the cover.
- If a published paper or unit exam must be rewritten anyway (semester-1 papers 6–10 on 2026-10-15; exams of units
  5–7 on 2026-11-02; all ten semester-1 papers on 2026-11-03; full-year papers 11–20 on 2026-12-07; full-year papers 13 and 22 on 2026-12-08, one normal-table item each, at the user's request), add it to `REVISION` in `src/global/lib/mockStore.ts` (papers) or `src/global/lib/storage.ts`
  (unit exams), or bump its number, so saved sessions/results of the old questions are not replayed against the new
  ones.
- Recall-map cards (added 2026-12-28 at the user's request): the card id (`l3-…` law, `i3-…` idea, `m0-…` slip; digit = unit) is the key of the
  student's mark in localStorage (`map:marks`): never rename, reuse or re-purpose a published id. The map is for active recall: the page shows the
  prompt alone and she marks a card only after revealing it; keep cards short (about ten per unit and part), only 2008-book content, and every
  formula checked by `eq` / `dv` / `integ` / `ok` (`concept=True` for a rule in words only). New cards go after the published ones of their part
  (`map_more_*`, `NEW[0] = True`) and into exactly one lesson of `map_sheets.py` (`check_sheets` asserts it); each unit summary must print on one A4 page.
- Do not modify published papers when asked to improve "new" ones (the user's explicit rule: e.g. restyle semester-1
  papers 6–10 only, never 1–5).
- While a student is solving (unit exams, the comprehensive exam, mock papers) never show the question's lesson or
  difficulty, nor the difficulty mix of an exam; both belong to the review after submission (the user's explicit rule).
  Unit exams also shuffle the question order and the options on every attempt (`pickQuestions` in
  `src/global/data/index.ts`; sessions store question ids), so a position never hints at the lesson; keep the
  generator files ordered lesson by lesson anyway (user's choice for unit 6 exams 4–8: 6 · 3 · 3 per exam).
- Every `.py` file name under `src/` must be unique (explanation files import each other across units; `run.py`
  puts all question-bank folders on one import path and stops on duplicates).

## How to write questions (process and mentality)

Read the semester's `previous-ministry/ANALYSIS.md` (semester 1 or semester 2) before writing or editing any item.
In short:

1. **Start from a specific ministry item, not from the textbook exercise.** Every new item is a *sibling* of one
   named official item: same skill, same stem structure, same kind of function and numbers, same difficulty and
   option grid — only the function and numbers change. **Never harder than the model** (the user's explicit rule,
   2026-11-02): no extra step or twist the official item does not have; if the model hands over a value (the foot F,
   a zero component that gives one unknown at once, the vectors at the right-angle vertex), the sibling hands it over
   too (three unit-6 items were rewritten for this). **Vary the ideas across a unit's exams** (the user's choice,
   2026-11-02, after a student found the unit-6 exams 4–8 repetitive): together the exams cover every ministry pattern
   of the unit; no two items of one pattern in one exam; any two exams share at most half of their patterns per
   lesson; a pattern appears in most exams only if the ministry asks it in most papers (unit-7 exams 5–8 were
   rebalanced this way; unit 6 was left as is because students had finished it). Write the model in a comment
   above the `Q(...)` (e.g. `# 2026 #13: log base a of (c + ln x), f'(e); options = e vs 1/e x ln(a^n)`), or for an
   expected item `# E (expected: <skill>), template 2026 #6: …`; semester-1 ANALYSIS.md section 9 lists every
   pattern by lesson, section 10 the mapping of all ten papers and section 11 the semester-1 unit exams (10 · 10 · 15 · 10
   exams, user's choice 2026-11-06; lesson mix per new exam 7 · 5 | 4 · 4 · 4 | 3 · 2 · 3 · 2 · 2 | 4 · 5 · 3; the comment starts
   with the pattern code, e.g. `# [a1] 2026 #1: …`). Restyling options alone is NOT modelling (that was tried for papers 6–10
   and rejected). The blueprint is the 2026 paper (items 1–25 = semester 1: unit 1 → 1–3, unit 2 → 4–8, unit 3 →
   9–18, unit 4 → 19–25); our 30-item semester-1 mocks scale this to 4 · 6 · 12 · 8 in the same order. Together the
   ten papers cover every in-scope 2023–2026 pattern (each 2026 item directly in at most five papers) plus expected
   items — 2008-book skills the ministry has not asked yet, mostly units 1–2, which only the 2026 paper covers —
   written with a ministry template and no harder than the ministry items of their lesson (revised 2026-11-03). Semester 2 = items
   26–50 (unit 5 → 26–37, unit 6 → 38–45, unit 7 → 46–50); our semester-2 mocks follow the 19 May 2026 trial
   (16 · 9 · 5). Papers 6–10 model every 2026 item (most twice, directly or as the same pattern from another year) and
   spread the other 2023–2026 patterns over the five
   (the variety rule above applied to mock papers; the few left out are in the unit exams; mapping in semester-2
   ANALYSIS.md section 9). The ten full-year papers (`full-year/mock-exams`, added 2026-12-02) are the 2026 paper itself:
   50 items in 3 hours, U1–U7 = 3 · 5 · 10 · 7 · 12 · 8 · 5 in the paper's order (lessons mixed inside each unit when printed), item 19 with the `i` note, one shared
   z, w stem per paper (and a shared vector stem in four papers), the normal table shared by the last items; every
   2026 item is modelled in at least one paper, every other pattern of the two ANALYSIS files spread over the ten (a code
   at most once per paper, any two papers share at most 6 codes), and expected items with the same limits. Papers 11–20
   (added 2026-12-03, the user's request: a student who finishes the twenty has practised every idea the ministry could
   bring) keep the layout and carry what 1–10 left out: every semester-1 code of ANALYSIS section 11 and unit-5 code of
   semester-2 section 10 not yet used, the 2026 patterns again in new forms, and second uses of the frequent patterns —
   never the function of the model or of another ministry item of the same pattern, not even rescaled (k·f, the same angle
   at the point) or with one number changed. Papers 21–30 (added 2026-12-04, the user's request: the new ones cover the ideas the
   twenty did not, in the ministry's style, so no exam item surprises the student) keep the layout; each carries 11–14 ideas no item
   of papers 1–20 asks (`# [n<k>-<item>] NEW (not in papers 1-20): <idea>; source: …; template <ministry item>`; from the 2008 book
   and workbook, the essays, the old curriculum, unit-bank ideas absent from the papers), each idea once in the ten, and the codes
   papers 1–20 practised least for the other items, in forms different from every earlier use. `PAPERS.md` there lists every item
   with its model (generated from the comments). On 2026-12-07 (the user's request: a student who finished papers 1–10 found them
   repetitive, "each paper must cover ideas the one before it did not") both groups were re-dealt for variety, and new papers keep
   these rules: inside a group of ten an idea (a pattern code in its lesson) at most once — a second use, in another form, only in the
   lessons with fewer ideas than slots (u5-l3, u5-l5, u6-l1, u6-l2, u7-l1, u7-l2) and at least two papers apart — no idea in two
   consecutive papers, no two codes of one family (6a1, 6a2) in a paper, one unit-3 graph item and one geometric and one binomial
   item per paper, every 2026 item modelled in each group. Papers 11–20 take first the ideas papers 1–10 did not ask (18–20 per
   paper, many of them ideas first written for papers 21–30, in another form: `# [n<k>-<i>] NEW idea (not in papers 1-10; first
   form f<k>q<i>)`). 200 items were rewritten in place (same id, lesson and slot; the other items byte-identical). The ideas of
   the 2008 student book that papers 1–30 do not ask, or ask only in part (208, 21 of them high priority; the user's request on
   2026-12-07: later papers cover them), are listed lesson by lesson in `BOOK_GAPS.md` there, with the book page, the nearest
   items and a suggested ministry-style item; new papers take their new ideas from it and cite the id
   (`# [bg5.3-1] BOOK gap (not in papers 1-30): …`). Papers 31–40 (added 2026-12-08, the user's request: cover every idea of
   the curriculum still missing, each paper as comprehensive as possible and like the next ministry paper) keep the layout and
   the variety rules; together they ask every one of the 208 BOOK_GAPS ideas exactly once (20–21 per paper, the high-priority
   ones 2–3 per paper; the last column of BOOK_GAPS.md names the item), model every 2026 item again in new forms, and fill the
   other slots with the codes papers 21–30 practised least, each in a form different from every earlier use. The normal table
   is read by the book's rule, the closest entry below the probability (`zclosest` in unit-7 `u7_helpers.py`). Papers 41 and 42 (added
   2026-12-28, the user's request after the student had finished the forty and found them repetitive: study every ministry paper since 2017,
   not only 2026, and every idea of the book, and cover what is missing) keep the layout but not the "every 2026 item again" rule: each of
   their items asks an idea or a combination that no question of the site asked before (3622 questions searched; `# [gap <code>] GAP book |
   GAP ministry | NEW FORM: <idea>; source …. Site before: <nearest items>`), no idea twice. Papers 43 and 44 (added the same
   day, the user's request: cover what is still missing) ask the ideas left over and 17 new combinations of two taught skills (N1–N17), so they do NOT have the ministry's
   distribution: 50 items in 3 hours from units 2–7, 83 of the 100 in units 3 and 5 (written unit by unit; `SCOPE` in `mock_fy.py` puts the content and a note on the cover, field
   `scope` of `MockPaper`). The second table of BOOK_GAPS.md names the item of every idea. An idea may have been asked in ANOTHER unit: search all
   lessons of the site, not only the item's own (19 items first written for papers 43–44 repeated a published question that way or in their own
   unit, and were replaced before publishing). **A new idea is one that changes what the student
   must do; new numbers, a new function or a new context on an asked idea is a repeat** (the user's complaint about papers 1–40).
2. **Stay inside the 2008 curriculum.** Lesson ids are in each `uN.py` `meta`. Extrema, monotonicity, concavity,
   optimisation, limits/continuity appear in 2023–2025 papers but are NOT in the 2008 semester-1 units.
3. **Phrase like the ministry**: `إذا كان: …، فإنّ … هو/هي:` · `أيُّ الآتية …؟` · `حلول المعادلة … في الفترة … هي:`;
   short stems, units in context stems and in options, `❖` notes and one shared stem for two items (complex numbers).
4. **Build options as a 2×2 grid of the two most likely mistakes** (the ministry's signature: 17 of 25 semester-1
   items in 2026). Typical switches: sign, reciprocal, missing `ln a`, missing chain factor, radius vs diameter,
   unit conversion (L→m³, km→m), quadrant / reference angle, `z` vs `z̄`, sum vs product, `<` vs `≤`, centre sign.
   Otherwise use a list of values of the same kind (±k pairs, unit fractions, small integers, quadrantal angles).
   All four options must look like the same answer.
5. **Regions in the complex plane**: options = centre sign × which boundary is strict; give the figure at least one
   dashed boundary so strictness matters. Encode every option as a predicate (`disk`, `outside`, `sector`,
   `nearer`, `closer`, `bisector`, `both` in `s1_helpers.py`); `region_truth` checks the options differ from the shaded
   region inside the plane and on its boundary, and the figure is shaded from the correct predicate.
6. **Figures where the ministry uses them**: two piecewise-linear graphs on a grid, the graph of f or f′, an applied
   diagram for related rates (tank, ladder, kite, camera…), points in the complex plane, the shaded region.
7. **Explain like a teacher** (`explain_*.py`, Arabic, addressing the student in the feminine as the site does):
   `idea`, staged `steps` (`## ` headings), optional `quick` exam shortcut, `wrong` = one reason per wrong option
   that names the switch it was built from, optional `tip`. Formulas must not start with `=`/arrows and must not
   contain Arabic (the build asserts this). `## ` headings are shown as plain text: no `$…$` in them (write
   "المتجه EC"), and write every string that holds LaTeX as a raw string (`"\vec"` silently becomes `\v` + `ec`).
8. **Verify** — every item goes through `qb.verify` (truth computed independently matches only the correct option,
   each option's LaTeX parses to its value, stem formulas parse to the expression the truth came from). Use
   `IndexQ` + a property for interval/region answers; `manual=` only when nothing can be computed (avoid).
   Parser pitfalls: `\log` parses as `ln` (write a base-10 `log` stem as plain text, not through `F`), and
   `2x\ln 10` loses the `x` (write `2x\cdot\ln 10`). Options written with `\hat{i},\hat{j},\hat{k}` need kind `'ijk'`
   (`ijk_opt` in `u6_helpers.py`); kind `'expr'` would read `\hat{i}` as a product of letters.
9. **Check before handing over**: generator passes; no repeated formula *or repeated context with new numbers* across
   papers and unit banks; KaTeX renders every formula; look at every new figure (render
   the SVG to PNG and view it); no formula/value duplicates the earlier mocks or the unit banks; answer key of each
   new paper stays balanced (8·8·7·7); old papers byte-identical; `npm run lint && npm run build`; drive a paper in
   a headless browser (start → submit → review) to see figures and explanations.

## Past ministry papers (`previous-ministry/`)

- Source: the ministry's official archive, linked from https://moe.gov.jo/ar/node/50540 → public Drive folder
  `1yUbburoYgd3-ab9LDC21AuL_1UanCasS` ("دورات سابقة كل الفروع", 2018–2026). PDFs are scans that bundle every
  subject of an exam day.
- How they were collected: list the Drive folders (the folder page embeds the file list), download each academic-
  branch PDF, OCR the top of every page with macOS Vision (a small Swift `VNRecognizeTextRequest` tool, Arabic) to
  find `المبحث: الرياضيات` headers and the branch, derive page ranges from the next exam header, check every range by
  eye on contact sheets, then cut the pages with PyMuPDF. Each folder's `README.md` lists file, session, date,
  paper, curriculum and the original file + pages.
- Curricula: 2023–2025 papers + 2026 "المنهاج القديم" (repeaters) use the 2023–2025 books (closest to ours);
  2026 "الثاني عشر الأكاديمي" is the 2008 generation (the blueprint); 2020–2023 `old-curriculum/` uses Arabic
  notation and older content. Not included: 2023 supplementary paper 1 (not in the archive), 2020 supplementary
  (branch unreadable), 2018–2019 (handwritten model answers only).
- The 2008 student book of each semester is in the same folder: `student-book-2025-semester1.pdf` (units 1–4, 200 pages)
  and `student-book-2025-semester2.pdf` (units 5–7, 207 pages), the official 2025 PDFs of the National Center for
  Curriculum Development, unmodified (https://nccd.gov.jo/ar/pages/TextBooksGrade/83; use the bare `nccd.gov.jo`, whose certificate does
  not cover `www.`; the page also has the workbook and the answer books). Book page = PDF page; each README lists the
  lessons with their pages. Check there that a skill is in the 2008 curriculum and how the book phrases it.
- When a new session is published: add it with the same pipeline, update the README index, re-read its semester
  items and update `ANALYSIS.md` (blueprint table, grid frequency, new contexts) before writing new mock papers.

## Docs

`README.md` (Arabic, for maintainers), `QUALITY.md` (sources, verification, per-mock-set coverage),
`previous-ministry/ANALYSIS.md` (ministry item-writing analysis), `full-year/mock-exams/PAPERS.md` (item → model of the
full-year papers), `full-year/mock-exams/BOOK_GAPS.md` (2008-book ideas the full-year papers do not ask yet). Update them when
content changes.
