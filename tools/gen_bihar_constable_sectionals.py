"""Generate Bihar Police Constable maths and reasoning sectional banks.

Matric-level, text-only, bilingual, 5 sets x 30 questions per subject.
"""
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "sectional_mock" / "bihar_constable"
TAGS = set(json.load(open(ROOT / "revision" / "topic_tags.json"))["tags"])

MONEY = lambda n: f"₹{n:,}"


def ordinal(n):
    if 10 <= n % 100 <= 20:
        suf = "th"
    else:
        suf = {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suf}"


def clean_opts(correct, distractors):
    out = []
    for x in [correct] + list(distractors):
        x = str(x)
        if x not in out:
            out.append(x)
    seed = 1
    while len(out) < 4:
        cand = f"{correct} + {seed}" if correct.lstrip("-").isdigit() else f"{correct} ({seed})"
        if cand not in out:
            out.append(cand)
        seed += 1
    return out[:4]


def item(qe, qh, correct, distractors, exp, tag, diff, trans=None, numeric=True):
    assert tag in TAGS, tag
    opts = clean_opts(correct, distractors)
    trans = trans or {}
    hopts = [trans.get(x, x) for x in opts]
    return {
        "qe": qe,
        "qh": qh,
        "correct": correct,
        "options": opts,
        "hoptions": hopts,
        "e": exp,
        "topic_tag": tag,
        "difficulty": diff,
    }


def finish(raw, idx):
    target = idx % 4
    others = [x for x in raw["options"] if x != raw["correct"]]
    hmap = dict(zip(raw["options"], raw["hoptions"]))
    opts = others[:target] + [raw["correct"]] + others[target:]
    hopts = [hmap[x] for x in opts]
    return {
        "p_id": "",
        "qe": raw["qe"],
        "qh": raw["qh"],
        "oe": opts,
        "oh": hopts,
        "a": target,
        "e": raw["e"],
        "topic_tag": raw["topic_tag"],
        "difficulty": raw["difficulty"],
    }


