#!/usr/bin/env python3
"""Build SSC CGL Tier 1 reasoning sectionals: 5 sets x 25 fresh questions."""
import json
import os

OUT = "sectional_mock/ssc/cgl/reasoning"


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
    assert len(oh_decoys) == 3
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


def r1(s):
    rows = [
        ("Doctor", "Hospital", "Teacher", "School", ["College", "Student", "Book"],
         "डॉक्टर", "अस्पताल", "शिक्षक", "स्कूल", ["कॉलेज", "छात्र", "पुस्तक"]),
        ("Author", "Book", "Architect", "Building", ["Blueprint", "Engineer", "Office"],
         "लेखक", "पुस्तक", "वास्तुकार", "भवन", ["नक्शा", "इंजीनियर", "कार्यालय"]),
        ("Cow", "Calf", "Horse", "Foal", ["Pony", "Mare", "Kitten"],
         "गाय", "बछड़ा", "घोड़ा", "बछेड़ा", ["टट्टू", "घोड़ी", "बिल्ली का बच्चा"]),
        ("Thermometer", "Temperature", "Barometer", "Pressure", ["Humidity", "Rainfall", "Wind"],
         "थर्मामीटर", "तापमान", "बैरोमीटर", "दबाव", ["आर्द्रता", "वर्षा", "हवा"]),
        ("Cobbler", "Shoe", "Carpenter", "Furniture", ["Wood", "Saw", "House"],
         "मोची", "जूता", "बढ़ई", "फर्नीचर", ["लकड़ी", "आरी", "मकान"]),
    ]
    a, b, c, d, dec, ha, hb, hc, hd, hdec = rows[s]
    return mk(1, f"{a} : {b} :: {c} : ?", f"{ha} : {hb} :: {hc} : ?", d, dec,
              f"{c} ka kaam/place {d} hai, jaise {a} ka {b}. Isliye sahi vikalp '{d}' hai.",
              "reasoning.analogy.word_analogy", "E", hd, hdec)


def r2(s):
    rows = [
        (6, 42, 8, 72, [56, 64, 80], "n(n + 1)"),
        (9, 90, 11, 132, [110, 121, 144], "n(n + 1)"),
        (5, 30, 12, 156, [132, 144, 168], "n(n + 1)"),
        (7, 63, 13, 195, [169, 182, 208], "n(n + 2)"),
        (4, 20, 14, 210, [196, 182, 224], "n(n + 1)"),
    ]
    a, b, c, d, dec, pat = rows[s]
    return mk(2, f"{a} : {b} :: {c} : ?", f"संख्या संबंध पहचानिए: {a} : {b} :: {c} : ?", d, dec,
              f"Pattern {pat} hai: {a} ke liye {b}, isliye {c} ke liye {d}.",
              "reasoning.numeric_analogy.number_relationships", "E")


def r3(s):
    rows = [
        ("AZ, BY, CX, ?", "DW", ["DV", "EW", "DX"]),
        ("BD, FH, JL, ?", "NP", ["MN", "NO", "OP"]),
        ("C, F, I, L, ?", "O", ["N", "P", "Q"]),
        ("Z, X, V, T, ?", "R", ["S", "Q", "P"]),
        ("AB, DE, GH, ?", "JK", ["IJ", "KL", "JM"]),
    ]
    q, ans, dec = rows[s]
    return mk(3, f"Find the next term: {q}", f"अगला पद ज्ञात कीजिए: {q}", ans, dec,
              f"Har baar pattern ke hisaab se agla term '{ans}' aata hai.",
              "reasoning.alphabetical_series.letter_patterns", "E")


def r4(s):
    rows = [
        ("3, 8, 15, 24, ?", 35, [32, 36, 48], "n^2 - 1"),
        ("2, 6, 12, 20, ?", 30, [28, 32, 36], "n(n + 1)"),
        ("5, 11, 23, 47, ?", 95, [91, 94, 96], "2n + 1"),
        ("81, 64, 49, 36, ?", 25, [16, 27, 30], "descending squares"),
        ("4, 9, 19, 39, ?", 79, [69, 78, 80], "2n + 1"),
    ]
    q, ans, dec, pat = rows[s]
    return mk(4, f"Find the missing number: {q}", f"अगली संख्या ज्ञात कीजिए: {q}", ans, dec,
              f"Series ka pattern {pat} hai, isliye missing term {ans} hai.",
              "reasoning.number_series.number_series", "E")


def r5(s):
    rows = [
        ("LAMP", "MBNQ", "DESK", "EFTL", ["EFSL", "DFTL", "EFTM"]),
        ("GOLD", "HPME", "SILVER", "TJMWFS", ["TJMVFS", "SJMWFS", "TJMWFT"]),
        ("CAT", "DBU", "MOUSE", "NPVTF", ["NPVSF", "MPVTF", "NPVTG"]),
        ("PEN", "QFO", "TABLE", "UBCMF", ["UBCNF", "TBCMF", "UBCME"]),
        ("BIRD", "CJSE", "CHAIR", "DIBJS", ["DIBIS", "DICJS", "DJBJS"]),
    ]
    a, ac, b, ans, dec = rows[s]
    return mk(5, f"If {a} is coded as {ac}, how is {b} coded?",
              f"यदि {a} को {ac} लिखा जाता है, तो {b} को कैसे लिखा जाएगा?",
              ans, dec, f"Har letter ko ek aage badhaya gaya hai (+1), isliye {b} = {ans}.",
              "reasoning.coding.letter_coding", "E")


