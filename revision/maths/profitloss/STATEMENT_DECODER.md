# Statement Decoder — Profit & Loss
### "Question samajh nahi aata" ka pakka ilaaj

> Concept aata hai, par statement ghuma deta hai — ye 90% students ki problem hai. Wajah: exam ki bhasha mein **numbers chhupe hue** hote hain. Yeh note sikhata hai statement ko **4 symbols** mein badalna: `Q`, `CP`, `SP`, `MP`, `%`.
>
> Rule: **Jo statement aap apne shabdon mein ek line mein nahi keh sakte, wo aap solve nahi kar sakte.** Isliye pehle statement ko "kholo", phir solve karo.

---

## 1. Statement ke sirf 3 slots hote hain

Koi bhi P&L statement in 3 sawaalon ka jawab chhupa kar rakhta hai:

| Slot | Sawaal | Symbol |
|---|---|---|
| Cheez | Kya, kitni? | `Q` |
| Paisa | Kitne mein kharida, kitne mein becha, kitna mark kiya? | `CP`, `SP`, `MP` |
| % | Kitna %, aur **kis par**? | profit/loss/discount |

**Aapka kaam:** statement padhte-padhte margin mein ye likhna:

```
Q = ____   CP = ____   SP = ____   MP = ____   % = ____ (base: CP? SP? MP?)
```

Ye 5 khaane bhar gaye = statement decode ho gaya. Baaki 6 steps (multiplier, chain, total CP–SP) apne aap chal jaayenge.

---

## 2. 5 grammar rules jo 80% confusion khatam kar dete hain

### Rule 1 — "**of**" ke baad jo likha hai, wahi percentage ka base hai
- "10% **of CP**" → CP par
- "20% **of SP**" → SP par (yahan CP par convert karna padega)
- "discount **of** 25%" → MP par

### Rule 2 — "**at**" ke baad asli price hoti hai
- "sold **at** ₹660" → SP = 660
- "bought **at** ₹500" → CP = 500
- "**at** 10% gain" → yahan "at" ka matlab rate/condition hai → SP = 1.1 CP

### Rule 3 — "**above / below / more than / less than**" comparison batata hai
- "marked 40% **above** CP" → MP = 1.4 CP
- "sold 10% **below** cost" → SP = 0.9 CP
- "₹50 **more**" → +50 (absolute)

### Rule 4 — "**each**" dikha to alarm bajao
"Two articles sold for ₹990 **each**" → **do alag CP**, SP same.
Yahan % average karna sabse badi galti hai. Do CP nikalo, paisa jodo.

### Rule 5 — "**would have / had he**" = same CP par doosra imaginary case
"Had he sold it for ₹40 more, he would have gained 10%."
→ Same CP, do SP: `SP₁` aur `SP₁ + 40 = 1.1 CP`.

Aur do supporting shabd: "**remaining / rest**" = 100% − diya hua%; "**whole transaction / overall**" = sab jodo, phir %.

---

## 3. Translation table — exam ke statement → machine line

| Aisa likha hota hai | Iska matlab (line ban jao) |
|---|---|
| "sold at 10% gain / 10% above cost" | `SP = 1.1 CP` |
| "sold at 10% loss / 10% below cost" | `SP = 0.9 CP` |
| "sold for ₹660 at 10% gain" | `1.1 CP = 660` → CP = 600 |
| "marks goods 40% above CP" | `MP = 1.4 CP` |
| "allows 25% discount" | `SP = 0.75 MP` |
| "two successive discounts 10% and 20%" | `SP = 0.9 × 0.8 × MP` (28% only) |
| "sells at marked price" | `SP = MP` |
| "profit is 25% of SP" | `profit/SP = 1/4` → CP:SP = 3:4 → **33⅓% on CP** |
| "SP is 4/5 of CP" | loss = **20%** |
| "SP of 10 articles = CP of 12 articles" | `10 SP = 12 CP` → **20% profit** |
| "CP of 25 articles = SP of 20 articles" | `25 CP = 20 SP` → **25% profit** |
| "sells 20 articles for the price of 25" | wahi baat → **25% profit** |
| "gains the SP of 5 articles on selling 20" | `20 SP − 20 CP = 5 SP` → `15 SP = 20 CP` → **33⅓%** |
| "loses the SP of 4 articles on selling 20" | `24 SP = 20 CP` → **16⅔% loss** |
| "bought 5 for ₹4 and sold 4 for ₹5" | per piece CP = 0.8, SP = 1.25 → m = 25/16 → **56.25%** |
| "bought 6 for ₹5 and sold 5 for ₹6" | m = 36/25 → **44% profit** |
| "sells at CP but uses 800 g for 1 kg" | weight multiplier = 1000/800 → **25% profit** |
| "sells at CP but gives 20% less" | 800 g diya → **25% profit** |
| "1 free with every 5" | paisa 5 ka, maal 6 → discount 1/6 = **16⅔%**; agar MP = CP → **20% profit** |
| "sold 2/3 at 20% profit, rest at 10% loss" | weighted: `(2×20 + 1×(−10))/3` → **10% profit** |
| "two articles at ₹990 each, 10% profit & 10% loss" | do CP: 900 + 1100 → **1% loss** |
| "MP is 25% above CP, discount 20%" | `1.25 × 0.8 = 1` → **no profit no loss** |
| "had he sold it for ₹50 more, gain would be 15%" | `SP + 50 = 1.15 CP` |
| "A sells to B at 20%, B sells to C at 10%" | chain: `CP × 6/5 × 11/10` |
| "allows discount of ₹120" | absolute → `SP = MP − 120` |
| "profit after giving 10% discount is 8%" | `CP × 1.08 = MP × 0.9` |
| "in the whole transaction" | total CP vs total SP |
| "mixture of ..." (do lots) | do alag CP, phir total |

