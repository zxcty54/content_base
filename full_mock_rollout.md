# Full-Length Mock Rollout — All Exams

**Updated:** 13 October 2026  
**Rule:** one “full mock” = one complete exam paper, not a 30/35-question sectional set.  
**Current-affairs removal:** all current-affairs questions were removed on request on 13 October 2026. Papers are therefore shorter than the official pattern; the counts below are the current file counts, not the original targets.

---

## 1. Full mocks now live

| Exam | Sets | Questions | Options | Marking | Pattern |
|---|---:|---:|---:|---|---|
| **BPSC CCE Prelims** | 3 | 113 / 113 / 119 | 5 (A–E, E = Not Attempted) | +1, −1/3; E = 0; blank = −1/3 | GS + GMA, 120 min |
| **BPSC AEDO Prelims** | 5 | 128 / 127 / 131 / 127 / 131 | 5 (A–E) | +1, −1/3; E = 0; blank = −1/3 | GS + GMA, 120 min |
| **Bihar SI Prelims** | 5 | 77 / 93 / 89 / 88 / 87 | 4 | +2, −0.2 | GS only, 120 min |
| **BSSC CGL Prelims** | 2 | 150 each | 4 | +4, −1 | GS 50 + Science/Maths 50 + Reasoning 50, 135 min |
| **BSSC Inter Prelims** | 2 | 150 each | 4 | +4, −1 | GS 50 + Science/Maths 50 + Mental Ability 50, 135 min |
| **BSSC LDC** | 1 | 50 | 4 | +4, no negative | GS + Science/Maths + English + Computer, 60 min |
| **Bihar Police Constable (CSBC)** | 1 | 100 | 4 | +1, no negative | Hindi 15 + English 15 + Maths 20 + Social Science 20 + Science 15 + GK 15, 120 min |
| **Bihar Amin (BCECE)** | 1 | 75 | 4 | +1, no negative | GK/GS 25 + Hindi 25 + Maths 25, 135 min |
| **BTSC Hostel Manager** | 1 | 100 | 4 | +2, −0.50 | GK/GS 25 + Reasoning/Quant 15 + ICT 5 + Hindi 8 + English 5 + Admin 5 + Hotel Mgmt 37, 120 min |
| **RRB NTPC UG CBT-1** | 2 | 94 + 100 | 4 | +1, −1/3 | Maths 30 + GA 40 + Reasoning 30, 90 min |
| **RRB NTPC Graduate CBT-1** | 2 | 92 + 100 | 4 | +1, −1/3 | Maths 30 + Reasoning 30 + GA 40, 90 min |
| **RRB ALP CBT-1** | 2 | 75 each | 4 | +1, −1/3 | Maths 20 + Reasoning 25 + GS 20 + GA 10, 60 min |
| **RRB Group D CBT** | 2 | 100 each | 4 | +1, −1/3 | GS 25 + Maths 25 + Reasoning 30 + GA 20, 90 min |
| **SSC GD Constable CBE** | 2 | 80 each | 4 | +2, −0.25 | Reasoning 20 + GK 20 + Maths 20 + English 20, 60 min |
| **SSC CGL Tier 1** | 2 | 100 each | 4 | +2, −0.50 | Reasoning 25 + GA 25 + Maths 25 + English 25, 60 min |

Current totals: **28 full-mock files under `full/` = 2,800 questions**, plus **5 BPSC AEDO prelims files = 644 questions**. Combined = **3,444 questions in 33 paper files**. The other 140 mock files are sectional banks.

Files:

- `sectional_mock/bpsc/cce/full/set1–3.json`
- `sectional_mock/bpsc/aedo/prelims/set1–5.json`
- `sectional_mock/bihar_si/full/set1–5.json`
- `sectional_mock/bssc/cgl/full/set1–2.json`
- `sectional_mock/bssc/inter/full/set1–2.json`
- `sectional_mock/bssc/ldc/full/set1.json`
- `sectional_mock/rrb/ntpc/full/set1–2.json`
- `sectional_mock/rrb/ntpc_graduate/full/set1–2.json`
- `sectional_mock/rrb/alp/full/set1–2.json`
- `sectional_mock/rrb/group_d/full/set1–2.json`
- `sectional_mock/bihar_constable/full/set1.json`
- `sectional_mock/bihar_amin/full/set1.json`
- `sectional_mock/btsc/hostel_manager/full/set1.json`
- `sectional_mock/ssc/gd/full/set1–2.json`
- `sectional_mock/ssc/cgl/full/set1–2.json`

Registry:

