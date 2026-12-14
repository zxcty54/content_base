#!/usr/bin/env python3
"""Build SSC CGL Tier 1 quantitative aptitude sectionals: 5 sets x 25 questions."""
import json
import os

OUT = "sectional_mock/ssc/cgl/aptitude"


def fmt(x):
    if isinstance(x, float):
        if x.is_integer():
            return str(int(x))
        return ("%g" % x)
    return str(x)


def mk(n, qe, qh, ans, decoys, e, tag, diff, oh_ans=None, oh_decoys=None):
    ans, decoys = fmt(ans), [fmt(d) for d in decoys]
    oh_ans = fmt(oh_ans if oh_ans is not None else ans)
    oh_decoys = [fmt(x) for x in (oh_decoys if oh_decoys is not None else decoys)]
    assert len(decoys) == 3, (n, decoys)
    assert len(set([ans] + decoys)) == 4, (n, ans, decoys)
    assert len(set([oh_ans] + oh_decoys)) == 4, (n, oh_ans, oh_decoys)
    key = n % 4
    oe, oh, di = [], [], 0
    for pos in range(4):
        if pos == key:
            oe.append(ans)
            oh.append(oh_ans)
        else:
            oe.append(decoys[di])
            oh.append(oh_decoys[di])
            di += 1
    return {
        "p_id": "",
        "qe": qe,
        "qh": qh,
        "oe": oe,
        "oh": oh,
        "a": key,
        "e": e,
        "topic_tag": tag,
        "difficulty": diff,
    }


def a1(s):
    rows = [(400, 500), (250, 300), (480, 600), (720, 810), (150, 180)]
    a, b = rows[s]
    ans = (b - a) * 100.0 / a
    dec = [round(ans + 5, 1), round(ans - 5, 1), round(ans * 0.4, 1)]
    return mk(1, f"A number increases from {a} to {b}. What is the percentage increase?",
              f"एक संख्या {a} से बढ़कर {b} हो जाती है। प्रतिशत वृद्धि कितनी है?",
              ans, dec, f"Percentage increase = ({b} - {a})/{a} × 100 = {fmt(ans)}%.",
              "maths.percentage.percentage_problems", "E")


def a2(s):
    rows = [
        ("A number increased by 20% becomes 480. Find the original number.", "400", [384, 420, 360],
         "480 / 1.20 = 400.", "एक संख्या 20% बढ़ने पर 480 हो जाती है। मूल संख्या ज्ञात कीजिए।"),
        ("A number decreased by 25% becomes 360. Find the original number.", "480", [450, 400, 540],
         "360 / 0.75 = 480.", "एक संख्या 25% घटने पर 360 हो जाती है। मूल संख्या ज्ञात कीजिए।"),
        ("What is 35% of 640?", "224", [214, 234, 240], "640 × 35/100 = 224.",
         "640 का 35% कितना है?"),
        ("What is 15% of 800?", "120", [110, 125, 130], "800 × 15/100 = 120.",
         "800 का 15% कितना है?"),
        ("A number decreased by 12% becomes 440. Find the original number.", "500", [492, 480, 520],
         "440 / 0.88 = 500.", "एक संख्या 12% घटने पर 440 हो जाती है। मूल संख्या ज्ञात कीजिए।"),
    ]
    qe, ans, dec, why, qh = rows[s]
    return mk(2, qe, qh, ans, dec, why,
              "maths.percentage.percentage_problems", "M")


def a3(s):
    rows = [(720, 5, 4), (1260, 7, 5), (880, 3, 5), (1350, 4, 5), (960, 7, 9)]
    total, x, y = rows[s]
    ans = total * max(x, y) / (x + y)
    dec = [total * min(x, y) / (x + y), total / 2, ans + 20]
    return mk(3, f"₹{total} is divided between A and B in the ratio {x}:{y}. What is the larger share?",
              f"₹{total} को A और B के बीच {x}:{y} के अनुपात में बाँटा जाता है। बड़ा हिस्सा कितना है?",
              ans, dec, f"Total parts = {x + y}; larger share = {total} × {max(x, y)}/{x + y} = {fmt(ans)}.",
              "maths.ratio.ratio_and_proportion_problems", "M")