---

## 4. Live demo — statement se line tak

> "A shopkeeper marks an article 40% above the cost price and allows a discount of 25%. If he sells it for ₹840, what is his profit per cent?"

**Decode (margin likho):**
```
MP = 1.4 CP
SP = 0.75 MP = 840
% = profit on CP
```

**Ab sirf chain multiply:**
`CP × 1.4 × 0.75 = 840` → `CP × 1.05 = 840` → CP = 800 → **5% profit**

Dekho — statement samajh liya to question **ek line** ka reh gaya. Confusion statement ka tha, maths ka nahi.

---

## 5. Jab statement mein koi absolute number hi na ho

Kai statements sirf rishte dete hain:
> "A sells an article to B at 20% profit. B sells it to C at 10% profit. C sells it to D at 5% loss. What is the overall profit/loss per cent?"

Yahan koi ₹ nahi hai → **koi CP maan lo (100)**:
`1.2 × 1.1 × 0.95 = 1.254` → **25.4% profit**.
Rule: **absolute number na ho to 100 maan lo.** Statement decode karte waqt ye likh lo: "sirf ratio, CP = 100".

Ulta case: statement mein sirf ₹ ho aur % na ho → per-unit banao.
> "6 pens for ₹90, sold at 10 for ₹200" → per pen CP 15, SP 20 → m = 4/3 → **33⅓%**.
(Jab tak dono side ki quantity same na ho, seedha ₹ compare karna galti hai — **per unit** par lao.)

---

## 6. Statement ke 8 dhokhe (jinme sab phanste hain)

1. **"each"** — same SP, alag CP. % average nahi, paisa jodna hai.
2. **"gains the SP of 5 articles"** — profit ek *rashi* hai, percentage nahi. Pehle equation banao.
3. **"profit is x% of SP"** — base CP nahi, SP hai. Convert karo: `p/(100−p)`.
4. **"marked above CP + discount"** — do alag base (CP aur MP). Ek hi % mat samjho.
5. **"successive"** — jodna nahi, multiply karna hai.
6. **"remaining/rest"** — 100 − diya hua; assume mat karo ki aadha-aadha hai.
7. **"uses 800 g for 1 kg"** — dhoka CP par nahi, **quantity** par hai.
8. **"had he sold for ₹x more"** — do statements hain, ek hi CP. Do SP banao, ghatana.

---

## 7. 10-minute drill (statement decode, solve nahi)

Har statement ke neeche sirf ye likho — `Q`, `CP`, `SP`, `MP`, kaunsa base, aur ek line ki equation. **Solve mat karo.** 5 din isi drill se statement ki darr khatam ho jaati hai.

1. A man buys 12 bananas for ₹48 and sells them at 15 for ₹75.
2. A shopkeeper marks his goods 30% above CP and gives two successive discounts of 10% and 5%.
3. By selling 25 pens, a man gains the selling price of 5 pens.
4. The SP of 15 chairs is equal to the CP of 18 chairs.
5. A trader sells at cost price but uses a 900 g weight for 1 kg.
6. He sells 3/5 of his stock at 20% profit and the rest at 5% loss.
7. Two watches were sold at ₹1,650 each; one at 10% profit and the other at 10% loss.
8. Had he sold the fan for ₹300 more, he would have gained 15% instead of 5% loss.
9. A gives 1 article free with every 4 purchased.
10. The profit is 20% of the selling price.

<details>
<summary>Decoded key</summary>

1. `Q` dono alag (12 vs 15) → per unit: CP 4, SP 5 → **25%** (bina per-unit kiye ₹48 vs ₹60 compare karna galti hai)
2. `MP = 1.3 CP`, `SP = 0.9 × 0.95 MP` → net `1.3 × 0.855 = 1.1115` → **11.15% profit**
3. `25 SP − 25 CP = 5 SP` → `20 SP = 25 CP` → **25% profit**
4. `15 SP = 18 CP` → **20% profit**
5. weight multiplier `1000/900` → **11 1/9% profit**
6. weighted `(3×20 + 2×(−5))/5 = 50/5` → **10% profit**
7. `CP = 1500 + 1833.33`; SP = 3300 → **1% loss** (x²/100)
8. `SP + 300 = 1.15 CP` aur `SP = 0.95 CP` → `0.2 CP = 300` → **CP = ₹1,500**
9. paisa 4 ka, maal 5 → agar MP = CP to **25% profit** (discount equivalent 20%)
10. `p/(100−p) = 20/80` → **25% on CP**

</details>

---

## 8. Exam-hall habit (yahi asli fix hai)

1. Statement **do baar** padho — pehli baar kahani ke liye, doosri baar **numbers tag karne** ke liye.
2. Har number ke aage `CP/SP/MP/Q` likho. Bina tag kiya number aapko dhokha dega.
3. Jahan `%` mile, wahin bracket mein base likho — `10% (CP par)`.
4. Statement ko **apne shabdon mein ek line** bolo (man mein ya dheere se). Bol nahi pa rahe → abhi decode adhoora hai, wapas padho.
5. Uske baad hi S1–S6 (universal steps) chalao. Sochna band, steps chalao.

> **Yaad rakho:** exam statement ko mushkil nahi banata — wo sirf **chhota** karta hai. Chhota karne ka matlab hota hai: "yeh shabd hataya, matlab ab tumhe samajhna hai". Decoder yahi missing link bharta hai.