- `bpsc` → `sectional_mock/bpsc/cce/full/set1–3` (3 sets)
- `bpsc_aedo` → `sectional_mock/bpsc/aedo/prelims` (5 sets)
- `bihar_si` → `sectional_mock/bihar_si/full` (5 sets)
- `bssc_cgl` → full (2 sets) + reasoning/aptitude sectionals
- `bssc_inter` → full (2 sets) + reasoning/aptitude sectionals
- `bssc_ldc` → full (1 set) + mathematics/computer/english sectionals
- `rrb_ntpc` → full (2 sets) + maths/reasoning sectionals
- `rrb_ntpc_graduate` → full (2 sets) + maths/reasoning sectionals
- `rrb_alp` → full (2 sets) + maths/reasoning/general-science sectionals
- `rrb_group_d` → full (2 sets) + maths/reasoning/general-science sectionals
- `bihar_constable` → full (1 set) + **5 mathematics + 5 reasoning sectionals**
- `bihar_amin` → full (1 set) + 5 practice sets under `practice/`
- `btsc` → full (1 set) + hotel-management/reasoning/ICT/Hindi-English sectionals
- `ssc_gd` → full (2 sets) + maths/reasoning sectionals
- `ssc` → full CGL Tier 1 (2 sets) + **5 reasoning + 5 aptitude sectionals**

### BPSC CCE sectional sets removed

CCE Prelims has no separate reasoning or mathematics paper — only about 9–10
mental-ability questions inside the 150-question GS paper. The old 27–50
question subject-wise CCE files were therefore removed. Only the three
full CCE mocks remain under `sectional_mock/bpsc/cce/`.

BSSC papers do test reasoning and mathematics (50 questions each in CGL and
Inter), so their 30/35-question subject-wise folders are retained alongside the
new full mocks.

### What changed in this rebuild

- CCE and SI are **no longer built from the AEDO bank**. A stem-by-stem check
  against `sectional_mock/bpsc/aedo/prelims` returns **zero overlaps**.
- CCE is built from **65th–71st BPSC CCE Prelims** questions, with the 71st
  official final key and the 70th bilingual paper used for cross-checking.
- SI is built from **2021 Prelims, 2021 Main and 2025 Main** SI papers, using only
  their GS questions. The BPSSC prelims paper is 100 GS questions; there is no
  separate maths or reasoning section. The earlier 60 GS + 20 MA + 20 CA pattern
  was wrong and has been dropped.
- No stem repeats inside an exam or between CCE and SI.
- Explanations come from the tagged BPSC bank only where the explanation matches
  the verified answer; unmatched items were replaced, not given a template line.
- Subject mix per CCE paper follows the 70th CCE weightage: Bihar 28, History 26,
  Science 29, Polity 11, Geography 14, Mental Ability 9, Economy 6; the
  current-affairs block was removed on 13 October 2026.

### Why CCE has 3 sets, not 5

Five 150-question CCE sets would need 750 non-repeating questions with a verified
key and a usable explanation. The 65th–71st pool gives 589 clean items; the
remaining PYQs are either from the 5-option "more than one / none of the above"
era, have broken options, or have explanations that contradict the official key.
Rather than pad the last two sets with duplicates or weak items, the rebuild ships
three complete CCE sets. Adding sets 4–5 is a later pass once more clean PYQs are
imported.

Bihar SI now has five sets. Sets 1–2 use the 2021 Prelims, 2021 Main and 2025
Main papers. Sets 3–5 are **new questions written at the same difficulty level**
after studying those papers and the 2019/2023 prelims pattern; no PYQ stem is
copied into them. All five sets stay GS-only after the current-affairs removal, with four options and +2 / −0.2.

### BSSC difficulty calibration

A 150-question paper is not written at one uniform level. Every BSSC full item
now carries a `difficulty` tag (`E` easy, `M` moderate, `H` hard), and the papers
are assembled so that a serious candidate can realistically reach **60–70%**
rather than facing an all-advanced paper.

The pass replaced 52 advanced science questions (ecology, soil science,
molecular biology), 39 verbose “laboratory/ledger” geography items that did not
read like an exam paper, and 13 items that repeated a Bihar SI question. Easy
and moderate factual questions from the class-6–10 science/geography syllabus
were used instead. CGL also had 21 extra maths questions in its reasoning
section; those were swapped for reasoning items so every paper is exactly
**GS 50 / Science+Maths 50 / Reasoning 50**. Hard items are concentrated where
the exam actually sets them — quadratic equations, probability, permutations,
circular arrangements and long reasoning puzzles.

Current mix (heuristic classification, per 150-question paper):

