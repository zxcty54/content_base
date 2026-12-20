# Physics Practice vs BPSC AEDO Prelims — Audit

**Date:** 13 October 2026  
**Scope:** `revision/static/physics/` (800 Q) vs `sectional_mock/bpsc/aedo/prelims/set1–5.json` (644 Q; **21 physics-tagged**, pre-fix 22)  
**Question:** Kya yah physics practice BPSC AEDO prelims ke liye sahi hai?

> **Update (13 Oct 2026):** Neeche ka analysis **pre-fix snapshot** hai. 13 physics tag issues commit **`7c01e13`** me fix ho chuke hain. Ab physics-tagged Q **21** hain (acid rain wala Q chemistry me chala gaya). Poore 644 Q me **85 non-physics Q** ke tags registry me nahi hain (**67 unique legacy tags**) — wo is fix ke scope se bahar hain.

---

## 1. Seedha verdict

| Layer | Score | Verdict |
|---|---:|---|
| Content quality / correctness | **8.5/10** | Achha, structured, duplicate-free |
| AEDO syllabus topic coverage | **8/10** | Major topics cover hain; kuch direct device/numerical items missing |
| AEDO **exam-format** fit | **3/10** | 4 options vs 5, E option nahi, negative marking/timer nahi, difficulty metadata nahi |
| AEDO ROI / priority fit | **5/10** | Physics AEDO me sirf ~4–5 Q/paper; 800 Q iska 160+ papers ke barabar hai |
| **Overall as AEDO physics practice** | **6/10** | **Concept revision ke liye haan; AEDO simulation ke liye nahi** |

**Ek line me:** Aapka physics bank quality-wise achha hai, lekin AEDO ke paper ke hisaab se **format aur priority dono mismatch** hain. Isse concept revise karo, isse AEDO ka physics section simulate mat karo.

---

## 2. AEDO me physics ka actual weight

Current 5 prelims sets ka data (pre-fix snapshot; 13 tags fix ke baad physics 21, chemistry 22):

| Set | Total Q | Physics Q (pre-fix) | Science Q (Phy+Chem+Bio) | Physics share |
|---|---:|---:|---:|---:|
| set1 | 128 | 2 | 12 | 1.6% |
| set2 | 127 | 5 | 14 | 3.9% |
| set3 | 131 | 6 | 17 | 4.6% |
| set4 | 127 | 5 | 17 | 3.9% |
| set5 | 131 | 4 | 16 | 3.1% |
| **Total** | **644** | **22** | **76** | **3.4%** |

- AEDO blueprint me **Science = 15/150** (10%), jisme physics ka share roughly **1/3 = ~5 Q**.
- Current sets me physics **4–5 Q per paper** — yeh blueprint se aligned hai.
- **800 static physics Q ≈ 160–180 AEDO papers ka physics volume.** Exam me 4–5 marks ke liye 800 Q karna ROI ke hisaab se over-investment hai, jab History/Polity/Geography/Economy ka weight kaafi zyada hai.
- Iska matlab bank kharab nahi — bas ise **reference bank** ki tarah use karo, “poora khatam karna hai” target ki tarah nahi.

---

## 3. Sabse bada gap: exam format

| Parameter | Static physics bank | AEDO prelims mock | Fit |
|---|---|---|---|
| Options per question | **4** (800/800) | **5** (A–E, 22/22) | ❌ |
| 5th option | Nahi | **E = Not Attempted** | ❌ |
| Skip index | Nahi | `skip_index: 4` | ❌ |
| Negative marking | Nahi | **+1, −1/3; blank bhi −1/3** | ❌ |
| Difficulty field | **0/800** | `E/M/H` (22/22) | ❌ |
| Options bilingual | **113/800** me Hindi parentheses; **687/800 English-only** | `oe` + `oh`, 22/22 | ⚠️ |
| Stems bilingual | Haan (`qe` + `qh`) | Haan (`qe` + `qh`) | ✅ |
| Timer / exam mode | Static practice | 120 min full paper | ⚠️ |

AEDO me **E mark karna compulsory** hai; blank chhodne par bhi 1/3 cut hota hai. 4-option static bank se yeh habit nahi banegi. Isliye static bank ko **learn/practice mode** me rakho, exam simulation ke liye 5-option set chahiye.

---

## 4. Kya achha hai

1. **800 Q / 14 chapters** — measurement, motion, light, electricity, magnetism, sound, heat, work-energy, fluids, wave optics, modern, semiconductor, applied, misc.
2. **AEDO ke physics topics ka concept-level coverage** mostly hai (pre-fix 22 items) — units, kinematics, mirror/lens, Snell, magnification, fuse, sound, n-type, EMF, thermistor-type devices, nuclear fusion, instruments.
3. **224 HOTS / 800 (28%)**, jisme **42 assertion–reason + 42 statement-based** — AEDO GS ka ~30% statement/conceptual nature ke liye useful.
4. **0 exact duplicate stems**, **0 duplicate `qh`**, key balance **196/206/204/194** (A/B/C/D).
5. **AEDO mocks ke saath 0 exact duplicate**; maximum near-similarity sirf **0.56** (generic “SI unit” type overlap).
6. Stems average **~83 characters**, 367/800 short (<70 chars) — easy/direct layer bhi maujood hai, sirf lengthy HOTS nahi.
7. Bilingual stems aur Hinglish explanations consistent hain.

