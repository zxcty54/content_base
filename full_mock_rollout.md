# Full-Length Mock Rollout — All Exams

**Date:** 13 October 2026  
**Rule:** one “full mock” = one complete exam-pattern paper, not a 30/35-question sectional set.

---

## 1. Full mocks now live

| Exam | Sets | Questions | Options | Marking | Pattern |
|---|---:|---:|---:|---|---|
| **BPSC CCE Prelims** | 5 | 150 each | 5 (A–E) | +1, −1/3; E = 0; blank = −1/3 | GS + GMA, 120 min |
| **BPSC AEDO Prelims** | 5 | 150 each | 5 (A–E) | +1, −1/3; E = 0; blank = −1/3 | GS + GMA, 120 min |
| **Bihar SI Prelims** | 5 | 100 each | 4 | +2, −0.2 | GS/CA + maths + reasoning, 120 min |

Files:

- `sectional_mock/bpsc/cce/full/set1–5.json`
- `sectional_mock/bpsc/aedo/prelims/set1–5.json`
- `sectional_mock/bihar_si/full/set1–5.json`

Registry:

- `bpsc` → `sectional_mock/bpsc/cce/full/set1–5`
- `bpsc_aedo` → `sectional_mock/bpsc/aedo/prelims`
- `bihar_si` → `sectional_mock/bihar_si/full`

Structural checks passed: no duplicate stems inside an exam, no key on E for CCE, every CCE set has a 38/38/37/37 key spread, every SI set has 25/25/25/25, and explanations are intact.

**Important caveat:** the CCE mocks are built from the same 750-question GS bank as AEDO, and each SI mock uses a 100-question subset of that bank (60 GS + 20 GMA + 20 CA). They are valid pattern mocks, but CCE/AEDO/SI will show overlapping questions. A separate CCE-only bank is a later content pass.

---

## 2. Remaining exams — current state

| Exam group | Existing content | Full mock status |
|---|---|---|
| Bihar Constable | 5 × 30 sectional | **Pending** |
| Bihar Amin | 5 × 30 sectional | **Pending** |
| BSSC CGL | 10 × 35 sectional | **Pending** |
| BSSC Inter | 10 × 30/35 sectional | **Pending** |
| BSSC LDC | 15 × 30/35 sectional | **Pending** |
| BTSC Hostel Manager | 20 × 30/35 sectional | **Pending** |
| RRB NTPC UG | 10 × 35 sectional | **Pending** |
| RRB NTPC Graduate | 10 × 35 sectional | **Pending** |
| RRB ALP | 15 × 30 sectional | **Pending** |
| RRB Group D | 15 × 30 sectional | **Pending** |
| SSC GD | 10 × 30 sectional | **Pending** |
| SSC CGL | 15 × 35 sectional | **Pending** |

These are all still section-wise sets. None has a full-length paper yet.

---

## 3. Build order

1. **Bihar state exams** — Constable, Amin, BSSC CGL/Inter/LDC. They can reuse the Bihar GS/CA bank and need fewer new subjects.
2. **Railway** — NTPC UG, NTPC Graduate, ALP, Group D. Pattern is maths + reasoning + GS; existing pools cover most of it.
3. **SSC** — GD and CGL. English is the main missing pool.
4. **BTSC Hostel Manager** — niche pattern; verify subject weights before building.

Each exam needs its official pattern locked first (question count, sections, marks, negative marking, option count) before generation. Building without that would create papers that look full-length but do not match the exam.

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