def a4(s):
    rows = [((3, 4), (2, 5), "3:10"), ((2, 3), (4, 5), "8:15"), ((5, 7), (3, 4), "15:28"),
            ((4, 5), (6, 7), "24:35"), ((7, 9), (3, 5), "7:15")]
    (a, b), (c, d), ans = rows[s]
    l = a * c
    r = b * d
    g = __import__("math").gcd(l, r)
    # correct answer is pre-computed in the lowest terms above
    dec = ["3:5", "4:9", "5:12"]
    if ans in dec:
        dec = ["3:5", "4:9", "5:12"]
    dec = [x for x in dec if x != ans][:3]
    return mk(4, f"If a:b = {a}:{b} and b:c = {c}:{d}, find a:c.",
              f"यदि a:b = {a}:{b} और b:c = {c}:{d}, तो a:c ज्ञात कीजिए।",
              ans, dec, f"a:c = (a/b) × (b/c) = ({a}×{c}):({b}×{d}) = {l}:{r}, lowest terms {ans}.",
              "maths.ratio.ratio_and_proportion_problems", "M")


def a5(s):
    rows = [(5, 32, 30), (8, 45, 44), (6, 28, None), (10, 36, 35), (4, 25, 30)]
    n, avg_old, avg_new = rows[s]
    if s == 2:
        ans = 7 * 30 - 6 * 28
        why = "New number = 7×30 - 6×28 = 42."
    elif s == 4:
        ans = 4 * 30 - 4 * 25
        why = "Replaced number = 4×25 + 20 = 120? Wait: new sum 120, old sum 100, so replaced number = 20."
    else:
        ans = n * avg_old - (n - 1) * avg_new
        why = f"Removed number = {n}×{avg_old} - {n - 1}×{avg_new} = {fmt(ans)}."
    dec = [ans + 4, ans - 5, ans + 8]
    qe = {
        2: "The average of 6 numbers is 28. When a seventh number is included, the average becomes 30. Find the seventh number.",
        4: "The average of 4 numbers is 25. One number is replaced by 40 and the average becomes 30. Find the replaced number.",
    }.get(s, f"The average of {n} numbers is {avg_old}. When one number is removed, the average becomes {avg_new}. Find the removed number.")
    qh = {
        2: "6 संख्याओं का औसत 28 है। सातवीं संख्या शामिल करने पर औसत 30 हो जाता है। सातवीं संख्या ज्ञात कीजिए।",
        4: "4 संख्याओं का औसत 25 है। एक संख्या को 40 से बदलने पर औसत 30 हो जाता है। बदली गई संख्या ज्ञात कीजिए।",
    }.get(s, f"{n} संख्याओं का औसत {avg_old} है। एक संख्या हटाने पर औसत {avg_new} हो जाता है। हटाई गई संख्या ज्ञात कीजिए।")
    if s == 4:
        why = "New sum = 4×30 = 120, old sum = 4×25 = 100; replaced number = 40 - 20 = 20."
    return mk(5, qe, qh, ans, dec, why,
              "maths.average.average_problems", "E")


def a6(s):
    rows = [(20, 30, 30, 40), (15, 20, 10, 30), (12, 40, 18, 50), (25, 24, 15, 32), (8, 60, 12, 45)]
    q1, p1, q2, p2 = rows[s]
    ans = (q1 * p1 + q2 * p2) / (q1 + q2)
    dec = [ans + 3, ans - 2, ans + 6]
    return mk(6, f"{q1} kg of rice at ₹{p1}/kg is mixed with {q2} kg at ₹{p2}/kg. Find the average price per kg.",
              f"{q1} किग्रा चावल ₹{p1}/किग्रा को {q2} किग्रा ₹{p2}/किग्रा के साथ मिलाया जाता है। औसत मूल्य प्रति किग्रा ज्ञात कीजिए।",
              ans, dec, f"Average = ({q1}×{p1} + {q2}×{p2})/{q1 + q2} = {fmt(ans)}.",
              "maths.average.average_problems", "M")


