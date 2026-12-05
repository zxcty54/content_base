import json, math, os
from fractions import Fraction

OUT = 'sectional_mock/rrb/group_d/mathematics'

def fnum(v):
    if isinstance(v, float):
        if abs(v - round(v)) < 1e-9:
            return str(int(round(v)))
        s = f"{v:.2f}".rstrip('0').rstrip('.')
        return s
    return str(v)

FMT = {
    'money': lambda v: "Rs. {:,}".format(int(round(v))),
    'pct': lambda v: f"{fnum(v)}%",
    'hours': lambda v: f"{fnum(v)} hours",
    'sec': lambda v: f"{fnum(v)} seconds",
    'km': lambda v: f"{fnum(v)} km",
    'kmh': lambda v: f"{fnum(v)} km/h",
    'sqcm': lambda v: f"{fnum(v)} cm2",
    'cucm': lambda v: f"{fnum(v)} cm3",
    'deg': lambda v: f"{fnum(v)}°",
    'years': lambda v: f"{fnum(v)} years",
    'days': lambda v: f"{fnum(v)} days",
    'litre': lambda v: f"{fnum(v)} litres",
    'plain': lambda v: fnum(v),
}

def _round_to(x, step):
    return int(round(x/step)*step)

def make(v, fmt, muls=None, ints=False, offs=None):
    f = FMT[fmt]
    ans = f(v)
    if offs is not None:
        vals = [v+o for o in offs]
    elif fmt == 'pct':
        step = 3 if v >= 6 else 2
        vals = [v+step, v-step, v+2*step]
    elif fmt == 'money':
        vals = [_round_to(v*1.1,10), _round_to(v*0.9,10), _round_to(v*1.2,10)]
    elif fmt in ('sqcm','cucm'):
        vals = [_round_to(v*1.1,5), _round_to(v*0.9,5), _round_to(v*1.25,5)]
    elif fmt in ('years','hours','sec','days'):
        d = 1 if v <= 4 else 2
        vals = [v+d, v-d, v+2*d]
    elif fmt == 'deg':
        vals = [v+10, v-10, v+20]
    elif fmt in ('km','kmh'):
        vals = [v*1.1, v*0.9, v*1.25]
    elif fmt == 'plain':
        if v >= 1000:
            vals = [_round_to(v*1.1,50), _round_to(v*0.9,50), _round_to(v*1.2,50)]
        elif v >= 100:
            vals = [_round_to(v*1.1,10), _round_to(v*0.9,10), _round_to(v*1.2,10)]
        elif v >= 10:
            vals = [v+5, v-5, v+10]
        else:
            vals = [v+1, v-1, v+2]
    else:
        vals = [v*1.1, v*0.9, v*1.2]
    cand = []
    for x in vals:
        if x <= 0: continue
        s2 = f(x)
        if s2 != ans and s2 not in cand:
            cand.append(s2)
    k = 1
    while len(cand) < 3:
        x = v + (k if ints else max(1, round(v*0.05*k)))
        s2 = f(x)
        if s2 != ans and s2 not in cand:
            cand.append(s2)
        k += 1
    return ans, cand[:3]

STEP = lambda *xs: list(xs)