def r6(s):
    rows = [
        ("If A = 1, B = 2, ..., Z = 26, how is FACE coded?", "6-1-3-5",
         ["6-2-3-5", "6-1-4-5", "5-1-3-5"],
         "A=1, ..., Z=26 ke hisaab se F=6, A=1, C=3, E=5."),
        ("If A = 0, B = 1, ..., Z = 25, how is DOG coded?", "3-14-6",
         ["4-14-6", "3-15-6", "3-14-7"],
         "A=0 se D=3, O=14, G=6."),
        ("If A = 26, B = 25, ..., Z = 1, how is CAGE coded?", "24-26-20-22",
         ["24-26-21-22", "23-26-20-22", "24-25-20-22"],
         "Reverse position se C=24, A=26, G=20, E=22."),
        ("If every letter's position is increased by 2, how is GO coded? (A=1)", "9-17",
         ["8-16", "9-16", "10-18"],
         "G=7 aur O=15; dono me 2 jodne par 9 aur 17."),
        ("If the code is the sum of letter positions (A=1), what is the code for BAD?", "7",
         ["6", "8", "9"],
         "B=2, A=1, D=4; sum = 7."),
    ]
    q, ans, dec, why = rows[s]
    qh = [
        "यदि A = 1, B = 2, ..., Z = 26 है, तो FACE को कैसे कोडित किया जाएगा?",
        "यदि A = 0, B = 1, ..., Z = 25 है, तो DOG को कैसे कोडित किया जाएगा?",
        "यदि A = 26, B = 25, ..., Z = 1 है, तो CAGE को कैसे कोडित किया जाएगा?",
        "यदि प्रत्येक अक्षर के स्थान में 2 जोड़ा जाए, तो GO का कोड क्या होगा? (A=1)",
        "यदि कोड अक्षर-स्थानों का योग है (A=1), तो BAD का कोड क्या है?",
    ][s]
    return mk(6, q, qh, ans, dec, why,
              "reasoning.coding.number_coding", "M")


def r7(s):
    rows = [
        ("A is the son of B. B is the sister of C. C is the father of D. How is A related to D?",
         "Cousin", ["Brother", "Nephew", "Uncle"],
         "A is B's son and B is C's sister, so A is C's nephew; D is C's child, so A and D are cousins.",
         "A, B का पुत्र है। B, C की बहन है। C, D का पिता है। A, D से किस प्रकार संबंधित है?",
         "चचेरा भाई", ["भाई", "भतीजा", "चाचा"]),
        ("A is B's mother. C is B's sister. D is C's father. How is A related to D?",
         "Wife", ["Sister", "Daughter", "Mother"],
         "A is the mother of B and C; D is the father of C, so A and D are husband and wife.",
         "A, B की माता है। C, B की बहन है। D, C का पिता है। A, D से किस प्रकार संबंधित है?",
         "पत्नी", ["बहन", "पुत्री", "माता"]),
        ("X is Y's brother. Y is Z's daughter. W is Z's son. How is X related to W?",
         "Brother", ["Father", "Maternal uncle", "Paternal uncle"],
         "X and W are both sons of Z (Y is Z's daughter), so X is W's brother.",
         "X, Y का भाई है। Y, Z की पुत्री है। W, Z का पुत्र है। X, W से किस प्रकार संबंधित है?",
         "भाई", ["पिता", "मामा", "चाचा"]),
        ("M is N's father. O is N's mother. P is O's father. How is M related to P?",
         "Son-in-law", ["Son", "Brother", "Father"],
         "M is O's husband and P is O's father, so M is P's son-in-law.",
         "M, N का पिता है। O, N की माता है। P, O का पिता है। M, P से किस प्रकार संबंधित है?",
         "दामाद", ["पुत्र", "भाई", "पिता"]),
        ("R is S's sister. T is S's son. U is T's father. How is R related to U?",
         "Sister-in-law", ["Wife", "Mother", "Sister"],
         "U is S's husband; R is S's sister, so R is U's sister-in-law.",
         "R, S की बहन है। T, S का पुत्र है। U, T का पिता है। R, U से किस प्रकार संबंधित है?",
         "साली", ["पत्नी", "माता", "बहन"]),
    ]
    qe, ans, dec, why, qh, hans, hdec = rows[s]
    return mk(7, qe, qh, ans, dec, why,
              "reasoning.blood_relations.family_relationships", "E", hans, hdec)


