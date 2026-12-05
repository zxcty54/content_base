# RRB ALP CBT-1 — PYQ audit aur mock alignment

## 1. Source papers

Uploaded 8 ALP papers. Text nikal kar 6 papers poore padhe ja sakte hain:

| Paper | Questions |
|---|---|
| ALP CBT-1, 03-11-2026 Shift 1 | 75 |
| ALP CBT-1, 03-11-2026 Shift 2 | 75 |
| ALP CBT-1, 05-11-2026 Shift 3 | 75 |
| ALP CBT-1, 13-02-2026 Shift 1 | 75 |
| ALP CBT-1, 16-02-2026 Shift 2 | 75 |
| ALP CBT-1, 11-03-2026 Shift 1 | 75 |

27-11-2024 aur 25-11-2024 ke do papers image-only PDF hain (text extract nahi hota), isliye unhe
sirf pattern confirmation ke liye use kiya gaya.

## 2. Exam pattern (papers se confirmed)

- 75 questions, 60 minutes, ek hi composite section.
- Subject split: **Mathematics 20, General Intelligence & Reasoning 25, General Science 20,
  General Awareness 10**.
- Marking: +1 sahi, −1/3 galat.
- CBT-1 qualifying hai; isliye mocks sectional hain — GA alag section hai, use GS me nahi milaya.

## 3. Maths me kya pucha ja raha hai (120 maths questions ka mix)

| Topic group | Approx share | Examples papers se |
|---|---|---|
| Arithmetic (SI/CI, profit-discount, ratio, age, average, mixture, partnership) | ~55% | SI amount, two-scheme CI, antifreeze mixture, 6 phones profit |
| Speed-work (train, boat, pipes, time-work) | ~15% | train-platform, tap fill/empty, boat upstream-downstream |
| Mensuration & geometry (word-described) | ~15% | cone slant height, cylinder painting cost, chord, rhombus, polygon |
| Algebra | ~6% | (14p+15q)^2 − (14p−15q)^2, two-variable equations |
| Trigonometry | ~5% | tan theta → sin+cos, angle of elevation |
| Statistics | ~3% | grouped median, mode |
| Number system / series | ~4% | 7-digit divisibility, wrong number series |

ALP ka maths Group D se clearly hard hai: ek hi question me 3 steps (discount → profit → CP,
SI → amount → instalment), aur mensuration me direct formula nahi, pehle missing dimension
nikalna padta hai (jaise slant height + height se radius).

## 4. Reasoning me kya pucha ja raha hai (150 questions)

- **Puzzles** sabse bada block: 7-person circular, 7-person linear, 6-floor, 7-box stacking,
  Monday-to-Sunday exam scheduling. Har paper me 8–10 questions.
- Coding-decoding: word→number, phrase code, letter-cluster code. 4–5 questions.
- Series/analogy: number series, letter-cluster series, odd one out, word analogy. 5–6 questions.
- Direction sense, blood relation, ranking/marks comparison: 3–4 questions.
- Syllogism, statement-assumption, data sufficiency: 3–4 questions.
- Venn diagram aur figure-based questions bhi aate hain, lekin wo is build me nahi hain.

## 5. GS me kya pucha ja raha hai (120 questions)

- Physics ~40%: units, sound, optics/refraction, lenses, levers, work-energy, circular motion,
  electricity (P = I²R), magnetism, gravitation, pressure.
- Chemistry ~30%: acids-bases, ethanol reactions, metallurgy, sublimation, reactivity series,
  periodic table, solutions/colloids.
- Biology ~30%: plant tissues, phloem, photosynthesis, reproduction, digestion, circulation,
  respiration, endocrine, cell, classification.
- NOT/INCORRECT type: papers me lagbhag 6–7% GS questions.

## 6. Jo banaya gaya

`sectional_mock/rrb/alp/` me 3 subjects × 5 sets × 30 questions = **450 questions**.

| Subject | Sets | Q/set | Tags used | Notes |
|---|---|---|---|---|
| Mathematics | 5 | 30 | 20 | 30 fixed slots; har set me arithmetic, mensuration, algebra, trig, stats |
| Reasoning | 5 | 30 | 15 | 4 puzzle types × 2 questions, plus coding/series/ranking/logic |
| General Science | 5 | 30 | 25 | physics-chemistry-biology mix, 6% NOT-type |

Har set me:
- answer key 7–8 questions per option par spread (30-Q set),
- 4 distinct options, distractors kabhi answer ke barabar nahi,
- `topic_tag` `revision/topic_tags.json` se valid,
- explanation `Step 1:` se shuru, plain text (koi LaTeX/HTML nahi).

Do naye tags registry me add kiye: `maths.mensuration_3d.solid_mensuration_problems` aur
`maths.statistics.statistics_problems`.

## 7. Deliberate exclusions

- **Figure-based questions** (venn diagram, figure series, mirror/water image, embedded figure) —
  user instruction ke according mock me nahi. Isliye mensuration/geometry ke saare questions
  word-described hain (cone/cylinder/chord/rhombus), koi diagram nahi.
- **General Awareness** — alag section hai, GS me count nahi kiya.
- **Data Interpretation** — nahi.

## 8. Validation

- 450/450 unique stems, 450 unique IDs.
- Har question me 4 distinct options; key spread 7–8 per option per set.
- Sabhi tags valid; koi LaTeX, `<br>` ya double space nahi.
- Puzzle solutions brute-force unique (circular 7 rotation ke saath, linear/floor/day absolute).

## Diversity pass (maths)

- Maths question order is rotated per set (offsets 0, 6, 12, 18, 24).
- All 30 maths slots now have a second framing on odd-numbered sets, e.g.
  SI -> amount vs SI; CI amount vs CI; MP-discount-profit vs SP; A's share vs
  B's share; father's age vs son's age; smaller vs larger number; concentrate
  needed vs final quantity; fill time vs fraction filled in 1 hour; days left
  vs fraction left; crossing time vs distance in 1 minute; equal time vs equal
  distance average; still-water vs stream speed; winner's votes vs valid votes;
  profit% vs total SP; equivalent discount vs SP after two discounts; cone CSA
  vs volume; painting cost vs curved area; cone volume vs cylinder volume;
  chord length vs distance from centre; rhombus perimeter vs area; polygon area
  vs difference; x vs angle AEF; difference of squares vs sum; y^2-x^2 vs
  x^2+y^2; sin+cos vs cos-sin; distance vs height; min vs max (A+B); median vs
  median class.
- Distinct maths skeletons: 67 (was 38); templates shared by all five sets:
  0 (was 28); maximum repeat of any skeleton: 3.
