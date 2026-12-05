import json, os, re

OUT = 'sectional_mock/bihar_amin'
KEYS = set(json.load(open('revision/topic_tags.json'))['tags'])

def num(x):
    if isinstance(x, float) and x.is_integer():
        x = int(x)
    return f"{x:g}" if isinstance(x, float) else str(x)

def dn(ans, cands):
    out = []
    for c in cands:
        c = round(c, 2)
        if c >= 0 and c != ans and num(c) != num(ans) and num(c) not in out:
            out.append(num(c))
    k = 1
    while len(out) < 3:
        for c in (ans + k, ans - k):
            if c >= 0 and c != ans and num(c) != num(ans) and num(c) not in out:
                out.append(num(c))
                if len(out) == 3:
                    break
        k += 1
    return out[:3]

def build_set(s):
    Q = []
    def add(qe, qh, ans, dists, tag, steps):
        Q.append(dict(qe=qe, qh=qh, ans=str(ans), dists=list(dists), tag=tag, steps=list(steps)))

    # 1 percentage
    x, y = [(15, 240), (12, 350), (25, 480), (18, 250), (22, 400)][s]
    a = x * y / 100
    add([f"What is {x}% of {y}?", f"{x}% of {y} equals:"][s % 2],
        [f"{y} का {x}% कितना है?", f"{y} का {x} प्रतिशत कितना होगा?"][s % 2],
        num(a), dn(a, [a + 5, a - 5, a + 10, a - 10]),
        'maths.percentage.percentage_problems',
        [f"{x}% = {x}/100.", f"{x}/100 × {y} = {num(a)}."])

    # 2 profit and loss
    cp, p = [(400, 15), (750, 12), (1250, 8), (960, 25), (640, 20)][s]
    a = cp * (1 + p / 100)
    add([f"An article bought for ₹{cp} is sold at {p}% profit. Find its selling price.",
         f"The cost price of an item is ₹{cp}. At {p}% profit, its selling price is:"][s % 2],
        [f"₹{cp} में खरीदी वस्तु को {p}% लाभ पर बेचा गया। विक्रय मूल्य ज्ञात कीजिए।",
         f"किसी वस्तु का क्रय मूल्य ₹{cp} है। {p}% लाभ पर विक्रय मूल्य क्या होगा?"][s % 2],
        num(a), dn(a, [a + 20, a - 20, a + 40, a - 40]),
        'maths.profit_and_loss.profit_loss_problems',
        [f"SP = CP × (1 + profit%/100).", f"= {cp} × {1 + p/100:.2f} = {num(a)}."])

    # 3 discount
    mp, d = [(800, 10), (1500, 20), (2400, 25), (1250, 12), (960, 15)][s]
    a = mp * (1 - d / 100)
    add([f"The marked price of an item is ₹{mp}. After a {d}% discount, its selling price is:",
         f"Find the selling price of an item marked at ₹{mp} after {d}% discount."][s % 2],
        [f"₹{mp} अंकित मूल्य वाली वस्तु पर {d}% छूट के बाद विक्रय मूल्य क्या होगा?",
         f"₹{mp} के अंकित मूल्य पर {d}% छूट देने पर कितना मूल्य मिलेगा?"][s % 2],
        num(a), dn(a, [a + 50, a - 50, a + 100, a - 100]),
        'maths.discount.discount_problems',
        [f"SP = MP × (1 - discount%/100).", f"= {mp} × {1 - d/100:.2f} = {num(a)}."])

    # 4 simple interest
    P, R, T = [(5000, 8, 2), (7200, 5, 3), (4500, 10, 4), (6400, 6, 2.5), (8400, 7, 3)][s]
    a = P * R * T / 100
    add([f"Find the simple interest on ₹{P} at {R}% per annum for {T} years.",
         f"The simple interest on ₹{P} at {R}% p.a. for {T} years is:"][s % 2],
        [f"₹{P} पर {R}% वार्षिक दर से {T} वर्ष का साधारण ब्याज ज्ञात कीजिए।",
         f"₹{P} पर {R}% वार्षिक दर से {T} वर्षों का साधारण ब्याज कितना होगा?"][s % 2],
        num(a), dn(a, [a + 100, a - 100, a + 200, a - 200]),
        'maths.simple_interest.simple_interest_problems',
        [f"SI = P × R × T / 100.", f"= {P} × {R} × {T} / 100 = {num(a)}."])

    # 5 compound interest (2 years)
    P, R = [(10000, 10), (8000, 5), (12500, 8), (15000, 12), (6000, 20)][s]
    a = P * ((1 + R / 100) ** 2 - 1)
    add([f"Find the compound interest on ₹{P} at {R}% per annum for 2 years.",
         f"The compound interest on ₹{P} at {R}% p.a. for 2 years is:"][s % 2],
        [f"₹{P} पर {R}% वार्षिक दर से 2 वर्ष का चक्रवृद्धि ब्याज ज्ञात कीजिए।",
         f"₹{P} पर {R}% वार्षिक दर से 2 वर्षों का चक्रवृद्धि ब्याज कितना होगा?"][s % 2],
        num(a), dn(a, [a + 100, a - 100, a + 200, a - 200]),
        'maths.compound_interest.compound_interest_problems',
        [f"A = P(1 + R/100)^2, CI = A - P.", f"CI = {num(a)}."])

    # 6 average
    nums = [(12, 18, 24), (25, 30, 35, 40), (16, 22, 28, 34, 40), (45, 55, 65), (8, 12, 16, 20)][s]
    a = sum(nums) / len(nums)
    lst = ', '.join(map(str, nums))
    add([f"Find the average of {lst}.", f"The average of the numbers {lst} is:"][s % 2],
        [f"{lst} का औसत ज्ञात कीजिए।", f"संख्याओं {lst} का औसत क्या है?"][s % 2],
        num(a), dn(a, [a + 2, a - 2, a + 3, a - 3]),
        'maths.average.average_problems',
        [f"Sum = {sum(nums)}.", f"Average = {sum(nums)}/{len(nums)} = {num(a)}."])

    # 7 ratio
    total, r1, r2 = [(1200, 2, 3), (2400, 3, 5), (1800, 4, 5), (3500, 2, 5), (2700, 4, 5)][s]
    a = total * min(r1, r2) / (r1 + r2)
    add([f"₹{total} is divided between A and B in the ratio {r1} : {r2}. What is the smaller share?",
         f"Divide ₹{total} in the ratio {r1} : {r2}. The smaller share is:"][s % 2],
        [f"₹{total} को A और B में {r1} : {r2} के अनुपात में बाँटा गया। छोटा हिस्सा कितना है?",
         f"₹{total} को {r1} : {r2} के अनुपात में बाँटने पर छोटा हिस्सा क्या होगा?"][s % 2],
        num(a), dn(a, [a + 50, a - 50, a + 100, a - 100]),
        'maths.ratio.ratio_and_proportion_problems',
        [f"Total parts = {r1 + r2}.", f"Smaller share = {total} × {min(r1,r2)}/{r1+r2} = {num(a)}."])

    # 8 time and work
    d1, d2 = [(12, 6), (10, 15), (20, 30), (8, 24), (18, 9)][s]
    a = 1 / (1 / d1 + 1 / d2)
    add([f"A alone can do a work in {d1} days and B alone in {d2} days. Working together, they will finish it in:",
         f"A takes {d1} days and B takes {d2} days to complete a work. Together they take:"][s % 2],
        [f"A अकेला काम {d1} दिनों में और B अकेला {d2} दिनों में करता है। दोनों मिलकर कितने दिनों में करेंगे?",
         f"A को काम पूरा करने में {d1} दिन और B को {d2} दिन लगते हैं। साथ मिलकर कितने दिन लगेंगे?"][s % 2],
        num(a), dn(a, [a + 1, a - 1, a + 2, a - 2]),
        'maths.time_and_work.time_and_work_problems',
        [f"One day work = 1/{d1} + 1/{d2}.", f"Time = {num(a)} days."])

    # 9 pipes
    h1, h2 = [(6, 3), (12, 4), (10, 15), (8, 24), (20, 5)][s]
    a = 1 / (1 / h1 + 1 / h2)
    add([f"One pipe fills a tank in {h1} hours and another in {h2} hours. If both are opened together, the tank fills in:",
         f"Two pipes can fill a tank in {h1} hours and {h2} hours respectively. Working together, they take:"][s % 2],
        [f"एक नल टंकी को {h1} घंटे में और दूसरा {h2} घंटे में भरता है। दोनों साथ खोलने पर टंकी कितने घंटे में भरेगी?",
         f"दो नल एक टंकी को क्रमशः {h1} और {h2} घंटे में भरते हैं। साथ में कितना समय लगेगा?"][s % 2],
        num(a), dn(a, [a + 1, a - 1, a + 2, a - 2]),
        'maths.pipes_and_cisterns.pipes_and_cisterns_problems',
        [f"Part filled in 1 hour = 1/{h1} + 1/{h2}.", f"Time = {num(a)} hours."])

    # 10 train
    speed, sec = [(72, 15), (90, 8), (54, 25), (108, 12), (60, 18)][s]
    a = speed * 5 / 18 * sec
    add([f"A train running at {speed} km/h crosses a pole in {sec} seconds. Its length is:",
         f"Find the length of a train moving at {speed} km/h that crosses a pole in {sec} seconds."][s % 2],
        [f"{speed} किमी/घंटा की गति से चलती ट्रेन {sec} सेकंड में खंभा पार करती है। ट्रेन की लंबाई ज्ञात कीजिए।",
         f"{speed} किमी/घंटा की गति वाली ट्रेन {sec} सेकंड में एक खंभा पार करती है। लंबाई कितनी है?"][s % 2],
        num(a), dn(a, [a + 50, a - 50, a + 100, a - 100]),
        'maths.train.train_speed_problems',
        [f"Speed = {speed} × 5/18 m/s.", f"Length = speed × time = {num(a)} m."])

    # 11 boats
    b, st = [(12, 3), (15, 5), (18, 4), (20, 6), (14, 4)][s]
    a = b + st
    add([f"The speed of a boat in still water is {b} km/h and the stream is {st} km/h. Its downstream speed is:",
         f"A boat's still-water speed is {b} km/h; the stream flows at {st} km/h. Find the downstream speed."][s % 2],
        [f"शांत जल में नाव की गति {b} किमी/घंटा और धारा की गति {st} किमी/घंटा है। धारा के अनुकूल गति ज्ञात कीजिए।",
         f"नाव की शांत जल गति {b} किमी/घंटा और धारा {st} किमी/घंटा है। अनुप्रवाह गति क्या होगी?"][s % 2],
        num(a), dn(a, [a + 2, a - 2, a + 3, a - 3]),
        'maths.boats_and_streams.boat_stream_problems',
        [f"Downstream = boat speed + stream speed.", f"= {b} + {st} = {num(a)} km/h."])

    # 12 rectangle
    l, w = [(15, 8), (22, 12), (18, 14), (25, 16), (30, 18)][s]
    a = l * w
    add([f"Find the area of a rectangle of length {l} cm and breadth {w} cm.",
         f"The area of a rectangle with sides {l} cm and {w} cm is:"][s % 2],
        [f"{l} सेमी लंबाई और {w} सेमी चौड़ाई वाले आयत का क्षेत्रफल ज्ञात कीजिए।",
         f"{l} सेमी × {w} सेमी माप के आयत का क्षेत्रफल क्या है?"][s % 2],
        f"{num(a)} cm²", [x + ' cm²' for x in dn(a, [a + 10, a - 10, a + 20, a - 20])],
        'maths.mensuration_2d.plane_mensuration_problems',
        [f"Area = length × breadth.", f"= {l} × {w} = {num(a)} cm²."])

    # 13 circle
    r = [7, 14, 21, 3.5, 10.5][s]
    a = 22 / 7 * r * r
    add([f"Find the area of a circle of radius {num(r)} cm. (Take π = 22/7)",
         f"The area of a circle with radius {num(r)} cm is (π = 22/7):"][s % 2],
        [f"{num(r)} सेमी त्रिज्या वाले वृत्त का क्षेत्रफल ज्ञात कीजिए। (π = 22/7 लें)",
         f"{num(r)} सेमी त्रिज्या वाले वृत्त का क्षेत्रफल क्या होगा? (π = 22/7)"][s % 2],
        f"{num(a)} cm²", [x + ' cm²' for x in dn(a, [a + 11, a - 11, a + 22, a - 22])],
        'maths.mensuration_2d.plane_mensuration_problems',
        [f"Area = πr².", f"= (22/7) × {num(r)}² = {num(a)} cm²."])

    # 14 triangle
    base, h = [(12, 9), (16, 7), (20, 15), (18, 11), (24, 13)][s]
    a = base * h / 2
    add([f"Find the area of a triangle with base {base} cm and height {h} cm.",
         f"A triangle has base {base} cm and height {h} cm. Its area is:"][s % 2],
        [f"{base} सेमी आधार और {h} सेमी ऊँचाई वाले त्रिभुज का क्षेत्रफल ज्ञात कीजिए।",
         f"{base} सेमी आधार और {h} सेमी ऊँचाई वाले त्रिभुज का क्षेत्रफल क्या है?"][s % 2],
        f"{num(a)} cm²", [x + ' cm²' for x in dn(a, [a + 6, a - 6, a + 12, a - 12])],
        'maths.mensuration_2d.plane_mensuration_problems',
        [f"Area = 1/2 × base × height.", f"= 1/2 × {base} × {h} = {num(a)} cm²."])

    # 15 algebra
    coef, cons, rhs = [(3, 5, 20), (4, 7, 31), (5, 3, 38), (6, 9, 57), (7, 4, 67)][s]
    a = (rhs - cons) / coef
    add([f"If {coef}x + {cons} = {rhs}, then x equals:",
         f"Solve for x: {coef}x + {cons} = {rhs}."][s % 2],
        [f"यदि {coef}x + {cons} = {rhs} हो, तो x का मान क्या है?",
         f"x का मान ज्ञात कीजिए: {coef}x + {cons} = {rhs}."][s % 2],
        num(a), dn(a, [a + 1, a - 1, a + 2, a - 2]),
        'maths.algebra.algebraic_equations',
        [f"{coef}x = {rhs} - {cons} = {rhs-cons}.", f"x = {rhs-cons}/{coef} = {num(a)}."])

    def addh(fe, fh, rows, tag):
        subj, subjh, ans, dists = rows[s]
        add(fe[s % 2].format(subj), fh[s % 2].format(subjh), ans, dists, tag,
            [f"'{subj}' ke liye sahi uttar {ans} hai."])

    # 1 sandhi
    addh(["Which type of sandhi is present in '{}'?", "Identify the sandhi type in '{}'."],
         ["'{}' में कौन-सी संधि है?", "'{}' शब्द में संधि का कौन-सा प्रकार है?"],
         [("सूर्योदय", "सूर्योदय", "गुण संधि", ["दीर्घ संधि", "यण संधि", "वृद्धि संधि"]),
          ("विद्यार्थी", "विद्यार्थी", "दीर्घ संधि", ["गुण संधि", "यण संधि", "वृद्धि संधि"]),
          ("नरेंद्र", "नरेंद्र", "गुण संधि", ["दीर्घ संधि", "यण संधि", "वृद्धि संधि"]),
          ("पुस्तकालय", "पुस्तकालय", "दीर्घ संधि", ["गुण संधि", "यण संधि", "वृद्धि संधि"]),
          ("राजेश", "राजेश", "गुण संधि", ["दीर्घ संधि", "यण संधि", "वृद्धि संधि"])],
         'hindi.grammar.grammar_and_usage')

    # 2 samasa
    addh(["Which type of samasa is used in '{}'?", "Identify the samasa type in '{}'."],
         ["'{}' में कौन-सा समास है?", "'{}' शब्द में समास का कौन-सा भेद है?"],
         [("राजपुत्र", "राजपुत्र", "तत्पुरुष", ["कर्मधारय", "बहुव्रीहि", "द्वंद्व"]),
          ("नीलकमल", "नीलकमल", "कर्मधारय", ["तत्पुरुष", "बहुव्रीहि", "अव्ययीभाव"]),
          ("चतुर्भुज", "चतुर्भुज", "बहुव्रीहि", ["तत्पुरुष", "कर्मधारय", "द्वंद्व"]),
          ("दिनरात", "दिनरात", "द्वंद्व", ["तत्पुरुष", "बहुव्रीहि", "अव्ययीभाव"]),
          ("यथाशक्ति", "यथाशक्ति", "अव्ययीभाव", ["तत्पुरुष", "कर्मधारय", "द्वंद्व"])],
         'hindi.grammar.grammar_and_usage')

    # 3 paryayvachi
    addh(["Which word is a synonym of '{}'?", "Choose the word with the same meaning as '{}'."],
         ["'{}' का पर्यायवाची कौन-सा है?", "'{}' के लिए समान अर्थ वाला शब्द कौन-सा है?"],
         [("पृथ्वी", "पृथ्वी", "धरती", ["आकाश", "जल", "अग्नि"]),
          ("सूर्य", "सूर्य", "रवि", ["चंद्र", "तारा", "मेघ"]),
          ("जल", "जल", "पानी", ["वायु", "मिट्टी", "अग्नि"]),
          ("पुष्प", "पुष्प", "फूल", ["पत्ता", "फल", "डाली"]),
          ("वायु", "वायु", "पवन", ["जल", "अग्नि", "आकाश"])],
         'hindi.grammar.grammar_and_usage')

    # 4 vilom
    addh(["What is the antonym of '{}'?", "Choose the opposite of '{}'."],
         ["'{}' का विलोम क्या है?", "'{}' का उल्टा अर्थ देने वाला शब्द कौन-सा है?"],
         [("दिन", "दिन", "रात", ["सुबह", "शाम", "दोपहर"]),
          ("सुख", "सुख", "दुख", ["आनंद", "हर्ष", "प्रसन्नता"]),
          ("ज्ञान", "ज्ञान", "अज्ञान", ["विद्या", "बुद्धि", "समझ"]),
          ("आदि", "आदि", "अंत", ["प्रारंभ", "शुरू", "मूल"]),
          ("हार", "हार", "जीत", ["पराजय", "हानि", "संघर्ष"])],
         'hindi.grammar.grammar_and_usage')

    # 5 muhavara
    addh(["What is the meaning of the idiom '{}'?", "Choose the correct meaning of '{}'."],
         ["'{}' मुहावरे का अर्थ क्या है?", "'{}' का सही अर्थ चुनिए।"],
         [("नौ दो ग्यारह होना", "नौ दो ग्यारह होना", "भाग जाना", ["डर जाना", "सो जाना", "लड़ पड़ना"]),
          ("आँखों का तारा", "आँखों का तारा", "बहुत प्यारा", ["बहुत बड़ा", "बहुत बूढ़ा", "बहुत दूर"]),
          ("ईद का चाँद होना", "ईद का चाँद होना", "बहुत दिनों बाद दिखना", ["रोज दिखना", "कभी न दिखना", "छिप जाना"]),
          ("अंगूठा दिखाना", "अंगूठा दिखाना", "साफ इनकार करना", ["स्वागत करना", "आदर करना", "मदद करना"]),
          ("लोहे के चने चबाना", "लोहे के चने चबाना", "कठिन काम करना", ["आसान काम करना", "व्यर्थ बैठना", "मदद माँगना"])],
         'hindi.grammar.grammar_and_usage')

    # 6 lokokti
    addh(["What is the meaning of the proverb '{}'?", "Choose the correct meaning of '{}'."],
         ["'{}' लोकोक्ति का अर्थ क्या है?", "'{}' का सही अर्थ चुनिए।"],
         [("अंधों में काना राजा", "अंधों में काना राजा", "अयोग्य लोगों में थोड़ा योग्य व्यक्ति भी बड़ा माना जाता है", ["सभी लोग बराबर होते हैं", "राजा को अंधा होना चाहिए", "योग्यता का कोई महत्व नहीं"]),
          ("नाच न जाने आँगन टेढ़ा", "नाच न जाने आँगन टेढ़ा", "अपनी अयोग्यता छिपाने के लिए बहाना बनाना", ["नाच सीखना", "आँगन साफ करना", "घर बदलना"]),
          ("थोथा चना बाजे घना", "थोथा चना बाजे घना", "ज्ञान कम होने पर भी अधिक दिखावा करना", ["ज्ञान अधिक होना", "चने की खेती", "धीमी आवाज में बोलना"]),
          ("एक पंथ दो काज", "एक पंथ दो काज", "एक प्रयास से दो लाभ", ["दो प्रयासों से एक लाभ", "बिना प्रयास लाभ", "दोनों हाथों से काम"]),
          ("जैसी संगत वैसी रंगत", "जैसी संगत वैसी रंगत", "संगत के अनुसार व्यक्ति का स्वभाव बदलता है", ["संगत से कोई प्रभाव नहीं पड़ता", "रंग केवल कपड़ों से जुड़ा है", "अकेले रहना अच्छा है"])],
         'hindi.grammar.grammar_and_usage')

    # 7 one word
    addh(["Which single word means '{}'?", "Choose the one-word substitution for '{}'."],
         ["'{}' के लिए उपयुक्त एक शब्द कौन-सा है?", "'{}' को एक शब्द में कैसे कहेंगे?"],
         [("जिसकी कोई तुलना न हो", "जिसकी कोई तुलना न हो", "अनुपम", ["साधारण", "प्रसिद्ध", "अज्ञात"]),
          ("जो ईश्वर को मानता हो", "जो ईश्वर को मानता हो", "आस्तिक", ["नास्तिक", "अज्ञेय", "आशावादी"]),
          ("जो सब कुछ जानता हो", "जो सब कुछ जानता हो", "सर्वज्ञ", ["अल्पज्ञ", "विद्वान", "मूर्ख"]),
          ("जिसे कभी बुढ़ापा न आए", "जिसे कभी बुढ़ापा न आए", "अजर", ["मरणशील", "वृद्ध", "क्षणभंगुर"]),
          ("जो दूसरों का भला करे", "जो दूसरों का भला करे", "परोपकारी", ["स्वार्थी", "परनिंदक", "उदासीन"])],
         'hindi.grammar.grammar_and_usage')

    # 8 tadbhav
    addh(["What is the tadbhav form of '{}'?", "Choose the tadbhav form of '{}'."],
         ["'{}' का तद्भव रूप क्या है?", "'{}' का तद्भव शब्द चुनिए।"],
         [("अक्षि", "अक्षि", "आँख", ["कान", "नाक", "पैर"]),
          ("कर्ण", "कर्ण", "कान", ["आँख", "दाँत", "नाक"]),
          ("दंत", "दंत", "दाँत", ["आँख", "कान", "पैर"]),
          ("नासिका", "नासिका", "नाक", ["आँख", "कान", "हाथ"]),
          ("पाद", "पाद", "पैर", ["हाथ", "नाक", "दाँत"])],
         'hindi.grammar.grammar_and_usage')

    # 9 plural
    addh(["What is the plural of '{}'?", "Choose the plural form of '{}'."],
         ["'{}' का बहुवचन क्या है?", "'{}' का वचन बदलकर बहुवचन कीजिए।"],
         [("लड़का", "लड़का", "लड़के", ["लड़की", "लड़कपन", "लड़कों"]),
          ("किताब", "किताब", "किताबें", ["किताबी", "किताबघर", "किताबों"]),
          ("नदी", "नदी", "नदियाँ", ["नदीपुत्र", "नदीय", "नदियों"]),
          ("माला", "माला", "मालाएँ", ["माली", "मालिक", "मालाओं"]),
          ("बात", "बात", "बातें", ["बातूनी", "बातचीत", "बातों"])],
         'hindi.grammar.grammar_and_usage')

    # 10 feminine
    addh(["What is the feminine form of '{}'?", "Choose the feminine form of '{}'."],
         ["'{}' का स्त्रीलिंग रूप क्या है?", "'{}' का स्त्रीलिंग चुनिए।"],
         [("राजा", "राजा", "रानी", ["राजकुमारी", "राजसी", "राज्य"]),
          ("बालक", "बालक", "बालिका", ["बालकनी", "बाल्य", "बालिश"]),
          ("लेखक", "लेखक", "लेखिका", ["लेखनी", "लेख", "लेखन"]),
          ("शेर", "शेर", "शेरनी", ["शेरू", "शेरगाह", "शेरदहाड़"]),
          ("नायक", "नायक", "नायिका", ["नायकी", "नायकत्व", "नायपन"])],
         'hindi.grammar.grammar_and_usage')

    # 11 karaka (custom)
    karaka = [("राम ने पत्र लिखा", "ने", "कर्ता कारक", ["कर्म कारक", "अपादान कारक", "संप्रदान कारक"]),
              ("मोहन ने रोटी खाई", "रोटी", "कर्म कारक", ["कर्ता कारक", "करण कारक", "अधिकरण कारक"]),
              ("पेड़ से पत्ते गिरे", "से", "अपादान कारक", ["कर्म कारक", "संप्रदान कारक", "करण कारक"]),
              ("माँ ने बच्चे को दूध दिया", "को", "संप्रदान कारक", ["कर्म कारक", "अपादान कारक", "अधिकरण कारक"]),
              ("कलम से लिखो", "से", "करण कारक", ["कर्ता कारक", "संप्रदान कारक", "अधिकरण कारक"])]
    sent, word, ans, dists = karaka[s]
    add(f"In the sentence '{sent}', which case (karaka) does '{word}' represent?",
        f"वाक्य '{sent}' में '{word}' कौन-सा कारक है?",
        ans, dists, 'hindi.grammar.sentence_structure',
        [f"'{word}' yahan {ans} ka chinha hai."])

    # 12 tense
    addh(["Which tense is used in the sentence '{}'?", "Identify the tense of '{}'."],
         ["वाक्य '{}' में कौन-सा काल है?", "'{}' वाक्य का काल पहचानिए।"],
         [("वह स्कूल जाता है।", "वह स्कूल जाता है।", "सामान्य वर्तमान", ["सामान्य भूत", "सामान्य भविष्य", "अपूर्ण वर्तमान"]),
          ("वह कल आया।", "वह कल आया।", "सामान्य भूत", ["सामान्य वर्तमान", "पूर्ण भूत", "सामान्य भविष्य"]),
          ("वह कल जाएगा।", "वह कल जाएगा।", "सामान्य भविष्य", ["सामान्य वर्तमान", "सामान्य भूत", "अपूर्ण भविष्य"]),
          ("वह पढ़ रहा है।", "वह पढ़ रहा है।", "अपूर्ण वर्तमान", ["सामान्य वर्तमान", "पूर्ण वर्तमान", "अपूर्ण भूत"]),
          ("उसने खाना खा लिया है।", "उसने खाना खा लिया है।", "पूर्ण वर्तमान", ["सामान्य वर्तमान", "अपूर्ण वर्तमान", "सामान्य भूत"])],
         'hindi.grammar.sentence_structure')

    # 13 adjective
    addh(["Which type of adjective is used in '{}'?", "Identify the adjective type in '{}'."],
         ["'{}' में विशेषण का कौन-सा भेद है?", "'{}' में प्रयुक्त विशेषण किस प्रकार का है?"],
         [("नीला आकाश", "नीला आकाश", "गुणवाचक", ["संख्यावाचक", "सार्वनामिक", "भाववाचक"]),
          ("दस लड़के", "दस लड़के", "संख्यावाचक", ["गुणवाचक", "सार्वनामिक", "प्रश्नवाचक"]),
          ("यह पुस्तक", "यह पुस्तक", "सार्वनामिक", ["गुणवाचक", "संख्यावाचक", "भाववाचक"]),
          ("कुछ लोग", "कुछ लोग", "अनिश्चित संख्यावाचक", ["निश्चित संख्यावाचक", "गुणवाचक", "सार्वनामिक"]),
          ("कौन-सा घर", "कौन-सा घर", "प्रश्नवाचक", ["सार्वनामिक", "गुणवाचक", "संख्यावाचक"])],
         'hindi.grammar.grammar_and_usage')

    # 14 noun
    addh(["Which type of noun is used in '{}'?", "Identify the noun type in '{}'."],
         ["'{}' में कौन-सी संज्ञा है?", "'{}' में संज्ञा का कौन-सा भेद है?"],
         [("राम", "राम", "व्यक्तिवाचक", ["जातिवाचक", "समूहवाचक", "भाववाचक"]),
          ("नदी", "नदी", "जातिवाचक", ["व्यक्तिवाचक", "द्रव्यवाचक", "भाववाचक"]),
          ("सेना", "सेना", "समूहवाचक", ["जातिवाचक", "व्यक्तिवाचक", "भाववाचक"]),
          ("ईमानदारी", "ईमानदारी", "भाववाचक", ["जातिवाचक", "द्रव्यवाचक", "समूहवाचक"]),
          ("सोना", "सोना", "द्रव्यवाचक", ["जातिवाचक", "भाववाचक", "व्यक्तिवाचक"])],
         'hindi.grammar.grammar_and_usage')

    # 15 alankara
    addh(["Which figure of speech is used in '{}'?", "Identify the alankara in '{}'."],
         ["'{}' में कौन-सा अलंकार है?", "'{}' में प्रयुक्त अलंकार पहचानिए।"],
         [("उसका मुख चाँद है", "उसका मुख चाँद है", "रूपक", ["उपमा", "अनुप्रास", "यमक"]),
          ("उसका मुख चाँद जैसा है", "उसका मुख चाँद जैसा है", "उपमा", ["रूपक", "अनुप्रास", "विरोधाभास"]),
          ("चारु चंद्र की चंचल किरणें", "चारु चंद्र की चंचल किरणें", "अनुप्रास", ["उपमा", "रूपक", "यमक"]),
          ("कहीं धूप, कहीं छाँव", "कहीं धूप, कहीं छाँव", "विरोधाभास", ["उपमा", "अनुप्रास", "रूपक"]),
          ("कनक कनक ते सौ गुनी", "कनक कनक ते सौ गुनी", "यमक", ["अनुप्रास", "उपमा", "विरोधाभास"])],
         'hindi.grammar.grammar_and_usage')

    # rotate within the maths and Hindi blocks
    m, h = Q[:15], Q[15:]
    mo, ho = (s * 4) % 15, (s * 3) % 15
    return m[mo:] + m[:mo] + h[ho:] + h[:ho]