def r8(s):
    rows = [
        ("A man walks 6 km north, then turns right and walks 8 km. How far is he from the starting point?",
         10, [14, 2, 8], "6-8-10 right triangle"),
        ("A person walks 5 km east, then turns left and walks 12 km. How far is he from the start?",
         13, [17, 7, 12], "5-12-13 right triangle"),
        ("A person facing north turns 90° clockwise, then 180° anticlockwise. Which direction is he facing now?",
         "West", ["East", "South", "North"], "North → East → West"),
        ("A man walks 3 km south, then turns left and walks 4 km. How far is he from the start?",
         5, [7, 1, 4], "3-4-5 right triangle"),
        ("A man walks 7 km west, then turns right and walks 24 km. How far is he from the start?",
         25, [31, 17, 24], "7-24-25 right triangle"),
    ]
    qe, ans, dec, why = rows[s]
    qh = [
        "एक व्यक्ति 6 किमी उत्तर चलता है, फिर दाएँ मुड़कर 8 किमी चलता है। वह प्रारंभिक बिंदु से कितनी दूर है?",
        "एक व्यक्ति 5 किमी पूर्व चलता है, फिर बाएँ मुड़कर 12 किमी चलता है। वह प्रारंभ से कितनी दूर है?",
        "उत्तर की ओर मुख करता एक व्यक्ति 90° दक्षिणावर्त, फिर 180° वामावर्त घूमता है। अब वह किस दिशा में है?",
        "एक व्यक्ति 3 किमी दक्षिण चलता है, फिर बाएँ मुड़कर 4 किमी चलता है। वह प्रारंभ से कितनी दूर है?",
        "एक व्यक्ति 7 किमी पश्चिम चलता है, फिर दाएँ मुड़कर 24 किमी चलता है। वह प्रारंभ से कितनी दूर है?",
    ][s]
    hdec = [["14", "2", "8"], ["17", "7", "12"], ["पूर्व", "दक्षिण", "उत्तर"], ["7", "1", "4"], ["31", "17", "24"]][s]
    hans = ans if isinstance(ans, str) else fmt(ans)
    return mk(8, qe, qh, ans, dec, f"{why}, isliye distance/direction '{ans}' hai.",
              "reasoning.direction_sense.direction_and_distance", "E", hans, hdec)


def r9(s):
    rows = [
        ("In a class of 40 students, A is 12th from the top. What is A's rank from the bottom?",
         29, [28, 30, 27], "40 - 12 + 1 = 29"),
        ("In a class of 50 students, B is 18th from the bottom. What is B's rank from the top?",
         33, [32, 34, 31], "50 - 18 + 1 = 33"),
        ("In a row of 35 children, C is 9th from the left and 12th from the right. How many children are between C and the right end?",
         11, [12, 14, 10], "Right end se C 12th hai, to uske baad 11 children."),
        ("In a class, D is 7th from the top and 19th from the bottom. How many students are in the class?",
         25, [26, 24, 27], "7 + 19 - 1 = 25"),
        ("In a row of 45 children, E is 21st from the left. What is E's rank from the right?",
         25, [24, 26, 23], "45 - 21 + 1 = 25"),
    ]
    qe, ans, dec, why = rows[s]
    qh = [
        "40 छात्रों की कक्षा में A ऊपर से 12वें स्थान पर है। नीचे से A का स्थान क्या है?",
        "50 छात्रों की कक्षा में B नीचे से 18वें स्थान पर है। ऊपर से B का स्थान क्या है?",
        "35 बच्चों की पंक्ति में C बाएँ से 9वें और दाएँ से 12वें स्थान पर है। C के और दाएँ छोर के बीच कितने बच्चे हैं?",
        "एक कक्षा में D ऊपर से 7वें और नीचे से 19वें स्थान पर है। कक्षा में कुल कितने छात्र हैं?",
        "45 बच्चों की पंक्ति में E बाएँ से 21वें स्थान पर है। दाएँ से E का स्थान क्या है?",
    ][s]
    return mk(9, qe, qh, ans, dec, why,
              "reasoning.ranking.position_and_order", "E")


def r10(s):
    rows = [
        ("Statements: All pens are books. All books are tables. Conclusions: I. All pens are tables. II. Some tables are pens.",
         "Both I and II follow"),
        ("Statements: Some cats are dogs. No dog is a cow. Conclusions: I. Some cats are not cows. II. No cat is a cow.",
         "Only I follows"),
        ("Statements: All A are B. Some B are C. Conclusions: I. Some A are C. II. Some C are B.",
         "Only II follows"),
        ("Statements: No tree is a stone. Some stones are rocks. Conclusions: I. Some rocks are not trees. II. No rock is a tree.",
         "Only I follows"),
        ("Statements: Some doctors are writers. All writers are poets. Conclusions: I. Some doctors are poets. II. All poets are writers.",
         "Only I follows"),
    ]
    qe, ans = rows[s]
    opts = ["Only I follows", "Only II follows", "Both I and II follow", "Neither I nor II follows"]
    dec = [x for x in opts if x != ans]
    qh = [
        "कथन: सभी कलम किताबें हैं। सभी किताबें मेज हैं। निष्कर्ष: I. सभी कलम मेज हैं। II. कुछ मेज कलम हैं।",
        "कथन: कुछ बिल्लियाँ कुत्ते हैं। कोई कुत्ता गाय नहीं है। निष्कर्ष: I. कुछ बिल्लियाँ गाय नहीं हैं। II. कोई बिल्ली गाय नहीं है।",
        "कथन: सभी A, B हैं। कुछ B, C हैं। निष्कर्ष: I. कुछ A, C हैं। II. कुछ C, B हैं।",
        "कथन: कोई पेड़ पत्थर नहीं है। कुछ पत्थर चट्टानें हैं। निष्कर्ष: I. कुछ चट्टानें पेड़ नहीं हैं। II. कोई चट्टान पेड़ नहीं है।",
        "कथन: कुछ डॉक्टर लेखक हैं। सभी लेखक कवि हैं। निष्कर्ष: I. कुछ डॉक्टर कवि हैं। II. सभी कवि लेखक हैं।",
    ][s]
    hmap = {
        "Only I follows": "केवल I अनुसरण करता है",
        "Only II follows": "केवल II अनुसरण करता है",
        "Both I and II follow": "I और II दोनों अनुसरण करते हैं",
        "Neither I nor II follows": "न I न II अनुसरण करता है",
    }
    return mk(10, qe, qh, ans, dec, f"Syllogism ke niyamon se: {ans}.",
              "reasoning.syllogism.logical_conclusions", "M", hmap[ans], [hmap[x] for x in dec])