def math_slots(r, s):
    out = []
    n = lambda a, b, step=1: r.randrange(a, b + 1, step)

    # 1 percentage of a number
    x = r.choice([15, 20, 25, 30, 40, 50, 60, 75])
    N = 400 + (s - 1) * 400 + r.randrange(0, 300, 100)
    ans = N * x // 100
    out.append(item(
        f"What is {x}% of {N}?", f"{N} का {x}% कितना है?", str(ans),
        [str(ans + 20), str(ans - 20), str(ans + 40)],
        f"Step 1: {x}% ko {x}/100 likho. Step 2: {N} x {x}/100 = {ans}. Atah, sahi vikalp '{ans}' hai.",
        "maths.percentage.percentage_problems", "E"))

    # 2 whole from percentage
    x = r.choice([20, 25, 40, 50])
    N = 500 + (s - 1) * 300 + r.randrange(0, 200, 100)
    A = N * x // 100
    out.append(item(
        f"If {x}% of a number is {A}, what is the number?",
        f"यदि किसी संख्या का {x}% = {A} है, तो वह संख्या कितनी है?",
        str(N), [str(A), str(N + 100), str(N - 100)],
        f"Step 1: Number = {A} x 100/{x}. Step 2: Number = {N}. Atah, sahi vikalp '{N}' hai.",
        "maths.percentage.percentage_problems", "E"))

    # 3 percentage increase
    old = 200 + (s - 1) * 200 + r.randrange(0, 100, 100)
    p = r.choice([10, 15, 20, 25, 50])
    new = old * (100 + p) // 100
    out.append(item(
        f"The price of an article increases from ₹{old} to ₹{new}. What is the percentage increase?",
        f"किसी वस्तु का मूल्य ₹{old} से बढ़कर ₹{new} हो जाता है। प्रतिशत वृद्धि कितनी है?",
        f"{p}%", [f"{p + 5}%", f"{p - 5}%", f"{p + 10}%"],
        f"Step 1: Increase = {new} - {old} = {new-old}. Step 2: {new-old} x 100/{old} = {p}%. Atah, sahi vikalp '{p}%' hai.",
        "maths.percentage.percentage_problems", "E"))

    # 4 score percentage
    total = 100
    p = [40, 55, 60, 70, 75][s - 1]
    marks = total * p // 100
    out.append(item(
        f"A student scored {marks} marks out of {total}. What percentage did the student score?",
        f"एक विद्यार्थी ने {total} में से {marks} अंक प्राप्त किए। उसका प्रतिशत कितना है?",
        f"{p}%", [f"{p + 5}%", f"{p - 5}%", f"{p + 10}%"],
        f"Step 1: Percentage = {marks} x 100/{total}. Step 2: {marks} x 100/{total} = {p}%. Atah, sahi vikalp '{p}%' hai.",
        "maths.percentage.percentage_problems", "E"))

    # 5 ratio share
    m, k = r.choice([(2, 3), (3, 4), (4, 5), (5, 7)])
    total = (m + k) * (100 * s)
    share = total * m // (m + k)
    out.append(item(
        f"₹{total} is divided between A and B in the ratio {m}:{k}. What is A's share?",
        f"₹{total} को A और B के बीच {m}:{k} के अनुपात में बाँटा जाता है। A का हिस्सा कितना है?",
        MONEY(share), [MONEY(total - share), MONEY(share + 200), MONEY(share - 200)],
        f"Step 1: Total parts = {m}+{k} = {m+k}. Step 2: A's share = {total} x {m}/{m+k} = {share}. Atah, sahi vikalp '{MONEY(share)}' hai.",
        "maths.ratio.ratio_and_proportion_problems", "E"))

    # 6 ratio larger
    m, k = r.choice([(3, 5), (4, 7), (5, 9), (2, 5)])
    unit = 20 + (s - 1) * 10 + r.randrange(0, 5)
    total = (m + k) * unit
    larger = total * max(m, k) // (m + k)
    out.append(item(
        f"The ratio of two numbers is {m}:{k} and their sum is {total}. What is the larger number?",
        f"दो संख्याओं का अनुपात {m}:{k} है और उनका योग {total} है। बड़ी संख्या कौन-सी है?",
        str(larger), [str(total - larger), str(larger + unit), str(larger - unit)],
        f"Step 1: Total parts = {m+k}. Step 2: Larger number = {total} x {max(m,k)}/{m+k} = {larger}. Atah, sahi vikalp '{larger}' hai.",
        "maths.ratio.ratio_and_proportion_problems", "E"))

    # 7 average of five
    nums = [n(10, 90) + s * 5 for _ in range(5)]
    total = sum(nums)
    nums[4] += (-total) % 5
    avg = sum(nums) // 5
    out.append(item(
        f"Find the average of {', '.join(map(str, nums))}.",
        f"{', '.join(map(str, nums))} का औसत ज्ञात करें।",
        str(avg), [str(avg + 2), str(avg - 2), str(avg + 5)],
        f"Step 1: Sum = {sum(nums)}. Step 2: Average = {sum(nums)}/5 = {avg}. Atah, sahi vikalp '{avg}' hai.",
        "maths.average.average_problems", "E"))

    # 8 average after replacement
    n_num = 10
    avg0 = 20 + s * 2
    x = 10 + s
    y = 30 + s
    total0 = n_num * avg0
    new_total = total0 - x + y
    if new_total % n_num:
        y += (-new_total) % n_num
        new_total = total0 - x + y
    new_avg = new_total // n_num
    out.append(item(
        f"The average of {n_num} numbers is {avg0}. If the number {x} is replaced by {y}, what is the new average?",
        f"{n_num} संख्याओं का औसत {avg0} है। यदि संख्या {x} को {y} से बदल दिया जाए, तो नया औसत क्या होगा?",
        str(new_avg), [str(avg0), str(new_avg + 1), str(new_avg - 1)],
        f"Step 1: Old total = {n_num} x {avg0} = {total0}. Step 2: New total = {total0} - {x} + {y} = {new_total}. Step 3: New average = {new_total}/{n_num} = {new_avg}. Atah, sahi vikalp '{new_avg}' hai.",
        "maths.average.average_problems", "M"))

    # 9 profit percent
    cp = 200 + (s - 1) * 200 + r.randrange(0, 100, 100)
    p = r.choice([10, 12, 15, 20, 25])
    sp = cp * (100 + p) // 100
    out.append(item(
        f"An article bought for ₹{cp} is sold for ₹{sp}. What is the profit percentage?",
        f"₹{cp} में खरीदी गई वस्तु ₹{sp} में बेची जाती है। लाभ प्रतिशत कितना है?",
        f"{p}%", [f"{p + 2}%", f"{p - 2}%", f"{p + 5}%"],
        f"Step 1: Profit = {sp} - {cp} = {sp-cp}. Step 2: Profit% = {sp-cp} x 100/{cp} = {p}%. Atah, sahi vikalp '{p}%' hai.",
        "maths.profit_and_loss.profit_loss_problems", "E"))

    # 10 discount
    mp = 400 + (s - 1) * 300 + r.randrange(0, 100, 100)
    d = r.choice([10, 15, 20, 25, 30])
    sp = mp * (100 - d) // 100
    out.append(item(
        f"The marked price of an article is ₹{mp}. After a discount of {d}%, what is its selling price?",
        f"किसी वस्तु का अंकित मूल्य ₹{mp} है। {d}% छूट के बाद उसका विक्रय मूल्य कितना होगा?",
        MONEY(sp), [MONEY(mp - sp), MONEY(sp + 50), MONEY(sp - 50)],
        f"Step 1: Discount = {d}% of {mp} = {mp*d//100}. Step 2: SP = {mp} - {mp*d//100} = {sp}. Atah, sahi vikalp '{MONEY(sp)}' hai.",
        "maths.discount.discount_problems", "E"))

    # 11 simple interest
    p0 = 2000 * s
    rate = [5, 8, 10, 12, 6][s - 1]
    t = [2, 3, 4, 2, 5][s - 1]
    si = p0 * rate * t // 100
    out.append(item(
        f"Find the simple interest on ₹{p0} at {rate}% per annum for {t} years.",
        f"₹{p0} पर {rate}% वार्षिक दर से {t} वर्ष का साधारण ब्याज ज्ञात करें।",
        MONEY(si), [MONEY(si + 100), MONEY(si - 100), MONEY(p0 + si)],
        f"Step 1: SI = P x R x T/100. Step 2: SI = {p0} x {rate} x {t}/100 = {si}. Atah, sahi vikalp '{MONEY(si)}' hai.",
        "maths.simple_interest.simple_interest_problems", "E"))

    # 12 compound interest
    p0 = 10000 * s + 5000
    rate = 10 if s % 2 else 20
    ci = p0 * ((100 + rate) ** 2) // 10000 - p0
    out.append(item(
        f"Find the compound interest on ₹{p0} at {rate}% per annum for 2 years.",
        f"₹{p0} पर {rate}% वार्षिक दर से 2 वर्ष का चक्रवृद्धि ब्याज ज्ञात करें।",
        MONEY(ci), [MONEY(p0 * rate * 2 // 100), MONEY(ci + 100), MONEY(ci - 100)],
        f"Step 1: Amount = {p0} x (1 + {rate}/100)^2 = {p0+ci}. Step 2: CI = {p0+ci} - {p0} = {ci}. Atah, sahi vikalp '{MONEY(ci)}' hai.",
        "maths.compound_interest.compound_interest_problems", "M"))

    # 13 work together
    x, y = [(10, 15), (12, 24), (24, 48), (15, 30), (18, 36)][s - 1]
    days = x * y // (x + y)
    out.append(item(
        f"A can do a work in {x} days and B in {y} days. Working together, in how many days will they finish it?",
        f"A एक काम {x} दिनों में और B {y} दिनों में कर सकता है। साथ मिलकर वे इसे कितने दिनों में पूरा करेंगे?",
        f"{days} days", [f"{days+2} days", f"{days-2} days", f"{x+y} days"],
        f"Step 1: One day work = 1/{x} + 1/{y} = {(x+y)//__import__('math').gcd(x+y,x*y)}/{(x*y)//__import__('math').gcd(x+y,x*y)}. Step 2: Time = {days} days. Atah, sahi vikalp '{days} days' hai.",
        "maths.time_and_work.time_and_work_problems", "M"))

    # 14 work remaining
    together, a = [(6, 10), (8, 12), (10, 15), (6, 12), (12, 20)][s - 1]
    b = together * a // (a - together)
    out.append(item(
        f"A and B together finish a work in {together} days. A alone can finish it in {a} days. In how many days can B alone finish it?",
        f"A और B मिलकर एक काम {together} दिनों में पूरा करते हैं। A अकेला इसे {a} दिनों में पूरा कर सकता है। B अकेला इसे कितने दिनों में पूरा करेगा?",
        f"{b} days", [f"{a-together} days", f"{a+together} days", f"{b+5} days"],
        f"Step 1: B's one day work = 1/{together} - 1/{a}. Step 2: B alone = {b} days. Atah, sahi vikalp '{b} days' hai.",
        "maths.time_and_work.time_and_work_problems", "M"))

    # 15 train pole
    speed, t = [(36, 10), (54, 14), (72, 15), (36, 15), (54, 10)][s - 1]
    length = speed * 5 * t // 18
    out.append(item(
        f"A train {length} m long is running at {speed} km/h. How long will it take to pass a pole?",
        f"{length} मीटर लंबी ट्रेन {speed} किमी/घंटा की गति से चल रही है। खंभे को पार करने में कितना समय लगेगा?",
        f"{t} seconds", [f"{t+2} seconds", f"{t-2} seconds", f"{t*2} seconds"],
        f"Step 1: Speed = {speed} x 5/18 = {speed*5//18} m/s. Step 2: Time = {length}/{speed*5//18} = {t} seconds. Atah, sahi vikalp '{t} seconds' hai.",
        "maths.train.train_speed_problems", "M"))

    # 16 train platform
    speed, t = [(36, 20), (54, 24), (72, 30), (36, 24), (54, 20)][s - 1]
    total = speed * 5 * t // 18
    length = total // 2
    platform = total - length
    out.append(item(
        f"A train {length} m long crosses a platform of {platform} m at {speed} km/h. How much time does it take?",
        f"{length} मीटर लंबी ट्रेन {platform} मीटर लंबे प्लेटफॉर्म को {speed} किमी/घंटा की गति से पार करती है। कितना समय लगेगा?",
        f"{t} seconds", [f"{t+2} seconds", f"{t-2} seconds", f"{t+5} seconds"],
        f"Step 1: Total distance = {length}+{platform} = {total} m. Step 2: Speed = {speed*5//18} m/s, time = {total}/{speed*5//18} = {t} seconds. Atah, sahi vikalp '{t} seconds' hai.",
        "maths.train.train_speed_problems", "M"))

    # 17 speed
    t = 2 + s
    speed = 40 + (s - 1) * 10
    dist = speed * t
    out.append(item(
        f"A car covers {dist} km in {t} hours. What is its speed?",
        f"एक कार {t} घंटों में {dist} किमी की दूरी तय करती है। उसकी गति कितनी है?",
        f"{speed} km/h", [f"{speed+10} km/h", f"{speed-10} km/h", f"{dist} km/h"],
        f"Step 1: Speed = Distance/Time. Step 2: {dist}/{t} = {speed} km/h. Atah, sahi vikalp '{speed} km/h' hai.",
        "maths.arithmetic.arithmetic_problems", "E"))

    # 18 rectangle area
    l, b = [(12, 8), (15, 10), (18, 12), (20, 14), (24, 16)][s - 1]
    area = l * b
    out.append(item(
        f"Find the area of a rectangle whose length is {l} cm and breadth is {b} cm.",
        f"उस आयत का क्षेत्रफल ज्ञात करें जिसकी लंबाई {l} सेमी और चौड़ाई {b} सेमी है।",
        f"{area} sq cm", [f"{2*(l+b)} sq cm", f"{area+10} sq cm", f"{l+b} sq cm"],
        f"Step 1: Area = length x breadth. Step 2: {l} x {b} = {area} sq cm. Atah, sahi vikalp '{area} sq cm' hai.",
        "maths.mensuration_2d.plane_mensuration_problems", "E"))

    # 19 square perimeter
    side = 7 + (s - 1) * 2
    per = 4 * side
    out.append(item(
        f"Find the perimeter of a square whose side is {side} cm.",
        f"उस वर्ग का परिमाप ज्ञात करें जिसकी भुजा {side} सेमी है।",
        f"{per} cm", [f"{side*side} cm", f"{per+4} cm", f"{per-4} cm"],
        f"Step 1: Perimeter = 4 x side. Step 2: 4 x {side} = {per} cm. Atah, sahi vikalp '{per} cm' hai.",
        "maths.mensuration_2d.plane_mensuration_problems", "E"))

    # 20 triangle area
    b, h = [(12, 8), (16, 10), (20, 12), (24, 15), (10, 6)][s - 1]
    area = b * h // 2
    out.append(item(
        f"Find the area of a triangle with base {b} cm and height {h} cm.",
        f"आधार {b} सेमी और ऊँचाई {h} सेमी वाले त्रिभुज का क्षेत्रफल ज्ञात करें।",
        f"{area} sq cm", [f"{b*h} sq cm", f"{area+10} sq cm", f"{area-10} sq cm"],
        f"Step 1: Area = 1/2 x base x height. Step 2: 1/2 x {b} x {h} = {area} sq cm. Atah, sahi vikalp '{area} sq cm' hai.",
        "maths.mensuration_2d.plane_mensuration_problems", "E"))

    # 21 circle circumference
    radius = 7 * s
    circ = 2 * 22 * radius // 7
    out.append(item(
        f"Find the circumference of a circle of radius {radius} cm. (Take π = 22/7)",
        f"{radius} सेमी त्रिज्या वाले वृत्त की परिधि ज्ञात करें। (π = 22/7 लें)",
        f"{circ} cm", [f"{circ+22} cm", f"{circ-22} cm", f"{22*radius*radius//7} sq cm"],
        f"Step 1: Circumference = 2πr. Step 2: 2 x 22/7 x {radius} = {circ} cm. Atah, sahi vikalp '{circ} cm' hai.",
        "maths.mensuration_2d.plane_mensuration_problems", "M"))

    # 22 cylinder volume
    radius = 7 * s
    h = 10 + s * 2
    vol = 22 * radius * radius * h // 7
    out.append(item(
        f"Find the volume of a cylinder with radius {radius} cm and height {h} cm. (Take π = 22/7)",
        f"{radius} सेमी त्रिज्या और {h} सेमी ऊँचाई वाले बेलन का आयतन ज्ञात करें। (π = 22/7 लें)",
        f"{vol} cubic cm", [f"{2*22*radius*h//7} cubic cm", f"{vol+100} cubic cm", f"{vol-100} cubic cm"],
        f"Step 1: Volume = πr²h. Step 2: 22/7 x {radius}² x {h} = {vol} cubic cm. Atah, sahi vikalp '{vol} cubic cm' hai.",
        "maths.mensuration_3d.solid_mensuration_problems", "H"))

    # 23 LCM
    a, b = [(10, 15), (15, 20), (24, 36), (18, 27), (20, 30)][s - 1]
    import math
    lcm = a * b // math.gcd(a, b)
    out.append(item(
        f"Find the LCM of {a} and {b}.", f"{a} और {b} का लघुत्तम समापवर्त्य (LCM) ज्ञात करें।",
        str(lcm), [str(math.gcd(a, b)), str(lcm + a), str(lcm - b)],
        f"Step 1: LCM = {a} x {b}/HCF. Step 2: HCF = {math.gcd(a,b)}, so LCM = {lcm}. Atah, sahi vikalp '{lcm}' hai.",
        "maths.hcf_and_lcm.hcf_and_lcm_problems", "M"))

    # 24 HCF
    a, b = [(36, 48), (45, 60), (54, 72), (64, 80), (42, 56)][s - 1]
    hcf = math.gcd(a, b)
    out.append(item(
        f"Find the HCF of {a} and {b}.", f"{a} और {b} का महत्तम समापवर्तक (HCF) ज्ञात करें।",
        str(hcf), [str(a * b // hcf), str(hcf + 2), str(hcf - 2)],
        f"Step 1: Common factors nikalo. Step 2: {a} aur {b} ka HCF = {hcf}. Atah, sahi vikalp '{hcf}' hai.",
        "maths.hcf_and_lcm.hcf_and_lcm_problems", "M"))

    # 25 square root
    root = 11 + s
    sq = root * root
    out.append(item(
        f"Find the square root of {sq}.", f"{sq} का वर्गमूल ज्ञात करें।",
        str(root), [str(root + 1), str(root - 1), str(root + 2)],
        f"Step 1: {root} x {root} = {sq}. Step 2: Isliye √{sq} = {root}. Atah, sahi vikalp '{root}' hai.",
        "maths.number_system.number_system_problems", "E"))

    # 26 cube root
    root = 5 + s
    cube = root ** 3
    out.append(item(
        f"Find the cube root of {cube}.", f"{cube} का घनमूल ज्ञात करें।",
        str(root), [str(root + 1), str(root - 1), str(root + 2)],
        f"Step 1: {root} x {root} x {root} = {cube}. Step 2: Isliye ∛{cube} = {root}. Atah, sahi vikalp '{root}' hai.",
        "maths.number_system.number_system_problems", "M"))

    # 27 linear equation
    a = 2 + s
    x0 = 4 + s
    b = 3 + s
    c = a * x0 + b
    out.append(item(
        f"Solve for x: {a}x + {b} = {c}.", f"x के लिए हल करें: {a}x + {b} = {c}।",
        str(x0), [str(x0 + 1), str(x0 - 1), str(x0 + 2)],
        f"Step 1: {a}x = {c} - {b} = {c-b}. Step 2: x = {c-b}/{a} = {x0}. Atah, sahi vikalp '{x0}' hai.",
        "maths.algebra.algebraic_equations", "H"))

    # 28 fraction to decimal
    a, b, dec = [(3, 8, "0.375"), (5, 8, "0.625"), (7, 20, "0.35"), (9, 25, "0.36"), (11, 40, "0.275")][s - 1]
    out.append(item(
        f"Convert the fraction {a}/{b} into a decimal.", f"भिन्न {a}/{b} को दशमलव में बदलें।",
        dec, ["0.325", "0.425", "0.525"],
        f"Step 1: {a} ÷ {b}. Step 2: {a}/{b} = {dec}. Atah, sahi vikalp '{dec}' hai.",
        "maths.number_system.number_system_problems", "M"))

    # 29 probability
    red, blue = [(2, 3), (3, 5), (4, 6), (5, 7), (6, 8)][s - 1]
    out.append(item(
        f"A bag contains {red} red and {blue} blue balls. One ball is drawn at random. What is the probability that it is red?",
        f"एक थैले में {red} लाल और {blue} नीली गेंदें हैं। एक गेंद यादृच्छिक रूप से निकाली जाती है। उसके लाल होने की प्रायिकता क्या है?",
        f"{red}/{red+blue}", [f"{blue}/{red+blue}", f"{red}/{blue}", f"{red}/{red+blue+1}"],
        f"Step 1: Total balls = {red}+{blue} = {red+blue}. Step 2: P(red) = {red}/{red+blue}. Atah, sahi vikalp '{red}/{red+blue}' hai.",
        "maths.probability.probability_problems", "M"))

    # 30 median
    nums = sorted(r.sample(range(10 + s * 3, 80 + s * 3), 5))
    out.append(item(
        f"Find the median of {', '.join(map(str, nums))}.",
        f"{', '.join(map(str, nums))} का माध्यक (median) ज्ञात करें।",
        str(nums[2]), [str(nums[1]), str(nums[3]), str(sum(nums) // 5)],
        f"Step 1: Numbers ko order me likho: {', '.join(map(str, nums))}. Step 2: Middle value = {nums[2]}. Atah, sahi vikalp '{nums[2]}' hai.",
        "maths.statistics.statistics_problems", "H"))
    return out


def reasoning_slots(r, s):
    out = []
    n = lambda a, b, step=1: r.randrange(a, b + 1, step)
    names = [
        ["A", "B", "C", "D", "E"],
        ["P", "Q", "R", "S", "T"],
        ["M", "N", "O", "P", "Q"],
        ["R", "S", "T", "U", "V"],
        ["K", "L", "M", "N", "O"],
    ][s - 1]
    alpha = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    days_en = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    days_hi = ["सोमवार", "मंगलवार", "बुधवार", "गुरुवार", "शुक्रवार", "शनिवार", "रविवार"]

    # 1 number series +d
    start, d = r.randrange(2, 12), r.randrange(3, 9)
    seq = [start + i * d for i in range(5)]
    ans = seq[-1] + d
    out.append(item(
        f"Find the next number in the series: {', '.join(map(str, seq))}, ?",
        f"श्रृंखला में अगली संख्या ज्ञात करें: {', '.join(map(str, seq))}, ?",
        str(ans), [str(ans + d), str(ans - d), str(ans + 2)],
        f"Step 1: Har term me {d} jud raha hai. Step 2: {seq[-1]} + {d} = {ans}. Atah, sahi vikalp '{ans}' hai.",
        "reasoning.number_series.number_series", "E"))

    # 2 square series
    base = s
    seq = [(base + i) ** 2 for i in range(5)]
    ans = (base + 5) ** 2
    out.append(item(
        f"Find the next number in the series: {', '.join(map(str, seq))}, ?",
        f"श्रृंखला में अगली संख्या ज्ञात करें: {', '.join(map(str, seq))}, ?",
        str(ans), [str(ans + 5), str(ans - 5), str(seq[-1] + 2)],
        f"Step 1: Terms {base}², {base+1}², {base+2}² ... hain. Step 2: Next = {base+5}² = {ans}. Atah, sahi vikalp '{ans}' hai.",
        "reasoning.number_series.number_series", "M"))

    # 3 letter series +2
    start = s - 1
    seq = [alpha[start + 2 * i] for i in range(4)]
    ans = alpha[start + 8]
    out.append(item(
        f"Find the next letter in the series: {', '.join(seq)}, ?",
        f"श्रृंखला में अगला अक्षर ज्ञात करें: {', '.join(seq)}, ?",
        ans, [alpha[start + 7], alpha[start + 9], alpha[start + 10]],
        f"Step 1: Har baar 2 letters aage badh rahe hain. Step 2: {seq[-1]} ke baad {ans}. Atah, sahi vikalp '{ans}' hai.",
        "reasoning.alphabetical_series.letter_patterns", "E"))

    # 4 reverse letter series
    start = 25 - (s - 1)
    seq = [alpha[start - 2 * i] for i in range(4)]
    ans = alpha[start - 8]
    out.append(item(
        f"Find the next letter in the series: {', '.join(seq)}, ?",
        f"श्रृंखला में अगला अक्षर ज्ञात करें: {', '.join(seq)}, ?",
        ans, [alpha[start - 7], alpha[start - 9], alpha[start - 10]],
        f"Step 1: Har baar 2 letters peeche ja rahe hain. Step 2: {seq[-1]} ke baad {ans}. Atah, sahi vikalp '{ans}' hai.",
        "reasoning.alphabetical_series.letter_patterns", "M"))

    # 5 number analogy
    a = 3 + s
    rel = ["x3+2", "square", "x2+1", "x3+2", "square"][s - 1]
    if rel == "x3+2":
        b, c = a * 3 + 2, a + 2
        ans = c * 3 + 2
        rule = "pehli sankhya ko 3 se guna karke 2 jodo"
    elif rel == "square":
        b, c = a * a, a + 2
        ans = c * c
        rule = "pehli sankhya ka square lo"
    else:
        b, c = a * 2 + 1, a + 3
        ans = c * 2 + 1
        rule = "pehli sankhya ko 2 se guna karke 1 jodo"
    out.append(item(
        f"{a} : {b} :: {c} : ?", f"अगला पद ज्ञात करें: {a} : {b} :: {c} : ?",
        str(ans), [str(ans + 2), str(ans - 2), str(ans + 5)],
        f"Step 1: {a} se {b} tak ka rule: {rule}. Step 2: {c} par wahi rule lagao, answer = {ans}. Atah, sahi vikalp '{ans}' hai.",
        "reasoning.numeric_analogy.number_relationships", "M"))

    # 6 letter analogy
    i = 3 * s
    p1, p2 = alpha[i] + alpha[i + 1], alpha[i + 2] + alpha[i + 3]
    p3 = alpha[i + 4] + alpha[i + 5]
    ans = alpha[i + 6] + alpha[i + 7]
    out.append(item(
        f"{p1} : {p2} :: {p3} : ?", f"अगला पद ज्ञात करें: {p1} : {p2} :: {p3} : ?",
        ans, [alpha[i + 8] + alpha[i + 9], alpha[i + 5] + alpha[i + 6], alpha[i + 7] + alpha[i + 8]],
        f"Step 1: Dono pairs me do-do letters aage badh rahe hain. Step 2: {p3} ke baad {ans}. Atah, sahi vikalp '{ans}' hai.",
        "reasoning.letter_pairing.alphabetical_pairs", "E"))

    # 7 coding shift +1
    words = [("CAT", "DBU"), ("PEN", "QFO"), ("BOOK", "CPPL"), ("FISH", "GJTI"), ("TREE", "USFF")]
    word, code = words[(s - 1) % len(words)]
    out.append(item(
        f"In a certain code, '{word}' is written as '{code}'. How is '{word}' written in that code?",
        f"एक निश्चित कूट भाषा में '{word}' को '{code}' लिखा जाता है। उस कूट में '{word}' कैसे लिखा जाएगा?",
        code, [word, code[::-1], code[1:] + code[0]],
        f"Step 1: Har letter ko alphabet me ek step aage badhaya gaya hai. Step 2: {word} → {code}. Atah, sahi vikalp '{code}' hai.",
        "reasoning.coding.letter_coding", "E"))

    # 8 coding positions
    words = ["CAT", "PEN", "BOOK", "FISH", "TREE"]
    word = words[s - 1]
    code = "-".join(str(alpha.index(ch) + 1) for ch in word)
    out.append(item(
        f"In a certain code, each letter is replaced by its position in the English alphabet. How is '{word}' written?",
        f"एक निश्चित कूट में प्रत्येक अक्षर को अंग्रेज़ी वर्णमाला में उसके स्थान से बदला जाता है। '{word}' कैसे लिखा जाएगा?",
        code, ["-".join(str(alpha.index(ch) + 2) for ch in word), word[::-1], str(sum(alpha.index(ch) + 1 for ch in word))],
        f"Step 1: {word} ke letters ke positions nikalo. Step 2: Code = {code}. Atah, sahi vikalp '{code}' hai.",
        "reasoning.coding.number_coding", "M"))

    # 9 blood relation simple
    a, b, c = names[0], names[1], names[2]
    out.append(item(
        f"{a} is the mother of {b} and {b} is the brother of {c}. How is {a} related to {c}?",
        f"{a}, {b} की माता है और {b}, {c} का भाई है। {a} का {c} से क्या संबंध है?",
        "Mother", ["Sister", "Aunt", "Daughter"],
        f"Step 1: {a} is {b}'s mother. Step 2: {c} is {b}'s sister, so {a} is {c}'s mother. Atah, sahi vikalp 'Mother' hai.",
        "reasoning.blood_relations.family_relationships", "E",
        trans={"Mother": "माता", "Sister": "बहन", "Aunt": "बुआ", "Daughter": "पुत्री"}))

    # 10 blood relation chain
    a, b, c = names[0], names[1], names[2]
    out.append(item(
        f"{a} is the father of {b} and {c} is the sister of {b}. How is {a} related to {c}?",
        f"{a}, {b} का पिता है और {c}, {b} की बहन है। {a} का {c} से क्या संबंध है?",
        "Father", ["Brother", "Uncle", "Son"],
        f"Step 1: {a} is {b}'s father. Step 2: {c} is {b}'s sister, so {a} is {c}'s father. Atah, sahi vikalp 'Father' hai.",
        "reasoning.blood_relations.family_relationships", "E",
        trans={"Father": "पिता", "Brother": "भाई", "Uncle": "चाचा", "Son": "पुत्र"}))

    # 11 direction distance
    a, b = [(3, 4), (6, 8), (9, 12), (5, 12), (8, 15)][s - 1]
    import math
    dist = int(math.hypot(a, b))
    out.append(item(
        f"A person walks {a} km north, then {b} km east. How far is the person from the starting point?",
        f"एक व्यक्ति {a} किमी उत्तर में चलता है, फिर {b} किमी पूर्व में चलता है। वह प्रारंभिक स्थान से कितनी दूर है?",
        f"{dist} km", [f"{a+b} km", f"{dist+1} km", f"{abs(b-a)} km"],
        f"Step 1: North aur east perpendicular hain, Pythagoras lagao. Step 2: √({a}²+{b}²) = {dist} km. Atah, sahi vikalp '{dist} km' hai.",
        "reasoning.direction_sense.direction_and_distance", "M"))

    # 12 direction facing
    turn_sets = [
        (("right", "right"), ("दाएँ", "दाएँ")),
        (("left", "right"), ("बाएँ", "दाएँ")),
        (("right", "left"), ("दाएँ", "बाएँ")),
        (("left", "left"), ("बाएँ", "बाएँ")),
        (("right", "right", "right"), ("दाएँ", "दाएँ", "दाएँ")),
    ]
    turns, hturns = turn_sets[s - 1]
    cur = 0
    for t in turns:
        cur = (cur + (1 if t == "right" else -1)) % 4
    final = ["North", "East", "South", "West"][cur]
    out.append(item(
        f"A person facing north turns {', then '.join(turns)}. Which direction is the person facing now?",
        f"उत्तर की ओर मुख किए व्यक्ति {', फिर '.join(hturns)} मुड़ता है। अब वह किस दिशा में मुख किए है?",
        final, [d for d in ["North", "East", "South", "West"] if d != final][:3],
        f"Step 1: North se {', '.join(turns)} turns lo. Step 2: Final direction = {final}. Atah, sahi vikalp '{final}' hai.",
        "reasoning.direction_sense.direction_and_distance", "E",
        trans={"North": "उत्तर", "South": "दक्षिण", "East": "पूर्व", "West": "पश्चिम"}))

    # 13 ranking from right
    total, pos = r.randrange(20, 50), r.randrange(5, 15)
    ans = total - pos + 1
    out.append(item(
        f"In a row of {total} students, A is {pos}th from the left. What is A's position from the right?",
        f"{total} विद्यार्थियों की पंक्ति में A बाएँ से {pos}वें स्थान पर है। दाएँ से A का स्थान क्या है?",
        ordinal(ans), [ordinal(ans + 1), ordinal(ans - 1), ordinal(ans + 2)],
        f"Step 1: Right se position = Total - Left se position + 1. Step 2: {total} - {pos} + 1 = {ans}. Atah, sahi vikalp '{ordinal(ans)}' hai.",
        "reasoning.ranking.position_and_order", "E"))

    # 14 ranking total
    left, right = r.randrange(5, 15), r.randrange(6, 18)
    total = left + right - 1
    out.append(item(
        f"In a row, A is {left}th from the left and {right}th from the right. How many people are in the row?",
        f"एक पंक्ति में A बाएँ से {left}वें और दाएँ से {right}वें स्थान पर है। पंक्ति में कुल कितने लोग हैं?",
        str(total), [str(total + 1), str(total - 1), str(total + 2)],
        f"Step 1: Total = Left + Right - 1. Step 2: {left} + {right} - 1 = {total}. Atah, sahi vikalp '{total}' hai.",
        "reasoning.ranking.position_and_order", "M"))

    # 15 syllogism all-all
    syl = [
        ("roses", "flowers", "plants", "गुलाब", "फूल", "पौधे"),
        ("pens", "books", "tables", "पेन", "पुस्तकें", "मेज़ें"),
        ("cats", "animals", "mammals", "बिल्लियाँ", "जानवर", "स्तनधारी"),
        ("mangoes", "fruits", "foods", "आम", "फल", "खाद्य पदार्थ"),
        ("lotuses", "flowers", "plants", "कमल", "फूल", "पौधे"),
    ][s - 1]
    a, b, c, ah, bh, ch = syl
    out.append(item(
        f"Statements: All {a} are {b}. All {b} are {c}. Conclusion: Which of the following follows?",
        f"कथन: सभी {ah}, {bh} हैं। सभी {bh}, {ch} हैं। निष्कर्ष: निम्नलिखित में से कौन सही है?",
        f"All {a} are {c}", [f"All {c} are {a}", f"Some {a} are not {c}", f"No {a} is {c}"],
        f"Step 1: All {a} → {b} → {c}. Step 2: Isliye all {a} are {c}. Atah, sahi vikalp 'All {a} are {c}' hai.",
        "reasoning.syllogism.logical_conclusions", "M",
        trans={f"All {a} are {c}": f"सभी {ah}, {ch} हैं", f"All {c} are {a}": f"सभी {ch}, {ah} हैं",
               f"Some {a} are not {c}": f"कुछ {ah}, {ch} नहीं हैं", f"No {a} is {c}": f"कोई {ah}, {ch} नहीं है"}))

    # 16 syllogism some-all
    syl2 = [
        ("doctors", "graduates", "citizens", "डॉक्टर", "स्नातक", "नागरिक"),
        ("students", "readers", "learners", "विद्यार्थी", "पाठक", "शिक्षार्थी"),
        ("players", "athletes", "sportspeople", "खिलाड़ी", "एथलीट", "खेलकर्मी"),
        ("teachers", "graduates", "citizens", "शिक्षक", "स्नातक", "नागरिक"),
        ("singers", "artists", "performers", "गायक", "कलाकार", "कलाप्रस्तुतकर्ता"),
    ][s - 1]
    a, b, c, ah, bh, ch = syl2
    out.append(item(
        f"Statements: Some {a} are {b}. All {b} are {c}. Conclusion: Which of the following follows?",
        f"कथन: कुछ {ah}, {bh} हैं। सभी {bh}, {ch} हैं। निष्कर्ष: निम्नलिखित में से कौन सही है?",
        f"Some {a} are {c}", [f"All {a} are {c}", f"No {a} is {c}", f"All {c} are {a}"],
        f"Step 1: Jo {a} {b} hain, wo sab {c} bhi hain. Step 2: Isliye some {a} are {c}. Atah, sahi vikalp 'Some {a} are {c}' hai.",
        "reasoning.syllogism.logical_conclusions", "H",
        trans={f"Some {a} are {c}": f"कुछ {ah}, {ch} हैं", f"All {a} are {c}": f"सभी {ah}, {ch} हैं",
               f"No {a} is {c}": f"कोई {ah}, {ch} नहीं है", f"All {c} are {a}": f"सभी {ch}, {ah} हैं"}))

    # 17 odd number out
    primes = [13, 17, 19, 23, 29, 31]
    r.shuffle(primes)
    odd = 21 if s % 2 else 27
    nums = primes[:3] + [odd]
    r.shuffle(nums)
    out.append(item(
        f"Find the odd one out: {', '.join(map(str, nums))}",
        f"विषम संख्या चुनें: {', '.join(map(str, nums))}",
        str(odd), [str(x) for x in nums if x != odd],
        f"Step 1: {', '.join(map(str, nums))} me se {odd} ke alawa sab prime hain. Step 2: {odd} composite hai. Atah, sahi vikalp '{odd}' hai.",
        "reasoning.odd_one_out.odd_one_out", "M"))

    # 18 odd word out
    sets = [
        (["Mango", "Apple", "Banana", "Potato"], "Potato", ["आम", "सेब", "केला", "आलू"]),
        (["Rose", "Lotus", "Lily", "Mango"], "Mango", ["गुलाब", "कमल", "लिली", "आम"]),
        (["Car", "Bus", "Truck", "Cycle"], "Cycle", ["कार", "बस", "ट्रक", "साइकिल"]),
        (["Eye", "Ear", "Nose", "Hand"], "Hand", ["आँख", "कान", "नाक", "हाथ"]),
        (["Gold", "Silver", "Iron", "Wood"], "Wood", ["सोना", "चाँदी", "लोहा", "लकड़ी"]),
    ]
    words, odd, hi = sets[s - 1]
    trans = dict(zip(words, hi))
    out.append(item(
        f"Find the odd one out: {', '.join(words)}",
        f"विषम शब्द चुनें: {', '.join(hi)}",
        odd, [x for x in words if x != odd],
        f"Step 1: {', '.join(words)} me {odd} baaki se alag category ka hai. Step 2: Isliye odd one out {odd} hai. Atah, sahi vikalp '{odd}' hai.",
        "reasoning.odd_one_out.odd_one_out", "E", trans=trans))

    # 19 clock angle
    h = 2 + s
    m = 10 * (s % 4)
    angle = abs(30 * h - 5.5 * m)
    angle = min(angle, 360 - angle)
    angle = int(angle) if float(angle).is_integer() else round(angle, 1)
    out.append(item(
        f"What is the angle between the hour and minute hands at {h}:{m:02d}?",
        f"{h}:{m:02d} बजे घंटे और मिनट की सुइयों के बीच कितना कोण होता है?",
        f"{angle}°", [f"{angle+10}°", f"{max(0, angle-10)}°", f"{180-angle}°"],
        f"Step 1: Angle = |30H - 5.5M|. Step 2: |30 x {h} - 5.5 x {m}| = {angle}°. Atah, sahi vikalp '{angle}°' hai.",
        "reasoning.clock_and_calendar.clock_and_calendar", "M"))

    # 20 calendar day
    idx = r.randrange(0, 7)
    n_days = r.choice([15, 23, 30, 45, 61, 75])
    ans_idx = (idx + n_days) % 7
    out.append(item(
        f"If today is {days_en[idx]}, what day will it be after {n_days} days?",
        f"यदि आज {days_hi[idx]} है, तो {n_days} दिनों के बाद कौन-सा दिन होगा?",
        days_en[ans_idx], [days_en[(ans_idx + 1) % 7], days_en[(ans_idx - 1) % 7], days_en[(ans_idx + 2) % 7]],
        f"Step 1: {n_days} ko 7 se divide karo, remainder {n_days%7}. Step 2: {days_en[idx]} se {n_days%7} din aage = {days_en[ans_idx]}. Atah, sahi vikalp '{days_en[ans_idx]}' hai.",
        "reasoning.clock_and_calendar.clock_and_calendar", "M",
        trans={d: h for d, h in zip(days_en, days_hi)}))

    # 21 coded inequality
    a, b, c = names[0], names[1], names[2]
    out.append(item(
        f"If {a} > {b} and {b} ≥ {c}, which of the following is definitely true?",
        f"यदि {a} > {b} और {b} ≥ {c} है, तो निम्नलिखित में से कौन निश्चित रूप से सत्य है?",
        f"{a} > {c}", [f"{c} > {a}", f"{a} = {c}", f"{b} < {c}"],
        f"Step 1: {a} > {b} ≥ {c}. Step 2: Isliye {a} > {c} definitely true hai. Atah, sahi vikalp '{a} > {c}' hai.",
        "reasoning.inequality.coded_inequalities", "M"))

    # 22 alphabet position
    y = 3 + s
    x = 3 + (s % 4)
    ans = alpha[y - 1 + x]
    out.append(item(
        f"Which letter is {ordinal(x)} to the right of the {ordinal(y)} letter from the left in the English alphabet?",
        f"अंग्रेज़ी वर्णमाला में बाएँ से {y}वें अक्षर के {x}वें स्थान दाईं ओर कौन-सा अक्षर है?",
        ans, [alpha[y - 1 + x - 1], alpha[y - 1 + x + 1], alpha[y + x + 2]],
        f"Step 1: {y}th letter from left = {alpha[y-1]}. Step 2: Usse {x} aage = {ans}. Atah, sahi vikalp '{ans}' hai.",
        "reasoning.letter_pairing.alphabetical_pairs", "M"))

    # 23 mathematical operations
    ops = [
        ("12 ÷ 4 + 3 − 2", 18, "12 ÷ 4 + 3 − 2 → 12 + 4 × 3 ÷ 2 = 12 + 6 = 18"),
        ("18 ÷ 3 + 2 − 4", 19.5, "18 ÷ 3 + 2 − 4 → 18 + 3 × 2 ÷ 4 = 18 + 1.5 = 19.5"),
        ("16 ÷ 8 + 5 − 2", 36, "16 ÷ 8 + 5 − 2 → 16 + 8 × 5 ÷ 2 = 16 + 20 = 36"),
        ("20 ÷ 5 + 4 − 2", 30, "20 ÷ 5 + 4 − 2 → 20 + 5 × 4 ÷ 2 = 20 + 10 = 30"),
        ("24 ÷ 6 + 3 − 2", 33, "24 ÷ 6 + 3 − 2 → 24 + 6 × 3 ÷ 2 = 24 + 9 = 33"),
    ][s - 1]
    expr, ans, steps = ops
    out.append(item(
        f"If '+' means '×', '−' means '÷', '×' means '−' and '÷' means '+', then what is the value of {expr}?",
        f"यदि '+' का अर्थ '×', '−' का अर्थ '÷', '×' का अर्थ '−' और '÷' का अर्थ '+' है, तो {expr} का मान क्या है?",
        str(ans), [str(ans + 2), str(ans - 2), str(ans + 4)],
        f"Step 1: Symbols badlo: {steps}. Step 2: Value = {ans}. Atah, sahi vikalp '{ans}' hai.",
        "reasoning.logical_reasoning.general_problems", "H"))

    # 24 linear seating
    p = names
    out.append(item(
        f"Five friends {p[0]}, {p[1]}, {p[2]}, {p[3]} and {p[4]} sit in a row facing north. {p[0]} is at the extreme left. {p[1]} is second to the right of {p[0]}. {p[2]} is at the extreme right. {p[3]} sits between {p[1]} and {p[2]}. Who is in the middle?",
        f"पाँच मित्र {p[0]}, {p[1]}, {p[2]}, {p[3]} और {p[4]} उत्तर की ओर मुख करके एक पंक्ति में बैठे हैं। {p[0]} सबसे बाएँ है। {p[1]} {p[0]} के दाएँ दूसरे स्थान पर है। {p[2]} सबसे दाएँ है। {p[3]} {p[1]} और {p[2]} के बीच बैठा है। बीच में कौन है?",
        p[1], [p[0], p[2], p[3]],
        f"Step 1: {p[0]} left end par, {p[1]} third position par, {p[2]} right end par. Step 2: {p[3]} fourth par, {p[4]} second par. Middle me {p[1]} hai. Atah, sahi vikalp '{p[1]}' hai.",
        "reasoning.puzzles.arrangement_puzzles", "H"))

    # 25 day count from date
    start = r.randrange(0, 7)
    date = r.choice([1, 5, 10])
    target = date + r.choice([7, 14, 21])
    ans_idx = (start + target - date) % 7
    out.append(item(
        f"If the {ordinal(date)} of a month is {days_en[start]}, what day is the {ordinal(target)} of the same month?",
        f"यदि किसी महीने की {date} तारीख को {days_hi[start]} है, तो उसी महीने की {target} तारीख को कौन-सा दिन होगा?",
        days_en[ans_idx], [days_en[(ans_idx + 1) % 7], days_en[(ans_idx - 1) % 7], days_en[(ans_idx + 2) % 7]],
        f"Step 1: {target} - {date} = {target-date} din ka difference. Step 2: {target-date} mod 7 = {(target-date)%7}, isliye {days_en[ans_idx]}. Atah, sahi vikalp '{days_en[ans_idx]}' hai.",
        "reasoning.clock_and_calendar.clock_and_calendar", "M",
        trans={d: h for d, h in zip(days_en, days_hi)}))

    # 26 word formation
    roots = ["TRANSPORT", "EDUCATION", "IMPORTANT", "SELECTION", "PARLIAMENT"]
    root = roots[(s - 1) % len(roots)]
    valid = {"TRANSPORT": "SPORT", "EDUCATION": "ACTION", "IMPORTANT": "PORT", "SELECTION": "SECTION", "PARLIAMENT": "PLANT"}[root]
    distract = {
        "TRANSPORT": ["TRAIN", "PLANT", "STONE"],
        "EDUCATION": ["TRAIN", "PLANT", "STONE"],
        "IMPORTANT": ["PLANT", "STONE", "TIGER"],
        "SELECTION": ["TRAIN", "PLANT", "TIGER"],
        "PARLIAMENT": ["STONE", "ROSE", "TIGER"],
    }[root]
    out.append(item(
        f"Which of the following words can be formed using only the letters of the word '{root}'?",
        f"निम्नलिखित में से कौन-सा शब्द '{root}' के अक्षरों से बनाया जा सकता है?",
        valid, distract,
        f"Step 1: '{root}' ke letters check karo. Step 2: '{valid}' ke saare letters isme hain. Atah, sahi vikalp '{valid}' hai.",
        "reasoning.logical_reasoning.general_problems", "H"))

    # 27 missing number matrix
    a, b = r.randrange(2, 7), r.randrange(2, 7)
    c, d = r.randrange(3, 8), r.randrange(2, 6)
    e, f = r.randrange(2, 6), r.randrange(3, 7)
    ans = e * f
    out.append(item(
        f"In the following rows, the third number is the product of the first two: [{a}, {b}, {a*b}], [{c}, {d}, {c*d}], [{e}, {f}, ?]. Find the missing number.",
        f"निम्नलिखित पंक्तियों में तीसरी संख्या पहली दो संख्याओं का गुणनफल है: [{a}, {b}, {a*b}], [{c}, {d}, {c*d}], [{e}, {f}, ?]। लुप्त संख्या ज्ञात करें।",
        str(ans), [str(e + f), str(ans + 2), str(ans - 2)],
        f"Step 1: Har row me third = first × second. Step 2: {e} × {f} = {ans}. Atah, sahi vikalp '{ans}' hai.",
        "reasoning.puzzles.arrangement_puzzles", "M"))

    # 28 statement conclusion
    scenarios = [
        ("All students in the class passed the examination.", "कक्षा के सभी विद्यार्थी परीक्षा में पास हुए।",
         "Some students in the class passed.", "कक्षा के कुछ विद्यार्थी पास हुए।",
         "No student in the class failed.", "कक्षा का कोई भी विद्यार्थी फेल नहीं हुआ।",
         "Both I and II", "All passed means some passed, and it also means none failed."),
        ("All roses in the garden are red.", "बगीचे के सभी गुलाब लाल हैं।",
         "Some roses in the garden are red.", "बगीचे के कुछ गुलाब लाल हैं।",
         "All red things in the garden are roses.", "बगीचे की सभी लाल चीज़ें गुलाब हैं।",
         "Only I", "I follows, but II reverses the relation and does not follow."),
        ("All members of the club paid the fee.", "क्लब के सभी सदस्यों ने शुल्क दिया।",
         "Some members of the club paid the fee.", "क्लब के कुछ सदस्यों ने शुल्क दिया।",
         "Every member paid the fee twice.", "हर सदस्य ने शुल्क दो बार दिया।",
         "Only I", "I follows, but paying twice is not stated, so II does not follow."),
        ("All books in the library are new.", "पुस्तकालय की सभी पुस्तकें नई हैं।",
         "Some books in the library are new.", "पुस्तकालय की कुछ पुस्तकें नई हैं।",
         "No old book is in the library.", "पुस्तकालय में कोई पुरानी पुस्तक नहीं है।",
         "Both I and II", "If every book is new, some are new and no old book is present."),
        ("All players in the team attended practice.", "टीम के सभी खिलाड़ियों ने अभ्यास में भाग लिया।",
         "Some players in the team attended practice.", "टीम के कुछ खिलाड़ियों ने अभ्यास में भाग लिया।",
         "All players who attended practice are captains.", "अभ्यास में भाग लेने वाले सभी खिलाड़ी कप्तान हैं।",
         "Only I", "I follows, but the captain claim is not supported by the statement."),
    ][s - 1]
    st_en, st_hi, c1_en, c1_hi, c2_en, c2_hi, ans, why = scenarios
    out.append(item(
        f"Statement: {st_en} Conclusion I: {c1_en} Conclusion II: {c2_en} Which conclusion(s) follow?",
        f"कथन: {st_hi} निष्कर्ष I: {c1_hi} निष्कर्ष II: {c2_hi} कौन-से निष्कर्ष सही हैं?",
        ans, ["Both I and II", "Only I", "Only II", "Neither I nor II"],
        f"Step 1: Statement se jo nishkarsh seedha nikalta hai, dekho. Step 2: {why} Atah, sahi vikalp '{ans}' hai.",
        "reasoning.logical_reasoning.critical_reasoning", "H",
        trans={"Both I and II": "I और II दोनों", "Only I": "केवल I", "Only II": "केवल II", "Neither I nor II": "न I न II"}))

    # 29 age puzzle
    total = 33 + s * 3
    b_age = total // 3
    a_age = 2 * b_age
    out.append(item(
        f"A is twice as old as B. If the sum of their ages is {total} years, what is A's age?",
        f"A की आयु B से दोगुनी है। यदि उनकी आयु का योग {total} वर्ष है, तो A की आयु कितनी है?",
        f"{a_age} years", [f"{b_age} years", f"{a_age+2} years", f"{a_age-2} years"],
        f"Step 1: A = 2B aur A+B = {total}. Step 2: 3B = {total}, B = {b_age}, A = {a_age}. Atah, sahi vikalp '{a_age} years' hai.",
        "maths.age.age_problems", "M"))

    # 30 set count
    total = r.choice([40, 50, 60])
    tea = r.choice([20, 25, 30])
    coffee = r.choice([18, 22, 28])
    both = r.choice([8, 10, 12])
    neither = total - (tea + coffee - both)
    out.append(item(
        f"In a class of {total} students, {tea} like tea, {coffee} like coffee and {both} like both. How many students like neither tea nor coffee?",
        f"{total} विद्यार्थियों की कक्षा में {tea} को चाय, {coffee} को कॉफ़ी और {both} को दोनों पसंद हैं। कितने विद्यार्थियों को न चाय न कॉफ़ी पसंद है?",
        str(neither), [str(neither + 2), str(neither + 4), str(max(0, neither - 2))],
        f"Step 1: Tea ya coffee pasand karne wale = {tea} + {coffee} - {both} = {tea+coffee-both}. Step 2: Neither = {total} - {tea+coffee-both} = {neither}. Atah, sahi vikalp '{neither}' hai.",
        "reasoning.logical_reasoning.general_problems", "H"))
    return out


def build(subject):
    for s in range(1, 6):
        r = random.Random(1000 * s + (17 if subject == "maths" else 29))
        raw = math_slots(r, s) if subject == "maths" else reasoning_slots(r, s)
        assert len(raw) == 30, (subject, s, len(raw))
        items = [finish(x, i) for i, x in enumerate(raw)]
        r.shuffle(items)
        prefix = "bpc_math" if subject == "maths" else "bpc_reason"
        for i, q in enumerate(items, 1):
            q["p_id"] = f"{prefix}_s{s}_{i:02d}"
        # key order for stable diffs
        items = [{k: q[k] for k in ["p_id", "qe", "qh", "oe", "oh", "a", "e", "topic_tag", "difficulty"]} for q in items]
        folder = OUT / ("mathematics" if subject == "maths" else "reasoning")
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / f"set{s}.json"
        path.write_text(json.dumps(items, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(subject, s, len(items))


if __name__ == "__main__":
    build("maths")
    build("reasoning")
