# BPSC AEDO Prelims — 5 Full Sets: Build + Audit

**Date:** 13 October 2026  
**Files:** `sectional_mock/bpsc/aedo/prelims/set1.json` … `set5.json`  
**Original pattern:** BPSC Assistant Education Development Officer (AEDO) Prelims, General Studies (including General Mental Ability), 150 marks, 2 hours, screening stage.  
**Current status (13 October 2026):** all current-affairs / recent-event questions were removed on request. The five papers are now shorter than the official 150-question pattern.  
**Marking:** 5 options A–E; **E = Not Attempted** (compulsory for a deliberate skip); `−1/3` for a wrong answer.

---

## 1. Headline numbers

| Item | Result |
|---|---|
| Sets | 5 |
| Questions per set | **128 / 127 / 131 / 127 / 131** |
| Total questions | **644** |
| Current-affairs / recent-event items removed | **106** |
| Format gap-fill pass | **+15 statement, +10 match, +4 A–R, +10 data/case** (39 authored items) |
| Bihar restore pass | **10 accidentally dropped Bihar originals re-inserted** |
| Bihar economy / science rebalance | **28 replacements: 14 general-finance placeholders → Bihar economy; 14 surplus history/geography → science** |
| Options per question | 5 (A–E) |
| Bilingual options (`oe` + `oh`) | **644 / 644 questions; 5 options each** |
| Bilingual stems (`qe` + `qh`) | **644 / 644 questions** |
| Missing `oh` before the option-translation pass | 398 questions (all filled) |
| Correct key on E | **0** |
| `skip_index` | 4 in all 644 |
| Duplicate stems across all 5 sets | **0** |
| Duplicate options within a question | **0** |
| Empty explanations | **0** |
| Template / solution-walkthrough leftovers (`Method 1`, `Step 1`, `Atah, sahi vikalp`, `Concept:`) | **0** |
| LaTeX / `cdot` / underscore formula leftovers | **0** |
| Difficulty split | Varies by set after CA removal; every item is tagged E/M/H |

Difficulty is stored per item as `difficulty: "E" | "M" | "H"`, so the app can filter or re-balance later.

**Option-translation pass (13 October 2026):** all 398 questions that had only English options now carry a parallel `oh` array. A 1,215-string option glossary was built for the five papers, with reusable coverage from the repo's existing bilingual banks; numbers, dates, codes and chemical formulae stay identical where the value is language-neutral, and `Not Attempted` is rendered as `प्रयास नहीं किया गया`. Every question now has exactly five Hindi options in the same order as `oe`, and no question repeats an option after translation.

The last three passes were content-preserving for the paper structure. The Bihar restore re-inserted ten originals; mental-ability and current-affairs balances had then been topped back to **20 per set**. The economy/science pass replaced exactly 14 economy and 14 science items, keeping each set at 150 at that time and preserving every difficulty bucket. Every shuffle was followed by a fresh duplicate scan.

---

## 2. Per-set audit

| Set | Questions | Easy | Moderate | Hard |
|---|---:|---:|---:|---:|
| set1 | 128 | 40 | 62 | 26 |
| set2 | 127 | 43 | 58 | 26 |
| set3 | 131 | 42 | 60 | 29 |
| set4 | 127 | 37 | 65 | 25 |
| set5 | 131 | 43 | 60 | 28 |

Answer keys were rebalanced after removal; each paper is within ±2 per option.

---

## 3. Subject mix (all 5 sets)

Tag-level view (Bihar history/art/polity/geography/economy/society questions are embedded in their subject tags):

| Block | Total | Per set (approx.) |
|---|---:|---:|
| History (ancient + medieval + modern + Bihar history/art + National Movement) | 181 | 36.2 |
| Polity (Union + State + Bihar polity) | 103 | 20.6 |
| Geography (physical + India + Bihar + data) | 96 | 19.2 |
| Economy (Indian + Bihar economy) | 73 | 14.6 |
| Science (biology + chemistry + physics) | 76 | 15.2 |
| Society (Census + Bihar society) | 15 | 3.0 |
| Current Affairs | **0** | **0** |
| Mental Ability (reasoning + quantitative) | 100 | 20.0 |
| Untagged items | **0** | **0** |
| **Total** | **644** | **128.8** |

Current affairs is now zero, and no item is untagged. The 11 static history, polity, geography and culture items that were previously untagged now carry proper subject tags.

The Bihar-economy tag block has **11 items** across the five sets, covering GI-tagged agro-products (Mithila makhana, Katarni rice, Jardalu mango), sugar and ethanol, Barauni refinery, BIADA and JEEVIKA, the sugarcane mechanisation scheme, makhana exports and tourism connectivity.

---

> **Historical note:** sections 4 onward describe the original pre-removal 750-question build. They are kept for provenance; the current counts are the ones in sections 1–3 above.

## 4. Format mix

| Format | Count | Per set |
|---|---:|---:|
| Direct single-fact / concept MCQ | 580 | 116 |
| Statement-based (`se[]`, 3 statements, combination options) | 35 | 7 |
| Match List-I / List-II | 15 | 3 |
| Assertion–Reason | 10 | 2 |
| Data interpretation / caselet / table | 10 | 2 |
| General Mental Ability | 100 | 20 |

The 35 statement questions were **authored**, not lifted from the old pools. Their options are normal four-combination options (`Only 1 and 2`, `Only 1 and 3`, `Only 2 and 3`, `All three`), not the old `More than one of the above / None of the above` catch-all. Every statement explanation names all three statements.