def r11(s):
    rows = [
        ("A > B ≥ C = D", "I. A > D   II. B ≥ D", "Both I and II follow"),
        ("P ≤ Q < R = S", "I. P < R   II. Q < S", "Both I and II follow"),
        ("X ≥ Y > Z ≤ W", "I. X > Z   II. W > Y", "Only I follows"),
        ("M = N ≥ O < P", "I. M ≥ O   II. P > N", "Only I follows"),
        ("A < B ≤ C = D", "I. A < C   II. B ≤ D", "Both I and II follow"),
    ]
    st, con, ans = rows[s]
    opts = ["Only I follows", "Only II follows", "Both I and II follow", "Neither I nor II follows"]
    dec = [x for x in opts if x != ans]
    qe = f"Statements: {st}. Conclusions: {con}. Which conclusion follows?"
    qh = f"कथन: {st}। निष्कर्ष: {con}। कौन-सा निष्कर्ष अनुसरण करता है?"
    hmap = {
        "Only I follows": "केवल I अनुसरण करता है",
        "Only II follows": "केवल II अनुसरण करता है",
        "Both I and II follow": "I और II दोनों अनुसरण करते हैं",
        "Neither I nor II follows": "न I न II अनुसरण करता है",
    }
    return mk(11, qe, qh, ans, dec, f"Inequality chain se seedha compare karke: {ans}.",
              "reasoning.inequality.coded_inequalities", "M", hmap[ans], [hmap[x] for x in dec])


def r12(s):
    rows = [
        ("Five friends A, B, C, D and E sit in a row facing north. A is at the extreme left. C is between A and B. D is second to the right of B. Who is at the extreme right?",
         "D", ["E", "B", "C"],
         "A _ C B _ D arrangement: A, C, B, E, D; extreme right D.",
         "पाँच मित्र A, B, C, D और E उत्तर की ओर मुख करके एक पंक्ति में बैठे हैं। A सबसे बाएँ है। C, A और B के बीच है। D, B के दूसरे स्थान दाईं ओर है। सबसे दाएँ कौन है?",
         "D", ["E", "B", "C"]),
        ("Five friends P, Q, R, S and T sit in a row facing north. R is at the extreme right. Q is immediately left of R. P is second from the left. T is adjacent to P. Who is in the middle?",
         "S", ["T", "Q", "P"],
         "P, T, S, Q, R; middle is S.",
         "पाँच मित्र P, Q, R, S और T उत्तर की ओर मुख करके एक पंक्ति में बैठे हैं। R सबसे दाएँ है। Q, R के ठीक बाएँ है। P बाएँ से दूसरे स्थान पर है। T, P के बगल में है। बीच में कौन है?",
         "S", ["T", "Q", "P"]),
        ("Five friends A, B, C, D and E sit in a row facing north. B is at the extreme right. A is second to the left of B. C is immediately right of D. Who is at the extreme left?",
         "D", ["E", "A", "C"],
         "D, C, A, E, B; extreme left D.",
         "पाँच मित्र A, B, C, D और E उत्तर की ओर मुख करके एक पंक्ति में बैठे हैं। B सबसे दाएँ है। A, B के दूसरे स्थान बाईं ओर है। C, D के ठीक दाएँ है। सबसे बाएँ कौन है?",
         "D", ["E", "A", "C"]),
        ("Five friends P, Q, R, S and T sit in a row facing north. P is at the extreme left. T is second to the right of P. Q is immediately left of R. Who is at the extreme right?",
         "R", ["S", "T", "Q"],
         "P, S, T, Q, R; extreme right R.",
         "पाँच मित्र P, Q, R, S और T उत्तर की ओर मुख करके एक पंक्ति में बैठे हैं। P सबसे बाएँ है। T, P के दूसरे स्थान दाईं ओर है। Q, R के ठीक बाएँ है। सबसे दाएँ कौन है?",
         "R", ["S", "T", "Q"]),
        ("Five friends A, B, C, D and E sit in a row facing north. E is at the extreme right. B is third to the left of E. C is immediately left of D. Who is second from the left?",
         "B", ["A", "C", "D"],
         "A, B, C, D, E; second from left B.",
         "पाँच मित्र A, B, C, D और E उत्तर की ओर मुख करके एक पंक्ति में बैठे हैं। E सबसे दाएँ है। B, E के तीसरे स्थान बाईं ओर है। C, D के ठीक बाएँ है। बाएँ से दूसरा कौन है?",
         "B", ["A", "C", "D"]),
    ]
    qe, ans, dec, why, qh, hans, hdec = rows[s]
    return mk(12, qe, qh, ans, dec, why,
              "reasoning.puzzles.arrangement_puzzles", "H", hans, hdec)