def a7(s):
    rows = [(400, 460, "profit"), (250, 225, "loss"), (1200, 1500, "profit"), (800, 720, "loss"), (640, 800, "profit")]
    cp, sp, kind = rows[s]
    pct = abs(sp - cp) * 100.0 / cp
    ans = f"{fmt(pct)}% {kind}"
    other = "loss" if kind == "profit" else "profit"
    dec = [f"{fmt(pct)}% {other}", f"{fmt(pct + 5)}% {kind}", f"{fmt(max(1, pct - 5))}% {kind}"]
    return mk(7, f"An article is bought for ₹{cp} and sold for ₹{sp}. Find the profit/loss percentage.",
              f"एक वस्तु ₹{cp} में खरीदी और ₹{sp} में बेची जाती है। लाभ/हानि प्रतिशत ज्ञात कीजिए।",
              ans, dec, f"{kind.title()}% = |{sp}-{cp}|/{cp} × 100 = {fmt(pct)}%.",
              "maths.profit_and_loss.profit_loss_problems", "E")


def a8(s):
    rows = [(800, 15), (1200, 20), (1500, 12), (650, 10), (960, 25)]
    mp, d = rows[s]
    ans = mp * (100 - d) / 100
    dec = [mp * d / 100, ans + 40, ans - 40]
    return mk(8, f"The marked price of an item is ₹{mp}. A discount of {d}% is given. Find the selling price.",
              f"एक वस्तु का अंकित मूल्य ₹{mp} है। {d}% छूट दी जाती है। विक्रय मूल्य ज्ञात कीजिए।",
              ans, dec, f"SP = {mp} × (100 - {d})/100 = ₹{fmt(ans)}.",
              "maths.discount.discount_problems", "E")


def a9(s):
    rows = [(5000, 8, 3), (7200, 5, 4), (4500, 6, 2.5), (8000, 7.5, 2), (3600, 10, 3)]
    p, r, t = rows[s]
    ans = p * r * t / 100
    dec = [ans + 100, ans - 90, ans * 1.1]
    return mk(9, f"Find the simple interest on ₹{p} at {r}% per annum for {t} years.",
              f"₹{p} पर {r}% वार्षिक दर से {t} वर्ष का साधारण ब्याज ज्ञात कीजिए।",
              ans, dec, f"SI = P×R×T/100 = {p}×{r}×{t}/100 = ₹{fmt(ans)}.",
              "maths.simple_interest.simple_interest_problems", "E")


def a10(s):
    rows = [(4000, 10), (5000, 20), (8000, 5), (10000, 10), (6000, 20)]
    p, r = rows[s]
    ans = p * ((1 + r / 100) ** 2 - 1)
    dec = [p * r * 2 / 100, ans + 100, ans - 80]
    return mk(10, f"Find the compound interest on ₹{p} at {r}% per annum for 2 years, compounded annually.",
              f"₹{p} पर {r}% वार्षिक दर से 2 वर्ष का चक्रवृद्धि ब्याज ज्ञात कीजिए (वार्षिक संयोजन)।",
              ans, dec, f"CI = P[(1+R/100)^2 - 1] = ₹{fmt(ans)}.",
              "maths.compound_interest.compound_interest_problems", "M")


def a11(s):
    rows = [(12, 18, "36/5"), (10, 15, "6"), (8, 12, "24/5"), (20, 30, "12"), (6, 12, "4")]
    a, b, ans = rows[s]
    dec = [str(int(a + b)), str(int(abs(a - b))), str(int((a + b) / 2))]
    dec = [x for x in dec if x != ans][:3]
    return mk(11, f"A alone can complete a job in {a} days, while B alone can complete the same job in {b} days. Working together, in how many days will the job be completed?",
              f"A अकेला एक कार्य को {a} दिनों में पूरा कर सकता है, जबकि B वही कार्य {b} दिनों में पूरा कर सकता है। साथ मिलकर कार्य कितने दिनों में पूरा होगा?",
              ans, dec, f"1/{a} + 1/{b} = {a + b}/{a * b}, so time = {a * b}/{a + b} = {ans} days.",
              "maths.time_and_work.time_and_work_problems", "M")