---

## 5. Gaps, priority order me

### Gap 1 — 4 options vs 5 (highest impact)
Static bank AEDO ka **option-E / skip discipline** nahi sikhata. Negative marking ke saath yeh serious mismatch hai.

### Gap 2 — Numerical practice weak / under-represented
AEDO physics ke pre-fix 22 Q (ab 21) me **2 numerical** hain:
- concave mirror, `f = 10 cm`, same-size real image → object at **20 cm (2f)**
- convex lens, `f = 25 cm` → power **+4 D**

Static bank me numerical **bilkul zero nahi** hain — purane chapters me **~10 calculation-based Q (1.25%)** hain:
- 2 HP → watt; 1 kWh → joule
- self-inductance `L = Φ/I`
- refractive index reciprocal
- lens power combinations (2 Q)
- beat period from 256/260 Hz
- dB increase for intensity ×100
- mass/weight on Moon
- quarter-circle displacement

Yeh **legacy items** hain; naye BPSC/HOTS batches me numericals nahi hain. Phir bhi AEDO me numerical share **2/22 (9%)** hai, aur wahan ke numerical **lens/mirror formula, power, kinematics, electricity** se aate hain — static bank ke unit-conversion items se nahi. Isliye numerical gap **zero nahi, under-represented aur wrong type** hai. Inhe static bank me aur mat milao — alag **AEDO numerical mini-set** banao; agar strict “no numerical” rule hai to legacy 10 items ko bhi alag numerical file me shift kar sakte hain.

### Gap 3 — Kuch direct device/definition items missing
Exact stem search ke hisaab se:

| AEDO-style item | Static bank me direct Q? | Note |
|---|---|---|
| Electric motor converts electrical → mechanical | ❌ (motor sirf explanations/options me) | Standard easy Q |
| Thermistor / temperature sensor | ❌ | Semiconductor applied |
| Impulse = F×t = Δp | ❌ (impulse sirf distractor me) | Mechanics |
| Conductance vs conductivity units | ❌ (sirf semiconductor conductivity ka assertion) | Current electricity |
| Hydrogen bomb = fusion vs atom bomb = fission | ❌ (fusion concept hai, bomb comparison nahi) | Modern physics |
| SI base quantities count (7) | ⚠️ (base units hain, “7 base quantities” nahi) | Measurement |
| Lens/mirror numerical | ❌ | Numerical gap |
| Sphygmomanometer | ❌ | Instrument matching |

Yeh 6–8 items hi hain; poora bank dobara banane ki zaroorat nahi. Ek **20–25 Q bridge set** kaafi hai.

### Gap 4 — Difficulty metadata nahi
AEDO blueprint: Science me **6 Easy + 6 Moderate + 3 Hard**. Static bank me `difficulty` field hi nahi, isliye app E/M/H filter ya analytics nahi de sakta. AEDO mocks me distribution **9 E / 9 M / 4 H** (41/41/18) hai — static bank ka actual mix isse milta-julta ho sakta hai, par **measure nahi kar sakte**.

### Gap 5 — Bilingual options inconsistent
- AEDO: **22/22** questions me `oe` (English) + `oh` (Hindi) parallel options.
- Static: **113/800** me Hindi parentheses; **687/800** options English-only.

Hindi-medium AEDO aspirant ke liye yeh exam-faithful nahi hai. Stems bilingual hain, options nahi.

### Gap 6 — AEDO mocks ke tag/quality defects (tags fixed)
Yeh aapke static bank ka dosh nahi, lekin audit me mila:

- **Fix ho chuka (commit `7c01e13`):** 7/22 invalid aur 6/22 semantic mis-tags ko valid tags se replace kiya. Neeche historical detail aur applied corrections hain.
- **7/22 physics tags invalid the** — `topic_tags.json` me maujood nahi:
  `physics.optics` (×2), `physics.sound`, `physics.electricity`, `physics.laws_of_motion`, `physics.electromagnetism`, `physics.units_and_measurement`.
- **6/22 semantically wrong tags**:
  - Acid rain → `physics.mechanics.work_energy_power` (yeh chemistry/environment Q hai)
  - n-type doping → `physics.measurement.units_and_instruments`
  - Thermistor → `physics.electricity.current_electricity`
  - Hydrogen bomb → `physics.measurement.units_and_instruments`
  - Conductance → `physics.electricity.electrostatics`
  - EMF/terminal pd → `physics.electricity.electrostatics`
- **1 question physics nahi hai** — acid rain wala Q chemistry/environment hai. Isliye effective physics **22 nahi, 21**.
- **Thermistor Q ke distractors absurd hain** (“magnetic levitation inside vacuum tubes”, “sound waves into HVDC”) — blueprint ke “plausible distractors” rule ke against.
- Kuch explanations thin/repetitive hain; kuch difficulty tags questionable hain (e.g. displacement/distance ratio ko `H` tag, jabki yeh basic definition hai).

