# SSC GD Constable — Sectional Mock Audit

## Source papers (pattern / topic-mix reference only)

| Paper | Shift | Text extractable | Used for |
|---|---|---|---|
| SSC GD 2026 | 28-Apr-2026, Shift 1 | yes (~80 Q) | maths, reasoning, GK topic mix |
| SSC GD 2026 | 29-Apr-2026, Shift 2 | yes (~80 Q) | maths, reasoning, GK topic mix |
| SSC GD 2026 | 30-Apr-2026, Shift 3 | yes (~80 Q) | maths, reasoning, GK topic mix |
| SSC GD 2026 | 18-May-2026, Shift 3 | no (image-only) | pattern only |
| SSC GD 2026 | 29-May-2026, Shift 1 | no (image-only) | pattern only |

No question stem, option, or figure from these papers is reproduced. All 450
questions below are newly written to the same topic mix, difficulty and
section order.

## Exam pattern used

- 80 questions / 60 minutes, 20 questions per section.
- Sections: Reasoning (Q1–20), GK/GA (Q21–40), Elementary Mathematics (Q41–60),
  English/Hindi (Q61–80).
- Marking: +1, −0.25.
- These mocks are 30-question sectional sets (5 per subject), one subject per set.

## Delivered

| Subject | Folder | Sets | Questions |
|---|---|---|---|
| Elementary Mathematics | `mathematics/` | 5 | 150 |
| General Intelligence & Reasoning | `reasoning/` | 5 | 150 |
| General Knowledge (GK/GA) | `general_knowledge/` | 5 | 150 |
| **Total** | | **15** | **450** |

## Topic coverage (from the three readable papers)

**Mathematics (30 slots/set):** BODMAS with decimals and `of`; square roots of
decimals; fraction comparison; percentage; CP–loss–SP; SP:CP ratio; discount and
successive discounts; MP–CP–SP chain; ratio division; ratio equation
`(ax+by):(ax−by)`; proportion; average and excluded number; average speed of
three equal distances; time–work (pairs, extra persons, hours per day); pipes
with a drain; train pole + platform; boat upstream/downstream; HCF/LCM including
"which can be the HCF"; square, rhombus, circle, cube; series sum; SI; CI; ages.

**Reasoning (30 slots/set):** letter series; letter-cluster analogy; odd cluster;
number series missing/wrong term; letter–number series; letter coding; number
coding; dictionary order; word formation; day-of-week; clock angle; rank from an
end; blood relations; direction sense; 5-person row facing south; two 7-person
row questions facing north; two 7-person circular questions facing the centre;
7-person circular facing outside; 6-floor puzzle (7 arrangement questions per
set); syllogism; statement–assumption; marks comparison; alphabet position;
odd number out; number analogy; word analogy; same-calendar year.

**GK/GA (30 slots/set):** polity 7 (articles, rights/DPSP, Parliament, executive,
Panchayati Raj, judiciary, one NOT-type), history 6 (ancient, medieval, modern,
personalities, acts/Viceroys, chronology), geography 5 (rivers, mountains,
states, climate/soil, world), economy 4 (basics, banking, budget/tax, one
scheme question — includes a NOT-type), science 4 (physics, chemistry, biology,
space/tech), books/authors 1, awards 1, sports 1, match-the-column 1.

## Automated checks (`/tmp/validate_gd.py`)

- 15 files × 30 questions = 450; 450 unique `p_id`, 450 unique stems.
- Schema keys exact, `oe == oh`, 4 unique options, no option equal to another.
- Answer key per 30-question set: 8/8/7/7 or 7/7/8/8 (never one option
  dominating); subject totals 38/38/37/37.
- `e` starts at `Step 1:` and ends with `Atah, sahi vikalp '<answer>' hai.`
- No `$`, `<br>`, backslash or double spaces; `cm2`/`cm3`/`sqrt()` plain text.
- Every `topic_tag` exists in `revision/topic_tags.json` (245 tags after adding
  `general_awareness.sports.sports_gk` and
  `general_awareness.static_gk.books_authors_and_awards`).
- No figure-based, mirror/water-image, paper-folding, Venn-diagram or DI
  questions; no APK assets used.

## Diversity pass (post-audit)

- Maths slot order is rotated per set (offsets 0, 6, 12, 18, 24), so Q1 is not
  the same topic in any two sets.
- Twelve maths slots now have a second framing on odd-numbered sets, so the
  five papers are not parallel:
  - profit/loss: CP + loss% -> SP vs SP + loss% -> CP;
  - profit%: SP:CP ratio vs direct CP/SP;
  - discount: MP -> SP vs SP -> MP;
  - successive discounts: net discount% vs SP after two discounts;
  - ratio: four-part difference vs three-part largest number;
  - average: excluded number vs one number replaced;
  - time-work: together-time vs "B alone", and extra persons vs hours per day;
  - pipes: fill + drain vs two filling pipes;
  - boat: stream speed vs downstream time;
  - HCF: "which can be HCF" vs other number from HCF x LCM;
  - mensuration: square vs rectangle, rhombus perimeter vs diagonals, circle
    area vs circumference, cube vs cuboid;
  - series: 1+2+...+n vs sum of first n odd numbers;
  - SI: find interest vs find rate; CI: find CI vs find amount;
  - ages: multiple-age equation vs ratio-age equation.
- Eight remaining slots got a third framing so no question skeleton appears in
  all five sets: fraction comparison (greatest / smallest / ascending order),
  square-root simplification (four-term / two-term / three-term), markup chain
  (profit% / SP:CP ratio / markup above CP), ratio equation (x:y / x/y /
  (x+y):(x-y)), proportion (x+a, x-a, a:b::x:c), average speed (three equal /
  two equal / unequal distances), LCM (LCM / HCF / smallest divisible number)
  and rhombus (perimeter + diagonal / two diagonals / side + diagonal).
- Distinct maths question skeletons: 70 (was 34); templates shared by all five
  sets: 0 (was 27). Maximum repeat of any skeleton is 3.
- Reasoning puzzle parties are renamed per set (five different name pools for
  row/circular/floor puzzles), so passages do not look copy-pasted.
- Three factually weak/ambiguous GK items were replaced: the DPSP education
  item (Article 45 overlap), the Nile/Amazon "longest river" item, and the
  PM POSHAN "not a health scheme" item. Replacements are a DPSP NOT-type
  (right to property), "largest continent" and "not an urban development
  scheme (PMGSY)".

## Method notes

- Generators: `tools/gen_gd_math.py`, `tools/gen_gd_reason.py`,
  `tools/gen_gd_gk.py`; each writes `indent=2` JSON with a trailing newline.
- Seating/floor puzzles are generated from a fixed valid arrangement, then
  clues are pruned until exactly one arrangement (rotation-normalised for
  circular) remains, so no puzzle is ambiguous.
- Calendar answers use Zeller's congruence; clock answers use
  `|30H − 5.5M|` with the smaller angle.