def a12(s):
    rows = [(6, 9, 18), (8, 12, 24), (10, 15, 30), (4, 6, 12), (12, 18, 36)]
    fill, drain, ans = rows[s]
    dec = [fill + drain, abs(drain - fill), ans + 2]
    return mk(12, f"A pipe can fill a tank in {fill} hours, while a drain can empty it in {drain} hours. If both are opened, how long will the tank take to fill?",
              f"एक पाइप टंकी को {fill} घंटे में भरता है, जबकि एक निकासी पाइप उसे {drain} घंटे में खाली करता है। दोनों खोलने पर टंकी भरने में कितना समय लगेगा?",
              ans, dec, f"Net rate = 1/{fill} - 1/{drain} = 1/{ans}, so time = {ans} hours.",
              "maths.pipes_and_cisterns.pipes_and_cisterns_problems", "M")


def a13(s):
    rows = [
        ("A car covers 240 km in 4 hours. At the same speed, how long will it take to cover 360 km?", "6", [5, 7, 8]),
        ("A train covers 150 km in 3 hours. At the same speed, how far will it go in 5 hours?", "250", [200, 300, 225]),
        ("A bus covers 300 km in 5 hours. At the same speed, how long will it take to cover 420 km?", "7", [6, 8, 9]),
        ("A cyclist covers 180 km in 2.5 hours. At the same speed, how far will he go in 4 hours?", "288", [240, 300, 270]),
        ("A car covers 420 km in 7 hours. At the same speed, how long will it take to cover 300 km?", "5", [4, 6, 7]),
    ]
    qe, ans, dec = rows[s]
    qh = [
        "एक कार 4 घंटे में 240 किमी चलती है। उसी गति से 360 किमी चलने में कितना समय लगेगा?",
        "एक ट्रेन 3 घंटे में 150 किमी चलती है। उसी गति से 5 घंटे में कितनी दूरी तय करेगी?",
        "एक बस 5 घंटे में 300 किमी चलती है। उसी गति से 420 किमी चलने में कितना समय लगेगा?",
        "एक साइकिल सवार 2.5 घंटे में 180 किमी चलता है। उसी गति से 4 घंटे में कितनी दूरी तय करेगा?",
        "एक कार 7 घंटे में 420 किमी चलती है। उसी गति से 300 किमी चलने में कितना समय लगेगा?",
    ][s]
    return mk(13, qe, qh, ans, dec, "Speed same hai, isliye distance/time ka proportion use karo.",
              "maths.arithmetic.arithmetic_problems", "E")


def a14(s):
    rows = [(150, 54, 10), (200, 72, 10), (120, 36, 12), (250, 90, 10), (180, 54, 12)]
    length, speed, ans = rows[s]
    dec = [ans + 2, ans - 2, ans + 4]
    return mk(14, f"A train {length} m long is running at {speed} km/h. How long will it take to cross a pole?",
              f"{length} मीटर लंबी ट्रेन {speed} किमी/घंटा की गति से चल रही है। एक खंभे को पार करने में कितना समय लगेगा?",
              ans, dec, f"{speed} km/h = {speed * 5 / 18} m/s; time = {length}/{speed * 5 / 18} = {ans} s.",
              "maths.train.train_speed_problems", "M")