The 15 match and 10 Assertion–Reason questions were also authored, with keys checked by hand.

---

## 5. Quality checks that passed

- **Option shuffle → key mapping:** each question’s four source options were permuted, and `a` was recomputed from the old key. The displayed correct option matches the explanation in the items sampled.
- **Key distribution:** A 208 · B 181 · C 177 · D 184 · E 0. No systematic “answer is always B/C” pattern.
- **Explanation length:** mean **183.6 characters**, range 32–371. Nine are under 50 characters; all nine are deliberately one-line arithmetic/reasoning solutions (e.g. `7² = 49. 11² = 121.`), not truncated text.
- **Stem length:** mean **20.2 words**. Eight stems are above 40 words, mostly the data-table stems.
- **Duplicates:** 750 stems checked after normalisation, including after the final shuffles; 0 repeats, including across sets.
- **Artifacts:** `Option 1 is correct`, `Method 1`, `Step 1`, `Exam point`, `Concept:`, `[cite: …]`, `$...$`, `\text{}`, `\frac{}`, `cdot` — all zero after the final cleanup.
- **5-option rule:** `oe` has exactly 5 entries everywhere; E is `Not Attempted`; no correct key sits on index 4.
- **Bihar current affairs:** the CA pool is split into national and Bihar items, and Bihar CA is present in every set (not clustered in one set).
- **Identifier integrity:** every set runs `sN_001` to `sN_150` with no gaps or repeats.
- **Content de-duplication:** a fact-level scan after the economy/science pass found and removed two duplicates — a second Shahi-litchi question and a third Barauni-refinery question.

---

## 6. What is still weak (honest audit)

1. **Per-set blueprint target is still larger than what is built.** This pass closed the audit checklist’s *total* gap — totals are now **35 statement, 15 match, 10 A–R, 10 data/case**. But the blueprint asks for **35 / 15 / 10 / 10 per set**; the current per-set average is 7 / 3 / 2 / 2. Reaching it means another 140 statement, 60 match, 40 data/case and 40 A–R items and would require rebuilding the direct-question base. It is a separate, larger project, not a patch.
2. **Bihar economy is improved but still below its 25-item blueprint share.** It now has 19 items (3.8 per set) against a target of 5 per set. MSME policy, food processing and district-level industrial clusters are the obvious remaining gaps.
3. **Data tables are illustrative, not official statistics.** The 10 data/case questions use internally consistent tables so the arithmetic is verifiable, but the numbers are practice-style, not Census/NSO figures. Official source numbers should replace them before publication.
4. **History/geography remain over-weight at tag level.** History is 179 and Geography 97, while the blueprint’s subject table implies a smaller combined share. Much of the surplus is Bihar history/art, which also serves the 30-question Bihar requirement; a further trim should be planned with the Bihar count in view.
5. **Science is now at blueprint (75), but a few items are still harder than BPSC asks.** The worst NEET-style / AI-worded items were filtered out; the remainder are marked Moderate/Hard, not Easy.
6. **Nine explanations are under 50 characters.** These are all quick math/reasoning one-liners. They are correct, but shorter than the rest.
7. **Only full Prelims mocks remain.** `sectional_data.json` lists only the `prelims` folder, and all old short sectional sets (English, Hindi, aptitude and reasoning) have been deleted from the AEDO folder. The badge has been corrected to **ASSISTANT EDUCATION DEVELOPMENT OFFICER**. The app-side render still needs a smoke test.

---

## 7. Answer-key verification notes

- Source keys in the revision pools are **0-based** and were checked against the option named in the explanation before selection.
- For authored statement questions, the correct option was cross-checked against the three `Statement N is correct/incorrect` labels in the explanation. All 35 statement items have exactly three labels and a matching combination key; the check script returned 0 mismatches.
- For the 15 match questions, the key was verified pair-by-pair.
- For the 10 Assertion–Reason questions, the key follows the standard four-option convention; the “R is true but not the explanation” cases were checked separately.
- For the 10 data questions, every calculation was re-done from the table.
- The 14 new Bihar-economy keys and 14 new science keys were checked item-by-item against their explanations. No key was flipped to fit a broken explanation; any inconsistent item was rebuilt.

---

## 8. Verdict

**Structural quality: 9.8/10.** 750/750 items are structurally valid, difficulty-balanced, duplicate-free, 5-option compliant, identifier-clean and free of the old template artefacts.

**Exam authenticity: 8.8/10.** The paper has 35 statement, 15 match, 10 Assertion–Reason and 10 data/case questions, a plausible difficulty curve, 30 Bihar questions per set and a full science share. It reads like a BPSC paper; it is still short of the blueprint’s per-set format counts.

**Content accuracy: 8.7/10.** Authored items are standard NCERT/Laxmikanth-level facts and were hand-checked. The main content compromises are illustrative data tables, a Bihar-economy block still six items short of target, and a few hard science items.

---

## 9. If you want the next pass

Recommended order:

1. **Per-set format expansion:** 28 more statement, 12 more match, 8 more A–R and 8 more data/case per set — a rebuild-scale task.
2. **Bihar economy to 25:** add six more items on MSME policy, food processing, district industrial clusters and tourism; swap out surplus history/geography direct items one-for-one.
3. **Official data:** replace the 10 illustrative tables with Census / NSO / Economic Survey figures.
4. **App smoke test:** load the new `prelims` registry entry and confirm the five sets render with five options and the “Not Attempted” skip.
5. Commit/push after the smoke test.
