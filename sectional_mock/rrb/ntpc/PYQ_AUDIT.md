# RRB NTPC UG CBT-1 — sectional mocks aur PYQ alignment

## 1. Source papers

Char NTPC UG 2026 papers attach kiye gaye the. Chaaron me text extraction kaam karta hai
(100 questions per paper), isliye pattern aur topic mix inhi se liya gaya hai:

| Paper | Questions | Use |
|---|---|---|
| RRB NTPC UG, 07-May-2026, Shift 1 | 100 | section order, maths + GA + reasoning mix |
| RRB NTPC UG, 08-May-2026, Shift 1 | 100 | maths/GA/reasoning topic mix |
| RRB NTPC UG, 09-May-2026, Shift 1 | 100 | section boundaries, reasoning puzzle types |
| RRB NTPC UG, 20-June-2026, Shift 1 | 100 | arithmetic and GA question styles |

Kisi bhi paper ka question stem, option ya figure copy nahi kiya gaya. Neeche ke saare
450 questions topic mix, difficulty aur language style ko dhyan me rakh kar naye likhe gaye hain.

## 2. Exam pattern (papers se confirmed)

- 100 questions, 90 minutes, +1 mark correct, −1/3 negative.
- Section order (09-May paper se): **Mathematics Q1–30, General Awareness Q31–72,
  General Intelligence & Reasoning Q73–100**. GA aur reasoning ka count paper-wise
  thoda badalta hai (GA 40–42, reasoning 28–30), par maths har paper me 30 hai.
- Questions English aur Hindi dono me hote hain; is repo me bhi har question ke saath
  `qe`/`qh` dono hain.

## 3. Delivered

| Subject | Folder | Sets | Questions |
|---|---|---|---|
| Mathematics | `mathematics/` | 5 | 150 |
| General Intelligence & Reasoning | `reasoning/` | 5 | 150 |
| General Awareness | `general_awareness/` | 5 | 150 |
| **Total** | | **15** | **450** |

Ye **subject-wise sectional sets** hain (30 questions per set), poora 100-question mock
nahi. Full mock ke liye teeno subjects ke ek-ek set ko 30 + 30 + 40 ke order me jodna hoga.
Har set ka recommended time 27 minutes hai (exam pace: 100 questions / 90 minutes).

## 4. Mathematics — topic coverage

Har set me 30 questions, in groups se (sets ke beech slots rotate hote hain):

- Percentage, successive percentage change, profit-loss, discount, successive discount.
- Simple interest, compound interest, partnership.
- Average, ages, ratio and proportion, HCF-LCM, number system/divisibility.
- Time-work, pipes and cisterns, train, boats and streams, mixture.
- Mensuration 2D (rectangle, circle, triangle) aur 3D (cylinder, sphere, hemisphere).
- Algebra (identities, linear equations), trigonometry, statistics.
- Probability aur counting/arrangements.

PYQ me observed style: multi-step arithmetic (discount → profit → CP), divisibility of a
large number, average after removal, two equal SI sums ka difference, partnership months,
successive discounts, ratio–LCM–HCF. Inhi patterns par questions bane hain.

## 5. Reasoning — topic coverage

- Number series, letter series, alphanumeric series, number/letter analogy.
- Odd one out (numbers aur words).
- Letter coding, number coding, symbolic operations, missing-number matrix.
- Blood relations, direction sense, ranking/order.
- Linear aur circular seating, floor/height order.
- Syllogism, coded inequality, dice, clock, calendar.
- Cube painting, dictionary order, letter counting, alphabet position.

PYQ me 7-person row/box puzzles, letter-cluster coding aur series ka weight zyada tha;
isliye seating, floor aur coding slots har set me rakhe gaye hain.

## 6. General Awareness — topic coverage

- Polity: Articles 14/21/32/44/51A, constitutional bodies aur unke Articles, first holders.
- History: freedom movement ke events/years, slogans, culture aur dance/festival states.
- Geography: state capitals, national parks, rivers, places, minerals.
- Economy: currencies, headquarters, government schemes, institutions ke establishment years.
- Science: SI units, chemical symbols, inventions, vitamins aur deficiency diseases, space missions.
- Static GK/sports: books aur authors, awards, trophies, sportspersons, important days, defence equipment.

## 7. Template variety (standing rule)

Kisi bhi folder me koi ek template paanchon sets me repeat nahi hota:

- Mathematics aur Reasoning me har slot ke do ya teen natural framings hain; sets ke beech
  slots rotate bhi hote hain.
- General Awareness me har slot ke teen alag question framings hain (direct question,
  inverse/passive framing, statement-style framing), jo `s % 3` se rotate hote hain.
- Audit (digits aur proper nouns normalise karke): Mathematics 95 unique skeletons,
  reasoning 105, GA 130; **shared-by-all-five = 0**; maximum repeat Maths 3, Reasoning 3,
  GA 2.

## 8. Validation

- Har set me exactly 30 questions; `p_id` unique (`rrb_ntpc_<subject>_s<set>_<n>`).
- Har question me 4 distinct options, `oe == oh`, `a` valid index, Hindi translation.
- Har `topic_tag` `revision/topic_tags.json` me maujood hai.
- Har explanation `Step 1..n` ke baad `Atah, sahi vikalp '<answer>' hai.` par khatam hota hai.
- Answers independently check kiye gaye (arithmetic recomputation, dates, Articles,
  headquarters, years); koi negative ya non-integer answer nahi chhoda gaya.