def a15(s):
    rows = [
        ("A boat's speed in still water is 8 km/h and the stream is 2 km/h. How long will it take to go 30 km downstream?", "3"),
        ("A boat's speed in still water is 10 km/h and the stream is 2 km/h. How long will it take to go 48 km upstream?", "6"),
        ("A boat's speed in still water is 12 km/h and the stream is 3 km/h. How long will it take to go 45 km downstream?", "3"),
        ("A boat's speed in still water is 9 km/h and the stream is 3 km/h. How long will it take to go 36 km upstream?", "6"),
        ("A boat's speed in still water is 15 km/h and the stream is 5 km/h. How long will it take to go 60 km downstream?", "3"),
    ]
    qe, ans = rows[s]
    dec = [str(int(ans) + 1), str(max(1, int(ans) - 1)), str(int(ans) + 2)]
    qh = [
        "एक नाव की शांत जल में गति 8 किमी/घंटा और धारा की गति 2 किमी/घंटा है। 30 किमी धारा के अनुकूल जाने में कितना समय लगेगा?",
        "एक नाव की शांत जल में गति 10 किमी/घंटा और धारा की गति 2 किमी/घंटा है। 48 किमी धारा के प्रतिकूल जाने में कितना समय लगेगा?",
        "एक नाव की शांत जल में गति 12 किमी/घंटा और धारा की गति 3 किमी/घंटा है। 45 किमी धारा के अनुकूल जाने में कितना समय लगेगा?",
        "एक नाव की शांत जल में गति 9 किमी/घंटा और धारा की गति 3 किमी/घंटा है। 36 किमी धारा के प्रतिकूल जाने में कितना समय लगेगा?",
        "एक नाव की शांत जल में गति 15 किमी/घंटा और धारा की गति 5 किमी/घंटा है। 60 किमी धारा के अनुकूल जाने में कितना समय लगेगा?",
    ][s]
    return mk(15, qe, qh, ans, dec, "Downstream speed = boat + stream; upstream = boat - stream.",
              "maths.boats_and_streams.boat_stream_problems", "M")


def a16(s):
    rows = [(40, 3, 1, 2, 1), (60, 2, 1, 1, 1), (60, 3, 1, 3, 2), (80, 7, 1, 7, 3), (90, 4, 1, 3, 1)]
    total, m1, w1, m2, w2 = rows[s]
    milk = total * m1 / (m1 + w1)
    water = total * w1 / (m1 + w1)
    # required water = milk * w2 / m2
    need = milk * w2 / m2
    ans = need - water
    dec = [ans + 5, ans - 2, ans + 10]
    return mk(16, f"{total} litres of a mixture has milk and water in the ratio {m1}:{w1}. How much water must be added to make the ratio {m2}:{w2}?",
              f"{total} लीटर मिश्रण में दूध और पानी का अनुपात {m1}:{w1} है। अनुपात {m2}:{w2} बनाने के लिए कितना पानी मिलाना होगा?",
              ans, dec, f"Milk = {fmt(milk)} L, water = {fmt(water)} L; required water = {fmt(need)} L, so add {fmt(ans)} L.",
              "maths.mixture.mixture_problems", "H")


def a17(s):
    rows = [(5000, 12, 8000, 6, "5:4"), (6000, 10, 9000, 5, "4:3"), (8000, 12, 12000, 4, "2:1"),
            (10000, 6, 15000, 4, "1:1"), (12000, 8, 18000, 4, "4:3")]
    a, ta, b, tb, ans = rows[s]
    dec = ["3:2", "5:3", "2:3"]
    dec = [x for x in dec if x != ans][:3]
    return mk(17, f"A invests ₹{a} for {ta} months and B invests ₹{b} for {tb} months. Find their profit-sharing ratio.",
              f"A ने ₹{a} का निवेश {ta} महीनों के लिए और B ने ₹{b} का निवेश {tb} महीनों के लिए किया। लाभ का अनुपात ज्ञात कीजिए।",
              ans, dec, f"Ratio = {a}×{ta} : {b}×{tb} = {a * ta}:{b * tb} = {ans}.",
              "maths.partnership.partnership_problems", "M")


