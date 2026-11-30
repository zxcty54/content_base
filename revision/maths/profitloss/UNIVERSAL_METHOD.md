# Profit & Loss — Universal Method
### Ek concept, saare questions (SSC CGL / BPSC / Railway / BSSC)

> Is note ka maqsad: **type-wise formula yaad karna band**. Sirf 6 steps aur ek fraction table. 95% questions inhi se nikal jaate hain, chahe question kaisa bhi ghuma ho.

---

## 0. Poora chapter ek line mein

Har profit–loss question bas yeh keh raha hai:

> **Kisi cheez ka CP (cost) tha, uska SP (sale value) ban gaya — beech mein kuch % ka change hua.**

Aur ek hi rule sab kuch decide karta hai:

> **% hamesha CP par nikalta hai** — jab tak question khud na kahe "SP par" ya "MP par".

Isliye ek hi machine kaafi hai:

```
Final SP = CP × m₁ × m₂ × m₃ × ...
```

yahan har `m` = us stage ka **multiplier** = (100 ± %) ÷ 100

| Situation | Multiplier |
|---|---|
| 20% profit | 120/100 = **6/5** |
| 10% loss | 90/100 = **9/10** |
| 25% discount (MP par) | 75/100 = **3/4** |
| 40% markup (CP par) | 140/100 = **7/5** |

Aur net result:

```
Net profit% = (m₁ × m₂ × ... − 1) × 100
```

Bas itna. "Successive discount", "false weight", "same SP wale do articles", "MP–discount–profit" — sab isi ek machine ke andar aa jaate hain. Alag-alag formula yaad karne ki zaroorat nahi.

> **Statement samajhne mein dikkat ho to:** saath wala `STATEMENT_DECODER.md` padho — wahan har exam phrase ka matlab aur question ko 4 symbols (Q, CP, SP, MP) mein badalne ka tarika hai.

---

## 1. Ek table jo poora chapter aasaan kar deta hai

Percent ko **fraction** mein badalna seekh lo. Fraction se multiply karna 10 guna tez hai.

| % | Fraction | % | Fraction |
|---|---|---|---|
| 50% | 1/2 | 10% | 1/10 |
| 33⅓% | 1/3 | 9 1/11% | 1/11 |
| 25% | 1/4 | 8⅓% | 1/12 |
| 20% | 1/5 | 6⅔% | 1/15 |
| 16⅔% | 1/6 | 6.25% | 1/16 |
| 14 2/7% | 1/7 | 5% | 1/20 |
| 12.5% | 1/8 | 4% | 1/25 |
| 11 1/9% | 1/9 | 2.5% | 1/40 |

**Rule:** profit 25% → m = 5/4. Loss 25% → m = 3/4. Discount 25% → m = 3/4.

> Yaad rakhne ka tarika: "**profit mein 1 jodo, loss/discount mein 1 ghatao**" (fraction ke upar wale number mein).

---

## 2. Universal 6-Step SOP

Har question par **isi order** mein steps chalao. Question ka type dekho hi na — bas steps.

### S1 — Base fix karo
Likho: *"CP kiski? ek piece ki ya poori lot ki?"*
- CP unknown → **CP = 100 units** maan lo (ya 1 unit)
- CP known → seedha number use karo

### S2 — Har % ko multiplier banao
% ko fraction mein badlo, phir `m = 1 ± fraction`.
- Profit → `m = 1 + p`
- Loss → `m = 1 − l`
- Discount → `m = 1 − d` (MP par lagega)

### S3 — Chain multiply karo
Jitne stages hain, sabke `m` multiply karo. Ek hi cheez baar-baar bik rahi ho (A → B → C) to bhi yahi.

```
CP × m₁ × m₂ = final SP
```

### S4 — Quantity / weight / rate normalize karo
Bade lot ka question ho to **per unit** par lao (`÷ quantity`). Isse "x for ₹y", "SP of n = CP of m" sab same line mein aa jaate hain.

### S5 — Total CP vs Total SP (paise mein)
- Profit/loss = SP − CP
- Profit% = (SP − CP)/CP × 100 — **CP par hi divide**

> Same SP wale do articles ho to **% ko average mat karo, paisa jodo.** (Bahut bada trap hai.)

### S6 — Sanity check
- SP > CP → profit (direction sahi?)
- Answer options ke size ke aas-paas hai?
- Discount 40% + 40% = 80% nahi, kam hoga — aisa common-sense check.

---

## 3. Master Table — har question ke liye same format

Question padhte hi ye chhoti table banao:

| Stage | Qty | CP (₹) | SP (₹) | Multiplier |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| **Total** | | | | |

Ye table ban gayi to question **half solve ho chuka** hai. Sach mein — kyunki P&L mein sirf 4 cheezein hoti hain: quantity, CP, SP, %. Jo diya hai usse baaki nikalna hai.

---

## 4. Saare question-types, same 6 steps se

### Type A — CP pata nahi, SP aur % diya hai
> SP = ₹720, profit 20%. CP?

