# Full-Length Mock Rollout — All Exams

**Updated:** 13 October 2026  
**Rule:** one “full mock” = one complete exam-pattern paper, not a 30/35-question sectional set.

---

## 1. Full mocks now live

| Exam | Sets | Questions | Options | Marking | Pattern |
|---|---:|---:|---:|---|---|
| **BPSC CCE Prelims** | 3 | 150 each | 5 (A–E, E = Not Attempted) | +1, −1/3; E = 0; blank = −1/3 | GS + GMA, 120 min |
| **BPSC AEDO Prelims** | 5 | 150 each | 5 (A–E) | +1, −1/3; E = 0; blank = −1/3 | GS + GMA, 120 min |
| **Bihar SI Prelims** | 5 | 100 each | 4 | +2, −0.2 | GS/CA only, 120 min |
| **BSSC CGL Prelims** | 2 | 150 each | 4 | +4, −1 | GS 50 + Science/Maths 50 + Reasoning 50, 135 min |
| **BSSC Inter Prelims** | 2 | 150 each | 4 | +4, −1 | GS 50 + Science/Maths 50 + Mental Ability 50, 135 min |
| **BSSC LDC** | 1 | 50 | 4 | +4, no negative | GS + Science/Maths + English + Computer, 60 min |

Files:

- `sectional_mock/bpsc/cce/full/set1–3.json`
- `sectional_mock/bpsc/aedo/prelims/set1–5.json`
- `sectional_mock/bihar_si/full/set1–5.json`
- `sectional_mock/bssc/cgl/full/set1–2.json`
- `sectional_mock/bssc/inter/full/set1–2.json`
- `sectional_mock/bssc/ldc/full/set1.json`

Registry:

- `bpsc` → `sectional_mock/bpsc/cce/full/set1–3` (3 sets)
- `bpsc_aedo` → `sectional_mock/bpsc/aedo/prelims` (5 sets)
- `bihar_si` → `sectional_mock/bihar_si/full` (5 sets)
- `bssc_cgl` → full (2 sets) + reasoning/aptitude sectionals
- `bssc_inter` → full (2 sets) + reasoning/aptitude sectionals
- `bssc_ldc` → full (1 set) + mathematics/computer/english sectionals

### BPSC CCE sectional sets removed

CCE Prelims has no separate reasoning or mathematics paper — only about 9–10
mental-ability questions inside the 150-question GS paper. The old 27–50
question subject-wise CCE files were therefore removed. Only the three
full-length CCE mocks remain under `sectional_mock/bpsc/cce/`.

BSSC papers do test reasoning and mathematics (50 questions each in CGL and
Inter), so their 30/35-question subject-wise folders are retained alongside the
new full mocks.

### What changed in this rebuild

- CCE and SI are **no longer built from the AEDO bank**. A stem-by-stem check
  against `sectional_mock/bpsc/aedo/prelims` returns **zero overlaps**.
- CCE is built from **65th–71st BPSC CCE Prelims** questions, with the 71st
  official final key and the 70th bilingual paper used for cross-checking.
- SI is built from **2021 Prelims, 2021 Main and 2025 Main** SI papers, using only
  their GS/CA questions. The BPSSC prelims paper is 100 GS/CA questions; there is
  no separate maths or reasoning section. The earlier 60 GS + 20 MA + 20 CA
  pattern was wrong and has been dropped.
- No stem repeats inside an exam or between CCE and SI.
- Explanations come from the tagged BPSC bank only where the explanation matches
  the verified answer; unmatched items were replaced, not given a template line.
- Subject mix per CCE paper follows the 70th CCE weightage: Bihar 28, History 26,
  Science 29, Current Affairs 27, Polity 11, Geography 14, Mental Ability 9,
  Economy 6.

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
copied into them. All five sets stay GS/CA-only, four options, +2 / −0.2.

### Validation

- 3 × 150 CCE questions, 5 options, `a ∈ 0–3`, `skip_index = 4`.
- 5 × 100 SI questions, 4 options, `a ∈ 0–3`, GS/CA only.
- 2 × 150 CGL + 2 × 150 Inter full sets: GS 50, Science/Maths 50, Reasoning 50.
- 1 × 50 LDC full set: GS 15, Science/Maths 15, English 10, Computer 10.
- No duplicate stem inside either exam.
- No CCE/SI stem overlap.
- No AEDO stem overlap.
- Every item has a non-empty explanation, a topic tag and a non-empty `qh`.
- `len(oh) == len(oe)` for all 1,600 items; option text is translated, not copied.
- No exact duplicate stem across all 1,600 full-mock questions.
- JSON is `indent=2` with a trailing newline.

### Language

All 1,600 full-mock questions are bilingual: `qe`/`qh` stems, `oe`/`oh` options
and a Hinglish explanation in `e` (450 CCE + 500 SI + 650 BSSC). CCE's fifth
option is `प्रयास नहीं किया` (E), which scores 0 and is not a wrong answer. SI and
BSSC use four options per their patterns.

---

## 2. Remaining exams — current state

| Exam group | Existing content | Full mock status |
|---|---|---|
| Bihar Constable | 5 × 30 sectional | **Pending** |
| Bihar Amin | 5 × 30 sectional | **Pending** |
| BTSC Hostel Manager | 20 × 30/35 sectional | **Pending** |
| RRB NTPC UG | 10 × 35 sectional | **Pending** |
| RRB NTPC Graduate | 10 × 35 sectional | **Pending** |
| RRB ALP | 15 × 30 sectional | **Pending** |
| RRB Group D | 15 × 30 sectional | **Pending** |
| SSC GD | 10 × 30 sectional | **Pending** |
| SSC CGL | 15 × 35 sectional | **Pending** |

These are still section-wise sets only. BSSC CGL, Inter and LDC have now moved
to the table above with full papers, while their subject-wise sets remain live.

---

## 3. Build order

1. **Bihar state exams** — Constable, Amin, BSSC CGL/Inter/LDC. They can reuse the Bihar GS/CA pool but need their own pattern and difficulty profile.
2. **Railway** — NTPC UG, NTPC Graduate, ALP, Group D. Pattern is maths + reasoning + GS.
3. **SSC** — GD and CGL. English is the main missing pool.
4. **BTSC Hostel Manager** — niche pattern; verify subject weights before building.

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