def a18(s):
    rows = [
        ("A father is 42 and his son is 12. What will be the ratio of their ages after 6 years?", "8:3"),
        ("A father is 36 and his son is 8. What will be the ratio of their ages after 4 years?", "10:3"),
        ("A mother is 30 and her daughter is 5. What will be the ratio of their ages after 5 years?", "7:2"),
        ("A is 24 and B is 16. What was the ratio of their ages 6 years ago?", "9:5"),
        ("A father is 45 and his son is 15. What will be the ratio of their ages after 5 years?", "5:2"),
    ]
    qe, ans = rows[s]
    dec = ["3:1", "4:1", "5:3"]
    dec = [x for x in dec if x != ans][:3]
    qh = [
        "पिता की आयु 42 वर्ष और पुत्र की 12 वर्ष है। 6 वर्ष बाद उनकी आयु का अनुपात क्या होगा?",
        "पिता की आयु 36 वर्ष और पुत्र की 8 वर्ष है। 4 वर्ष बाद उनकी आयु का अनुपात क्या होगा?",
        "माता की आयु 30 वर्ष और पुत्री की 5 वर्ष है। 5 वर्ष बाद उनकी आयु का अनुपात क्या होगा?",
        "A की आयु 24 वर्ष और B की 16 वर्ष है। 6 वर्ष पहले उनकी आयु का अनुपात क्या था?",
        "पिता की आयु 45 वर्ष और पुत्र की 15 वर्ष है। 5 वर्ष बाद उनकी आयु का अनुपात क्या होगा?",
    ][s]
    return mk(18, qe, qh, ans, dec, "Age difference same rehti hai; required years add/subtract karke ratio nikalo.",
              "maths.age.age_problems", "E")


def a19(s):
    rows = [(120, 4, 24, 20), (180, 6, 36, 30), (240, 8, 48, 40), (360, 12, 72, 60), (144, 6, 24, 36)]
    lcm, hcf, a, b = rows[s]
    dec = [b + 4, b - 2, b * 2]
    return mk(19, f"The LCM of two numbers is {lcm} and their HCF is {hcf}. If one number is {a}, find the other.",
              f"दो संख्याओं का LCM {lcm} और HCF {hcf} है। यदि एक संख्या {a} है, तो दूसरी संख्या ज्ञात कीजिए।",
              b, dec, f"Product = LCM × HCF = {lcm * hcf}; other = {lcm * hcf}/{a} = {b}.",
              "maths.hcf_and_lcm.hcf_and_lcm_problems", "H")


def a20(s):
    rows = [
        ("A rectangular plot is 18 m long and 12 m wide. Find its area.", 216, [206, 226, 198]),
        ("A circular field has a circumference of 44 m. Find its area. (Take π = 22/7)", 154, [144, 164, 132]),
        ("A triangular plot has a base of 16 m and a height of 9 m. Find its area.", 72, [64, 80, 60]),
        ("A square field has a perimeter of 48 m. Find its area.", 144, [156, 132, 120]),
        ("A rectangular park has a perimeter of 60 m and a length of 18 m. Find its area.", 216, [206, 226, 198]),
    ]
    qe, ans, dec = rows[s]
    qh = [
        "एक आयताकार भूखंड 18 मीटर लंबा और 12 मीटर चौड़ा है। उसका क्षेत्रफल ज्ञात कीजिए।",
        "एक वृत्ताकार खेत की परिधि 44 मीटर है। उसका क्षेत्रफल ज्ञात कीजिए। (π = 22/7 लें)",
        "एक त्रिभुजाकार भूखंड का आधार 16 मीटर और ऊँचाई 9 मीटर है। उसका क्षेत्रफल ज्ञात कीजिए।",
        "एक वर्गाकार खेत का परिमाप 48 मीटर है। उसका क्षेत्रफल ज्ञात कीजिए।",
        "एक आयताकार पार्क का परिमाप 60 मीटर और लंबाई 18 मीटर है। उसका क्षेत्रफल ज्ञात कीजिए।",
    ][s]
    return mk(20, qe, qh, ans, dec, "Standard area formula lagao; units square me hain.",
              "maths.mensuration_2d.plane_mensuration_problems", "H")