os.makedirs(OUT, exist_ok=True)
for s in range(5):
    Q = build_set(s)
    assert len(Q) == 30, (s, len(Q))
    out = []
    for i, q in enumerate(Q, 1):
        idx = (i - 1 + s) % 4
        dists = []
        for x in q['dists']:
            if x != q['ans'] and x not in dists:
                dists.append(x)
        assert len(dists) >= 3, (s, i, q['dists'])
        opts, it = [], iter(dists)
        for j in range(4):
            opts.append(q['ans'] if j == idx else next(it))
        assert len(set(opts)) == 4, (s, i, opts)
        assert q['tag'] in KEYS, (s, i, q['tag'])
        steps = q['steps'] + [f"Atah, sahi vikalp '{q['ans']}' hai."]
        e = '\n'.join(f"Step {k}: {t}" for k, t in enumerate(steps, 1))
        out.append(dict(p_id=f"bihar_amin_s{s+1}_{i:02d}", qe=q['qe'], qh=q['qh'],
                        oe=opts, oh=opts[:], a=idx, e=e, topic_tag=q['tag']))
    p = f"{OUT}/set{s+1}.json"
    json.dump(out, open(p, 'w'), ensure_ascii=False, indent=2)
    open(p, 'a').write('\n')
    print(p, len(out))