| Paper | Easy | Moderate | Hard |
|---|---:|---:|---:|
| BSSC CGL set 1 | 64 | 74 | 12 |
| BSSC CGL set 2 | 32 | 106 | 12 |
| BSSC Inter set 1 | 97 | 52 | 1 |
| BSSC Inter set 2 | 90 | 59 | 1 |
| BSSC LDC (50 Q) | 31 | 19 | 0 |

The Inter paper is deliberately easier than CGL, matching the 12th-level
candidate pool; CGL keeps a larger block of application maths and reasoning.
With +4/−1 marking, this mix puts a well-prepared candidate at roughly 60–70%
and leaves the cutoff-sensitive questions spread across the paper instead of
clustered in one section.

### RRB and SSC full mocks

The four RRB papers and the two SSC exams now have complete full sets,
assembled in the exact section order of the exam. ALP, Group D, SSC GD and
SSC CGL have two sets each; NTPC UG and NTPC Graduate also have two each. The subject blocks come from the existing RRB/SSC sectional banks.
The missing General Awareness blocks were written fresh: 155 bilingual GA
questions for the first batch and 45 for the second SSC sets. The first SSC GD
English block (20 questions) was written at matric level; the second set draws
its English block from the existing SSC English bank.

- **RRB NTPC UG:** Maths 30 → GA 40 → Reasoning 30.
- **RRB NTPC Graduate:** Maths 30 → Reasoning 30 → GA 40.
- **RRB ALP CBT-1:** Maths 20 → Reasoning 25 → General Science 20 → GA 10.
- **RRB Group D:** General Science 25 → Maths 25 → Reasoning 30 → GA 20.
- **SSC GD:** Reasoning 20 → GK 20 → Maths 20 → English 20.
- **SSC CGL Tier 1:** Reasoning 25 → GA 25 → Maths 25 → English 25.

No question stem from the RRB/SSC PYQ audits is reproduced. The section order
shown above is the original exam order; current-affairs slots inside GA/GK are
empty now, so the papers are shorter. The full papers use four options each and
the marking shown in the table above. GA questions are
fully bilingual. In maths, reasoning and general-science blocks, symbols,
numbers and standard technical terms may read the same in `oe` and `oh`, as they
do in the original sectional banks.

### Validation

- 3 CCE papers (113, 113, 119), 5 options, `a ∈ 0–3`, `skip_index = 4`.
- 5 SI papers (77, 93, 89, 88, 87), 4 options, `a ∈ 0–3`, GS only after CA removal.
- 2 × 150 CGL + 2 × 150 Inter full sets: exactly **GS 50 / Science+Maths 50 / Reasoning 50**.
- 1 × 50 LDC full set: GS 15, Science+Maths 15, English 10, Computer 10.
- 1 × 100 Bihar Police Constable full set: Hindi 15, English 15, Maths 20,
  Social Science 20, Science 15, GK 15.
- 1 × 75 Bihar Amin full set: GK/GS 25, Hindi 25, Maths 25.
- 1 × 100 BTSC Hostel Manager full set: GK/GS 25, Reasoning/Quant 15, ICT 5,
  Hindi 8, English 5, Admin 5, Hotel Management 37.
- 2 NTPC UG (94 + 100), 2 NTPC Graduate (92 + 100), 2 × 75 ALP, 2 × 100 Group D,
  2 × 80 SSC GD and 2 × 100 SSC CGL, with the section counts shown above.
- No duplicate stem inside an exam or across the full-mock set.
- No CCE/SI stem overlap.
- No AEDO stem overlap.
- Every item in all 33 paper files has a non-empty explanation, a topic tag,
  a `qh` and a `difficulty` tag, with bilingual options and balanced keys.
- `len(oh) == len(oe)` for all 2,800 `full/` items. Authored GA/English options are translated; static-GK items adapted from the revision pool may keep English proper nouns, and symbols, numbers and technical terms can be identical in both languages.
- **0 exact duplicate stems across all 2,800 `full/` questions.** The only
  remaining cross-exam near-match is a CCE item (“first woman President of the
  INC”) against an SI item (“first President of the INC”) — different questions
  with different answers.
- Answer keys are balanced per paper within ±2 items per option, including the
  papers shortened by the current-affairs removal.
- JSON is `indent=2` with a trailing newline.

### Language

All 2,800 `full/` questions are bilingual: `qe`/`qh` stems, `oe`/`oh` options
and a Hinglish explanation in `e` (345 CCE + 434 SI + 650 BSSC + 1,096 RRB/SSC + 100 Bihar Constable + 75 Bihar Amin + 100 BTSC). CCE's fifth
option is `प्रयास नहीं किया` (E), which scores 0 and is not a wrong answer. SI and
BSSC use four options per their patterns.

