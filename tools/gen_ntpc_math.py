import json, os, math
from fractions import Fraction

OUT='sectional_mock/rrb/ntpc/mathematics'
os.makedirs(OUT,exist_ok=True)

def money(v):
    v=int(round(v)); return f"Rs. {v:,}"
def fnum(v):
    if isinstance(v,float):
        if abs(v-round(v))<1e-9: return str(int(round(v)))
        return f"{v:.2f}".rstrip('0').rstrip('.')
    return str(v)
def opts(ans,cands):
    out=[]
    for c in cands:
        if c!=ans and c not in out: out.append(c)
    assert len(out)>=3,(ans,cands)
    return out[:3]

def build_set(s):
    Q=[]
    def add(qe,qh,ans,dist,tag,steps):
        Q.append(dict(qe=qe,qh=qh,ans=str(ans),dist=[str(x) for x in dist],tag=tag,steps=steps))

    # 1 net percentage change
    x,y=[(15,12),(20,10),(25,20),(12,8),(30,20)][s]
    net=x-y-x*y/100
    if s%2==0:
        add(f"If a salary is first increased by {x}% and then decreased by {y}%, what is the net change?",
            f"यदि वेतन पहले {x}% बढ़ाया जाए और फिर {y}% घटाया जाए, तो शुद्ध परिवर्तन क्या होगा?",
            f"{fnum(net)}%",[f"{fnum(abs(net)+1)}%",f"{fnum(x-y)}%",f"{fnum(abs(net)+2)}%"],'maths.percentage.percentage_problems',
            [f"Step 1: Net change = x - y - xy/100 = {x} - {y} - {x}x{y}/100.",f"Step 2: = {fnum(net)}%."])
    else:
        val=(100+x)*(100-y)/100
        add(f"An item priced at Rs. 100 is increased by {x}% and then decreased by {y}%. What is its final price?",
            f"Rs. 100 मूल्य की वस्तु का मूल्य {x}% बढ़ाकर फिर {y}% घटा दिया जाए। अंतिम मूल्य क्या होगा?",
            f"Rs. {fnum(val)}",[f"Rs. {fnum(val+2)}",f"Rs. {fnum(val-2)}",f"Rs. {fnum(100+x-y)}"],'maths.percentage.percentage_problems',
            [f"Step 1: Final = 100 x (100+{x})/100 x (100-{y})/100.",f"Step 2: = Rs. {fnum(val)}."])

    # 2 cubes identity
    b,c=[(9,7),(8,6),(12,5),(11,4),(15,8)][s]; a=b+c; val=3*a*b*c
    if s%2==0:
        add(f"Evaluate: {a}^3 + (-{b})^3 + (-{c})^3",
            f"मान ज्ञात कीजिए: {a}^3 + (-{b})^3 + (-{c})^3",
            str(val),[str(val+3*a),str(val-3*b),str(val+3*c)],'maths.algebra.algebraic_equations',
            [f"Step 1: Yahan {a} + (-{b}) + (-{c}) = 0.",
             f"Step 2: a^3+b^3+c^3 = 3abc = 3 x {a} x {b} x {c} = {val}."])
    else:
        add(f"Simplify: ({a} + {b})^3 - {a}^3 - {b}^3",
            f"सरल कीजिए: ({a} + {b})^3 - {a}^3 - {b}^3",
            str(val),[str(val+3*(a+b)),str(3*a*b),str(val-3*a*b)],'maths.algebra.algebraic_equations',
            [f"Step 1: (a+b)^3 - a^3 - b^3 = 3ab(a+b).",
             f"Step 2: 3 x {a} x {b} x {a+b} = {val}."])

    # 3 divisibility
    base=[(88,[1232,1144,968,1058],1058),(72,[2160,1872,1584,1470],1470),
                (56,[1176,1064,952,1001],1001),(96,[1632,1440,1248,1350],1350),
                (64,[1088,960,832,900],900)][s]
    div,nums,bad=base
    if s%2==0:
        add(f"Which of the following numbers is NOT divisible by {div}? {', '.join(map(str,nums))}",
            f"निम्नलिखित में से कौन-सी संख्या {div} से विभाज्य नहीं है? {', '.join(map(str,nums))}",
            str(bad),[str(x) for x in nums if x!=bad],'maths.number_system.number_system_problems',
            [f"Step 1: {', '.join(str(x) for x in nums if x!=bad)} ko {div} se divide karein.",
             f"Step 2: {bad} = {div} x {bad//div} + {bad%div}, isliye shesh bachta hai."])
    else:
        add(f"Which of the following numbers is divisible by {div}? {', '.join(map(str,nums))}",
            f"निम्नलिखित में से कौन-सी संख्या {div} से विभाज्य है? {', '.join(map(str,nums))}",
            str(nums[0]),[str(x) for x in nums[1:]],'maths.number_system.number_system_problems',
            [f"Step 1: {nums[0]}/{div} = {nums[0]//div}.",
             f"Step 2: Baaki sankhyaon me shesh bachta hai."])

    # 4 average removal
    n,A,m,B=[(5,18.5,4,16),(6,20,5,17),(7,24,6,21),(8,15,7,13),(9,30,8,27)][s]
    removed=n*A-m*B
    if s%2==0:
        add(f"The average of {n} numbers is {fnum(A)}. If one number is removed, the average of the remaining {m} becomes {fnum(B)}. Find the removed number.",
            f"{n} संख्याओं का औसत {fnum(A)} है। एक संख्या हटाने पर शेष {m} संख्याओं का औसत {fnum(B)} हो जाता है। हटाई गई संख्या ज्ञात कीजिए।",
            fnum(removed),[fnum(removed+2),fnum(removed-1),fnum(n*A+m*B)],'maths.average.average_problems',
            [f"Step 1: Total = {n} x {fnum(A)} = {fnum(n*A)}; remaining total = {m} x {fnum(B)} = {fnum(m*B)}.",
             f"Step 2: Removed = {fnum(n*A)} - {fnum(m*B)} = {fnum(removed)}."])
    else:
        added=removed
        add(f"The average of {m} numbers is {fnum(B)}. When one more number is included, the average of all {n} numbers becomes {fnum(A)}. Find the included number.",
            f"{m} संख्याओं का औसत {fnum(B)} है। एक और संख्या शामिल करने पर सभी {n} संख्याओं का औसत {fnum(A)} हो जाता है। शामिल की गई संख्या ज्ञात कीजिए।",
            fnum(added),[fnum(added+3),fnum(added-2),fnum(n*A+m*B)],'maths.average.average_problems',
            [f"Step 1: New total = {n} x {fnum(A)} = {fnum(n*A)}; old total = {m} x {fnum(B)} = {fnum(m*B)}.",
             f"Step 2: Included = {fnum(n*A)} - {fnum(m*B)} = {fnum(added)}."])

    # 5 ages
    mo,da=[(36,12),(40,14),(45,15),(32,10),(50,18)][s]
    yrs=mo-2*da
    if s%2==0:
        add(f"The present ages of a mother and her daughter are {mo} years and {da} years. After how many years will the mother be twice as old as the daughter?",
            f"माँ और बेटी की वर्तमान आयु क्रमशः {mo} वर्ष और {da} वर्ष है। कितने वर्ष बाद माँ की आयु बेटी की दोगुनी होगी?",
            f"{yrs} years",[f"{yrs+2} years",f"{yrs-1} years",f"{yrs+4} years"],'maths.age.age_problems',
            [f"Step 1: {mo} + x = 2({da} + x).",f"Step 2: x = {mo} - 2 x {da} = {yrs} years."])
    else:
        fa,so=[(42,10),(48,12),(36,9),(54,14),(60,16)][s]; k=(fa-3*so)//2
        add(f"A father is {fa} years old and his son is {so} years old. After how many years will the father be three times as old as the son?",
            f"पिता की आयु {fa} वर्ष और पुत्र की आयु {so} वर्ष है। कितने वर्ष बाद पिता की आयु पुत्र की तीन गुनी होगी?",
            f"{k} years",[f"{k+2} years",f"{k-1} years",f"{k+3} years"],'maths.age.age_problems',
            [f"Step 1: {fa} + x = 3({so} + x).",f"Step 2: 2x = {fa} - 3 x {so} = {fa-3*so}, so x = {k} years."])

    # 6 SI difference
    r1,r2,t,D=[(5,7,2,40),(6,9,3,90),(4,8,2,80),(5,10,4,200),(7,9,5,100)][s]
    P=D*100//((r2-r1)*t)
    if s%2==0:
        add(f"Two equal sums are lent for {t} years at {r1}% and {r2}% per annum simple interest. If the difference in interest is Rs. {D}, find each sum.",
            f"दो समान धनराशियाँ {t} वर्ष के लिए क्रमशः {r1}% और {r2}% वार्षिक साधारण ब्याज पर दी जाती हैं। ब्याज का अंतर Rs. {D} है। प्रत्येक धनराशि ज्ञात कीजिए।",
            money(P),[money(P+200),money(P-200),money(P+500)],'maths.simple_interest.simple_interest_problems',
            [f"Step 1: Difference = P x ({r2}-{r1}) x {t}/100.",f"Step 2: P = {D} x 100/({r2-r1} x {t}) = Rs. {P:,}."])
    else:
        diff=P*(r2-r1)*t//100
        add(f"A sum of Rs. {P:,} is lent at {r1}% for {t} years and another equal sum at {r2}% for the same period (simple interest). What is the difference in interest?",
            f"Rs. {P:,} की धनराशि {r1}% पर {t} वर्ष के लिए और उतनी ही धनराशि {r2}% पर उतने ही समय के लिए साधारण ब्याज पर दी जाती है। ब्याज का अंतर क्या है?",
            money(diff),[money(diff+50),money(diff-50),money(diff*2)],'maths.simple_interest.simple_interest_problems',
            [f"Step 1: Difference = {P} x ({r2}-{r1}) x {t}/100.",f"Step 2: = Rs. {diff:,}."])

    # 7 CI
    Pc,rc=[(8000,10),(12000,5),(10000,20),(15000,8),(6000,12)][s]
    amt=Pc*(100+rc)*(100+rc)//10000; ci=amt-Pc
    if s%2==0:
        add(f"Find the compound interest on Rs. {Pc:,} at {rc}% per annum for 2 years, compounded annually.",
            f"Rs. {Pc:,} पर {rc}% वार्षिक दर से 2 वर्ष का चक्रवृद्धि ब्याज ज्ञात कीजिए, जो वार्षिक संयोजित होता है।",
            money(ci),[money(ci+200),money(ci-200),money(Pc*rc*2//100)],'maths.compound_interest.compound_interest_problems',
            [f"Step 1: Amount = {Pc} x ({100+rc}/100)^2 = {amt}.",f"Step 2: CI = {amt} - {Pc} = Rs. {ci:,}."])
    else:
        add(f"What will Rs. {Pc:,} amount to in 2 years at {rc}% per annum compound interest, compounded annually?",
            f"Rs. {Pc:,} 2 वर्ष में {rc}% वार्षिक चक्रवृद्धि ब्याज पर कितना हो जाएगा, जब ब्याज वार्षिक संयोजित हो?",
            money(amt),[money(amt+250),money(amt-250),money(Pc+ci//2)],'maths.compound_interest.compound_interest_problems',
            [f"Step 1: A = P(1 + R/100)^2.",f"Step 2: = {Pc} x ({100+rc}/100)^2 = Rs. {amt:,}."])

    # 8 profit and loss
    CP,pr=[(1250,20),(800,25),(2400,15),(1500,12),(960,30)][s]
    SP=CP*(100+pr)//100
    if s%2==0:
        add(f"A shopkeeper sells an article for Rs. {SP:,} and earns a profit of {pr}%. Find the cost price.",
            f"एक दुकानदार एक वस्तु Rs. {SP:,} में बेचकर {pr}% लाभ कमाता है। क्रय मूल्य ज्ञात कीजिए।",
            money(CP),[money(CP+50),money(CP-50),money(SP*100//(100+2*pr))],'maths.profit_and_loss.profit_loss_problems',
            [f"Step 1: CP = SP x 100/(100 + profit%).",f"Step 2: = {SP} x 100/{100+pr} = Rs. {CP:,}."])
    else:
        add(f"The cost price of an article is Rs. {CP:,}. If it is sold at a loss of {pr}%, what is the selling price?",
            f"एक वस्तु का क्रय मूल्य Rs. {CP:,} है। यदि उसे {pr}% हानि पर बेचा जाए, तो विक्रय मूल्य क्या होगा?",
            money(CP*(100-pr)//100),[money(CP*(100-pr)//100+40),money(CP*(100-pr)//100-40),money(CP*(100+pr)//100)],'maths.profit_and_loss.profit_loss_problems',
            [f"Step 1: SP = CP x (100 - loss%)/100.",f"Step 2: = {CP} x {100-pr}/100 = Rs. {CP*(100-pr)//100:,}."])

    # 9 successive discounts
    MP,d1,d2=[(2500,20,10),(1800,25,20),(6400,15,10),(4500,30,20),(3000,20,15)][s]
    SPv=MP*(100-d1)*(100-d2)//10000; eq=d1+d2-d1*d2/100
    if s%2==0:
        add(f"The marked price of an article is Rs. {MP:,}. Two successive discounts of {d1}% and {d2}% are given. Find the selling price.",
            f"एक वस्तु का अंकित मूल्य Rs. {MP:,} है। उस पर {d1}% और {d2}% की दो क्रमिक छूटें दी जाती हैं। विक्रय मूल्य ज्ञात कीजिए।",
            money(SPv),[money(SPv+60),money(SPv-60),money(MP*(100-d1-d2)//100)],'maths.discount.discount_problems',
            [f"Step 1: SP = {MP} x {100-d1}/100 x {100-d2}/100.",f"Step 2: = Rs. {SPv:,}."])
    else:
        add(f"Two successive discounts of {d1}% and {d2}% are offered on an article. What single discount is equivalent to them?",
            f"किसी वस्तु पर {d1}% और {d2}% की दो क्रमिक छूटें दी जाती हैं। इनके समतुल्य एकल छूट क्या है?",
            f"{fnum(eq)}%",[f"{fnum(eq+2)}%",f"{fnum(eq-2)}%",f"{d1+d2}%"],'maths.discount.discount_problems',
            [f"Step 1: Equivalent = d1 + d2 - d1d2/100.",f"Step 2: = {d1} + {d2} - {d1*d2//100} = {fnum(eq)}%."])

    # 10 ratio LCM -> HCF
    a,b,c,L=[(4,13,9,6084),(2,3,5,360),(3,4,5,720),(5,6,8,1440),(2,5,7,700)][s]
    hcf=L//math.lcm(a,b,c)
    if s%2==0:
        add(f"Three numbers are in the ratio {a} : {b} : {c} and their LCM is {L}. Find their HCF.",
            f"तीन संख्याएँ {a} : {b} : {c} के अनुपात में हैं और उनका LCM {L} है। उनका HCF ज्ञात कीजिए।",
            str(hcf),[str(hcf+2),str(hcf-1),str(hcf*2)],'maths.hcf_and_lcm.hcf_and_lcm_problems',
            [f"Step 1: Numbers = {a}h, {b}h, {c}h; LCM = h x LCM({a},{b},{c}) = h x {math.lcm(a,b,c)}.",
             f"Step 2: h = {L}/{math.lcm(a,b,c)} = {hcf}."])
    else:
        nums=[a*hcf,b*hcf,c*hcf]
        add(f"The HCF of three numbers in the ratio {a} : {b} : {c} is {hcf}. What is their LCM?",
            f"{a} : {b} : {c} अनुपात वाली तीन संख्याओं का HCF {hcf} है। उनका LCM क्या है?",
            str(L),[str(L+60),str(L-60),str(L*2)],'maths.hcf_and_lcm.hcf_and_lcm_problems',
            [f"Step 1: Numbers = {nums[0]}, {nums[1]}, {nums[2]}.",
             f"Step 2: LCM = {L}."])

    # 11 time and work
    w1,w2=[(12,18),(10,15),(20,30),(8,24),(15,20)][s]
    together=w1*w2//(w1+w2); part=Fraction(3,w1)+Fraction(3,w2)
    if s%2==0:
        add(f"A can complete a work in {w1} days and B in {w2} days. Working together, in how many days will they complete it?",
            f"A एक कार्य {w1} दिनों में और B {w2} दिनों में पूरा कर सकता है। साथ मिलकर वे इसे कितने दिनों में पूरा करेंगे?",
            f"{together} days",[f"{together+2} days",f"{together-1} days",f"{w1+w2} days"],'maths.time_and_work.time_and_work_problems',
            [f"Step 1: 1/{w1} + 1/{w2} = {w1+w2}/{w1*w2}.",f"Step 2: Time = {w1*w2}/{w1+w2} = {together} days."])
    else:
        fr=f"{part.numerator}/{part.denominator}"
        add(f"A can do a work in {w1} days and B in {w2} days. What part of the work will they finish in 3 days working together?",
            f"A एक कार्य {w1} दिनों में और B {w2} दिनों में कर सकता है। साथ मिलकर 3 दिनों में कार्य का कितना भाग पूरा होगा?",
            fr,[f"2/{w1+w2}",f"{w1+w2}/{w1*w2}",f"1/{w1}"],'maths.time_and_work.time_and_work_problems',
            [f"Step 1: 3 x (1/{w1} + 1/{w2}).",f"Step 2: = {fr}."])

    # 12 pipes
    pf,pe=[(8,12),(6,9),(10,15),(12,18),(8,24)][s]
    fill=pf*pe//(pe-pf)
    if s%2==0:
        add(f"One pipe fills a tank in {pf} hours and another empties it in {pe} hours. If both are opened together, in how many hours will the tank be full?",
            f"एक पाइप टंकी को {pf} घंटे में भरता है और दूसरा उसे {pe} घंटे में खाली करता है। दोनों साथ खोलने पर टंकी कितने घंटे में भरेगी?",
            f"{fill} hours",[f"{fill+2} hours",f"{fill-1} hours",f"{pe-pf} hours"],'maths.pipes_and_cisterns.pipes_and_cisterns_problems',
            [f"Step 1: Net rate = 1/{pf} - 1/{pe} = {pe-pf}/{pf*pe}.",f"Step 2: Time = {pf*pe}/{pe-pf} = {fill} hours."])
    else:
        fr=Fraction(pe-pf,pf*pe)
        add(f"One pipe fills a tank in {pf} hours while a drain empties it in {pe} hours. What part of the tank gets filled in one hour when both are open?",
            f"एक पाइप टंकी को {pf} घंटे में भरता है जबकि निकास उसे {pe} घंटे में खाली करता है। दोनों खुला होने पर एक घंटे में टंकी का कितना भाग भरेगा?",
            f"{fr.numerator}/{fr.denominator}",[f"{fr.denominator}/{fr.numerator}",f"1/{pf}",f"1/{pe}"],'maths.pipes_and_cisterns.pipes_and_cisterns_problems',
            [f"Step 1: 1/{pf} - 1/{pe} = {fr.numerator}/{fr.denominator}.",f"Step 2: Itna bhag ek ghante me bharega."])

    # 13 train
    L,Sp,Pl=[(180,72,240),(250,90,350),(150,54,210),(300,108,420),(200,72,280)][s]
    sp=Sp*5//18; t=(L+Pl)//sp
    if s%2==0:
        add(f"A train {L} m long is running at {Sp} km/h. How long will it take to cross a platform {Pl} m long?",
            f"{L} मीटर लंबी ट्रेन {Sp} किमी/घंटा की चाल से चल रही है। {Pl} मीटर लंबे प्लेटफॉर्म को पार करने में कितना समय लगेगा?",
            f"{t} seconds",[f"{t+2} seconds",f"{t-2} seconds",f"{t+4} seconds"],'maths.train.train_speed_problems',
            [f"Step 1: Distance = {L}+{Pl} = {L+Pl} m; speed = {sp} m/s.",f"Step 2: Time = {L+Pl}/{sp} = {t} s."])
    else:
        tp=L//sp
        add(f"A train {L} m long is moving at {Sp} km/h. How much time will it take to pass a pole?",
            f"{L} मीटर लंबी ट्रेन {Sp} किमी/घंटा की चाल से चल रही है। खंभे को पार करने में कितना समय लगेगा?",
            f"{tp} seconds",[f"{tp+2} seconds",f"{tp-1} seconds",f"{tp+3} seconds"],'maths.train.train_speed_problems',
            [f"Step 1: Speed = {sp} m/s.",f"Step 2: Time = {L}/{sp} = {tp} s."])

    # 14 boats
    B,St,D=[(12,3,45),(15,5,60),(18,4,66),(10,2,36),(20,5,75)][s]
    down=D//(B+St); up=D//(B-St)
    if s%2==0:
        add(f"A boat covers {D} km downstream in {down} hours and returns in {up} hours. Find its speed in still water.",
            f"एक नाव {D} किमी धारा के अनुकूल {down} घंटे में और वापस {up} घंटे में तय करती है। शांत जल में चाल ज्ञात कीजिए।",
            f"{B} km/h",[f"{B+2} km/h",f"{B-2} km/h",f"{St} km/h"],'maths.boats_and_streams.boat_stream_problems',
            [f"Step 1: Downstream = {B+St}, upstream = {B-St}.",f"Step 2: Boat speed = ({B+St}+{B-St})/2 = {B} km/h."])
    else:
        add(f"The speed of a boat in still water is {B} km/h and the stream is {St} km/h. How much time will it take to go {D} km downstream?",
            f"शांत जल में नाव की चाल {B} किमी/घंटा और धारा की चाल {St} किमी/घंटा है। {D} किमी धारा के अनुकूल जाने में कितना समय लगेगा?",
            f"{down} hours",[f"{down+1} hours",f"{down-1} hours",f"{up} hours"],'maths.boats_and_streams.boat_stream_problems',
            [f"Step 1: Downstream speed = {B}+{St} = {B+St} km/h.",f"Step 2: Time = {D}/{B+St} = {down} hours."])

    # 15 mixture
    T,m,w,w2=[(60,7,3,5),(40,3,1,2),(90,5,4,6),(70,4,1,3),(84,9,5,7)][s]
    milk=T*m//(m+w); water=T*w//(m+w); need=milk*w2//m; addw=need-water
    if s%2==0:
        add(f"A mixture of {T} litres has milk and water in the ratio {m} : {w}. How much water must be added so that the ratio becomes {m} : {w2}?",
            f"{T} लीटर मिश्रण में दूध और पानी का अनुपात {m} : {w} है। कितना पानी मिलाया जाए कि अनुपात {m} : {w2} हो जाए?",
            f"{addw} litres",[f"{addw+2} litres",f"{addw-2} litres",f"{need} litres"],'maths.mixture.mixture_problems',
            [f"Step 1: Milk = {milk} L, water = {water} L.",f"Step 2: New water = {need} L; add {need}-{water} = {addw} L."])
    else:
        add(f"A {T}-litre mixture contains milk and water in the ratio {m} : {w}. After adding water to make the ratio {m} : {w2}, what is the total quantity of the mixture?",
            f"{T} लीटर मिश्रण में दूध और पानी का अनुपात {m} : {w} है। अनुपात {m} : {w2} करने के लिए पानी मिलाने पर मिश्रण की कुल मात्रा क्या होगी?",
            f"{T+addw} litres",[f"{T+addw+2} litres",f"{T+addw-2} litres",f"{need} litres"],'maths.mixture.mixture_problems',
            [f"Step 1: Water added = {addw} L.",f"Step 2: Total = {T} + {addw} = {T+addw} L."])
    # 16 partnership
    ia,ta,ib,tb,prof=[(6000,10,9000,8,6600),(8000,9,5000,12,8800),(12000,5,10000,9,7500),(15000,8,10000,6,9000),(9000,12,12000,6,10000)][s]
    A1=ia*ta; B1=ib*tb; tot=A1+B1; pa=prof*A1//tot
    if s%2==0:
        add(f"A invests Rs. {ia:,} for {ta} months and B invests Rs. {ib:,} for {tb} months. If the total profit is Rs. {prof:,}, find A's share.",
            f"A ने Rs. {ia:,} को {ta} महीनों के लिए और B ने Rs. {ib:,} को {tb} महीनों के लिए निवेश किया। कुल लाभ Rs. {prof:,} है। A का हिस्सा ज्ञात कीजिए।",
            money(pa),[money(pa+200),money(pa-200),money(prof-pa)],'maths.partnership.partnership_problems',
            [f"Step 1: Ratio = {A1} : {B1}.",f"Step 2: A's share = {prof} x {A1}/{tot} = Rs. {pa:,}."])
    else:
        add(f"A invests Rs. {ia:,} for {ta} months and B invests Rs. {ib:,} for {tb} months. In what ratio will they share the profit?",
            f"A ने Rs. {ia:,} को {ta} महीनों के लिए और B ने Rs. {ib:,} को {tb} महीनों के लिए निवेश किया। लाभ किस अनुपात में बंटेगा?",
            f"{A1//math.gcd(A1,B1)} : {B1//math.gcd(A1,B1)}",[f"{B1//math.gcd(A1,B1)} : {A1//math.gcd(A1,B1)}",f"{ia} : {ib}",f"{ta} : {tb}"],'maths.partnership.partnership_problems',
            [f"Step 1: A x time = {ia} x {ta} = {A1}.",f"Step 2: B x time = {ib} x {tb} = {B1}; ratio = {A1} : {B1}."])

    # 17 percentage
    P,N=[(15,240),(12,350),(25,480),(18,250),(35,200)][s]
    val=N*P//100
    if s%2==0:
        add(f"What is {P}% of {N}?",
            f"{N} का {P}% क्या है?",
            str(val),[str(val+6),str(val-6),str(val*2)],'maths.percentage.percentage_problems',
            [f"Step 1: {P}% of {N} = {N} x {P}/100.",f"Step 2: = {val}."])
    else:
        x,y=[(45,180),(42,280),(120,480),(38,190),(84,240)][s]
        pc=x*100//y
        add(f"{x} is what percent of {y}?",
            f"{x}, {y} का कितना प्रतिशत है?",
            f"{pc}%",[f"{pc+5}%",f"{pc-5}%",f"{pc*2}%"],'maths.percentage.percentage_problems',
            [f"Step 1: Percentage = {x}/{y} x 100.",f"Step 2: = {pc}%."])

    # 18 fractions
    frs=[['3/4','5/8','7/12','2/3'],['4/5','7/10','2/3','9/12'],['5/6','8/9','11/15','7/12'],
         ['6/7','9/11','5/6','7/9'],['3/5','5/9','7/15','2/3']][s]
    key=lambda f:(int(f.split('/')[0])/int(f.split('/')[1]))
    best=max(frs,key=key) if s%2==0 else min(frs,key=key)
    if s%2==0:
        add(f"Which of the following fractions is the largest? {', '.join(frs)}",
            f"निम्नलिखित में से कौन-सी भिन्न सबसे बड़ी है? {', '.join(frs)}",
            best,[f for f in frs if f!=best],'maths.arithmetic.arithmetic_problems',
            [f"Step 1: Sabhi bhinn ko decimal me badlein.",f"Step 2: Sabse badi = {best}."])
    else:
        add(f"Which of the following fractions is the smallest? {', '.join(frs)}",
            f"निम्नलिखित में से कौन-सी भिन्न सबसे छोटी है? {', '.join(frs)}",
            best,[f for f in frs if f!=best],'maths.arithmetic.arithmetic_problems',
            [f"Step 1: Sabhi bhinn ko decimal me badlein.",f"Step 2: Sabse chhoti = {best}."])

    # 19 square roots
    a1,a2=[(1764,1296),(2025,1024),(2401,1444),(1521,676),(2916,841)][s]
    r1=int(math.isqrt(a1)); r2=int(math.isqrt(a2))
    if s%2==0:
        add(f"Find the value of sqrt({a1}) + sqrt({a2}).",
            f"sqrt({a1}) + sqrt({a2}) का मान ज्ञात कीजिए।",
            str(r1+r2),[str(r1+r2+4),str(r1+r2-4),str(r1+r2+8)],'maths.number_system.number_system_problems',
            [f"Step 1: sqrt({a1}) = {r1}, sqrt({a2}) = {r2}.",f"Step 2: Sum = {r1+r2}."])
    else:
        add(f"Find the value of sqrt({a1}) - sqrt({a2}).",
            f"sqrt({a1}) - sqrt({a2}) का मान ज्ञात कीजिए।",
            str(r1-r2),[str(r1-r2+3),str(r1-r2-3),str(r1+r2)],'maths.number_system.number_system_problems',
            [f"Step 1: sqrt({a1}) = {r1}, sqrt({a2}) = {r2}.",f"Step 2: Difference = {r1-r2}."])

    # 20 HCF LCM
    h,L,one=[(12,720,48),(18,1512,126),(15,900,75),(8,1440,32),(24,1080,72)][s]
    other=h*L//one
    if s%2==0:
        add(f"The HCF of two numbers is {h} and their LCM is {L}. If one number is {one}, find the other.",
            f"दो संख्याओं का HCF {h} और LCM {L} है। यदि एक संख्या {one} है, तो दूसरी ज्ञात कीजिए।",
            str(other),[str(other+12),str(other-12),str(other*2)],'maths.hcf_and_lcm.hcf_and_lcm_problems',
            [f"Step 1: Other = HCF x LCM / given number.",f"Step 2: = {h} x {L}/{one} = {other}."])
    else:
        prod=h*L
        add(f"The product of two numbers is {prod} and their HCF is {h}. Find their LCM.",
            f"दो संख्याओं का गुणनफल {prod} है और उनका HCF {h} है। उनका LCM ज्ञात कीजिए।",
            str(L),[str(L+36),str(L-36),str(L*2)],'maths.hcf_and_lcm.hcf_and_lcm_problems',
            [f"Step 1: HCF x LCM = product.",f"Step 2: LCM = {prod}/{h} = {L}."])

    # 21 unit digit
    base,exp=[(7,45),(3,52),(8,33),(4,27),(9,48)][s]
    ud=lambda b,e:int(str(b**e)[-1])
    if s%2==0:
        add(f"What is the unit digit of {base}^{exp}?",
            f"{base}^{exp} का इकाई अंक क्या है?",
            str(ud(base,exp)),[str((ud(base,exp)+2)%10),str((ud(base,exp)+4)%10),str((ud(base,exp)+6)%10)],'maths.number_system.number_system_problems',
            [f"Step 1: {base} ke powers ka cycle dekhein.",f"Step 2: Unit digit = {ud(base,exp)}."])
    else:
        mult=[3,7,2,5,9][s]; val=(ud(base,exp)*mult)%10
        add(f"What is the unit digit of {base}^{exp} x {mult}?",
            f"{base}^{exp} x {mult} का इकाई अंक क्या है?",
            str(val),[str((val+1)%10),str((val+2)%10),str((val+3)%10)],'maths.number_system.number_system_problems',
            [f"Step 1: {base}^{exp} ka unit digit {ud(base,exp)} hai.",f"Step 2: {ud(base,exp)} x {mult} ka unit digit {val}."])

    # 22 algebra
    sm,ab=[(15,56),(13,40),(17,72),(11,30),(19,90)][s]
    if s%2==0:
        ans=sm*sm-2*ab
        add(f"If a + b = {sm} and ab = {ab}, find a^2 + b^2.",
            f"यदि a + b = {sm} और ab = {ab} है, तो a^2 + b^2 ज्ञात कीजिए।",
            str(ans),[str(ans+10),str(ans-10),str(ans+20)],'maths.algebra.algebraic_equations',
            [f"Step 1: a^2 + b^2 = (a+b)^2 - 2ab.",f"Step 2: = {sm*sm} - {2*ab} = {ans}."])
    else:
        d,ab2=[(7,60),(5,36),(9,20),(4,45),(6,40)][s]
        ans=d**3+3*ab2*d
        add(f"If a - b = {d} and ab = {ab2}, find a^3 - b^3.",
            f"यदि a - b = {d} और ab = {ab2} है, तो a^3 - b^3 ज्ञात कीजिए।",
            str(ans),[str(ans+40),str(ans-40),str(ans+80)],'maths.algebra.algebraic_equations',
            [f"Step 1: a^3 - b^3 = (a-b)^3 + 3ab(a-b).",f"Step 2: = {d**3} + {3*ab2*d} = {ans}."])

    # 23 linear equations
    a1,b1,c1,sm2=[(2,3,47,19),(3,5,76,20),(4,7,111,21),(5,2,64,20),(3,4,93,27)][s]
    yv=(c1-a1*sm2)//(b1-a1); xv=sm2-yv
    if s%2==0:
        add(f"If {a1}x + {b1}y = {c1} and x + y = {sm2}, what is the value of x?",
            f"यदि {a1}x + {b1}y = {c1} और x + y = {sm2} है, तो x का मान क्या है?",
            str(xv),[str(yv),str(xv+2),str(xv-2)],'maths.algebra.algebraic_equations',
            [f"Step 1: Substitute y = {sm2} - x.",f"Step 2: x = {xv}, y = {yv}."])
    else:
        add(f"If {a1}x + {b1}y = {c1} and x + y = {sm2}, what is the value of y?",
            f"यदि {a1}x + {b1}y = {c1} और x + y = {sm2} है, तो y का मान क्या है?",
            str(yv),[str(xv),str(yv+2),str(yv-2)],'maths.algebra.algebraic_equations',
            [f"Step 1: Substitute x = {sm2} - y.",f"Step 2: y = {yv}, x = {xv}."])

    # 24 rectangle
    per,ln=[(60,18),(80,25),(100,30),(72,21),(120,35)][s]
    br=per//2-ln
    if s%2==0:
        add(f"The perimeter of a rectangle is {per} cm and its length is {ln} cm. Find its area.",
            f"एक आयत का परिमाप {per} सेमी और लंबाई {ln} सेमी है। उसका क्षेत्रफल ज्ञात कीजिए।",
            f"{ln*br} cm2",[f"{ln*br+20} cm2",f"{ln*br-20} cm2",f"{per*ln//2} cm2"],'maths.mensuration_2d.plane_mensuration_problems',
            [f"Step 1: Breadth = {per}/2 - {ln} = {br} cm.",f"Step 2: Area = {ln} x {br} = {ln*br} cm2."])
    else:
        l,b=[(12,5),(15,8),(20,21),(9,12),(24,7)][s]
        dg=int(math.isqrt(l*l+b*b))
        add(f"The length and breadth of a rectangle are {l} cm and {b} cm. Find its diagonal.",
            f"एक आयत की लंबाई और चौड़ाई क्रमशः {l} सेमी और {b} सेमी है। उसका विकर्ण ज्ञात कीजिए।",
            f"{dg} cm",[f"{dg+2} cm",f"{dg-2} cm",f"{l+b} cm"],'maths.mensuration_2d.plane_mensuration_problems',
            [f"Step 1: Diagonal = sqrt({l}^2 + {b}^2).",f"Step 2: = sqrt({l*l+b*b}) = {dg} cm."])

    # 25 circle
    C=[44,88,132,176,220][s]; r=C*7//44; area=22*r*r//7
    if s%2==0:
        add(f"The circumference of a circle is {C} cm. Find its area.",
            f"एक वृत्त की परिधि {C} सेमी है। उसका क्षेत्रफल ज्ञात कीजिए।",
            f"{area} cm2",[f"{area+154} cm2",f"{area+77} cm2",f"{area+308} cm2"],'maths.mensuration_2d.plane_mensuration_problems',
            [f"Step 1: r = {C} x 7/44 = {r} cm.",f"Step 2: Area = 22/7 x {r}^2 = {area} cm2."])
    else:
        add(f"The area of a circle is {area} cm2. Find its circumference.",
            f"एक वृत्त का क्षेत्रफल {area} cm2 है। उसकी परिधि ज्ञात कीजिए।",
            f"{C} cm",[f"{C+22} cm",f"{C-22} cm",f"{C*2} cm"],'maths.mensuration_2d.plane_mensuration_problems',
            [f"Step 1: 22/7 r^2 = {area} => r = {r} cm.",f"Step 2: Circumference = 2 x 22/7 x {r} = {C} cm."])

    # 26 cylinder
    cr,ch=[(7,10),(14,5),(21,2),(7,15),(3.5,20)][s]
    vol=22/7*cr*cr*ch
    if s%2==0:
        add(f"Find the volume of a cylinder of radius {fnum(cr)} cm and height {ch} cm. (Take pi = 22/7)",
            f"{fnum(cr)} सेमी त्रिज्या और {ch} सेमी ऊँचाई वाले बेलन का आयतन ज्ञात कीजिए। (pi = 22/7 लें)",
            f"{fnum(vol)} cm3",[f"{fnum(vol+308)} cm3",f"{fnum(vol-308)} cm3",f"{fnum(vol*2)} cm3"],'maths.mensuration_3d.solid_mensuration_problems',
            [f"Step 1: V = 22/7 r^2 h.",f"Step 2: = 22/7 x {fnum(cr)} x {fnum(cr)} x {ch} = {fnum(vol)} cm3."])
    else:
        csa=2*22/7*cr*ch
        add(f"Find the curved surface area of a cylinder of radius {fnum(cr)} cm and height {ch} cm. (Take pi = 22/7)",
            f"{fnum(cr)} सेमी त्रिज्या और {ch} सेमी ऊँचाई वाले बेलन का वक्र पृष्ठीय क्षेत्रफल ज्ञात कीजिए। (pi = 22/7 लें)",
            f"{fnum(csa)} cm2",[f"{fnum(csa+154)} cm2",f"{fnum(csa-154)} cm2",f"{fnum(csa*2)} cm2"],'maths.mensuration_3d.solid_mensuration_problems',
            [f"Step 1: CSA = 2 x 22/7 x r x h.",f"Step 2: = {fnum(csa)} cm2."])

    # 27 sphere
    sr=[7,14,21,28,35][s]
    if s%2==0:
        tsa=4*22/7*sr*sr
        add(f"Find the total surface area of a sphere of radius {sr} cm. (Take pi = 22/7)",
            f"{sr} सेमी त्रिज्या वाले गोले का संपूर्ण पृष्ठीय क्षेत्रफल ज्ञात कीजिए। (pi = 22/7 लें)",
            f"{fnum(tsa)} cm2",[f"{fnum(tsa+308)} cm2",f"{fnum(tsa-308)} cm2",f"{fnum(tsa*2)} cm2"],'maths.mensuration_3d.solid_mensuration_problems',
            [f"Step 1: TSA = 4 x 22/7 x r^2.",f"Step 2: = {fnum(tsa)} cm2."])
    else:
        hsa=3*22/7*sr*sr
        add(f"Find the total surface area of a solid hemisphere of radius {sr} cm. (Take pi = 22/7)",
            f"{sr} सेमी त्रिज्या वाले ठोस अर्धगोले का संपूर्ण पृष्ठीय क्षेत्रफल ज्ञात कीजिए। (pi = 22/7 लें)",
            f"{fnum(hsa)} cm2",[f"{fnum(hsa+231)} cm2",f"{fnum(hsa-231)} cm2",f"{fnum(hsa*2)} cm2"],'maths.mensuration_3d.solid_mensuration_problems',
            [f"Step 1: TSA of hemisphere = 3 pi r^2.",f"Step 2: = {fnum(hsa)} cm2."])

    # 28 triangle angles
    a2,b2,c3=[(2,3,4),(3,4,5),(1,2,3),(4,5,6),(2,3,5)][s]
    tot=a2+b2+c3
    if s%2==0:
        ang=180*max(a2,b2,c3)//tot
        add(f"The angles of a triangle are in the ratio {a2} : {b2} : {c3}. Find the largest angle.",
            f"एक त्रिभुज के कोण {a2} : {b2} : {c3} के अनुपात में हैं। सबसे बड़ा कोण ज्ञात कीजिए।",
            f"{ang}°",[f"{ang+10}°",f"{ang-10}°",f"{ang+20}°"],'maths.mensuration_2d.plane_mensuration_problems',
            [f"Step 1: Sum of parts = {tot}.",f"Step 2: Largest = 180 x {max(a2,b2,c3)}/{tot} = {ang}°."])
    else:
        ang=180*min(a2,b2,c3)//tot
        add(f"In a triangle, the angles are in the ratio {a2} : {b2} : {c3}. What is the measure of the smallest angle?",
            f"एक त्रिभुज में कोण {a2} : {b2} : {c3} के अनुपात में हैं। सबसे छोटे कोण का मान क्या है?",
            f"{ang}°",[f"{ang+10}°",f"{ang-10}°",f"{ang+20}°"],'maths.mensuration_2d.plane_mensuration_problems',
            [f"Step 1: Sum of parts = {tot}.",f"Step 2: Smallest = 180 x {min(a2,b2,c3)}/{tot} = {ang}°."])

    # 29 trigonometry
    p,q2=[(3,4),(5,12),(8,15),(7,24),(20,21)][s]; hyp=int(math.isqrt(p*p+q2*q2))
    if s%2==0:
        ans=f"{p+q2}/{hyp}"
        add(f"If tan theta = {p}/{q2} and theta is acute, find sin theta + cos theta.",
            f"यदि tan theta = {p}/{q2} और theta न्यून कोण है, तो sin theta + cos theta ज्ञात कीजिए।",
            ans,[f"{p+q2}/{hyp+1}",f"{abs(p-q2)}/{hyp}",f"{p}/{hyp}"],'maths.trigonometry.trigonometry_problems',
            [f"Step 1: Perpendicular = {p}, base = {q2}, hypotenuse = {hyp}.",
             f"Step 2: ({p}+{q2})/{hyp} = {ans}."])
    else:
        ans=f"{q2-p}/{hyp}"
        add(f"If tan theta = {p}/{q2} and theta is acute, find cos theta - sin theta.",
            f"यदि tan theta = {p}/{q2} और theta न्यून कोण है, तो cos theta - sin theta ज्ञात कीजिए।",
            ans,[f"{p+q2}/{hyp}",f"{q2-p}/{hyp+1}",f"{p}/{hyp}"],'maths.trigonometry.trigonometry_problems',
            [f"Step 1: Perpendicular = {p}, base = {q2}, hypotenuse = {hyp}.",
             f"Step 2: ({q2}-{p})/{hyp} = {ans}."])

    # 30 statistics
    arr=[(12,18,24,30,36),(15,20,25,30,35),(8,12,16,20,24),(10,14,18,22,26),(21,24,27,30,33)][s]
    mean=sum(arr)//5
    med=[(12,18,24,30,36,42,48),(15,20,25,30,35,40,45),(8,12,16,20,24,28,32),
         (10,14,18,22,26,30,34),(21,24,27,30,33,36,39)][s]
    if s%2==0:
        add(f"Find the mean of the numbers: {', '.join(map(str,arr))}.",
            f"संख्याओं {', '.join(map(str,arr))} का माध्य ज्ञात कीजिए।",
            str(mean),[str(mean+2),str(mean-2),str(mean+4)],'maths.statistics.statistics_problems',
            [f"Step 1: Sum = {sum(arr)}.",f"Step 2: Mean = {sum(arr)}/5 = {mean}."])
    else:
        m=med[3]
        add(f"Find the median of the numbers: {', '.join(map(str,med))}.",
            f"संख्याओं {', '.join(map(str,med))} का माध्यक ज्ञात कीजिए।",
            str(m),[str(m+3),str(m-3),str(m+6)],'maths.statistics.statistics_problems',
            [f"Step 1: Numbers already ascending hain.",f"Step 2: 4th term = {m} median hai."])

    # 31 simple interest
    P0,R0,T0=[(8000,5,3),(12000,4,2),(15000,6,1),(9000,8,2),(10000,7,3)][s]
    si=P0*R0*T0//100
    if s%2==0:
        add(f"Find the simple interest on Rs. {P0:,} at {R0}% per annum for {T0} years.",
            f"Rs. {P0:,} पर {R0}% वार्षिक दर से {T0} वर्ष का साधारण ब्याज ज्ञात कीजिए।",
            money(si),[money(si+120),money(si-120),money(P0*R0*T0//50)],'maths.simple_interest.simple_interest_problems',
            [f"Step 1: SI = P x R x T / 100.",f"Step 2: = {P0} x {R0} x {T0}/100 = Rs. {si:,}."])
    else:
        add(f"The simple interest on a sum at {R0}% per annum for {T0} years is Rs. {si:,}. Find the sum.",
            f"किसी राशि पर {R0}% वार्षिक दर से {T0} वर्ष का साधारण ब्याज Rs. {si:,} है। राशि ज्ञात कीजिए।",
            money(P0),[money(P0+1000),money(P0-1000),money(P0*2)],'maths.simple_interest.simple_interest_problems',
            [f"Step 1: P = SI x 100 / (R x T).",f"Step 2: = {si} x 100 / ({R0} x {T0}) = Rs. {P0:,}."])

    # 32 compound interest
    P1,R1=[(10000,10),(8000,5),(12000,10),(15000,8),(10000,12)][s]
    amt=P1*(100+R1)*(100+R1)//10000; ci=amt-P1
    if s%2==0:
        add(f"Find the amount on Rs. {P1:,} for 2 years at {R1}% per annum compound interest.",
            f"Rs. {P1:,} पर {R1}% वार्षिक चक्रवृद्धि ब्याज से 2 वर्ष का मिश्रधन ज्ञात कीजिए।",
            money(amt),[money(amt+100),money(amt-100),money(P1+ci//2)],'maths.compound_interest.compound_interest_problems',
            [f"Step 1: A = P(1 + R/100)^2.",f"Step 2: = {P1} x ({100+R1}/100)^2 = Rs. {amt:,}."])
    else:
        add(f"The compound interest on a sum for 2 years at {R1}% per annum is Rs. {ci:,}. Find the sum.",
            f"किसी राशि पर {R1}% वार्षिक दर से 2 वर्ष का चक्रवृद्धि ब्याज Rs. {ci:,} है। राशि ज्ञात कीजिए।",
            money(P1),[money(P1+500),money(P1-500),money(P1*2)],'maths.compound_interest.compound_interest_problems',
            [f"Step 1: CI = P[(1 + R/100)^2 - 1].",f"Step 2: P = {ci} / {((100+R1)**2-10000)/10000:.4f} = Rs. {P1:,}."])

    # 33 profit and loss
    CP,SP=[(500,600),(800,720),(1200,1500),(4000,4600),(2500,2000)][s]
    pct=(SP-CP)*100//CP
    if s%2==0:
        add(f"An article bought for Rs. {CP:,} is sold for Rs. {SP:,}. Find the profit or loss percent.",
            f"Rs. {CP:,} में खरीदी गई वस्तु Rs. {SP:,} में बेची गई। लाभ या हानि प्रतिशत ज्ञात कीजिए।",
            f"{abs(pct)}% {'profit' if pct>0 else 'loss'}",
            [f"{abs(pct)}% {'loss' if pct>0 else 'profit'}",f"{abs(pct)+5}% {'profit' if pct>0 else 'loss'}",f"{abs(pct)+2}% {'profit' if pct>0 else 'loss'}"],
            'maths.profit_and_loss.profit_loss_problems',
            [f"Step 1: Difference = {SP} - {CP} = {SP-CP}.",f"Step 2: Percent = {abs(SP-CP)}/{CP} x 100 = {abs(pct)}%."])
    else:
        sp2=CP*(100+pct)//100
        kind='profit' if pct>0 else 'loss'; hp='लाभ' if pct>0 else 'हानि'
        add(f"Find the selling price of an article costing Rs. {CP:,} if it is sold at a {kind} of {abs(pct)}%.",
            f"Rs. {CP:,} लागत वाली वस्तु को {abs(pct)}% {hp} पर बेचने पर विक्रय मूल्य ज्ञात कीजिए।",
            money(sp2),[money(sp2+40),money(sp2-40),money(CP)],'maths.profit_and_loss.profit_loss_problems',
            [f"Step 1: SP = CP x (100 {'+' if pct>0 else '-'} {abs(pct)})/100.",f"Step 2: = {CP} x {100+pct}/100 = Rs. {sp2:,}."])

    # 34 discount
    MPD=[(800,15,0),(1200,25,0),(1500,20,0),(2400,10,0),(3000,12,0)][s]
    MP,D,_d2=MPD
    SPd=MP*(100-D)//100 if _d2==0 else MP*(100-D)*(100-_d2)//10000
    if s%2==0:
        add(f"The marked price of an item is Rs. {MP:,}. After a discount of {D}%, what is its selling price?",
            f"किसी वस्तु का अंकित मूल्य Rs. {MP:,} है। {D}% छूट के बाद उसका विक्रय मूल्य क्या है?",
            money(SPd),[money(SPd+50),money(SPd-50),money(MP)],'maths.discount.discount_probems'.replace('probems','problems'),
            [f"Step 1: SP = MP x (100 - D)/100.",f"Step 2: = {MP} x {100-D}/100 = Rs. {SPd:,}."])
    else:
        add(f"After a discount of {D}%, an item is sold for Rs. {SPd:,}. Find its marked price.",
            f"{D}% छूट के बाद कोई वस्तु Rs. {SPd:,} में बिकती है। उसका अंकित मूल्य ज्ञात कीजिए।",
            money(MP),[money(MP+100),money(MP-100),money(SPd+MP)],'maths.discount.discount_problems',
            [f"Step 1: MP = SP x 100/(100 - D).",f"Step 2: = {SPd} x 100/{100-D} = Rs. {MP:,}."])

    # 35 average
    nums=[(10,20,30,40,50),(12,16,20,24,28),(5,15,25,35,45),(18,22,26,30,34),(7,14,21,28,35)][s]
    avg=sum(nums)//5
    av6,rem=[(20,25),(30,30),(25,20),(18,18),(15,15)][s]
    if s%2==0:
        add(f"Find the average of {', '.join(map(str,nums))}.",
            f"{', '.join(map(str,nums))} का औसत ज्ञात कीजिए।",
            str(avg),[str(avg+3),str(avg-3),str(avg+5)],'maths.average.average_problems',
            [f"Step 1: Sum = {sum(nums)}.",f"Step 2: Average = {sum(nums)}/5 = {avg}."])
    else:
        newavg=(av6*6-rem)//5
        add(f"The average of 6 numbers is {av6}. If the number {rem} is removed, what is the average of the remaining numbers?",
            f"6 संख्याओं का औसत {av6} है। संख्या {rem} हटाने पर शेष संख्याओं का औसत क्या होगा?",
            str(newavg),[str(newavg+2),str(newavg-2),str(newavg+4)],'maths.average.average_problems',
            [f"Step 1: Total = 6 x {av6} = {av6*6}.",f"Step 2: New average = ({av6*6} - {rem})/5 = {newavg}."])

    # 36 ages
    sm3,m=[(48,3),(60,4),(55,4),(42,5),(72,5)][s]
    son=sm3//(m+1)
    m2,n2,k2=[(3,2,6),(4,3,10),(5,3,8),(4,2,6),(5,4,10)][s]
    son2=k2*(n2-1)//(m2-n2)
    if s%2==0:
        add(f"A father is {m} times as old as his son. If the sum of their ages is {sm3} years, find the son's age.",
            f"पिता की आयु अपने पुत्र से {m} गुना है। यदि दोनों की आयु का योग {sm3} वर्ष है, तो पुत्र की आयु ज्ञात कीजिए।",
            f"{son} years",[f"{son+3} years",f"{son-3} years",f"{m*son} years"],'maths.age.age_problems',
            [f"Step 1: Son = x, father = {m}x.",f"Step 2: {m+1}x = {sm3} => x = {son} years."])
    else:
        add(f"A father is {m2} times as old as his son. After {k2} years he will be {n2} times as old as his son. Find the son's present age.",
            f"पिता की आयु अपने पुत्र से {m2} गुना है। {k2} वर्ष बाद वह पुत्र से {n2} गुना बड़ा होगा। पुत्र की वर्तमान आयु ज्ञात कीजिए।",
            f"{son2} years",[f"{son2+2} years",f"{son2-2} years",f"{son2*2} years"],'maths.age.age_problems',
            [f"Step 1: {m2}x + {k2} = {n2}(x + {k2}).",f"Step 2: x = {son2} years."])

    # 37 ratio
    tot,a3,b3,share=[(720,2,3,288),(900,4,5,400),(1050,3,4,450),(560,3,5,210),(1200,7,5,500)][s]
    if s%2==0:
        add(f"Rs. {tot:,} is divided between A and B in the ratio {a3} : {b3}. Find the smaller share.",
            f"Rs. {tot:,} को A और B में {a3} : {b3} के अनुपात में बाँटा जाता है। छोटा हिस्सा ज्ञात कीजिए।",
            money(min(share,tot-share)),[money(max(share,tot-share)),money(min(share,tot-share)+40),money(min(share,tot-share)-40)],
            'maths.ratio.ratio_and_proportion_problems',
            [f"Step 1: Total parts = {a3+b3}.",f"Step 2: Smaller share = {tot} x {min(a3,b3)}/{a3+b3} = Rs. {min(share,tot-share):,}."])
    else:
        sm4=share if a3>b3 else tot-share
        add(f"In a ratio {a3} : {b3}, B's share is Rs. {sm4:,}. Find the total amount.",
            f"{a3} : {b3} के अनुपात में B का हिस्सा Rs. {sm4:,} है। कुल राशि ज्ञात कीजिए।",
            money(tot),[money(tot+100),money(tot-100),money(tot+200)],'maths.ratio.ratio_and_proportion_problems',
            [f"Step 1: B corresponds to {b3} parts = {sm4}.",f"Step 2: Total = {sm4} x ({a3+b3})/{b3} = Rs. {tot:,}."])

    # 38 speed distance time
    dist,time=[(240,4),(300,5),(180,3),(420,7),(360,6)][s]
    sp=dist//time
    if s%2==0:
        add(f"A car covers {dist} km in {time} hours. Find its speed.",
            f"एक कार {dist} किमी की दूरी {time} घंटे में तय करती है। उसकी चाल ज्ञात कीजिए।",
            f"{sp} km/h",[f"{sp+10} km/h",f"{sp-10} km/h",f"{dist} km/h"],'maths.arithmetic.arithmetic_problems',
            [f"Step 1: Speed = Distance/Time.",f"Step 2: = {dist}/{time} = {sp} km/h."])
    else:
        add(f"A train travels at {sp} km/h. How much time will it take to cover {dist} km?",
            f"एक रेलगाड़ी {sp} किमी/घंटा की चाल से चलती है। {dist} किमी की दूरी तय करने में कितना समय लगेगा?",
            f"{time} hours",[f"{time+1} hours",f"{time-1} hours",f"{dist-sp} hours"],'maths.arithmetic.arithmetic_problems',
            [f"Step 1: Time = Distance/Speed.",f"Step 2: = {dist}/{sp} = {time} hours."])

    # 39 train
    tl,tp,tv=[(240,160,20),(300,150,15),(350,250,20),(180,120,25),(400,300,35)][s]
    tt=(tl+tp)//tv
    if s%2==0:
        add(f"A train {tl} m long crosses a platform {tp} m long at {tv} m/s. Find the time taken.",
            f"{tl} मीटर लंबी रेलगाड़ी {tp} मीटर लंबे प्लेटफॉर्म को {tv} मी/से की चाल से पार करती है। समय ज्ञात कीजिए।",
            f"{tt} s",[f"{tt+2} s",f"{tt-2} s",f"{tl//tv} s"],'maths.train.train_speed_problems',
            [f"Step 1: Total distance = {tl} + {tp} = {tl+tp} m.",f"Step 2: Time = {tl+tp}/{tv} = {tt} s."])
    else:
        add(f"A train {tl} m long crosses a platform {tp} m long in {tt} seconds. Find its speed.",
            f"{tl} मीटर लंबी रेलगाड़ी {tp} मीटर लंबे प्लेटफॉर्म को {tt} सेकंड में पार करती है। उसकी चाल ज्ञात कीजिए।",
            f"{tv} m/s",[f"{tv+5} m/s",f"{tv-5} m/s",f"{(tl+tp)//tt+2} m/s"],'maths.train.train_speed_problems',
            [f"Step 1: Distance = {tl} + {tp} = {tl+tp} m.",f"Step 2: Speed = {tl+tp}/{tt} = {tv} m/s."])

    # 40 boats
    B,S,d=[(12,3,60),(15,5,80),(10,2,48),(18,3,105),(20,4,96)][s]
    dt=d//(B+S)
    if s%2==0:
        add(f"A boat's speed in still water is {B} km/h and the stream flows at {S} km/h. Find the time to go {d} km downstream.",
            f"शांत जल में नाव की चाल {B} किमी/घंटा और धारा की चाल {S} किमी/घंटा है। धारा के साथ {d} किमी जाने में कितना समय लगेगा?",
            f"{dt} hours",[f"{dt+1} hours",f"{dt-1} hours",f"{d//(B-S)} hours"],'maths.boats_and_streams.boat_stream_problems',
            [f"Step 1: Downstream speed = {B} + {S} = {B+S} km/h.",f"Step 2: Time = {d}/{B+S} = {dt} hours."])
    else:
        add(f"A boat goes {d} km downstream in {dt} hours and its speed in still water is {B} km/h. Find the speed of the stream.",
            f"एक नाव {d} किमी धारा के साथ {dt} घंटे में जाती है और शांत जल में उसकी चाल {B} किमी/घंटा है। धारा की चाल ज्ञात कीजिए।",
            f"{S} km/h",[f"{S+1} km/h",f"{S-1} km/h",f"{B-S} km/h"],'maths.boats_and_streams.boat_stream_problems',
            [f"Step 1: Downstream speed = {d}/{dt} = {B+S} km/h.",f"Step 2: Stream = {B+S} - {B} = {S} km/h."])

    # 41 time and work
    da,db=[(10,15),(12,24),(20,30),(15,30),(9,18)][s]
    tog=da*db//(da+db)
    if s%2==0:
        add(f"A can do a work in {da} days and B in {db} days. Working together, in how many days will they finish it?",
            f"A एक काम {da} दिनों में और B {db} दिनों में कर सकता है। साथ मिलकर वे उसे कितने दिनों में पूरा करेंगे?",
            f"{tog} days",[f"{tog+2} days",f"{tog-2} days",f"{da+db} days"],'maths.time_and_work.time_and_work_problems',
            [f"Step 1: One day's work = 1/{da} + 1/{db} = {da+db}/{da*db}.",f"Step 2: Time = {da*db}/{da+db} = {tog} days."])
    else:
        add(f"A and B together finish a work in {tog} days. If B alone takes {db} days, how long will A alone take?",
            f"A और B मिलकर एक काम {tog} दिनों में पूरा करते हैं। यदि B अकेला {db} दिन लेता है, तो A अकेला कितने दिन लेगा?",
            f"{da} days",[f"{da+3} days",f"{da-3} days",f"{db-tog} days"],'maths.time_and_work.time_and_work_problems',
            [f"Step 1: 1/A = 1/{tog} - 1/{db}.",f"Step 2: A alone = {da} days."])

    # 42 pipes
    pa,pb=[(10,15),(12,24),(20,30),(15,30),(9,18)][s]
    fill=pa*pb//(pa+pb)
    if s%2==0:
        add(f"Pipe A fills a tank in {pa} hours and pipe B in {pb} hours. How long will they take together?",
            f"पाइप A टंकी को {pa} घंटे में और पाइप B {pb} घंटे में भरता है। साथ में कितना समय लेंगे?",
            f"{fill} hours",[f"{fill+2} hours",f"{fill-2} hours",f"{pa+pb} hours"],'maths.pipes_and_cisterns.pipes_and_cisterns_problems',
            [f"Step 1: Part filled in 1 hour = 1/{pa} + 1/{pb} = {pa+pb}/{pa*pb}.",f"Step 2: Time = {fill} hours."])
    else:
        pf,pl=[(12,36),(8,24),(15,60),(9,18),(10,15)][s]
        net=pf*pl//(pl-pf)
        add(f"A pipe fills a tank in {pf} hours while a leak empties it in {pl} hours. If both work together, how long will the tank take to fill?",
            f"एक पाइप टंकी को {pf} घंटे में भरता है जबकि एक रिसाव उसे {pl} घंटे में खाली करता है। दोनों साथ काम करें तो टंकी भरने में कितना समय लगेगा?",
            f"{net} hours",[f"{net+2} hours",f"{net-2} hours",f"{pl-pf} hours"],'maths.pipes_and_cisterns.pipes_and_cisterns_problems',
            [f"Step 1: Net part in 1 hour = 1/{pf} - 1/{pl} = {pl-pf}/{pf*pl}.",f"Step 2: Time = {net} hours."])

    # 43 mixture
    mt,a4,b4=[(60,3,2),(80,5,3),(90,4,5),(120,7,5),(100,3,7)][s]
    milk=mt*a4//(a4+b4)
    if s%2==0:
        add(f"A mixture of {mt} litres contains milk and water in the ratio {a4} : {b4}. Find the quantity of milk.",
            f"{mt} लीटर मिश्रण में दूध और पानी {a4} : {b4} के अनुपात में हैं। दूध की मात्रा ज्ञात कीजिए।",
            f"{milk} litres",[f"{milk+5} litres",f"{milk-5} litres",f"{mt-milk+5} litres"],'maths.mixture.mixture_problems',
            [f"Step 1: Milk part = {a4}/{a4+b4}.",f"Step 2: = {mt} x {a4}/{a4+b4} = {milk} litres."])
    else:
        vol,ma,wa,newr=[(40,3,1,4),(60,2,1,3),(80,3,1,5),(50,4,1,6),(36,5,1,9)][s]
        wat=vol//(ma+wa); mil=vol-wat
        addm=wat*newr-mil
        add(f"A {vol}-litre mixture contains milk and water in the ratio {ma} : {wa}. How much milk must be added to make the ratio {newr} : 1?",
            f"{vol} लीटर मिश्रण में दूध और पानी {ma} : {wa} के अनुपात में हैं। अनुपात {newr} : 1 करने के लिए कितना दूध मिलाना होगा?",
            f"{addm} litres",[f"{addm+5} litres",f"{addm-5} litres",f"{wat} litres"],'maths.mixture.mixture_problems',
            [f"Step 1: Water = {wat} L, milk = {mil} L.",f"Step 2: Required milk = {newr} x {wat} = {newr*wat} L; add {addm} L."])

    # 44 probability
    from fractions import Fraction as F
    tc=[(7,6),(6,5),(9,4),(8,5),(5,4)][s]
    pr=F(tc[1],36)
    rb=[(4,2),(6,4),(7,3),(5,5),(8,2)][s]
    pr2=F(rb[0],rb[0]+rb[1])
    if s%2==0:
        add("Two dice are thrown together. What is the probability that the sum of the numbers is "+str(tc[0])+"?",
            f"दो पासे एक साथ फेंके जाते हैं। संख्याओं का योग {tc[0]} होने की प्रायिकता क्या है?",
            str(pr),[str(F(tc[1],35)),str(F(tc[1]-1,36)),str(F(tc[1]+1,36))],'maths.probability.probability_problems',
            [f"Step 1: Favorable outcomes = {tc[1]}, total = 36.",f"Step 2: Probability = {tc[1]}/36 = {pr}."])
    else:
        add(f"A bag contains {rb[0]} red and {rb[1]} blue balls. One ball is drawn at random. Find the probability that it is red.",
            f"एक थैले में {rb[0]} लाल और {rb[1]} नीली गेंदें हैं। एक गेंद यादृच्छया निकाली जाती है। उसके लाल होने की प्रायिकता ज्ञात कीजिए।",
            str(pr2),[str(F(rb[0],rb[0]+rb[1]+1)),str(F(rb[0]-1,rb[0]+rb[1])),str(F(rb[0]+1,rb[0]+rb[1]))],'maths.probability.probability_problems',
            [f"Step 1: Total balls = {rb[0]+rb[1]}.",f"Step 2: P(red) = {rb[0]}/{rb[0]+rb[1]} = {pr2}."])

    # 45 combinatorics
    n3=4 if s==0 else 5 if s==1 else 6 if s==2 else 3 if s==3 else 7
    c3=[(5,2),(6,2),(7,3),(8,2),(9,2)][s]
    if s%2==0:
        val3=math.factorial(n3)
        add(f"In how many ways can {n3} different people be seated in {n3} chairs in a row?",
            f"{n3} अलग-अलग व्यक्तियों को एक पंक्ति में {n3} कुर्सियों पर कितने तरीकों से बैठाया जा सकता है?",
            str(val3),[str(val3*2),str(val3//2),str(val3+n3)],'maths.combinatorics.counting_and_arrangements',
            [f"Step 1: Number of arrangements = {n3}!.",f"Step 2: = {val3}."])
    else:
        val4=math.comb(c3[0],c3[1])
        add(f"In how many ways can {c3[1]} persons be selected from {c3[0]} persons?",
            f"{c3[0]} व्यक्तियों में से {c3[1]} व्यक्तियों को कितने तरीकों से चुना जा सकता है?",
            str(val4),[str(val4+5),str(val4-5),str(c3[0]*c3[1])],'maths.combinatorics.counting_and_arrangements',
            [f"Step 1: Selection = C({c3[0]}, {c3[1]}).",f"Step 2: = {val4}."])

    return Q


import re
KEYS=set(json.load(open('revision/topic_tags.json'))['tags'])

os.makedirs(OUT,exist_ok=True)
for s in range(5):
    Q=build_set(s)
    assert len(Q)==45,(s,len(Q))
    off=(s*9)%45
    Q=Q[off:]+Q[:off]
    Q=Q[:30]
    out=[]
    for i,item in enumerate(Q,1):
        idx=(i-1+s)%4
        dist=[]
        for x in item['dist']:
            if x!=item['ans'] and x not in dist: dist.append(x)
        assert len(dist)>=3,(s,i,item['dist'])
        opts=[]; it=iter(dist)
        for j in range(4):
            opts.append(item['ans'] if j==idx else next(it))
        assert len(set(opts))==4,(s,i,opts)
        assert item['tag'] in KEYS,(s,i,item['tag'])
        steps=[re.sub(r'^Step \d+: ','',t) for t in item['steps']]+[f"Atah, sahi vikalp '{item['ans']}' hai."]
        e='\n'.join(f"Step {k}: {t}" for k,t in enumerate(steps,1))
        out.append(dict(p_id=f"rrb_ntpc_math_s{s+1}_{i:02d}",qe=item['qe'],qh=item['qh'],oe=opts,oh=opts,a=idx,e=e,topic_tag=item['tag']))
    p=f"{OUT}/set{s+1}.json"
    json.dump(out,open(p,'w'),ensure_ascii=False,indent=2); open(p,'a').write('\n')
    print(p,len(out))