def r13(s):
    rows = [
        ("A is taller than B but shorter than C. D is taller than C. Who is the tallest?",
         "D", ["A", "B", "C"], "D > C > A > B, so D.",
         "A, B से लंबा है लेकिन C से छोटा है। D, C से लंबा है। सबसे लंबा कौन है?",
         "D", ["A", "B", "C"]),
        ("P is heavier than Q but lighter than R. S is lighter than Q. Who is the lightest?",
         "S", ["P", "Q", "R"], "R > P > Q > S, so S.",
         "P, Q से भारी है लेकिन R से हल्का है। S, Q से हल्का है। सबसे हल्का कौन है?",
         "S", ["P", "Q", "R"]),
        ("A is older than B. C is younger than B. D is older than A. Who is the youngest?",
         "C", ["A", "B", "D"], "D > A > B > C, so C.",
         "A, B से बड़ा है। C, B से छोटा है। D, A से बड़ा है। सबसे छोटा कौन है?",
         "C", ["A", "B", "D"]),
        ("X is faster than Y but slower than Z. W is faster than Z. Who is the fastest?",
         "W", ["X", "Y", "Z"], "W > Z > X > Y, so W.",
         "X, Y से तेज़ है लेकिन Z से धीमा है। W, Z से तेज़ है। सबसे तेज़ कौन है?",
         "W", ["X", "Y", "Z"]),
        ("M is richer than N but poorer than O. P is poorer than N. Who is the poorest?",
         "P", ["M", "N", "O"], "O > M > N > P, so P.",
         "M, N से अमीर है लेकिन O से गरीब है। P, N से गरीब है। सबसे गरीब कौन है?",
         "P", ["M", "N", "O"]),
    ]
    qe, ans, dec, why, qh, hans, hdec = rows[s]
    return mk(13, qe, qh, ans, dec, why,
              "reasoning.ranking.position_and_order", "M", hans, hdec)


def r14(s):
    rows = [
        ("A lives on floor 3. B lives two floors above A. C lives immediately below B. On which floor does C live?",
         "4", ["5", "3", "6"], "B is on 5, C immediately below B is on 4.",
         "A तीसरी मंज़िल पर रहता है। B, A से दो मंज़िल ऊपर रहता है। C, B के ठीक नीचे रहता है। C किस मंज़िल पर रहता है?"),
        ("P lives on floor 2. Q lives three floors above P. R lives immediately above Q. On which floor does R live?",
         "6", ["5", "4", "3"], "Q is on 5, R immediately above Q is on 6.",
         "P दूसरी मंज़िल पर रहता है। Q, P से तीन मंज़िल ऊपर रहता है। R, Q के ठीक ऊपर रहता है। R किस मंज़िल पर रहता है?"),
        ("X lives on floor 5. Y lives two floors below X. Z lives immediately below Y. On which floor does Z live?",
         "2", ["3", "4", "1"], "Y is on 3, Z immediately below Y is on 2.",
         "X पाँचवीं मंज़िल पर रहता है। Y, X से दो मंज़िल नीचे रहता है। Z, Y के ठीक नीचे रहता है। Z किस मंज़िल पर रहता है?"),
        ("M lives on floor 1. N lives four floors above M. O lives immediately below N. On which floor does O live?",
         "4", ["5", "3", "6"], "N is on 5, O immediately below N is on 4.",
         "M पहली मंज़िल पर रहता है। N, M से चार मंज़िल ऊपर रहता है। O, N के ठीक नीचे रहता है। O किस मंज़िल पर रहता है?"),
        ("A lives on floor 6. B lives three floors below A. C lives immediately above B. On which floor does C live?",
         "4", ["3", "5", "2"], "B is on 3, C immediately above B is on 4.",
         "A छठी मंज़िल पर रहता है। B, A से तीन मंज़िल नीचे रहता है। C, B के ठीक ऊपर रहता है। C किस मंज़िल पर रहता है?"),
    ]
    qe, ans, dec, why, qh = rows[s]
    return mk(14, qe, qh, ans, dec, why,
              "reasoning.puzzles.arrangement_puzzles", "E")


def r15(s):
    rows = [
        ("4, 9, 16, 25, 30", "30", ["4", "9", "25"], "30 is not a perfect square; the rest are."),
        ("3, 5, 7, 11, 14", "14", ["3", "7", "11"], "14 is composite; the rest are prime."),
        ("8, 27, 64, 100, 125", "100", ["27", "64", "125"], "100 is not a perfect cube; the rest are cubes."),
        ("2, 4, 8, 16, 24", "24", ["4", "8", "16"], "24 is not a power of 2; the rest are."),
        ("12, 18, 24, 30, 35", "35", ["12", "18", "30"], "35 is not a multiple of 6; the rest are."),
    ]
    q, ans, dec, why = rows[s]
    return mk(15, f"Find the odd one out: {q}", f"विषम संख्या चुनिए: {q}", ans, dec, why,
              "reasoning.odd_one_out.odd_one_out", "E")


def r16(s):
    rows = [
        (["Apple", "Apply", "Appear", "Appeal"], "Apply"),
        (["Bark", "Barn", "Barrel", "Barrier"], "Barrier"),
        (["Cast", "Castle", "Casual", "Caste"], "Casual"),
        (["Metal", "Method", "Meter", "Metro"], "Metro"),
        (["Plain", "Plan", "Plane", "Plant"], "Plant"),
    ]
    words, ans = rows[s]
    dec = [w for w in words if w != ans]
    return mk(16, "Which word comes last in dictionary order? " + ", ".join(words),
              "शब्दकोश के अनुसार कौन-सा शब्द अंत में आएगा? " + ", ".join(words),
              ans, dec, f"Dictionary order me '{ans}' sabse baad me aata hai.",
              "reasoning.alphabetical_series.letter_patterns", "M")