---

## 2. Coverage — all bundled exams

Every bundled exam now has at least one full paper, and every RRB/SSC
exam has two. The old Bihar Amin and BTSC gap is closed.

Pattern notes:

- **Bihar Police Constable (CSBC):** 100 questions / 100 marks / 2 hours, +1,
  no negative marking. Matric-level bank plus 20 fresh moderate questions
  (79 easy / 21 moderate).
- **Bihar Amin (BCECE):** 75 questions / 75 marks / 2 hours 15 minutes, +1, no
  negative marking. Built on the 2025 BCECE cycle: GK/GS 25, Hindi 25, Maths 25. A later revision (100 questions / 400 marks at +4/−1) is noted but
  not used.
- **BTSC Hostel Manager:** 100 questions / 200 marks / 2 hours, +2/−0.50, with
  the official section split, with the CA block removed: GK/GS 25, Reasoning/Quant 15, ICT 5, Hindi 8,
  English 5, Administrative Aptitude 5, Hotel Management 37.

### Bihar Constable subject sectionals

- **Mathematics:** 5 sets x 30 questions, matric level, four options, +1 with no negative marking. Topics follow the CSBC class-9/10 syllabus: number system, percentage, ratio, average, profit and loss, discount, SI/CI, time-work, speed-distance, mensuration, algebra, probability and statistics.
- **Reasoning:** 5 sets x 30 questions, matric level and text-only. This is a practice bank: the official CSBC 01/2025 subject list does not name reasoning separately, so it is not presented as an exam section.
- **Bihar SI:** no maths/reasoning sectionals were added. The BPSSC Prelims paper is GS/CA only; SI Mains (which carries maths and mental ability inside Paper 2) is parked for now.
- **Legacy mixed sets removed:** the old 30-question root-level `bihar_constable/set1–5` and the orphan `bihar_si/set1–2` files were deleted. Every exam now keeps mocks only inside `full/` or a named subject folder; no folder mixes full papers with loose practice files.

### SSC CGL reasoning and aptitude sectionals

- **Reasoning:** 5 sets × 25 questions, Tier 1 level. Topics include analogy, series, coding, blood relations, direction, ranking, syllogism, inequality, seating/floor puzzles, calendar, clock, critical reasoning and data sufficiency.
- **Quantitative aptitude:** 5 sets × 25 questions. Topics include percentage, ratio, average, profit/loss, discount, SI/CI, time-work, pipes, speed-distance, trains, boats, mixture, partnership, ages, HCF/LCM, mensuration, algebra, probability and statistics.
- Every question is fresh, bilingual and text-only; no stem duplicates any CGL full mock or another bank in the repo. Keys are balanced 7/6/6/6 and each set has 10 E / 10 M / 5 H.

### Sectional cleanup (October 2026)

- The legacy `ssc_cgl_ntpc` shared bank was deleted: 15 files / 524 questions, of which 149 duplicated CGL full-mock stems. Its three registry entries were removed with it. SSC CGL now has its two full Tier-1 mocks plus fresh reasoning and aptitude sectionals.
- Registry formats were aligned with the app loader: BPSC and Bihar SI carry both `total_sets` and `path_prefix`, and SSC uses an `items` wrapper with `folders` metadata so CGL, GD, CCE and AEDO folder tiles keep their names.
- All Venn-diagram, paper-folding, cube-net, mirror/water-image and
  figure-counting questions were removed from the SSC CGL, BSSC CGL, BPSC AEDO,
  Bihar SI and BTSC banks and replaced with text-only syllogism, series, blood
  relation, ranking, coding, calendar and inequality items.
- GA/GK sectionals stay removed on request and are **not** being re-added. GA
  appears only inside full mocks where the exam pattern itself has a GA section.

---

## 3. Build order

1. **Bihar state exams** — BSSC, Constable, Amin and BTSC are complete.
2. **Additional sets** — every bundled RRB/SSC exam now has two full papers; third sets can be added after review.
3. **Bilingual cleanup** — complete: all 93 older AEDO stems now have a Hindi
   `qh`, and the 11 previously untagged static items carry subject tags.

Each exam needs its official pattern locked first (question count, sections, marks,
negative marking, option count) before generation. Building without that would
create papers that look full-length but do not match the exam.

---

## 4. Registry convention for the next batch

```json
{
  "title": "<Exam> — Full Mocks",
  "sets": 5,
  "folder": "sectional_mock/<path>/full",
  "sub_exam": "<SHORT CODE>",
  "sub_exam_badge": "<BADGE>"
}
```

Old sectional folders stay on disk but stay out of the registry, as done for AEDO.