def a21(s):
    rows = [
        ("A cylinder has radius 7 cm and height 10 cm. Find its volume. (π = 22/7)", 1540, [1440, 1640, 1500]),
        ("A cube has edge 6 cm. Find its total surface area.", 216, [196, 236, 180]),
        ("A cuboid is 8 cm × 5 cm × 4 cm. Find its volume.", 160, [140, 180, 120]),
        ("A cylinder has radius 14 cm and height 5 cm. Find its volume. (π = 22/7)", 3080, [2980, 3180, 2800]),
        ("A sphere has radius 7 cm. Find its surface area. (π = 22/7)", 616, [596, 636, 700]),
    ]
    qe, ans, dec = rows[s]
    qh = [
        "एक बेलन की त्रिज्या 7 सेमी और ऊँचाई 10 सेमी है। उसका आयतन ज्ञात कीजिए। (π = 22/7)",
        "एक घन का किनारा 6 सेमी है। उसका कुल पृष्ठीय क्षेत्रफल ज्ञात कीजिए।",
        "एक घनाभ 8 सेमी × 5 सेमी × 4 सेमी है। उसका आयतन ज्ञात कीजिए।",
        "एक बेलन की त्रिज्या 14 सेमी और ऊँचाई 5 सेमी है। उसका आयतन ज्ञात कीजिए। (π = 22/7)",
        "एक गोले की त्रिज्या 7 सेमी है। उसका पृष्ठीय क्षेत्रफल ज्ञात कीजिए। (π = 22/7)",
    ][s]
    return mk(21, qe, qh, ans, dec, "3D mensuration ka formula lagao; units cubic/square hain.",
              "maths.mensuration_3d.solid_mensuration_problems", "H")


def a22(s):
    rows = [(5, 23), (4, 14), (-3, 11), (6, 34), (5, 27)]
    k, ans = rows[s]
    if s == 2:
        qe = "If x - 1/x = 3, find x^2 + 1/x^2."
        qh = "यदि x - 1/x = 3, तो x^2 + 1/x^2 ज्ञात कीजिए।"
        why = "(x - 1/x)^2 = x^2 + 1/x^2 - 2, so x^2 + 1/x^2 = 9 + 2 = 11."
    elif s == 4:
        qe = "If x - 1/x = 5, find x^2 + 1/x^2."
        qh = "यदि x - 1/x = 5, तो x^2 + 1/x^2 ज्ञात कीजिए।"
        why = "(x - 1/x)^2 = x^2 + 1/x^2 - 2, so x^2 + 1/x^2 = 25 + 2 = 27."
    else:
        qe = f"If x + 1/x = {k}, find x^2 + 1/x^2."
        qh = f"यदि x + 1/x = {k}, तो x^2 + 1/x^2 ज्ञात कीजिए।"
        why = f"(x + 1/x)^2 = x^2 + 1/x^2 + 2, so x^2 + 1/x^2 = {k}^2 - 2 = {ans}."
    dec = [ans + 2, ans - 2, ans + 4]
    return mk(22, qe, qh, ans, dec, why,
              "maths.algebra.algebraic_equations", "H")


def a23(s):
    rows = [(4, 6, "red", "2/5"), (5, 7, "red", "5/12"), (3, 5, "blue", "5/8"), (6, 4, "red", "3/5"), (7, 3, "blue", "3/10")]
    r, b, colour, ans = rows[s]
    total = r + b
    dec = [
        ["3/5", "2/3", "1/2"],
        ["7/12", "5/7", "1/2"],
        ["3/8", "3/5", "2/3"],
        ["2/5", "3/4", "1/2"],
        ["7/10", "3/7", "1/3"],
    ][s]
    dec = [x for x in dec if x != ans][:3]
    assert len(dec) == 3
    return mk(23, f"A box contains {r} red and {b} blue marbles. One marble is drawn at random. What is the probability that it is {colour}?",
              f"एक बॉक्स में {r} लाल और {b} नीले कंचे हैं। एक कंचा यादृच्छिक रूप से निकाला जाता है। उसके { 'लाल' if colour == 'red' else 'नीला' } होने की प्रायिकता क्या है?",
              ans, dec, f"Favourable = {r if colour == 'red' else b}, total = {total}; probability = {ans}.",
              "maths.probability.probability_problems", "E")