def r17(s):
    rows = [
        ("If 15 August 2024 was Thursday, what day was 15 August 2025?", "Friday",
         ["Saturday", "Wednesday", "Sunday"], "365 days = 1 odd day, so Thursday + 1 = Friday."),
        ("If 26 January 2024 was Friday, what day was 26 January 2025?", "Sunday",
         ["Saturday", "Monday", "Thursday"], "2024 is a leap year, so 366 days = 2 odd days: Friday + 2 = Sunday."),
        ("If 2 October 2023 was Monday, what day was 2 October 2024?", "Wednesday",
         ["Tuesday", "Thursday", "Monday"], "The interval includes 29 February 2024, so 366 days = 2 odd days: Monday + 2 = Wednesday."),
        ("If 1 January 2025 was Wednesday, what day was 1 January 2026?", "Thursday",
         ["Wednesday", "Friday", "Saturday"], "365 days = 1 odd day, so Wednesday + 1 = Thursday."),
        ("If 15 August 2023 was Tuesday, what day was 15 August 2024?", "Thursday",
         ["Wednesday", "Friday", "Monday"], "The interval includes 29 February 2024, so 366 days = 2 odd days: Tuesday + 2 = Thursday."),
    ]
    qe, ans, dec, why = rows[s]
    qh = [
        "यदि 15 अगस्त 2024 को गुरुवार था, तो 15 अगस्त 2025 को कौन-सा दिन था?",
        "यदि 26 जनवरी 2024 को शुक्रवार था, तो 26 जनवरी 2025 को कौन-सा दिन था?",
        "यदि 2 अक्टूबर 2023 को सोमवार था, तो 2 अक्टूबर 2024 को कौन-सा दिन था?",
        "यदि 1 जनवरी 2025 को बुधवार था, तो 1 जनवरी 2026 को कौन-सा दिन था?",
        "यदि 15 अगस्त 2023 को मंगलवार था, तो 15 अगस्त 2024 को कौन-सा दिन था?",
    ][s]
    hmap = {"Friday": "शुक्रवार", "Saturday": "शनिवार", "Wednesday": "बुधवार", "Sunday": "रविवार",
            "Monday": "सोमवार", "Thursday": "गुरुवार", "Tuesday": "मंगलवार"}
    return mk(17, qe, qh, ans, dec, why,
              "reasoning.clock_and_calendar.clock_and_calendar", "M", hmap[ans], [hmap[x] for x in dec])


def r18(s):
    rows = [
        ("3:40", 130, [120, 140, 110]),
        ("5:20", 40, [30, 50, 45]),
        ("7:30", 45, [30, 60, 50]),
        ("9:10", 145, [135, 155, 150]),
        ("2:50", 145, [135, 155, 150]),
    ]
    t, ans, dec = rows[s]
    return mk(18, f"What is the smaller angle between the hour and minute hands at {t}?",
              f"{t} पर घंटे और मिनट की सुइयों के बीच छोटा कोण कितना है?",
              ans, dec, f"Angle = |30H - 5.5M|; {t} ke liye chhota angle {ans}° hai.",
              "reasoning.clock_and_calendar.clock_and_calendar", "M")


def r19(s):
    rows = [
        ("Statement: The government has banned single-use plastic. Conclusions: I. Plastic pollution may decrease. II. All plastic production will stop.",
         "Only I follows", "Ban se pollution kam ho sakta hai, lekin sab production band hona zaroori nahi."),
        ("Statement: The price of petrol has increased by 10%. Conclusions: I. Transport cost may rise. II. People will stop using vehicles.",
         "Only I follows", "Petrol mehnga hone se transport cost badh sakta hai; log vehicles use karna band karenge, ye pakka nahi."),
        ("Statement: A new flyover has been opened to traffic. Conclusions: I. Traffic congestion may reduce. II. Travel time on that route may reduce.",
         "Both I and II follow", "Flyover se congestion aur travel time dono kam ho sakte hain."),
        ("Statement: The company reported a loss for the third consecutive year. Conclusions: I. Its financial position may be weak. II. It will close next year.",
         "Only I follows", "Lagatar loss financial weakness dikhata hai, par next year bandh hona guaranteed nahi."),
        ("Statement: The university has increased the number of engineering seats. Conclusions: I. More students may get admission. II. Engineering fees will definitely fall.",
         "Only I follows", "Seats badhne se zyada students admission pa sakte hain; fees girna pakka nahi."),
    ]
    qe, ans, why = rows[s]
    opts = ["Only I follows", "Only II follows", "Both I and II follow", "Neither I nor II follows"]
    dec = [x for x in opts if x != ans]
    hmap = {
        "Only I follows": "केवल I अनुसरण करता है",
        "Only II follows": "केवल II अनुसरण करता है",
        "Both I and II follow": "I और II दोनों अनुसरण करते हैं",
        "Neither I nor II follows": "न I न II अनुसरण करता है",
    }
    qh = [
        "कथन: सरकार ने सिंगल-यूज़ प्लास्टिक पर प्रतिबंध लगा दिया है। निष्कर्ष: I. प्लास्टिक प्रदूषण कम हो सकता है। II. सभी प्लास्टिक उत्पादन बंद हो जाएगा।",
        "कथन: पेट्रोल की कीमत 10% बढ़ गई है। निष्कर्ष: I. परिवहन लागत बढ़ सकती है। II. लोग वाहनों का उपयोग बंद कर देंगे।",
        "कथन: यातायात के लिए एक नया फ्लाईओवर खोला गया है। निष्कर्ष: I. यातायात भीड़ कम हो सकती है। II. उस मार्ग पर यात्रा का समय कम हो सकता है।",
        "कथन: कंपनी ने लगातार तीसरे वर्ष घाटा दर्ज किया है। निष्कर्ष: I. उसकी वित्तीय स्थिति कमजोर हो सकती है। II. वह अगले वर्ष बंद हो जाएगी।",
        "कथन: विश्वविद्यालय ने इंजीनियरिंग सीटों की संख्या बढ़ा दी है। निष्कर्ष: I. अधिक छात्रों को प्रवेश मिल सकता है। II. इंजीनियरिंग की फीस निश्चित रूप से घटेगी।",
    ][s]
    return mk(19, qe, qh, ans, dec, why,
              "reasoning.logical_reasoning.critical_reasoning", "H", hmap[ans], [hmap[x] for x in dec])