**Tag correction table (applied in `7c01e13`):**

| Set | Item | Current | Correct |
|---|---|---|---|
| set1 | Concave mirror numerical | `physics.optics` | `physics.optics.light_and_optics` |
| set2 | Sound in vacuum | `physics.sound` | `physics.waves.sound_and_wave_motion` |
| set2 | Electric fuse | `physics.electricity` | `physics.electricity.current_electricity` |
| set2 | Acid rain | `physics.mechanics.work_energy_power` | chemistry/environment tag (registry me dedicated tag nahi) |
| set3 | Newton’s third law | `physics.laws_of_motion` | `physics.mechanics.force_and_motion` |
| set3 | n-type doping | `physics.measurement.units_and_instruments` | `physics.semiconductor.semiconductor_devices` |
| set3 | Electric motor | `physics.electromagnetism` | `physics.magnetism.magnetic_fields` |
| set4 | SI unit of pressure | `physics.units_and_measurement` | `physics.measurement.units_and_instruments` |
| set4 | Thermistor | `physics.electricity.current_electricity` | `physics.semiconductor.semiconductor_devices` |
| set4 | Hydrogen bomb | `physics.measurement.units_and_instruments` | `physics.modern.nuclear_physics` |
| set4 | Lens power numerical | `physics.optics` | `physics.optics.light_and_optics` |
| set5 | Conductance/conductivity | `physics.electricity.electrostatics` | `physics.electricity.current_electricity` |
| set5 | EMF/terminal pd | `physics.electricity.electrostatics` | `physics.electricity.current_electricity` |

---

## 6. AEDO ke liye chapter priority

22 physics Q ke topic hits aur blueprint ke hisaab se:

| Priority | Chapters | Reason |
|---|---|---|
| **1 — pehle** | Measurement & units, Motion, Light/Optics, Electricity | AEDO me sabse zyada direct Q; numerical bhi yahin se |
| **2 — defaults** | Heat, Sound, Work–Energy–Power, Fluids | Syllabus me hain, mock me kam |
| **3 — one pass** | Magnetism, Modern physics, Semiconductor | Low weight; sirf standard definitions/devices |
| **4 — reference only** | Applied, Misc, Wave optics | Concept clarity ke liye, ratne ke liye nahi |

**Static bank me sabse zyada overrepresented:** Magnetism **94 Q** (AEDO me ~1–2 Q), Light **121 Q** (AEDO me ~5 Q), Sound **51 Q** (AEDO me ~1 Q). Yeh galat nahi, par AEDO ke liye time allocation ke hisaab se heavy hai.

---

## 7. Fix plan (agar aage badhana ho)

1. **Static bank ko waise hi rehne do.** 800 Q ka quality kaam ho chuka; isme aur numerical/5-option mix karke ise corrupt mat karo. Agar strict “no numerical” rule hai to legacy ~10 calculation items ko alag numerical file me shift karo — naye items static bank me mat daalo.
2. **Alag AEDO-format physics sectional banao** — 40 Q (ya 5 sets × 8 Q):
   - `oe` + `oh` bilingual options
   - 5 options, 5th = “Not Attempted”
   - `difficulty: E/M/H`
   - `skip_index: 4`
   - +1 / −1/3 marking, 120-min paper ke andar
3. **25-Q numerical bridge set** (alag file, static bank ke bahar):
   - lens/mirror formula & power (5–6)
   - kinematics (5)
   - work–power–energy (4)
   - Ohm’s law / EMF-terminal pd (4)
   - heat/calorimetry (3)
   - units/conversions (3)
4. **AEDO mock tags fix karo** — upar ki table ke hisaab se; isse app analytics aur chapter mapping sahi hoga.
5. **App me 5-option renderer + E skip + negative marking** verify karo; static bank ko “learn mode” me chalao, full mock ko “exam mode” me.
6. **Bihar/History/Polity/Geography** par time bachao — physics AEDO me 4–5 marks ka hi hai.

---

## 8. Bottom line

> **Concept practice ke liye:** Haan, 800-Q bank achha hai — quality, coverage aur duplication control sab theek hai.  
> **AEDO exam practice ke liye:** Nahi, yeh alone sufficient nahi — 4-option format, no E, no negative marking, no difficulty, aur numerical practice weak/wrong-type hai.  
> **Best use:** 800 me se ~150–200 high-yield Q select karke revision karo; AEDO ke liye alag 40-Q 5-option bilingual physics sectional + 25-Q numerical bridge banao.  
> **AEDO mocks ke 13/22 physics tag issues fix ho chuke hain** (`7c01e13`); poore 644 Q me **85 non-physics Q** ke tags registry me nahi hain (**67 unique legacy tags**).

**Net score: 6/10 as AEDO physics practice; 8.5/10 as a standalone physics concept bank.**