S2: m = 6/5. S3: `CP × 6/5 = 720` → **CP = 720 × 5/6 = ₹600**.

### Type B — CP diya, SP nikalna hai
> CP = ₹480, profit 12.5%.

m = 9/8 → SP = 480 × 9/8 = **₹540**.

### Type C — dono diye, % nikalna hai
> CP 400, SP 460.

m = 460/400 = 23/20 → p = 3/20 = **15%**.

### Type D — same cheez, do different SP (same CP)
> ₹720 mein bechne par 10% loss. 15% profit ke liye kitne mein bechun?

CP same → **SP seedha m ke proportional** hai.
10% loss ka m = 90/100, 15% profit ka m = 115/100 → ratio **90 : 115**.
SP₂ = 720 × 115/90 = **₹920**.
(CP = 800, to 800 ka 115% = 920 — dono raaste same.)

### Type E — Chain: A → B → C
> A, B ko 20% profit par becha; B ne C ko 10% profit par. C ne ₹660 diya. A ka CP?

S3: m = 6/5 × 11/10 = 66/50 = 33/25
`CP × 33/25 = 660` → CP = 660 × 25/33 = **₹500**.
Check: 500 → 600 → 660 ✓

### Type F — MP → discount → profit (3-stage chain)
> MP ₹800, 20% discount, 25% profit. CP?

`SP = 800 × 4/5 = 640`, `CP = 640 ÷ 5/4 = 512` → **₹512**.
Ek line: `CP × 5/4 = MP × 4/5`.

### Type G — kitna discount dein ki target profit mile
> CP ₹500, MP ₹700, 12% profit chahiye.

S5 se required SP = 500 × 28/25 = ₹560
Discount = 700 − 560 = ₹140 → **140/700 = 20%**.

### Type H — same SP, ek par profit ek par loss (sabse bada trap)
> Do articles, har ek ₹990 mein becha. Ek par 10% profit, doosre par 10% loss. Net?

**% average mat karo.** Paisa jodo:
- CP₁ = 990 ÷ 11/10 = ₹900
- CP₂ = 990 ÷ 9/10 = ₹1,100
- Total CP = 2,000, Total SP = 1,980 → **1% loss**.

Yahi se ek general baat khud nikal aati hai: same SP par x% profit aur x% loss → hamesha **loss = x²/100 %**. Isko yaad karne ki zaroorat nahi, 10 second mein nikala ja sakta hai. (Isi tarah same CP par x% profit aur x% loss → **no profit no loss**.)

### Type I — kuch hissa profit par, kuch loss par
> 2/3 maal 20% profit par, 1/3 maal 10% loss par. Overall?

Ye **weighted average** hai (alligation bhi yahi hai):
`(2 × 20 + 1 × (−10)) / 3 = 30/3 = +10%` → **10% profit**.
Rule: multiplier ko quantity se weight karo, phir total quantity se divide.

### Type J — per unit / "x for ₹y" / "SP of n = CP of m"
> 12 pen ₹180 mein. 20% profit par 15 pen ka SP?

S4: per pen CP = 15 → per pen SP = 18 → 15 pen = **₹270**.

> 10 article ka SP = 12 article ka CP. Profit%?

`10 × SP = 12 × CP` → SP/CP = 6/5 → **20%**.

### Type K — dishonest dealer / false weight
> CP par bechta hai par 1 kg ki jagah 800 g deta hai.

S1 ka base badlo: **jo maal wo deta hai = uska CP**, jo charge karta hai = SP.
CP = 800 g ka, SP = 1000 g ka → m = 1000/800 = 5/4 → **25% profit**.

Agar saath mein CP se 20% markup bhi ho (800 g dete hue): m = 6/5 × 5/4 = 3/2 → **50% profit**.
Aur agar 900 g deta ho: m = 6/5 × 10/9 = 4/3 → **33⅓% profit**.
(Yahan weight ka ratio khud ek multiplier hai — koi alag formula yaad karne ki zaroorat nahi.)

### Type L — buy x get y free / successive discount
> "5 kharido 1 free" — equivalent discount?

Wo 6 cheezein le ja raha hai, paisa 5 ka de raha hai → `m = 5/6` → discount = **16⅔%**.

> 10% aur 20% discount?

`0.9 × 0.8 = 0.72` → **28%** (30% nahi!).

### Type M — profit, SP ka % diya hai (CP ka nahi)
> Profit, SP ka 20% hai. CP par profit%?

S2: `profit/SP = 1/5` → CP : SP = 4 : 5 → profit on CP = 1/4 = **25%**.
General: SP par p% → CP par `p/(100−p) × 100`.

---

## 5. Traps jo har exam mein aate hain