def r20(s):
    rows = [
        ("If North is called East, East is called South, South is called West and West is called North, then a person walking towards actual West is said to be walking towards which direction?",
         "North", ["South", "East", "West"],
         "Actual West ka code North hai."),
        ("If North is called South, South is called East, East is called West and West is called North, then actual East is called:",
         "West", ["East", "North", "South"], "East ka naya naam West hai."),
        ("If North-East is called North, South-East is called East, South-West is called South and North-West is called West, then actual South-West is called:",
         "South", ["West", "North", "East"], "South-West ka naya naam South hai."),
        ("If North is called North-West, North-West is called West, West is called South-West and South-West is called South, then actual West is called:",
         "South-West", ["North-West", "South", "North"], "West ka naya naam South-West hai."),
        ("If East is called North-East, North-East is called North, North is called North-West and North-West is called West, then actual North is called:",
         "North-West", ["West", "North-East", "South"], "North ka naya naam North-West hai."),
    ]
    qe, ans, dec, why = rows[s]
    qh = [
        "यदि उत्तर को पूर्व, पूर्व को दक्षिण, दक्षिण को पश्चिम और पश्चिम को उत्तर कहा जाए, तो वास्तविक पश्चिम की ओर जाने वाला व्यक्ति किस दिशा में जा रहा कहलाएगा?",
        "यदि उत्तर को दक्षिण, दक्षिण को पूर्व, पूर्व को पश्चिम और पश्चिम को उत्तर कहा जाए, तो वास्तविक पूर्व को क्या कहा जाएगा?",
        "यदि उत्तर-पूर्व को उत्तर, दक्षिण-पूर्व को पूर्व, दक्षिण-पश्चिम को दक्षिण और उत्तर-पश्चिम को पश्चिम कहा जाए, तो वास्तविक दक्षिण-पश्चिम को क्या कहा जाएगा?",
        "यदि उत्तर को उत्तर-पश्चिम, उत्तर-पश्चिम को पश्चिम, पश्चिम को दक्षिण-पश्चिम और दक्षिण-पश्चिम को दक्षिण कहा जाए, तो वास्तविक पश्चिम को क्या कहा जाएगा?",
        "यदि पूर्व को उत्तर-पूर्व, उत्तर-पूर्व को उत्तर, उत्तर को उत्तर-पश्चिम और उत्तर-पश्चिम को पश्चिम कहा जाए, तो वास्तविक उत्तर को क्या कहा जाएगा?",
    ][s]
    hmap = {"North": "उत्तर", "South": "दक्षिण", "East": "पूर्व", "West": "पश्चिम",
            "North-East": "उत्तर-पूर्व", "North-West": "उत्तर-पश्चिम",
            "South-East": "दक्षिण-पूर्व", "South-West": "दक्षिण-पश्चिम"}
    return mk(20, qe, qh, ans, dec, why,
              "reasoning.direction_sense.direction_and_distance", "M", hmap[ans], [hmap[x] for x in dec])


def r21(s):
    rows = [
        ("(4, 9, 16), (9, 16, 25), (16, 25, ?)", 36, [30, 35, 40], "Har row me consecutive squares hain; 16, 25 ke baad 36."),
        ("(2, 3, 13), (3, 4, 25), (4, 5, ?)", 41, [29, 36, 45], "Row ka third number = first^2 + second^2; 4^2 + 5^2 = 41."),
        ("(5, 6, 61), (6, 7, 85), (7, 8, ?)", 113, [97, 105, 121], "Third = a^2 + b^2; 7^2 + 8^2 = 113."),
        ("(3, 4, 25), (5, 12, 169), (8, 15, ?)", 289, [225, 256, 300], "Third = hypotenuse ka square; 8^2 + 15^2 = 289."),
        ("(7, 8, 15), (9, 10, 19), (11, 12, ?)", 23, [21, 22, 24], "Third = sum of first two; 11 + 12 = 23."),
    ]
    q, ans, dec, why = rows[s]
    return mk(21, f"Find the missing number: {q}", f"लुप्त संख्या ज्ञात कीजिए: {q}", ans, dec, why,
              "reasoning.number_series.number_series", "H")


def r22(s):
    rows = [
        ("South", "135° clockwise", "North-West"),
        ("East", "135° anticlockwise", "North-West"),
        ("North", "225° clockwise", "South-West"),
        ("West", "225° anticlockwise", "North-East"),
        ("South", "90° clockwise", "West"),
    ]
    start, turn, ans = rows[s]
    dec = [d for d in ["North", "South", "East", "West", "North-East", "North-West", "South-East", "South-West"] if d != ans][:3]
    return mk(22, f"A person facing {start} turns {turn}. Which direction is he facing now?",
              f"{start} की ओर मुख करता व्यक्ति {turn} घूमता है। अब वह किस दिशा में है?",
              ans, dec, f"{start} se {turn} ghoomne par direction {ans} ho jati hai.",
              "reasoning.direction_sense.direction_and_distance", "M")


