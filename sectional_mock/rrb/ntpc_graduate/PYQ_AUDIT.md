# RRB NTPC Graduate CBT-1 — sectional mocks aur PYQ alignment

## 1. Source papers

Teen NTPC Graduate CBT-1 papers attach kiye gaye the. Teeno me text extraction kaam
karta hai (100 questions per paper), isliye pattern aur topic mix inhi se liya gaya hai:

| Paper | Questions | Use |
|---|---|---|
| RRB NTPC Graduate CBT-1, 16-03-2026, Shift 1 | 100 | maths + reasoning + GA topic mix |
| RRB NTPC Graduate CBT-1, 17-03-2026, Shift 1 | 100 | arithmetic, reasoning puzzle aur GA styles |
| RRB NTPC Graduate CBT-1, 27-03-2026, Shift 1 | 100 | section order, difficulty aur option style |

Kisi bhi paper ka question stem, option ya figure copy nahi kiya gaya. Neeche ke saare
450 questions topic mix, difficulty aur language style ko dhyan me rakh kar naye likhe
gaye hain. Facts aur answers standard reference se cross-check kiye gaye hain.

## 2. Exam pattern (papers se confirmed)

- 100 questions, 90 minutes, +1 mark correct, −1/3 negative.
- Section split: **Mathematics 30, General Intelligence & Reasoning 30, General Awareness 40**.
- Questions English aur Hindi dono me hote hain; is repo me bhi har question ke saath
  `qe`/`qh` dono hain.
- Options chaar hote hain aur "Ans" marker se sahi option pata chalta hai. Repo schema me
  yahi information `oe`/`oh`, `a` aur `e` fields me hai.

## 3. Delivered

| Subject | Folder | Sets | Questions |
|---|---|---|---|
| Mathematics | `mathematics/` | 5 | 150 |
| General Intelligence & Reasoning | `reasoning/` | 5 | 150 |
| General Awareness | `general_awareness/` | 5 | 150 |
| **Total** | | **15** | **450** |

Ye **subject-wise sectional sets** hain (30 questions per set), poora 100-question mock
nahi. Full mock ke liye teeno subjects ke ek-ek set ko **30 + 30 + 40** ke order me jodna
hoga. Har set ka recommended time 27 minutes hai (exam pace: 100 questions / 90 minutes).

> Note: Graduate paper me GA 40 questions ka hota hai, par repo ki existing NTPC UG
> convention ki tarah har sectional set 30 questions ka rakha gaya hai. Full mock banate
> samay GA ke do sets ya ek set + 10 extra questions jodkar 40 pura karein.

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
isliye seating, floor aur coding slots har set me rakhe gaye hain. Diagram-based
questions (figure series, mirror image) nahi rakhe gaye, kyunki repo schema text-only hai.

## 6. General Awareness — topic coverage

- Polity: Articles 12/15/17/19/25, amendments (42nd, 44th, 73rd, 74th, 101st), first holders.
- History: freedom movement ke events/years, leaders aur movements.
- Geography: countries ke capitals/currencies, peaks, rivers, deserts, biosphere reserves,
  GI products, city–river, straits aur canals.
- Economy: GDP, repo rate, inflation, fiscal deficit, GST, banks ke establishment years,
  schemes, international organisations ke headquarters.
- Science: SI units, chemical symbols, vitamins ke chemical names, inventions, human body
  facts, space firsts.
- Static GK/sports: books aur authors, awards, sports events ke host cities, important days,
  defence equipment.

## 7. Template variety (standing rule)

Kisi bhi folder me koi ek template paanchon sets me repeat nahi hota. Audit method:
question stem se numbers aur proper nouns mask karke skeleton nikala gaya, phir dekha
gaya ki wahi skeleton kitne sets me aata hai.

| Subject | Unique skeletons | Max repeat (sets) | Shared by all 5 sets |
|---|---|---|---|
| Mathematics | 61 | 3 | 0 |
| Reasoning | 103 | 3 | 0 |
| General Awareness | 112 | 3 | 0 |

Saath hi, har section ka exact text existing NTPC UG bank se compare kiya gaya:

| Subject | Exact-text overlap with UG NTPC |
|---|---|
| Mathematics | 0 |
| Reasoning | 0 |
| General Awareness | 0 |

Do purane overlaps is pass me hata diye gaye: cube-painting wala `side 6 cm` item
(6 cm cube par "exactly one face painted" ka koi valid answer nahi banta) aur
`T, R, P, N, L` letter series. Cube row me ab sirf solvable side lengths hain.

## 8. Answer-key verification

- Har numeric question ka answer generator ke formula se independent hand-check kiya gaya;
  jo rows galat nikli unhe badla gaya (misal: mixture ka negative answer, sphere radius,
  simplification ka numerator, calendar ka weekday offset).
- Calendar questions me weekday ko Monday-indexed list se calculate kiya gaya, taaki
  "Thursday + 53 days" type sawaal sahi ho.
- GA ke facts do baar cross-check kiye gaye; ambiguous rows (jaise border par sthit peaks)
  ko hata kar unambiguous facts rakhe gaye.
- Har record ka `e` field `Step 1:` se shuru hota hai aur `Atah, sahi vikalp '<answer>' hai.`
  par khatam hota hai; `oe == oh` aur chaaron options distinct hain.

## 9. Known limitations

- Text-only schema ki wajah se diagram/figure questions shamil nahi hain.
- GA current-affairs nahi hai; ye static + exam-stable facts par based hai, kyunki
  papers ki exact date ke current affairs bank me verify nahi kiye ja sakte.
- Hindi translation literal hai, official RRB translation ki tarah word-for-word nahi.