def a24(s):
    rows = [
        ("Find the median of 7, 9, 4, 11, 8.", 8, [7, 9, 11], "Sorted: 4, 7, 8, 9, 11; median = 8."),
        ("Find the mean of 12, 15, 18, 21, 24.", 18, [17, 19, 20], "Sum = 90, count = 5, mean = 18."),
        ("Find the median of 10, 14, 12, 16, 18, 20.", 15, [14, 16, 18], "Sorted: 10, 12, 14, 16, 18, 20; median = (14+16)/2 = 15."),
        ("Find the mode of 5, 7, 5, 9, 5, 8.", 5, [7, 8, 9], "5 sabse zyada baar (3 times) aata hai."),
        ("Find the range of 23, 17, 31, 12, 26.", 19, [18, 20, 14], "Range = 31 - 12 = 19."),
    ]
    qe, ans, dec, why = rows[s]
    qh = [
        "7, 9, 4, 11, 8 का माध्यक ज्ञात कीजिए।",
        "12, 15, 18, 21, 24 का माध्य ज्ञात कीजिए।",
        "10, 14, 12, 16, 18, 20 का माध्यक ज्ञात कीजिए।",
        "5, 7, 5, 9, 5, 8 का बहुलक ज्ञात कीजिए।",
        "23, 17, 31, 12, 26 का परिसर ज्ञात कीजिए।",
    ][s]
    return mk(24, qe, qh, ans, dec, why,
              "maths.statistics.statistics_problems", "E")


def a25(s):
    rows = [
        ("A sum of money doubles itself in 8 years at simple interest. Find the rate.", "12.5"),
        ("A sum of money triples itself in 10 years at simple interest. Find the rate.", "20"),
        ("A sum of money doubles itself in 12 years at simple interest. Find the rate.", "25/3"),
        ("A sum becomes 1.5 times in 5 years at simple interest. Find the rate.", "10"),
        ("A sum of money triples itself in 12 years at simple interest. Find the rate.", "50/3"),
    ]
    qe, ans = rows[s]
    dec = [
        ["10", "15", "8"],
        ["15", "25", "18"],
        ["10", "12", "8"],
        ["8", "12", "15"],
        ["15", "12", "20"],
    ][s]
    dec = [x for x in dec if x != ans][:3]
    assert len(dec) == 3
    qh = [
        "कोई धन साधारण ब्याज पर 8 वर्ष में दुगना हो जाता है। दर ज्ञात कीजिए।",
        "कोई धन साधारण ब्याज पर 10 वर्ष में तिगुना हो जाता है। दर ज्ञात कीजिए।",
        "कोई धन साधारण ब्याज पर 12 वर्ष में दुगना हो जाता है। दर ज्ञात कीजिए।",
        "कोई धन साधारण ब्याज पर 5 वर्ष में 1.5 गुना हो जाता है। दर ज्ञात कीजिए।",
        "कोई धन साधारण ब्याज पर 12 वर्ष में तिगुना हो जाता है। दर ज्ञात कीजिए।",
    ][s]
    return mk(25, qe, qh, ans, dec, "SI me interest = (final - principal); R = interest×100/(P×T).",
              "maths.simple_interest.simple_interest_problems", "H")


DIFFS = ["E", "M", "M", "M", "E", "M", "E", "E", "E", "M", "M", "M", "E", "M", "M", "H", "M", "E", "H", "E", "H", "H", "E", "E", "H"]
FUNCS = [a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14, a15, a16, a17, a18, a19, a20, a21, a22, a23, a24, a25]


def main():
    os.makedirs(OUT, exist_ok=True)
    for s in range(5):
        rows = []
        for n, fn in enumerate(FUNCS, 1):
            q = fn(s)
            q["p_id"] = f"ssc_cgl_quant_s{s + 1}_{n:02d}"
            q["difficulty"] = DIFFS[n - 1]
            rows.append(q)
        with open(os.path.join(OUT, f"set{s + 1}.json"), "w", encoding="utf-8") as fh:
            json.dump(rows, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
        print(f"aptitude set{s + 1}: {len(rows)} questions")


if __name__ == "__main__":
    main()