def r23(s):
    rows = [
        ("8 + 4 − 2 × 3 ÷ 1", 14, [10, 12, 16]),
        ("12 ÷ 6 + 2 − 3 × 2", 14, [8, 10, 18]),
        ("18 ÷ 3 + 2 × 5 − 1", 19, [15, 17, 21]),
        ("20 − 4 + 3 × 2 ÷ 2", 15, [9, 12, 18]),
        ("16 − 4 + 2 × 3 ÷ 2", 7, [5, 8, 11]),
    ]
    expr, ans, dec = rows[s]
    return mk(23, f"If '+' means '×', '−' means '÷', '×' means '−' and '÷' means '+', then {expr} = ?",
              f"यदि '+' का अर्थ '×', '−' का अर्थ '÷', '×' का अर्थ '−' और '÷' का अर्थ '+' है, तो {expr} = ?",
              ans, dec, "Symbols replace karke BODMAS se solve karne par answer milta hai.",
              "reasoning.logical_reasoning.general_problems", "H")


def r24(s):
    rows = [
        ("Among A, B and C, who is the tallest? I. A is taller than B. II. C is taller than A.",
         "Both statements together are sufficient", "C > A > B"),
        ("What is the value of x? I. x is a positive integer less than 3. II. x is even.",
         "Both statements together are sufficient", "x = 2"),
        ("Who scored the highest among five students? I. A scored more than B and C. II. D scored more than E.",
         "Both statements together are not sufficient", "A > B, C aur D > E diya hai, lekin A aur D ke beech comparison nahi hai."),
        ("What is the number? I. It is a multiple of 6 between 20 and 35. II. It is not a multiple of 10.",
         "Both statements together are sufficient", "24 aur 30 me se 30 multiple of 10 hai, isliye 24."),
        ("Is x greater than 10? I. x > 8. II. x < 12.",
         "Both statements together are not sufficient", "x 9, 10 ya 11 ho sakta hai; 10 se bada hona pakka nahi."),
    ]
    qe, ans, why = rows[s]
    opts = ["I alone is sufficient", "II alone is sufficient", "Both statements together are sufficient",
            "Both statements together are not sufficient"]
    dec = [x for x in opts if x != ans]
    qh = qe.replace("Among", "में से").replace("who is the tallest?", "सबसे लंबा कौन है?")
    # Hindi fallback uses a simple prefixed translation; options are translated below.
    qh = {
        0: "A, B और C में सबसे लंबा कौन है? I. A, B से लंबा है। II. C, A से लंबा है।",
        1: "x का मान क्या है? I. x एक धनात्मक पूर्णांक है जो 3 से छोटा है। II. x सम है।",
        2: "पाँच छात्रों में सबसे अधिक अंक किसने प्राप्त किए? I. A ने B और C से अधिक अंक प्राप्त किए। II. D ने E से अधिक अंक प्राप्त किए।",
        3: "संख्या क्या है? I. यह 20 और 35 के बीच 6 का गुणज है। II. यह 10 का गुणज नहीं है।",
        4: "क्या x, 10 से बड़ा है? I. x > 8. II. x < 12.",
    }[s]
    hmap = {
        "I alone is sufficient": "केवल I पर्याप्त है",
        "II alone is sufficient": "केवल II पर्याप्त है",
        "Both statements together are sufficient": "दोनों कथन मिलकर पर्याप्त हैं",
        "Both statements together are not sufficient": "दोनों कथन मिलकर भी पर्याप्त नहीं हैं",
    }
    return mk(24, qe, qh, ans, dec, why,
              "reasoning.logical_reasoning.critical_reasoning", "H", hmap[ans], [hmap[x] for x in dec])


def r25(s):
    rows = [
        ("A1, C4, E9, G16, ?", "I25", ["I24", "H25", "I36"]),
        ("B2, D6, F12, H20, ?", "J30", ["J28", "I30", "J32"]),
        ("Z1, X4, V9, T16, ?", "R25", ["R24", "S25", "R36"]),
        ("A2, B6, C12, D20, ?", "E30", ["E28", "E32", "D30"]),
        ("M3, K8, I15, G24, ?", "E35", ["E36", "F35", "E34"]),
    ]
    q, ans, dec = rows[s]
    return mk(25, f"Find the next term: {q}", f"अगला पद ज्ञात कीजिए: {q}", ans, dec,
              "Letters apne pattern se chalte hain aur numbers squares/triangular pattern follow karte hain.",
              "reasoning.alphabetical_series.letter_patterns", "M")


DIFFS = ["E", "E", "E", "E", "E", "M", "E", "E", "E", "M", "M", "H", "M", "E", "E", "M", "M", "M", "H", "M", "H", "M", "H", "H", "M"]
FUNCS = [r1, r2, r3, r4, r5, r6, r7, r8, r9, r10, r11, r12, r13, r14, r15, r16, r17, r18, r19, r20, r21, r22, r23, r24, r25]


def main():
    os.makedirs(OUT, exist_ok=True)
    for s in range(5):
        rows = []
        for n, fn in enumerate(FUNCS, 1):
            q = fn(s)
            q["p_id"] = f"ssc_cgl_reason_s{s + 1}_{n:02d}"
            q["difficulty"] = DIFFS[n - 1]
            rows.append(q)
        with open(os.path.join(OUT, f"set{s + 1}.json"), "w", encoding="utf-8") as fh:
            json.dump(rows, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
        print(f"reasoning set{s + 1}: {len(rows)} questions")


if __name__ == "__main__":
    main()