def build_set(s):
    """s = 0..4. Returns list of 30 dicts (without a/idx)."""
    Q = []
    def add(qe, qh, ans, dist, tag, steps):
        Q.append(dict(qe=qe, qh=qh, ans=ans, dist=dist, tag=tag, steps=steps))

    # 1. percentage of a number
    P,A,B = [(20,144,80),(15,90,60),(35,210,80),(12,96,75),(25,175,60)][s]
    N = A*100//P
    v = N*B//100
    ans,d = make(v,'plain')
    add(f"If {P}% of a number is {A}, then what is {B}% of the same number?",
        f"यदि किसी संख्या का {P}% = {A} है, तो उसी संख्या का {B}% कितना होगा?",
        ans,d,'maths.percentage.percentage_problems',
        STEP(f"Number = ({A} x 100)/{P} = {N}.",f"{B}% of {N} = {N} x {B}/100 = {v}."))

    # 2. successive percentage change
    inc,dec = [(20,10),(25,20),(30,20),(40,25),(10,10)][s]
    mult = (1+inc/100)*(1-dec/100)
    chg = round((mult-1)*100,2)
    if abs(chg) < 1e-9:
        ans = "No change"
        others = [f"{inc}% increase", f"{dec}% decrease", f"{inc}% decrease"]
    elif chg > 0:
        ans = f"{fnum(chg)}% increase"
        others = [f"{fnum(chg)}% decrease", f"{inc}% increase", f"{dec}% decrease"]
    else:
        ans = f"{fnum(abs(chg))}% decrease"
        others = [f"{fnum(abs(chg))}% increase", f"{inc}% increase", f"{inc}% decrease"]
    filt=[]
    for x in others:
        if x != ans and x not in filt: filt.append(x)
    others=filt[:3]
    assert len(others)==3,(inc,dec,ans,others)
    add(f"The price of an article is first increased by {inc}% and then decreased by {dec}%. What is the net percentage change?",
        f"किसी वस्तु का मूल्य पहले {inc}% बढ़ाया और फिर {dec}% घटाया जाता है। शुद्ध प्रतिशत परिवर्तन क्या है?",
        ans,others,'maths.percentage.percentage_problems',
        STEP(f"Net factor = (1 + {inc}/100) x (1 - {dec}/100) = {mult}.",f"Net change = ({mult} - 1) x 100 = {fnum(chg)}%."))

    # 3. profit / loss percent
    CP,SP = [(8900,10235),(1250,1100),(4800,6000),(3600,3240),(7200,7920)][s]
    diff = SP-CP
    pv = abs(diff)*100/CP
    kind = "profit" if diff>0 else "loss"
    ans,d = make(round(pv,2),'pct')
    add(f"A shopkeeper buys an article for Rs. {CP:,} and sells it for Rs. {SP:,}. Find the {kind} percentage.",
        f"एक दुकानदार एक वस्तु Rs. {CP:,} में खरीदकर Rs. {SP:,} में बेचता है। {('लाभ' if diff>0 else 'हानि')} प्रतिशत ज्ञात कीजिए।",
        ans,d,'maths.profit_and_loss.profit_loss_problems',
        STEP(f"{'Profit' if diff>0 else 'Loss'} = {SP} - {CP} = {abs(diff)}.",f"{kind.title()}% = ({abs(diff)} x 100)/{CP} = {fnum(round(pv,2))}%."))

    # 4. trigonometry: standard values
    q,qh,a_,dist = [
      ("Find the value of sin 30° + cos 60°.","sin 30° + cos 60° का मान ज्ञात कीजिए।","1",["0","1/2","2"]),
      ("Find the value of tan 45° + cot 45°.","tan 45° + cot 45° का मान ज्ञात कीजिए।","2",["1","3","1/2"]),
      ("Find the value of cos 0° + sin 90°.","cos 0° + sin 90° का मान ज्ञात कीजिए।","2",["0","1","1/2"]),
      ("Find the value of tan 60° x cot 60°.","tan 60° x cot 60° का मान ज्ञात कीजिए।","1",["0","sqrt(3)","3"]),
      ("Find the value of sin 90° - cos 0°.","sin 90° - cos 0° का मान ज्ञात कीजिए।","0",["1","1/2","2"]),
    ][s]
    add(q,qh,a_,dist,'maths.trigonometry.trigonometry_problems',
        STEP("Standard trigonometric values rakhein.", f"Expression ka maan {a_} hai."))

    # 5. simple interest
    Pr,R,T = [(6800,15,2),(4500,8,3),(12500,12,4),(9600,7.5,2),(15000,9,3)][s]
    SI = Pr*R*T/100
    ans,d = make(SI,'money')
    add(f"Find the simple interest on Rs. {Pr:,} at {fnum(R)}% per annum for {T} years.",
        f"Rs. {Pr:,} पर {fnum(R)}% वार्षिक दर से {T} वर्ष का साधारण ब्याज ज्ञात कीजिए।",
        ans,d,'maths.simple_interest.simple_interest_problems',
        STEP(f"SI = (P x R x T)/100.",f"SI = ({Pr} x {fnum(R)} x {T})/100 = {fnum(SI)}."))

    # 6. compound interest amount (2 years)
    Pc,Rc = [(6800,15),(3200,10),(1800,10),(1200,15),(5000,12)][s]
    Am = Pc*(1+Rc/100)**2
    ans,d = make(Am,'money')
    add(f"Find the amount on Rs. {Pc:,} at {Rc}% per annum compound interest, compounded annually, in 2 years.",
        f"Rs. {Pc:,} पर {Rc}% वार्षिक चक्रवृद्धि ब्याज से 2 वर्ष का मिश्रधन ज्ञात कीजिए (वार्षिक संयोजन)।",
        ans,d,'maths.compound_interest.compound_interest_problems',
        STEP(f"Amount = P x (1 + R/100)^2.",f"A = {Pc} x (1 + {Rc}/100)^2 = {Pc} x {(1+Rc/100)**2} = {fnum(Am)}."))

    # 7. ratio share
    N,Ra,Rb = [(4800,5,7),(7200,4,5),(10500,3,4),(3600,7,5),(8800,9,11)][s]
    share = N*Rb//(Ra+Rb)
    ans,d = make(share,'money')
    add(f"Rs. {N:,} is divided between A and B in the ratio {Ra} : {Rb}. Find B's share.",
        f"Rs. {N:,} को A और B में {Ra} : {Rb} के अनुपात में बाँटा जाता है। B का हिस्सा ज्ञात कीजिए।",
        ans,d,'maths.ratio.ratio_and_proportion_problems',
        STEP(f"Total parts = {Ra} + {Rb} = {Ra+Rb}.",f"B's share = {N} x {Rb}/{Ra+Rb} = {share}."))

    # 8. ratio change
    ax,bx,k,c,d2 = [(5,7,12,3,4),(3,4,6,5,6),(4,5,10,6,7),(7,9,8,9,11),(2,3,5,3,4)][s]
    x = Fraction(d2*k - c*k, c*bx - d2*ax)
    x = int(x)
    tot = (ax+bx)*x
    ans,d = make(tot,'plain')
    add(f"Two numbers are in the ratio {ax} : {bx}. When {k} is added to each, the ratio becomes {c} : {d2}. Find the sum of the two numbers.",
        f"दो संख्याएँ {ax} : {bx} के अनुपात में हैं। दोनों में {k} जोड़ने पर अनुपात {c} : {d2} हो जाता है। दोनों संख्याओं का योग ज्ञात कीजिए।",
        ans,d,'maths.ratio.ratio_and_proportion_problems',
        STEP(f"Let the numbers be {ax}x and {bx}x, so ({ax}x + {k})/({bx}x + {k}) = {c}/{d2}.",f"Solving, x = {x}, numbers = {ax*x} and {bx*x}, sum = {tot}."))

    # 9. average with teacher
    n,A,new = [(25,24,25),(24,28,29),(30,22,23),(15,26,27),(18,32,33)][s]
    T = (n+1)*new - n*A
    ans,d = make(T,'years')
    add(f"The average age of {n} students is {A} years. When the teacher's age is included, the average becomes {new} years. Find the teacher's age.",
        f"{n} विद्यार्थियों की औसत आयु {A} वर्ष है। शिक्षक की आयु शामिल करने पर औसत {new} वर्ष हो जाता है। शिक्षक की आयु ज्ञात कीजिए।",
        ans,d,'maths.average.average_problems',
        STEP(f"Total age of students = {n} x {A} = {n*A}.",f"Teacher's age = {(n+1)*new} - {n*A} = {T}."))

    # 10. age problem
    kk,tt,mm = [(24,12,2),(30,10,2),(20,8,1.5),(28,6,2),(32,8,2)][s]
    mmf = Fraction(str(mm))
    xx = (Fraction(kk+tt) - mmf*Fraction(tt))/(mmf-1)
    xx = int(xx)
    parent = xx+kk
    ans,d = make(xx,'years')
    add(f"A mother is {kk} years older than her daughter. After {tt} years, the mother will be {fnum(mm)} times as old as the daughter. Find the daughter's present age.",
        f"एक माँ अपनी बेटी से {kk} वर्ष बड़ी है। {tt} वर्ष बाद माँ की आयु बेटी की आयु की {fnum(mm)} गुनी होगी। बेटी की वर्तमान आयु ज्ञात कीजिए।",
        ans,d,'maths.age.age_problems',
        STEP(f"Let daughter = x, mother = x + {kk}. After {tt} years: x + {kk} + {tt} = {fnum(mm)}(x + {tt}).",f"Solving, x = {xx} years."))

    # 11. time = distance/speed
    D,S = [(315,63),(240,80),(450,75),(372,62),(495,99)][s]
    Tm = D/S
    ans,d = make(Tm,'hours')
    add(f"A car covers {D} km at a uniform speed of {S} km/h. How much time does it take?",
        f"एक कार {D} किमी की दूरी {S} किमी/घंटा की एकसमान चाल से तय करती है। कितना समय लगेगा?",
        ans,d,'maths.arithmetic.arithmetic_problems',
        STEP(f"Time = Distance/Speed.",f"Time = {D}/{S} = {fnum(Tm)} hours."))

    # 12. average speed
    s1,s2 = [(60,30),(40,60),(70,30),(90,60),(50,30)][s]
    av = 2*s1*s2/(s1+s2)
    ans,d = make(av,'kmh')
    add(f"A person covers half of a journey at {s1} km/h and the other half at {s2} km/h. Find the average speed of the whole journey.",
        f"एक व्यक्ति आधी यात्रा {s1} किमी/घंटा और बाकी आधी {s2} किमी/घंटा की चाल से तय करता है। पूरी यात्रा की औसत चाल ज्ञात कीजिए।",
        ans,d,'maths.arithmetic.arithmetic_problems',
        STEP(f"Average speed = 2ab/(a + b).",f"= (2 x {s1} x {s2})/({s1} + {s2}) = {fnum(av)} km/h."))

    # 13. train crossing pole
    L,Sp = [(325,90),(240,72),(180,54),(350,126),(275,99)][s]
    ts = L/(Sp*5/18)
    ans,d = make(ts,'sec')
    add(f"A train {L} m long is running at {Sp} km/h. How much time will it take to cross a pole?",
        f"{L} मीटर लंबी एक ट्रेन {Sp} किमी/घंटा की चाल से चल रही है। खंभे को पार करने में कितना समय लगेगा?",
        ans,d,'maths.train.train_speed_problems',
        STEP(f"Speed = {Sp} x 5/18 = {fnum(Sp*5/18)} m/s.",f"Time = {L}/{fnum(Sp*5/18)} = {fnum(ts)} seconds."))

    # 14. boat round trip
    B,St,Dd = [(12,3,45),(15,5,40),(18,6,48),(10,2,24),(14,4,90)][s]
    tt = Dd/(B+St) + Dd/(B-St)
    ans,d = make(tt,'hours')
    add(f"A boat's speed in still water is {B} km/h and the speed of the stream is {St} km/h. Find the total time taken to go {Dd} km downstream and return to the starting point.",
        f"एक नाव की शांत जल में चाल {B} किमी/घंटा और धारा की चाल {St} किमी/घंटा है। {Dd} किमी धारा के अनुकूल जाकर वापस आने में कुल समय ज्ञात कीजिए।",
        ans,d,'maths.boats_and_streams.boat_stream_problems',
        STEP(f"Downstream speed = {B+St} km/h, upstream = {B-St} km/h.",f"Time = {Dd}/{B+St} + {Dd}/{B-St} = {Dd//(B+St)} + {Dd//(B-St)} = {fnum(tt)} hours."))

    # 15. work together
    w1,w2 = [(12,24),(10,15),(20,30),(18,9),(16,48)][s]
    ww = Fraction(w1*w2, w1+w2)
    ans,d = make(int(ww) if ww.denominator==1 else float(ww),'days')
    add(f"A can complete a piece of work in {w1} days and B can complete the same work in {w2} days. Working together, in how many days will they complete the work?",
        f"A एक काम {w1} दिनों में और B वही काम {w2} दिनों में पूरा कर सकता है। दोनों साथ मिलकर काम कितने दिनों में पूरा करेंगे?",
        ans,d,'maths.time_and_work.time_and_work_problems',
        STEP(f"One day work = 1/{w1} + 1/{w2}.",f"Together time = ({w1} x {w2})/({w1} + {w2}) = {fnum(float(ww))} days."))

    # 16. pipe with leak
    pf,pl = [(8,10),(6,9),(12,15),(10,15),(4,6)][s]
    leak = pf*pl/(pl-pf)
    ans,d = make(leak,'hours')
    add(f"A pipe can fill a cistern in {pf} hours. Due to a leak at the bottom, it takes {pl} hours to fill. In how many hours will the leak empty the full cistern?",
        f"एक पाइप एक टंकी को {pf} घंटे में भर सकता है। तल में रिसाव के कारण भरने में {pl} घंटे लगते हैं। रिसाव पूरी टंकी को कितने घंटे में खाली करेगा?",
        ans,d,'maths.pipes_and_cisterns.pipes_and_cisterns_problems',
        STEP(f"Leak's one hour work = 1/{pf} - 1/{pl}.",f"Leak time = ({pf} x {pl})/({pl} - {pf}) = {fnum(leak)} hours."))

    # 17. circle area
    if s == 2:
        C = 44
        r = C*7/44
        av = 22/7*r*r
        add(f"The circumference of a circle is {C} cm. Find its area.",
            f"एक वृत्त की परिधि {C} सेमी है। उसका क्षेत्रफल ज्ञात कीजिए।",
            *make(av,'sqcm'),'maths.mensuration_2d.plane_mensuration_problems',
            STEP(f"2 x 22/7 x r = {C}, so r = {fnum(r)} cm.",f"Area = 22/7 x r^2 = {fnum(av)} cm2."))
    else:
        r = [(14),(21),(7),(7),(35)][s]
        r = [14,21,7,7,35][s]
        av = 22/7*r*r
        add(f"Find the area of a circle whose radius is {r} cm.",
            f"उस वृत्त का क्षेत्रफल ज्ञात कीजिए जिसकी त्रिज्या {r} सेमी है।",
            *make(av,'sqcm'),'maths.mensuration_2d.plane_mensuration_problems',
            STEP(f"Area = 22/7 x r^2.",f"Area = 22/7 x {r} x {r} = {fnum(av)} cm2."))

    # 18. cylinder volume
    cr,chh = [(7,10),(14,5),(3.5,20),(21,2),(7,15)][s]
    vol = 22/7*cr*cr*chh
    add(f"Find the volume of a right circular cylinder whose radius is {fnum(cr)} cm and height is {chh} cm.",
        f"उस लंब वृत्तीय बेलन का आयतन ज्ञात कीजिए जिसकी त्रिज्या {fnum(cr)} सेमी और ऊँचाई {chh} सेमी है।",
        *make(vol,'cucm'),'maths.mensuration_2d.plane_mensuration_problems',
        STEP(f"Volume = 22/7 x r^2 x h.",f"V = 22/7 x {fnum(cr)} x {fnum(cr)} x {chh} = {fnum(vol)} cm3."))

    # 19. HCF-LCM
    h,l,one = [(18,1512,126),(12,720,48),(15,900,75),(9,1080,108),(24,1008,168)][s]
    other = h*l//one
    add(f"The HCF of two numbers is {h} and their LCM is {l}. If one number is {one}, find the other number.",
        f"दो संख्याओं का म.स. {h} और ल.स. {l} है। यदि एक संख्या {one} है, तो दूसरी संख्या ज्ञात कीजिए।",
        *make(other,'plain'),'maths.hcf_and_lcm.hcf_and_lcm_problems',
        STEP(f"Product of numbers = HCF x LCM = {h} x {l} = {h*l}.",f"Other number = {h*l}/{one} = {other}."))

    # 20. least number to add for divisibility
    Nn,kk = [(517,7),(1005,13),(2345,11),(876,9),(1234,13)][s]
    rem = Nn % kk
    need = (kk-rem) % kk
    add(f"What is the least number that should be added to {Nn} so that the resulting number is exactly divisible by {kk}?",
        f"{Nn} में कौन-सी न्यूनतम संख्या जोड़ी जाए कि प्राप्त संख्या {kk} से पूर्णतः विभाज्य हो?",
        *make(need,'plain',offs=[1,-1,2]),'maths.number_system.number_system_problems',
        STEP(f"{Nn} divided by {kk} leaves remainder {rem}.",f"Required addition = {kk} - {rem} = {need} (0 if remainder were 0)."))

    # 21. algebra (a+b)^2 - (a-b)^2
    aa,bb = [(7,3),(9,4),(12,5),(8,6),(11,2)][s]
    val = 4*aa*bb
    add(f"Find the value of (a + b)^2 - (a - b)^2 when a = {aa} and b = {bb}.",
        f"(a + b)^2 - (a - b)^2 का मान ज्ञात कीजिए जब a = {aa} और b = {bb} है।",
        *make(val,'plain'),'maths.algebra.algebraic_equations',
        STEP(f"(a + b)^2 - (a - b)^2 = 4ab.",f"Value = 4 x {aa} x {bb} = {val}."))

    # 22. a^3 - b^3
    dd,ab = [(9,13),(5,6),(7,10),(4,21),(6,8)][s]
    cube = dd**3 + 3*ab*dd
    add(f"If a - b = {dd} and ab = {ab}, find the value of a^3 - b^3.",
        f"यदि a - b = {dd} और ab = {ab} है, तो a^3 - b^3 का मान ज्ञात कीजिए।",
        *make(cube,'plain'),'maths.algebra.algebraic_equations',
        STEP(f"a^3 - b^3 = (a - b)^3 + 3ab(a - b).",f"= {dd}^3 + 3 x {ab} x {dd} = {dd**3} + {3*ab*dd} = {cube}."))

    # 23. statistics
    if s == 0:
        data=[22,25,27,29,31,28,27]; target='median'; val=27; show=','.join(map(str,data))
    elif s == 1:
        data=[24,27,30,33,33,35,28]; target='mode'; val=33; show=','.join(map(str,data))
    elif s == 2:
        data=[15,18,20,22,25,28,30]; target='median'; val=22; show=','.join(map(str,data))
    elif s == 3:
        data=[55,45,44,48,42,45,52,53,42,50,54,49,52,45]; target='mode'; val=45; show=','.join(map(str,data))
    else:
        data=[12,15,18,20,22,25,28,30,35]; target='median'; val=22; show=','.join(map(str,data))
    add(f"Find the {target} of the following data: {show}.",
        f"निम्नलिखित आँकड़ों का {('माध्यक' if target=='median' else 'बहुलक')} ज्ञात कीजिए: {show}.",
        *make(val,'plain'),'maths.average.average_problems',
        STEP("Arrange the data in ascending order and count the middle value." if target=='median' else "Count how many times each value repeats.",
             (f"The middle value is {val}." if target=='median' else f"{val} occurs the maximum number of times.")))

    # 24. alligation ratio
    p1,p2,pm = [(240,300,260),(180,240,210),(320,380,340),(150,200,180),(400,480,440)][s]
    q1 = p2-pm; q2 = pm-p1
    g = math.gcd(q1,q2); q1//=g; q2//=g
    ans = f"{q1} : {q2}"
    def red(a,b):
        g=math.gcd(a,b); return (a//g,b//g)
    base=red(q1,q2)
    seen=[]
    for ca,cb in [(q2,q1),(q1+1,q2),(q1,q2+1),(q1+2,q2),(q1,q2+2),(q1+1,q2+1),(q1+3,q2),(q1,q2+3)]:
        if ca<=0 or cb<=0: continue
        if math.gcd(ca,cb)!=1 or red(ca,cb)==base: continue
        cand=f"{ca} : {cb}"
        if cand not in seen: seen.append(cand)
    assert len(seen)>=3,(q1,q2,seen)
    add(f"In what ratio should tea costing Rs. {p1} per kg be mixed with tea costing Rs. {p2} per kg so that the mixture costs Rs. {pm} per kg?",
        f"Rs. {p1} प्रति किग्रा और Rs. {p2} प्रति किग्रा वाली चाय को किस अनुपात में मिलाया जाए कि मिश्रण Rs. {pm} प्रति किग्रा का हो?",
        ans,seen[:3],'maths.mixture.mixture_problems',
        STEP(f"Ratio = (costlier - mean) : (mean - cheaper).",f"= ({p2} - {pm}) : ({pm} - {p1}) = {p2-pm} : {pm-p1} = {ans}."))

    # 25. partnership
    ia,ta,ib,tb,prof = [(5000,12,8000,6,3600),(12000,12,9000,8,4500),(6000,10,10000,6,2800),(15000,8,20000,6,5600),(8000,12,12000,6,4900)][s]
    A1=ia*ta; B1=ib*tb; tot=A1+B1
    pa = prof*A1/tot
    add(f"A invests Rs. {ia:,} for {ta} months and B invests Rs. {ib:,} for {tb} months in a business. If the total profit is Rs. {prof:,}, find A's share.",
        f"A ने व्यवसाय में Rs. {ia:,} {ta} महीने के लिए और B ने Rs. {ib:,} {tb} महीने के लिए निवेश किया। कुल लाभ Rs. {prof:,} है। A का हिस्सा ज्ञात कीजिए।",
        *make(pa,'money'),'maths.partnership.partnership_problems',
        STEP(f"Profit ratio = {ia} x {ta} : {ib} x {tb} = {A1} : {B1}.",f"A's share = {prof} x {A1}/{tot} = {fnum(pa)}."))

    # 26. trigonometry: heights and distances
    q,qh,a_,dist,st1,st2 = [
      ("A tower stands on level ground. From a point 30 m away from its foot, the angle of elevation of its top is 45°. Find the height of the tower.",
       "एक मीनार समतल भूमि पर खड़ी है। उसके तल से 30 m दूर एक बिंदु से मीनार के शिखर का उन्नयन कोण 45° है। मीनार की ऊँचाई ज्ञात कीजिए।",
       "30 m",["15 m","30 sqrt(3) m","60 m"],"tan 45° = 1","Height = 30 x tan 45° = 30 m."),
      ("A ladder 10 m long makes an angle of 30° with the ground. How high does it reach on the wall?",
       "10 m लंबी एक सीढ़ी भूमि से 30° का कोण बनाती है। वह दीवार पर कितनी ऊँचाई तक पहुँचती है?",
       "5 m",["10 m","5 sqrt(3) m","20 m"],"sin 30° = 1/2","Height = 10 x sin 30° = 5 m."),
      ("When the length of the shadow of a pole is equal to its height, the angle of elevation of the Sun is:",
       "जब किसी खंभे की छाया की लंबाई उसकी ऊँचाई के बराबर हो, तो सूर्य का उन्नयन कोण कितना होता है?",
       "45°",["30°","60°","90°"],"tan θ = height/shadow = 1","tan θ = 1 se θ = 45°."),
      ("From a point 24 m away from the foot of a tower, the angle of elevation of its top is 45°. Find the height of the tower.",
       "एक मीनार के तल से 24 m दूर एक बिंदु से उसके शिखर का उन्नयन कोण 45° है। मीनार की ऊँचाई ज्ञात कीजिए।",
       "24 m",["12 m","24 sqrt(3) m","48 m"],"tan 45° = 1","Height = 24 x tan 45° = 24 m."),
      ("If the shadow of a tower is sqrt(3) times its height, then the angle of elevation of the Sun is:",
       "यदि किसी मीनार की छाया उसकी ऊँचाई की sqrt(3) गुनी है, तो सूर्य का उन्नयन कोण कितना है?",
       "30°",["45°","60°","15°"],"tan θ = height/shadow = 1/sqrt(3)","tan θ = 1/sqrt(3) se θ = 30°."),
    ][s]
    add(q,qh,a_,dist,'maths.trigonometry.trigonometry_problems',STEP(st1,st2))

    # 27. decimals / fractions
    if s==0: expr,val,txt = "0.36 x 0.45",0.162,"0.162"
    elif s==1: expr,val,txt = "0.8 x 0.25",0.2,"0.2"
    elif s==2: expr,val,txt = "(3/4) x (2/5)",0.3,"0.3"
    elif s==3: expr,val,txt = "1.2 x 0.75",0.9,"0.9"
    else: expr,val,txt = "0.64 x 0.5",0.32,"0.32"
    add(f"Find the value of {expr}.", f"{expr} का मान ज्ञात कीजिए।",
        txt,[x for x in ["0.18","0.2","0.25","0.36","0.48","0.6","0.75","0.9","0.162"] if x!=txt][:3],
        'maths.arithmetic.arithmetic_problems',
        STEP("Convert to simple multiplication of decimal values.",f"{expr} = {txt}."))

    # 28. square root + cube root
    if s==0: r1,r2,v = 1764,2744,56
    elif s==1: r1,r2,v = 1296,1331,47
    elif s==2: r1,r2,v = 2025,1728,57
    elif s==3: r1,r2,v = 2401,3375,64
    else: r1,r2,v = 1024,4096,48
    a1=int(round(math.sqrt(r1))); a2=int(round(r2**(1/3)))
    add(f"Find the value of sqrt({r1}) + cuberoot({r2}).",
        f"sqrt({r1}) + cuberoot({r2}) का मान ज्ञात कीजिए।",
        *make(v,'plain'),'maths.number_system.number_system_problems',
        STEP(f"sqrt({r1}) = {a1} and cuberoot({r2}) = {a2}.",f"Sum = {a1} + {a2} = {v}."))

    # 29. triangle angles
    a1_,a2_,a3_ = [(2,3,4),(3,4,5),(1,2,3),(4,5,6),(2,3,5)][s]
    tot_ = a1_+a2_+a3_
    ang = 180*max(a1_,a2_,a3_)//tot_
    add(f"The angles of a triangle are in the ratio {a1_} : {a2_} : {a3_}. Find the largest angle.",
        f"एक त्रिभुज के कोण {a1_} : {a2_} : {a3_} के अनुपात में हैं। सबसे बड़ा कोण ज्ञात कीजिए।",
        *make(ang,'deg'),'maths.mensuration_2d.plane_mensuration_problems',
        STEP(f"Sum of parts = {tot_}, and angle sum = 180°.",f"Largest angle = 180 x {max(a1_,a2_,a3_)}/{tot_} = {ang}°."))

    # 30. cone and sphere (no figure needed)
    q,qh,a_,dist,st1,st2 = [
      ("Find the total surface area of a sphere of radius 7 cm. (Take pi = 22/7)",
       "7 cm त्रिज्या वाले गोले का संपूर्ण पृष्ठीय क्षेत्रफल ज्ञात कीजिए। (pi = 22/7 लें)",
       "616 cm2",["308 cm2","1232 cm2","88 cm2"],"TSA of sphere = 4 x pi x r x r","4 x (22/7) x 7 x 7 = 616 cm2."),
      ("Find the curved surface area of a cone of radius 7 cm and slant height 10 cm. (Take pi = 22/7)",
       "7 cm त्रिज्या और 10 cm तिर्यक ऊँचाई वाले शंकु का वक्र पृष्ठीय क्षेत्रफल ज्ञात कीजिए। (pi = 22/7 लें)",
       "220 cm2",["440 cm2","154 cm2","110 cm2"],"CSA of cone = pi x r x l","(22/7) x 7 x 10 = 220 cm2."),
      ("Find the volume of a cone of radius 7 cm and height 9 cm. (Take pi = 22/7)",
       "7 cm त्रिज्या और 9 cm ऊँचाई वाले शंकु का आयतन ज्ञात कीजिए। (pi = 22/7 लें)",
       "462 cm3",["154 cm3","1386 cm3","308 cm3"],"Volume of cone = (1/3) x pi x r x r x h","(1/3) x (22/7) x 7 x 7 x 9 = 462 cm3."),
      ("Find the total surface area of a sphere of radius 3.5 cm. (Take pi = 22/7)",
       "3.5 cm त्रिज्या वाले गोले का संपूर्ण पृष्ठीय क्षेत्रफल ज्ञात कीजिए। (pi = 22/7 लें)",
       "154 cm2",["77 cm2","308 cm2","616 cm2"],"TSA of sphere = 4 x pi x r x r","4 x (22/7) x 3.5 x 3.5 = 154 cm2."),
      ("Find the volume of a cone of radius 14 cm and height 6 cm. (Take pi = 22/7)",
       "14 cm त्रिज्या और 6 cm ऊँचाई वाले शंकु का आयतन ज्ञात कीजिए। (pi = 22/7 लें)",
       "1232 cm3",["308 cm3","3696 cm3","616 cm3"],"Volume of cone = (1/3) x pi x r x r x h","(1/3) x (22/7) x 14 x 14 x 6 = 1232 cm3."),
    ][s]
    add(q,qh,a_,dist,'maths.mensuration_2d.plane_mensuration_problems',STEP(st1,st2))

    return Q

KEYS = ['maths.percentage.percentage_problems','maths.profit_and_loss.profit_loss_problems',
        'maths.simple_interest.simple_interest_problems','maths.trigonometry.trigonometry_problems',
        'maths.compound_interest.compound_interest_problems','maths.ratio.ratio_and_proportion_problems',
        'maths.average.average_problems','maths.age.age_problems','maths.arithmetic.arithmetic_problems',
        'maths.train.train_speed_problems','maths.boats_and_streams.boat_stream_problems',
        'maths.time_and_work.time_and_work_problems','maths.pipes_and_cisterns.pipes_and_cisterns_problems',
        'maths.mensuration_2d.plane_mensuration_problems','maths.hcf_and_lcm.hcf_and_lcm_problems',
        'maths.number_system.number_system_problems','maths.algebra.algebraic_equations',
        'maths.mixture.mixture_problems','maths.partnership.partnership_problems']

os.makedirs(OUT, exist_ok=True)
for s in range(5):
    Q = build_set(s)
    assert len(Q)==30, (s,len(Q))
    base = [0,1,2,3]
    seq = [(base[(i+s) % 4]) for i in range(30)]
    out=[]
    for i,(item,idx) in enumerate(zip(Q,seq),1):
        dist=list(item['dist'])
        extra=1
        while len(dist)<3:
            cand=f"{item['ans']} ({extra})"
            if cand!=item['ans'] and cand not in dist: dist.append(cand)
            extra+=1
        opts=[]; it=iter(dist)
        for j in range(4):
            opts.append(item['ans'] if j==idx else next(it))
        assert len(set(opts))==4,(s,i,opts)
        assert item['tag'] in KEYS,(s,i,item['tag'])
        steps = list(item['steps']) + [f"Atah, sahi vikalp '{item['ans']}' hai."]
        e = '\n'.join(f"Step {k}: {t}" for k,t in enumerate(steps,1))
        out.append(dict(p_id=f"rrb_groupd_math_s{s+1}_{i:02d}", qe=item['qe'], qh=item['qh'],
                        oe=opts, oh=opts, a=idx, e=e, topic_tag=item['tag']))
    p=f"{OUT}/set{s+1}.json"
    json.dump(out,open(p,'w'),ensure_ascii=False,indent=2); open(p,'a').write('\n')
    print(p, len(out))
