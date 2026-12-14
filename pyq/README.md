# PYQ corpus — BPSC CCE & Bihar SI

This folder records the previous-year questions used as the **level and pattern
reference** for the BPSC CCE and Bihar SI full-length mocks. The shipped mocks are
new questions written at that level, not verbatim copies of these papers, so a
student who has already read the PYQ still gets fresh practice.

## Files

| File | Records | What it contains |
|---|---:|---|
| `bpsc_cce_pyq.json` | 450 | BPSC CCE previous-year questions used as the level reference for `sectional_mock/bpsc/cce/full/set1–3.json`. Each record has exam, question number, stem, four options and the verified answer. |
| `bihar_si_pyq.json` | 200 | Bihar SI preliminary GS/CA questions used in `sectional_mock/bihar_si/full/set1–2.json`. All are from published SI papers. Sets 3–5 are new items at the same level, not copies. |

## Sources

### BPSC CCE

- **65th–71st CCE Prelims** question text and options: `happyhaiabhi/GhatnaChakra-BPSC`
  (`BPSC PYQ/bpsc_parsed.json`, `bpsc_verified_answers.json`).
- **71st CCE final key** was cross-checked against the BPSC final answer-key PDF
  (`bpsc.bihar.gov.in`, 31-10-2025). The five questions deleted by BPSC were not used.
- **70th CCE** was cross-checked against the bilingual Set-H paper
  (`freshersjob4u.in`, 150 questions) and the published weightage table.
- **68th and earlier 5-option papers** were not used as the base for the 2027-pattern
  mocks because their options include "more than one / none of the above"; the
  modern paper needs four substantive options plus E = Not Attempted.

### Bihar SI

- **2021 Prelims (93 GS/CA questions)**, **2021 Main GS (80 GS/CA questions)** and
  **2025 Main GS (50 GS/CA questions)**: `mukul5098/mock-test-by-mukul` solved-paper
  pages. Only the GS/CA questions were used.
- **BPSSC prelims pattern:** 100 questions, 200 marks, 2 hours, all General
  Knowledge & Current Affairs, +2 for a correct answer and −0.2 for a wrong one.
  No separate maths or reasoning section is used in the prelims paper, so the SI
  mocks are 100% GS/CA.
- **`yourmocktest.com` keys were not imported.** Its stems/options were used only for
  cross-checking; many of its published answers were visibly wrong.

## Selection rules used for the mocks

1. No question from `sectional_mock/bpsc/aedo/prelims/`.
2. No repeated stem inside a paper or across the papers of an exam.
3. CCE: 150 Q, five options, E = "Not Attempted", +1 / −1/3.
4. SI: 100 Q, four options, +2 / −0.2, GS/CA only.
5. CCE subject mix follows the 70th CCE weightage: Bihar 28, History 26,
   Science 29, Current Affairs 27, Polity 11, Geography 14, Mental Ability 9,
   Economy 6 per paper. The 65th paper is used only for its Bihar and history
   questions, so no 2019 current-affairs item enters the mocks.
6. Explanations are drawn from the tagged BPSC/SI bank where the bank's explanation
   matches the verified answer; otherwise the item was replaced. No empty or
   template-only explanation remains.

## Language

Every mock item carries a bilingual stem (`qe` / `qh`), bilingual options
(`oe` / `oh`) and a Hinglish explanation (`e`). The English stems come from the
PYQ papers above; the Hindi text is a reviewed translation, not machine output.
CCE items use five options (A–E, E = `प्रयास नहीं किया`); SI items use four.