1. **% ka base:** "20% profit" → CP par. "20% discount" → MP par. Question "profit is 20% of SP" kahe to base badal chuka hai.
2. **Successive discount add nahi hota:** 10% + 20% = 28%, 30% nahi.
3. **Same SP, x% profit + x% loss → net loss** (x²/100). Same CP → no profit no loss. Confuse mat karo.
4. **% ko average karna galat hai** jab paisa (CP/SP) same na ho. Hamesha paisa jodo, phir % nikalo.
5. **Chain mein har % apne CP par** lagta hai — pehle wale SP par nahi.
6. **Dishonest dealer ka profit** "jo diya" ke hisaab se hota hai, "jo dikhaya" ke hisaab se nahi.
7. **Markup aur profit alag hain:** markup CP par, discount MP par. `1.4 × 0.75 = 1.05` → 5% profit, 15% nahi.
8. **Option elimination:** SP > CP ho to loss wale options turant cut. 25% profit ka answer CP ka 1.25 guna hi ho sakta hai.

---

## 6. Question dekh kar 10 second mein rasta chuno

Teen sawaal khud se poocho:

1. **CP pata hai?** → haan: multiply karo. Nahi: divide karo. (Bas itna.)
2. **Ek hi cheez ek se zyada baar bik rahi hai?** → chain, multipliers multiply.
3. **Same SP ya same CP ka zikr hai?** → units/LCM banao, **paisa jodo**, % average mat karo.

Iske baad seedha S1–S6. Sochna band, steps chalao. Yahi "proven tarika" hai — dimaag ko type pehchanne mein mat lagao, steps pe lagao.

---

## 7. Speed rules (exam hall ke liye)

- **10% rule:** kisi bhi number ka 10% = decimal shift. 15% = 10% + 5% (aadha).
- **Fraction pehle, decimal baad mein:** 12.5% ko 0.125 se multiply karne se accha 1/8 se karo.
- **CP = 100 maan lo** jab bhi CP unknown ho aur options % mein hon — algebra hi khatam.
- **LCM trick:** same SP wale questions mein SP ko 100 ya LCM maan lo, CP seedha aa jaayega.
- **Answer ka size pehle andazo:** 20% profit ka matlab SP ≈ CP ka 1.2 guna. Options mein 5 guna wala answer ho to calculation galat hai.
- **Do stages se zyada ho to ek hi line likho:** `CP × 6/5 × 11/10 = 660`. Steps likhne mein time waste na karo.

---

## 8. 21-din ka practice plan

| Din | Kaam | Focus |
|---|---|---|
| 1–3 | Sirf Type A, B, C (25 Q/din) | multiplier banana |
| 4–6 | Type D, E (chain) | multiply karna |
| 7–9 | Type F, G (MP–discount) | 3-stage chain |
| 10–12 | Type H, I (same SP / part-loss) | paisa jodna |
| 13–15 | Type J, K, L | per unit + weight |
| 16–18 | Mixed 30 Q, 45 second/question | speed |
| 19–21 | Full mock ke P&L section + galti ki list | accuracy |

**Error log (sabse important):** har galat question ke saamne likho — *kaunsa step toota?* S1 (base galat), S2 (multiplier ulta), S4 (quantity normalize nahi kiya), S5 (% average kar diya). 20 questions ke baad aapko apna hi pattern dikh jaayega, aur wahi 1–2 galtiyan theek karni hongi — poora chapter dobara padhne ki zaroorat nahi.

---

## 9. Self-test (10 questions, 8 minute)

1. CP ₹1,250, profit 12%. SP?
2. SP ₹5,280, loss 12%. CP?
3. ₹840 ka article ₹924 mein becha. Profit%?
4. Successive profit 25% aur 20%. Net profit%?
5. MP ₹2,000 par 10% aur 20% discount. SP aur single equivalent discount?
6. CP ₹800, MP ₹1,000, discount 12%. Profit%?
7. Do articles, har ek ₹2,200 mein. Ek par 10% profit, doosre par 10% loss. Net?
8. Dukandaar CP se 40% upar mark karta hai, 25% discount deta hai. Profit%?
9. CP par bechta hai par 1 kg ki jagah 750 g deta hai. Profit%?
10. Profit, SP ka 20% hai. CP par profit%?

<details>
<summary>Answers</summary>

1. 1,250 × 28/25 = **₹1,400**
2. 5,280 × 25/22 = **₹6,000**
3. 84/840 = **10%**
4. 5/4 × 6/5 = 3/2 → **50%**
5. SP = 2000 × 0.9 × 0.8 = **₹1,440**; discount = **28%**
6. SP = 880 → 80/800 = **10%**
7. CP = 2,000 + 2,444.44 → SP 4,400 < CP 4,444.44 → **1% loss** (x²/100)
8. 7/5 × 3/4 = 21/20 → **5% profit**
9. 250/750 = **33⅓%**
10. 20/80 = **25%**

</details>

---

## 10. Ek-page revision card (exam se pehle 60 second)

```
SP = CP × m₁ × m₂ ...
m = (100 ± %)/100        profit → +, loss/discount → −
% hamesha CP par (discount MP par)
Net% = (product of m − 1) × 100

CP unknown → divide.  CP known → multiply.
Chain → multiply.      Same SP/CP → paisa jodo.
Weight/quantity → multiplier hi hai (1000/800 etc.)
Profit on SP ka p% → CP par p/(100−p) × 100
```

Yahi poora chapter hai. Baaki sirf practice hai.
