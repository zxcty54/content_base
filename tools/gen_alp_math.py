import json, os, re
from fractions import Fraction

OUT='sectional_mock/rrb/alp/mathematics'

def fnum(v):
    if isinstance(v,float):
        if abs(v-round(v))<1e-9: return str(int(round(v)))
        s=f"{v:.2f}".rstrip('0').rstrip('.')
        return s
    return str(v)

def money(v): return "Rs. {:,}".format(int(round(v)))

def dnum(ans, offs, fmt=fnum):
    out=[]
    for o in offs:
        v=ans+o
        if v>0 and v!=ans:
            s=fmt(v)
            if s!=fmt(ans) and s not in out: out.append(s)
    k=2
    while len(out)<3:
        s=fmt(ans+k)
        if s!=fmt(ans) and s not in out: out.append(s)
        k+=1
    return out[:3]

def build_set(s):
    Q=[]
    def add(qe,qh,ans,dist,tag,steps):
        Q.append(dict(qe=qe,qh=qh,ans=ans,dist=list(dist),tag=tag,steps=steps))

    # 1. SI -> amount
    P,r,t=[(48000,12,3),(72000,10,2),(64000,15,2),(84000,9,3),(56000,12,4)][s]
    si=P*r*t//100; amt=P+si
    if s%2==0:
        add(f"A person invested Rs. {P:,} at the rate of {r}% per annum simple interest for {t} years. What amount will he receive after {t} years?",
            f"एक व्यक्ति ने Rs. {P:,} {r}% वार्षिक साधारण ब्याज पर {t} वर्ष के लिए निवेश किए। {t} वर्ष बाद उसे कुल कितनी राशि मिलेगी?",
            money(amt),dnum(amt,[-2000,2000,-4000],money),'maths.simple_interest.simple_interest_problems',
            [f"Step 1: SI = {P:,} x {r} x {t} / 100 = Rs. {si:,}.",
             f"Step 2: Amount = {P:,} + {si:,} = Rs. {amt:,}."])
    else:
        add(f"A person invested Rs. {P:,} at the rate of {r}% per annum simple interest for {t} years. What is the simple interest earned?",
            f"एक व्यक्ति ने Rs. {P:,} {r}% वार्षिक साधारण ब्याज पर {t} वर्ष के लिए निवेश किए। अर्जित साधारण ब्याज क्या है?",
            money(si),dnum(si,[-1000,1000,-2000],money),'maths.simple_interest.simple_interest_problems',
            [f"Step 1: SI = P x R x T/100.",
             f"Step 2: {P:,} x {r} x {t}/100 = Rs. {si:,}."])

    # 2. CI compounded half-yearly
    P,r=[(20000,12),(40000,10),(25000,8),(50000,20),(30000,16)][s]
    A=int(P*(1+r/200)**2); si=P*r//100+P
    if s%2==0:
        add(f"A sum of Rs. {P:,} is invested at {r}% per annum compound interest, compounded half-yearly, for 1 year. What amount will be received at the end of the year?",
            f"Rs. {P:,} की राशि {r}% वार्षिक चक्रवृद्धि ब्याज पर, जो अर्धवार्षिक रूप से संयोजित होता है, 1 वर्ष के लिए निवेश की जाती है। वर्ष के अंत में कितनी राशि प्राप्त होगी?",
            money(A),[money(A-472),money(si),money(A+528)],'maths.compound_interest.compound_interest_problems',
            [f"Step 1: Half-yearly rate = {r}/2 = {fnum(r/2)}%, periods = 2.",
             f"Step 2: A = {P:,} x (1 + {fnum(r/200)})^2 = Rs. {A:,}."])
    else:
        ci=A-P
        add(f"Find the compound interest on Rs. {P:,} at {r}% per annum for 1 year, when the interest is compounded half-yearly.",
            f"Rs. {P:,} पर {r}% वार्षिक दर से 1 वर्ष का चक्रवृद्धि ब्याज ज्ञात कीजिए, जब ब्याज अर्धवार्षिक रूप से संयोजित होता है।",
            money(ci),dnum(ci,[-200,200,-400],money),'maths.compound_interest.compound_interest_problems',
            [f"Step 1: A = {P:,} x (1 + {fnum(r/200)})^2 = Rs. {A:,}.",
             f"Step 2: CI = {A:,} - {P:,} = Rs. {ci:,}."])

    # 3. CI - SI for 2 years
    P,r=[(10000,10),(15000,8),(25000,12),(20000,15),(12500,16)][s]
    diff=P*r*r//10000
    ci2=P*(100+r)*(100+r)//10000-P
    if s%2==0:
        add(f"Find the difference between the compound interest and the simple interest on Rs. {P:,} for 2 years at {r}% per annum.",
            f"Rs. {P:,} पर {r}% वार्षिक दर से 2 वर्ष के चक्रवृद्धि ब्याज और साधारण ब्याज का अंतर ज्ञात कीजिए।",
            money(diff),dnum(diff,[diff//2+40,diff*2,diff+80],money),'maths.compound_interest.compound_interest_problems',
            [f"Step 1: 2 varsh ka antar = P x (r/100)^2.",
             f"Step 2: {P:,} x ({r}/100)^2 = Rs. {diff:,}."])
    else:
        assert P*(100+r)*(100+r)%10000==0
        add(f"Find the compound interest on Rs. {P:,} for 2 years at {r}% per annum, compounded annually.",
            f"Rs. {P:,} पर {r}% वार्षिक दर से 2 वर्ष का चक्रवृद्धि ब्याज ज्ञात कीजिए, जो वार्षिक रूप से संयोजित होता है।",
            money(ci2),dnum(ci2,[200,-200,400],money),'maths.compound_interest.compound_interest_problems',
            [f"Step 1: A = {P:,} x (1 + {r}/100)^2.",
             f"Step 2: CI = A - P = Rs. {ci2:,}."])

    # 4. MP -> discount -> profit -> CP
    MP,d,p=[(5000,20,25),(4000,25,20),(7200,10,20),(6000,15,25),(8000,20,28)][s]
    CP=int(MP*(100-d)/100*100/(100+p))
    spv=MP*(100-d)//100
    if s%2==0:
        add(f"The marked price of an article is Rs. {MP:,}. After allowing a discount of {d}%, a shopkeeper earns a profit of {p}%. What is the cost price of the article?",
            f"एक वस्तु का अंकित मूल्य Rs. {MP:,} है। {d}% छूट देने के बाद दुकानदार {p}% लाभ कमाता है। वस्तु का क्रय मूल्य क्या है?",
            money(CP),dnum(CP,[200,-200,400],money),'maths.profit_and_loss.profit_loss_problems',
            [f"Step 1: SP = {MP:,} x {100-d}/100 = Rs. {MP*(100-d)//100:,}.",
             f"Step 2: CP = SP x 100/{100+p} = Rs. {CP:,}."])
    else:
        add(f"The marked price of an article is Rs. {MP:,}. A discount of {d}% is allowed on it. What is the selling price?",
            f"एक वस्तु का अंकित मूल्य Rs. {MP:,} है। उस पर {d}% की छूट दी जाती है। विक्रय मूल्य क्या है?",
            money(spv),dnum(spv,[-200,200,-400],money),'maths.discount.discount_problems',
            [f"Step 1: SP = MP x (100 - d)/100.",
             f"Step 2: {MP:,} x {100-d}/100 = Rs. {spv:,}."])

    # 5. partnership with months
    Ia,ma,Ib,mb,T=[(8,12,10,9,9300),(9,12,6,15,9900),(7,12,5,16,8200),(10,12,12,8,10800),(11,12,6,22,8800)][s]
    pa=Ia*ma; pb=Ib*mb
    ash=T*pa//(pa+pb)
    if s%2==0:
        add(f"A and B started a business. A invested Rs. {Ia*1000:,} for {ma} months and B invested Rs. {Ib*1000:,} for {mb} months. If the total profit is Rs. {T:,}, what is A's share?",
            f"A और B ने व्यापार शुरू किया। A ने Rs. {Ia*1000:,} {ma} महीने के लिए और B ने Rs. {Ib*1000:,} {mb} महीने के लिए निवेश किए। कुल लाभ Rs. {T:,} है, तो A का हिस्सा क्या है?",
            money(ash),dnum(ash,[300,-300,600],money),'maths.partnership.partnership_problems',
            [f"Step 1: Capital ratio = {Ia}x{ma} : {Ib}x{mb} = {pa} : {pb}.",
             f"Step 2: A ka hissa = {T:,} x {pa}/{pa+pb} = Rs. {ash:,}."])
    else:
        bsh=T-ash
        add(f"A and B started a business. A invested Rs. {Ia*1000:,} for {ma} months and B invested Rs. {Ib*1000:,} for {mb} months. If the total profit is Rs. {T:,}, what is B's share?",
            f"A और B ने व्यापार शुरू किया। A ने Rs. {Ia*1000:,} {ma} महीने के लिए और B ने Rs. {Ib*1000:,} {mb} महीने के लिए निवेश किए। कुल लाभ Rs. {T:,} है, तो B का हिस्सा क्या है?",
            money(bsh),dnum(bsh,[300,-300,600],money),'maths.partnership.partnership_problems',
            [f"Step 1: Capital ratio = {pa} : {pb}.",
             f"Step 2: B ka hissa = {T:,} x {pb}/{pa+pb} = Rs. {bsh:,}."])

    # 6. ages: sum + ratio k years ago
    S,k,m,n1,n2=[(76,4,3,'Ravi','Sunil'),(61,5,2,'Amit','Varun'),(68,4,4,'Deepak','Manish'),(70,5,3,'Rahul','Nitin'),(80,4,5,'Suresh','Anil')][s]
    y=(S-k+m*k)//(m+1); e=S-y
    if s%2==0:
        add(f"The sum of the present ages of {n1} and {n2} is {S} years. {k} years ago, {n1} was {m} times as old as {n2}. What is the present age of {n1}?",
            f"{n1} और {n2} की वर्तमान आयु का योग {S} वर्ष है। {k} वर्ष पहले {n1} की आयु {n2} की {m} गुनी थी। {n1} की वर्तमान आयु क्या है?",
            f"{e} years",dnum(e,[-3,3,-6],lambda v:f"{v} years"),'maths.age.age_problems',
            [f"Step 1: {k} varsh pahle dono ki kul aayu = {S} - 2x{k} = {S-2*k}.",
             f"Step 2: {n2} ki tab ki aayu = {S-2*k}/{m+1} = {y-k}; ab {n2} = {y}, {n1} = {e}."])
    else:
        add(f"The sum of the present ages of {n1} and {n2} is {S} years. {k} years ago, {n1} was {m} times as old as {n2}. What is the present age of {n2}?",
            f"{n1} और {n2} की वर्तमान आयु का योग {S} वर्ष है। {k} वर्ष पहले {n1} की आयु {n2} की {m} गुनी थी। {n2} की वर्तमान आयु क्या है?",
            f"{y} years",dnum(y,[-3,3,-6],lambda v:f"{v} years"),'maths.age.age_problems',
            [f"Step 1: {k} varsh pahle kul aayu = {S-2*k}; anupat {m}:1.",
             f"Step 2: {n2} ki tab ki aayu = {S-2*k}/{m+1} = {y-k}; ab {n2} = {y}."])

    # 7. father multiple + daughter
    m,d,S=[(3,5,75),(4,6,72),(2,4,64),(3,2,58),(5,3,95)][s]
    son=(S+d)//(m+2); dad=m*son; dau=son-d
    if s%2==0:
        add(f"A father is {m} times as old as his son. His daughter is {d} years younger than his son. If the sum of their three ages is {S} years, what is the father's age?",
            f"एक पिता अपने बेटे की {m} गुना आयु का है। उसकी बेटी बेटे से {d} वर्ष छोटी है। तीनों की आयु का योग {S} वर्ष है। पिता की आयु क्या है?",
            f"{dad} years",dnum(dad,[-4,4,-8],lambda v:f"{v} years"),'maths.age.age_problems',
            [f"Step 1: Son = x, father = {m}x, daughter = x - {d}.",
             f"Step 2: {m+2}x - {d} = {S} => x = {son}; father = {dad} years."])
    else:
        add(f"A father is {m} times as old as his son. His daughter is {d} years younger than his son. If the sum of their three ages is {S} years, what is the son's age?",
            f"एक पिता अपने बेटे की {m} गुना आयु का है। उसकी बेटी बेटे से {d} वर्ष छोटी है। तीनों की आयु का योग {S} वर्ष है। बेटे की आयु क्या है?",
            f"{son} years",dnum(son,[-2,2,-4],lambda v:f"{v} years"),'maths.age.age_problems',
            [f"Step 1: Son = x, father = {m}x, daughter = x - {d}.",
             f"Step 2: {m+2}x = {S+d} => x = {son} years."])

    # 8. ratio with constant added
    a,b,k,c,d=[(3,4,10,4,5),(2,3,12,5,7),(4,5,6,6,7),(7,9,8,9,11),(3,5,6,5,8)][s]
    x=Fraction(k*(c-d),a*d-b*c); assert x.denominator==1,(s,x); x=int(x)
    small=min(a,b)*x; large=max(a,b)*x
    if s%2==0:
        add(f"Two numbers are in the ratio {a} : {b}. When {k} is added to each number, the ratio becomes {c} : {d}. What is the smaller number?",
            f"दो संख्याएँ {a} : {b} के अनुपात में हैं। दोनों में {k} जोड़ने पर अनुपात {c} : {d} हो जाता है। छोटी संख्या क्या है?",
            str(small),dnum(small,[x,x*2,-x]),'maths.ratio.ratio_and_proportion_problems',
            [f"Step 1: Numbers {a}x aur {b}x; ({a}x+{k})/({b}x+{k}) = {c}/{d}.",
             f"Step 2: x = {x}; chhoti sankhya = {min(a,b)} x {x} = {small}."])
    else:
        add(f"Two numbers are in the ratio {a} : {b}. When {k} is added to each number, the ratio becomes {c} : {d}. What is the larger number?",
            f"दो संख्याएँ {a} : {b} के अनुपात में हैं। दोनों में {k} जोड़ने पर अनुपात {c} : {d} हो जाता है। बड़ी संख्या क्या है?",
            str(large),dnum(large,[x,x*2,-x]),'maths.ratio.ratio_and_proportion_problems',
            [f"Step 1: Numbers {a}x aur {b}x; anupat {c}:{d} se x = {x}.",
             f"Step 2: Badi sankhya = {max(a,b)} x {x} = {large}."])

    # 9. alligation: add pure component
    V,p,q,ctx=[(8,25,75,'radiator'),(12,40,70,'laboratory'),(10,20,60,'paint'),(6,50,80,'coolant'),(9,40,70,'sprayer')][s]
    need=Fraction(V*(q-p),100-q); assert need.denominator==1; need=int(need)
    if s%2==1:
        add(f"A {ctx} needs a mixture containing {q}% of a concentrate. A worker has {V} litres of a mixture that contains {p}% concentrate. He adds the required amount of pure concentrate. What is the total quantity of the final mixture?",
            f"एक {ctx} में {q}% कंसंट्रेट वाला मिश्रण चाहिए। कारीगर के पास {V} लीटर मिश्रण है जिसमें {p}% कंसंट्रेट है। वह आवश्यक मात्रा में शुद्ध कंसंट्रेट मिलाता है। अंतिम मिश्रण की कुल मात्रा क्या है?",
            f"{V+need} litres",dnum(V+need,[2,-2,4],lambda v:f"{v} litres"),'maths.alligation.alligation_problems',
            [f"Step 1: Shuddh concentrate = {V}({q}-{p})/(100-{q}) = {need} L.",
             f"Step 2: Kul mishran = {V} + {need} = {V+need} L."])
    else:
        add(f"A {ctx} needs a mixture containing {q}% of a concentrate. A worker has {V} litres of a mixture that contains {p}% concentrate. How many litres of pure concentrate must be added to it?",
            f"एक {ctx} में {q}% कंसंट्रेट वाला मिश्रण चाहिए। कारीगर के पास {V} लीटर मिश्रण है जिसमें {p}% कंसंट्रेट है। इसमें कितने लीटर शुद्ध कंसंट्रेट मिलाना चाहिए?",
            f"{need} litres",dnum(need,[2,-2,4],lambda v:f"{v} litres"),'maths.alligation.alligation_problems',
            [f"Step 1: Concentrate pehle = {V} x {p}/100 = {fnum(V*p/100)} L; target {q}%.",
             f"Step 2: {V}({q}-{p})/(100-{q}) = {need} L shuddh concentrate."])

    # 10. pipes fill / empty
    a,b=[(7,56),(6,12),(12,20),(9,12),(10,14)][s]
    tq=Fraction(a*b,b-a); assert tq.denominator==1; tq=int(tq)
    if s%2==0:
        add(f"One pipe can fill a tank in {a} hours and another pipe can empty the full tank in {b} hours. If both pipes are opened together when the tank is empty, in how many hours will the tank be filled?",
            f"एक पाइप टंकी को {a} घंटे में भर सकता है और दूसरा पाइप भरी टंकी को {b} घंटे में खाली कर सकता है। खाली टंकी में दोनों पाइप एक साथ खोलने पर टंकी कितने घंटे में भरेगी?",
            f"{tq} hours",dnum(tq,[2,-2,4],lambda v:f"{v} hours"),'maths.pipes_and_cisterns.pipes_and_cisterns_problems',
            [f"Step 1: 1 ghante ka kaam = 1/{a} - 1/{b} = {fnum(Fraction(1,a)-Fraction(1,b))}.",
             f"Step 2: Samay = {a}x{b}/({b}-{a}) = {tq} ghante."])
    else:
        fr=Fraction(1,a)-Fraction(1,b)
        add(f"One pipe can fill a tank in {a} hours and another pipe can empty the full tank in {b} hours. Both pipes are opened together in an empty tank. What part of the tank will be filled in 1 hour?",
            f"एक पाइप टंकी को {a} घंटे में भर सकता है और दूसरा पाइप भरी टंकी को {b} घंटे में खाली कर सकता है। खाली टंकी में दोनों पाइप एक साथ खोले जाते हैं। 1 घंटे में टंकी का कितना भाग भरेगा?",
            f"{fr.numerator}/{fr.denominator}",[f"{fr.denominator}/{fr.numerator}",f"1/{a+b}",f"1/{b-a}"],'maths.pipes_and_cisterns.pipes_and_cisterns_problems',
            [f"Step 1: 1 ghante ka net kaam = 1/{a} - 1/{b}.",
             f"Step 2: = {fr.numerator}/{fr.denominator}."])

    # 11. work left after A leaves
    a,b,x=[(12,18,4),(10,15,4),(16,24,6),(20,30,8),(15,20,6)][s]
    done=x*(Fraction(1,a)+Fraction(1,b)); rem=1-done
    y=Fraction(b)*rem; assert y.denominator==1; y=int(y)
    if s%2==0:
        add(f"A can complete a work in {a} days and B can complete it in {b} days. They work together for {x} days, after which A leaves. In how many more days will B complete the remaining work?",
            f"A एक काम {a} दिन में और B {b} दिन में पूरा कर सकता है। दोनों {x} दिन साथ काम करते हैं, फिर A चला जाता है। शेष काम B कितने दिन में पूरा करेगा?",
            f"{y} days",dnum(y,[2,-2,3],lambda v:f"{v} days"),'maths.time_and_work.time_and_work_problems',
            [f"Step 1: {x} din ka kaam = {x} x (1/{a} + 1/{b}) = {fnum(done)}.",
             f"Step 2: Shesh {fnum(rem)} kaam B {y} din me karega."])
    else:
        add(f"A can complete a work in {a} days and B can complete it in {b} days. They work together for {x} days, after which A leaves. What fraction of the work is still left?",
            f"A एक काम {a} दिन में और B {b} दिन में पूरा कर सकता है। दोनों {x} दिन साथ काम करते हैं, फिर A चला जाता है। अभी काम का कितना भाग शेष है?",
            f"{rem.numerator}/{rem.denominator}",[f"{rem.denominator}/{rem.numerator}",f"{done.numerator}/{done.denominator}","1/2"],'maths.time_and_work.time_and_work_problems',
            [f"Step 1: {x} din ka kaam = {fnum(done)}.",
             f"Step 2: Shesh kaam = 1 - {fnum(done)} = {rem.numerator}/{rem.denominator}."])

    # 12. train over platform
    L,v,P=[(275,108,325),(240,90,360),(180,72,220),(350,126,490),(200,108,340)][s]
    sp=v*5//18; t=(L+P)//sp
    if s%2==0:
        add(f"A train {L} m long is running at {v} km/h. How much time will it take to cross a platform {P} m long?",
            f"{L} मीटर लंबी एक ट्रेन {v} किमी/घंटा की चाल से चल रही है। {P} मीटर लंबे प्लेटफॉर्म को पार करने में कितना समय लगेगा?",
            f"{t} seconds",dnum(t,[2,-2,4],lambda v:f"{v} seconds"),'maths.train.train_speed_problems',
            [f"Step 1: Speed = {v} x 5/18 = {sp} m/s; total distance = {L+P} m.",
             f"Step 2: Time = {L+P}/{sp} = {t} seconds."])
    else:
        dm=sp*60
        add(f"A train is running at a speed of {v} km/h. How much distance will it cover in 1 minute?",
            f"एक ट्रेन {v} किमी/घंटा की चाल से चल रही है। वह 1 मिनट में कितनी दूरी तय करेगी?",
            f"{dm} m",dnum(dm,[20,-20,40],lambda v:f"{v} m"),'maths.train.train_speed_problems',
            [f"Step 1: {v} km/h = {v} x 5/18 = {sp} m/s.",
             f"Step 2: 1 minute = 60 s; doori = {sp} x 60 = {dm} m."])

    # 13. average speed, equal time
    v1,v2=[(37,58),(40,60),(45,65),(30,50),(52,68)][s]
    av=(v1+v2)/2
    if s%2==0:
        add(f"A person travels for some time at {v1} km/h and for an equal time at {v2} km/h. What is his average speed for the whole journey?",
            f"एक व्यक्ति कुछ समय {v1} किमी/घंटा और उतने ही समय {v2} किमी/घंटा की चाल से यात्रा करता है। पूरी यात्रा की औसत चाल क्या है?",
            f"{fnum(av)} km/h",dnum(av,[5,-5,10],lambda v:f"{fnum(v)} km/h"),'maths.average.average_problems',
            [f"Step 1: Barabar samay ho to average = (v1 + v2)/2.",
             f"Step 2: ({v1} + {v2})/2 = {fnum(av)} km/h."])
    else:
        ah=2*v1*v2/(v1+v2)
        add(f"A person covers two equal distances at the speeds of {v1} km/h and {v2} km/h respectively. What is his average speed for the whole journey?",
            f"एक व्यक्ति दो समान दूरियाँ क्रमशः {v1} किमी/घंटा और {v2} किमी/घंटा की चाल से तय करता है। पूरी यात्रा की औसत चाल क्या है?",
            f"{fnum(round(ah,2))} km/h",[fnum(round(ah+5,2))+' km/h',fnum(round(ah-5,2))+' km/h',fnum(round((v1+v2)/2,2))+' km/h'],'maths.average.average_problems',
            [f"Step 1: Barabar doori ho to average = 2uv/(u+v).",
             f"Step 2: 2 x {v1} x {v2}/({v1}+{v2}) = {fnum(round(ah,2))} km/h."])

    # 14. boats
    D,u,dn=[(48,4,3),(60,5,3),(72,6,4),(40,5,4),(80,5,4)][s]
    up=D//u; down=D//dn
    boat=(up+down)//2
    if s%2==0:
        add(f"A boat covers {D} km upstream in {u} hours and returns the same distance downstream in {dn} hours. What is the speed of the boat in still water?",
            f"एक नाव {D} किमी धारा के विपरीत {u} घंटे में जाती है और वही दूरी धारा के साथ {dn} घंटे में लौटती है। शांत जल में नाव की चाल क्या है?",
            f"{boat} km/h",dnum(boat,[2,-2,4],lambda v:f"{v} km/h"),'maths.boats_and_streams.boat_stream_problems',
            [f"Step 1: Upstream = {D}/{u} = {up} km/h, downstream = {D}/{dn} = {down} km/h.",
             f"Step 2: Boat = ({up} + {down})/2 = {boat} km/h."])
    else:
        st=(down-up)//2
        add(f"A boat covers {D} km upstream in {u} hours and returns the same distance downstream in {dn} hours. What is the speed of the stream?",
            f"एक नाव {D} किमी धारा के विपरीत {u} घंटे में जाती है और वही दूरी धारा के साथ {dn} घंटे में लौटती है। धारा की चाल क्या है?",
            f"{st} km/h",dnum(st,[1,-1,2],lambda v:f"{v} km/h"),'maths.boats_and_streams.boat_stream_problems',
            [f"Step 1: Upstream = {up}, downstream = {down} km/h.",
             f"Step 2: Stream = ({down} - {up})/2 = {st} km/h."])

    # 15. voting percentage
    p,m,N=[(60,240,300),(55,180,250),(65,300,400),(58,128,150),(62,192,220)][s]
    V=100*m//(2*p-100); T=V+N; win=p*V//100
    if s%2==0:
        add(f"Out of {T} students, {N} did not vote. The winner got {p}% of the valid votes and won by {m} votes. How many votes did the winner get?",
            f"{T} विद्यार्थियों में से {N} ने मतदान नहीं किया। विजेता को वैध मतों के {p}% मत मिले और वह {m} मतों से जीता। विजेता को कितने मत मिले?",
            str(win),dnum(win,[30,-30,60]),'maths.percentage.percentage_problems',
            [f"Step 1: Valid votes V: {p}% - {100-p}% = {2*p-100}% = {m} => V = {V}.",
             f"Step 2: Winner = {p}% of {V} = {win}."])
    else:
        add(f"Out of {T} students, {N} did not vote. The winner got {p}% of the valid votes and won by {m} votes. How many valid votes were polled?",
            f"{T} विद्यार्थियों में से {N} ने मतदान नहीं किया। विजेता को वैध मतों के {p}% मत मिले और वह {m} मतों से जीता। कुल वैध मत कितने पड़े?",
            str(V),dnum(V,[50,-50,100]),'maths.percentage.percentage_problems',
            [f"Step 1: Antar = {p}% - {100-p}% = {2*p-100}% = {m}.",
             f"Step 2: Valid votes = {m} x 100/{2*p-100} = {V}."])

    # 16. multiple items profit
    n,C,k,S=[(6,60000,2,24000),(10,80000,3,30000),(8,120000,5,86250),(5,50000,2,26000),(7,75000,3,36000)][s]
    tot=S*n//k; pr=(tot-C)*100//C
    if s%2==0:
        add(f"A shopkeeper bought {n} identical items for Rs. {C:,}. He sold {k} of them for Rs. {S:,} and the remaining at the same rate per item. What is his profit percentage?",
            f"एक दुकानदार ने {n} समान वस्तुएँ Rs. {C:,} में खरीदीं। उसने उनमें से {k} वस्तुएँ Rs. {S:,} में बेचीं और शेष भी उसी प्रति-वस्तु दर पर बेचीं। उसका लाभ प्रतिशत क्या है?",
            f"{pr}%",dnum(pr,[5,-5,10],lambda v:f"{v}%"),'maths.profit_and_loss.profit_loss_problems',
            [f"Step 1: Total SP = {S:,} x {n}/{k} = Rs. {tot:,}.",
             f"Step 2: Profit% = ({tot:,} - {C:,})/{C:,} x 100 = {pr}%."])
    else:
        add(f"A shopkeeper bought {n} identical items for Rs. {C:,}. He sold {k} of them for Rs. {S:,} and the remaining at the same rate per item. What is the total selling price?",
            f"एक दुकानदार ने {n} समान वस्तुएँ Rs. {C:,} में खरीदीं। उसने उनमें से {k} वस्तुएँ Rs. {S:,} में बेचीं और शेष भी उसी प्रति-वस्तु दर पर बेचीं। कुल विक्रय मूल्य क्या है?",
            money(tot),dnum(tot,[1000,-1000,2000],money),'maths.profit_and_loss.profit_loss_problems',
            [f"Step 1: Ek vastu ka SP = {S:,}/{k}.",
             f"Step 2: Kul SP = {S:,} x {n}/{k} = Rs. {tot:,}."])

    # 17. successive discounts
    d1,d2=[(10,20),(20,25),(30,20),(40,10),(12,20)][s]
    eq=d1+d2-d1*d2/100
    if s%2==0:
        add(f"Two successive discounts of {d1}% and {d2}% are given on an article. What single discount is equivalent to these two discounts?",
            f"किसी वस्तु पर {d1}% और {d2}% की दो क्रमिक छूटें दी जाती हैं। इन दोनों के समतुल्य एकल छूट क्या है?",
            f"{fnum(eq)}%",dnum(eq,[2,-2,4],lambda v:f"{fnum(v)}%"),'maths.discount.discount_problems',
            [f"Step 1: Equivalent discount = {d1} + {d2} - {d1}x{d2}/100.",
             f"Step 2: = {fnum(eq)}%."])
    else:
        spv=1000*(100-d1)*(100-d2)//10000
        add(f"The marked price of an article is Rs. 1,000. Two successive discounts of {d1}% and {d2}% are given on it. What is the selling price?",
            f"एक वस्तु का अंकित मूल्य Rs. 1,000 है। उस पर {d1}% और {d2}% की दो क्रमिक छूटें दी जाती हैं। विक्रय मूल्य क्या है?",
            money(spv),dnum(spv,[50,-50,100],money),'maths.discount.discount_problems',
            [f"Step 1: Pehli chhoot ke baad = {1000*(100-d1)//100:,}.",
             f"Step 2: Doosri chhoot ke baad = Rs. {spv:,}."])

    # 18. cone CSA
    l,h=[(35,21),(35,28),(70,56),(70,42),(91,35)][s]
    r=int((l*l-h*h)**0.5); csa=22*r*l//7
    if s%2==0:
        add(f"The slant height of a right circular cone is {l} cm and its height is {h} cm. Find its curved surface area (in cm2).",
            f"एक लंब वृत्तीय शंकु की तिर्यक ऊँचाई {l} सेमी और ऊँचाई {h} सेमी है। उसका वक्र पृष्ठीय क्षेत्रफल (cm2 में) ज्ञात कीजिए।",
            f"{csa} cm2",dnum(csa,[154,-154,308],lambda v:f"{v} cm2"),'maths.mensuration_3d.solid_mensuration_problems',
            [f"Step 1: r = sqrt({l}^2 - {h}^2) = {r} cm.",
             f"Step 2: CSA = 22/7 x {r} x {l} = {csa} cm2."])
    else:
        vol=22*r*r*h//21
        assert 22*r*r*h%21==0
        add(f"The slant height of a right circular cone is {l} cm and its height is {h} cm. Find its volume (in cm3).",
            f"एक लंब वृत्तीय शंकु की तिर्यक ऊँचाई {l} सेमी और ऊँचाई {h} सेमी है। उसका आयतन (cm3 में) ज्ञात कीजिए।",
            f"{vol} cm3",dnum(vol,[308,-308,616],lambda v:f"{v} cm3"),'maths.mensuration_3d.solid_mensuration_problems',
            [f"Step 1: r = sqrt({l}^2 - {h}^2) = {r} cm.",
             f"Step 2: Volume = 1/3 x 22/7 x {r}^2 x {h} = {vol} cm3."])

    # 19. cylinder curved surface painting cost
    r,h,rate=[(0.7,5,75),(1.4,10,40),(2.1,5,55),(0.35,20,90),(1.75,8,65)][s]
    area=round(2*22/7*r*h); cost=area*rate
    if s%2==0:
        add(f"A cylindrical pillar has radius {fnum(r)} m and height {h} m. Find the cost of painting its curved surface at Rs. {rate} per m2.",
            f"एक बेलनाकार खंभे की त्रिज्या {fnum(r)} मीटर और ऊँचाई {h} मीटर है। उसके वक्र पृष्ठ को Rs. {rate} प्रति m2 की दर से रंगने का खर्च ज्ञात कीजिए।",
            money(cost),dnum(cost,[rate*10,-rate*10,rate*20],money),'maths.mensuration_3d.solid_mensuration_problems',
            [f"Step 1: CSA = 2 x 22/7 x {fnum(r)} x {h} = {area} m2.",
             f"Step 2: Cost = {area} x {rate} = Rs. {cost:,}."])
    else:
        add(f"A cylindrical pillar has radius {fnum(r)} m and height {h} m. What is the area of its curved surface (in m2)?",
            f"एक बेलनाकार खंभे की त्रिज्या {fnum(r)} मीटर और ऊँचाई {h} मीटर है। उसका वक्र पृष्ठीय क्षेत्रफल (m2 में) क्या है?",
            f"{area} m2",dnum(area,[10,-10,20],lambda v:f"{v} m2"),'maths.mensuration_3d.solid_mensuration_problems',
            [f"Step 1: CSA = 2 x 22/7 x r x h.",
             f"Step 2: 2 x 22/7 x {fnum(r)} x {h} = {area} m2."])

    # 20. cone volume
    r,h=[(7,12),(14,15),(21,10),(7,24),(14,9)][s]
    vol=22*r*r*h//(7*3)
    if s%2==0:
        add(f"Find the volume (in cm3) of a right circular cone whose radius is {r} cm and height is {h} cm.",
            f"एक लंब वृत्तीय शंकु का आयतन (cm3 में) ज्ञात कीजिए जिसकी त्रिज्या {r} सेमी और ऊँचाई {h} सेमी है।",
            f"{vol} cm3",dnum(vol,[154,-154,308],lambda v:f"{v} cm3"),'maths.mensuration_3d.solid_mensuration_problems',
            [f"Step 1: Volume = 1/3 x 22/7 x r^2 x h.",
             f"Step 2: 1/3 x 22/7 x {r}^2 x {h} = {vol} cm3."])
    else:
        cvol=22*r*r*h//7
        add(f"Find the volume (in cm3) of a cylinder whose radius is {r} cm and height is {h} cm. (Take pi = 22/7)",
            f"एक बेलन का आयतन (cm3 में) ज्ञात कीजिए जिसकी त्रिज्या {r} सेमी और ऊँचाई {h} सेमी है। (pi = 22/7 लें)",
            f"{cvol} cm3",dnum(cvol,[154,-154,308],lambda v:f"{v} cm3"),'maths.mensuration_3d.solid_mensuration_problems',
            [f"Step 1: Volume = 22/7 x r^2 x h.",
             f"Step 2: 22/7 x {r}^2 x {h} = {cvol} cm3."])

    # 21. chord of circle
    R,d=[(17,8),(25,7),(13,5),(10,6),(41,9)][s]
    half=int((R*R-d*d)**0.5); ch=2*half
    if s%2==0:
        add(f"In a circle of radius {R} cm, a chord is at a distance of {d} cm from the centre. What is the length of the chord?",
            f"{R} सेमी त्रिज्या वाले वृत्त में एक जीवा केंद्र से {d} सेमी की दूरी पर है। जीवा की लंबाई क्या है?",
            f"{ch} cm",dnum(ch,[2,-2,4],lambda v:f"{v} cm"),'maths.mensuration_2d.plane_mensuration_problems',
            [f"Step 1: Half chord = sqrt({R}^2 - {d}^2) = {half} cm.",
             f"Step 2: Chord = 2 x {half} = {ch} cm."])
    else:
        add(f"In a circle of radius {R} cm, a chord of length {ch} cm is drawn. What is the distance of the chord from the centre?",
            f"{R} सेमी त्रिज्या वाले वृत्त में {ch} सेमी लंबी एक जीवा खींची गई है। जीवा की केंद्र से दूरी क्या है?",
            f"{d} cm",dnum(d,[1,-1,2],lambda v:f"{v} cm"),'maths.mensuration_2d.plane_mensuration_problems',
            [f"Step 1: Aadha chord = {ch}/2 = {half} cm.",
             f"Step 2: Doori = sqrt({R}^2 - {half}^2) = {d} cm."])

    # 22. rhombus perimeter
    d1,d2=[(7,24),(16,30),(10,24),(18,24),(14,48)][s]
    side=((d1*d1+d2*d2)**0.5)/2; per=int(4*side)
    if s%2==0:
        add(f"The diagonals of a rhombus are {d1} cm and {d2} cm. Find the perimeter of the rhombus.",
            f"एक समचतुर्भुज के विकर्ण {d1} सेमी और {d2} सेमी हैं। समचतुर्भुज का परिमाप ज्ञात कीजिए।",
            f"{per} cm",dnum(per,[4,-4,8],lambda v:f"{v} cm"),'maths.mensuration_2d.plane_mensuration_problems',
            [f"Step 1: Side = sqrt(({fnum(d1/2)})^2 + ({fnum(d2/2)})^2) = {fnum(side)} cm.",
             f"Step 2: Perimeter = 4 x {fnum(side)} = {per} cm."])
    else:
        ar=d1*d2//2
        add(f"The diagonals of a rhombus are {d1} cm and {d2} cm. Find its area.",
            f"एक समचतुर्भुज के विकर्ण {d1} सेमी और {d2} सेमी हैं। उसका क्षेत्रफल ज्ञात कीजिए।",
            f"{ar} cm2",dnum(ar,[20,-20,40],lambda v:f"{v} cm2"),'maths.mensuration_2d.plane_mensuration_problems',
            [f"Step 1: Area = 1/2 x d1 x d2.",
             f"Step 2: 1/2 x {d1} x {d2} = {ar} cm2."])

    # 23. polygon = parallelogram + trapezium
    b,hp,p,q,ht=[(12,8,10,14,6),(15,6,8,12,5),(20,7,9,13,4),(10,9,6,14,8),(18,5,12,16,6)][s]
    area=b*hp+(p+q)*ht//2
    if s%2==0:
        add(f"A polygon is made by joining a parallelogram and a trapezium. The parallelogram has base {b} cm and height {hp} cm. The trapezium has parallel sides {p} cm and {q} cm and height {ht} cm. Find the area of the polygon.",
            f"एक बहुभुज एक समांतर चतुर्भुज और एक समलंब को जोड़कर बनाया गया है। समांतर चतुर्भुज का आधार {b} सेमी और ऊँचाई {hp} सेमी है। समलंब की समांतर भुजाएँ {p} सेमी और {q} सेमी तथा ऊँचाई {ht} सेमी है। बहुभुज का क्षेत्रफल ज्ञात कीजिए।",
            f"{area} cm2",dnum(area,[10,-10,20],lambda v:f"{v} cm2"),'maths.mensuration_2d.plane_mensuration_problems',
            [f"Step 1: Parallelogram = {b} x {hp} = {b*hp}; trapezium = 1/2 x ({p}+{q}) x {ht} = {(p+q)*ht//2}.",
             f"Step 2: Total = {area} cm2."])
    else:
        dfa=b*hp-(p+q)*ht//2
        add(f"A parallelogram has base {b} cm and height {hp} cm. A trapezium has parallel sides {p} cm and {q} cm and height {ht} cm. By how much is the area of the parallelogram more than the area of the trapezium?",
            f"एक समांतर चतुर्भुज का आधार {b} सेमी और ऊँचाई {hp} सेमी है। एक समलंब की समांतर भुजाएँ {p} सेमी और {q} सेमी तथा ऊँचाई {ht} सेमी है। समांतर चतुर्भुज का क्षेत्रफल समलंब के क्षेत्रफल से कितना अधिक है?",
            f"{dfa} cm2",dnum(dfa,[10,-10,20],lambda v:f"{v} cm2"),'maths.mensuration_2d.plane_mensuration_problems',
            [f"Step 1: Parallelogram = {b*hp} cm2, trapezium = {(p+q)*ht//2} cm2.",
             f"Step 2: Antar = {b*hp} - {(p+q)*ht//2} = {dfa} cm2."])

    # 24. parallel lines, co-interior angles
    a,b,c,d=[(3,10,2,20),(4,15,1,30),(2,25,3,5),(5,20,2,11),(3,10,2,30)][s]
    xval=(180+b-d)//(a+c)
    assert a*xval-b+c*xval+d==180,(s,a*xval-b,c*xval+d)
    if s%2==0:
        add(f"AB is parallel to CD and PQ is a transversal that meets AB at E and CD at F. The angles on the same side of PQ are angle AEF = ({a}x - {b}) degrees and angle EFD = ({c}x + {d}) degrees. Find x.",
            f"AB, CD के समांतर है और PQ एक तिर्यक रेखा है जो AB को E पर और CD को F पर मिलती है। PQ के एक ही ओर के कोण angle AEF = ({a}x - {b}) डिग्री और angle EFD = ({c}x + {d}) डिग्री हैं। x ज्ञात कीजिए।",
            str(xval),dnum(xval,[2,-2,4]),'maths.mensuration_2d.plane_mensuration_problems',
            [f"Step 1: Same-side interior angles supplementary: ({a}x - {b}) + ({c}x + {d}) = 180.",
             f"Step 2: {a+c}x + {d-b} = 180 => x = {xval}."])
    else:
        ang=a*xval-b
        add(f"AB is parallel to CD and PQ is a transversal that meets AB at E and CD at F. The angles on the same side of PQ are angle AEF = ({a}x - {b}) degrees and angle EFD = ({c}x + {d}) degrees, where x = {xval}. Find angle AEF.",
            f"AB, CD के समांतर है और PQ एक तिर्यक रेखा है जो AB को E पर और CD को F पर मिलती है। PQ के एक ही ओर के कोण angle AEF = ({a}x - {b}) डिग्री और angle EFD = ({c}x + {d}) डिग्री हैं, जहाँ x = {xval} है। angle AEF ज्ञात कीजिए।",
            f"{ang} degrees",dnum(ang,[10,-10,20],lambda v:f"{v} degrees"),'maths.mensuration_2d.plane_mensuration_problems',
            [f"Step 1: x = {xval}.",
             f"Step 2: angle AEF = {a} x {xval} - {b} = {ang} degrees."])

    # 25. algebra identity
    a,b=[(14,15),(12,11),(9,20),(16,25),(13,15)][s]
    coef=4*a*b
    if s%2==0:
        add(f"Simplify: ({a}p + {b}q)^2 - ({a}p - {b}q)^2",
            f"सरल कीजिए: ({a}p + {b}q)^2 - ({a}p - {b}q)^2",
            f"{coef}pq",[f"{coef//2}pq",f"{coef+4*a}pq",f"{coef}p^2q^2"],'maths.algebra.algebraic_equations',
            ["Step 1: (A+B)^2 - (A-B)^2 = 4AB.",
             f"Step 2: 4 x {a}p x {b}q = {coef}pq."])
    else:
        ans=f"{2*a*a}p^2 + {2*b*b}q^2"
        add(f"Simplify: ({a}p + {b}q)^2 + ({a}p - {b}q)^2",
            f"सरल कीजिए: ({a}p + {b}q)^2 + ({a}p - {b}q)^2",
            ans,[f"{2*a*a}p^2 - {2*b*b}q^2",f"{a*a}p^2 + {b*b}q^2",f"{coef}pq"],'maths.algebra.algebraic_equations',
            ["Step 1: (A+B)^2 + (A-B)^2 = 2A^2 + 2B^2.",
             f"Step 2: 2 x ({a}p)^2 + 2 x ({b}q)^2 = {ans}."])

    # 26. linear equations -> y^2 - x^2
    a1,b1,c1,sm,xv,yv=[(4,5,174,36,6,30),(3,5,124,28,8,20),(5,3,114,30,12,18),(2,7,93,24,15,9),(6,2,88,24,10,14)][s]
    assert a1*xv+b1*yv==c1 and xv+yv==sm
    ans=yv*yv-xv*xv
    if s%2==0:
        add(f"If {a1}x + {b1}y = {c1} and x + y = {sm}, what is the value of y^2 - x^2?",
            f"यदि {a1}x + {b1}y = {c1} और x + y = {sm}, तो y^2 - x^2 का मान क्या है?",
            str(ans),dnum(ans,[24,-24,48]),'maths.algebra.algebraic_equations',
            [f"Step 1: Solve: x = {xv}, y = {yv}.",
             f"Step 2: y^2 - x^2 = {yv}^2 - {xv}^2 = {ans}."])
    else:
        s2=xv*xv+yv*yv
        add(f"If {a1}x + {b1}y = {c1} and x + y = {sm}, what is the value of x^2 + y^2?",
            f"यदि {a1}x + {b1}y = {c1} और x + y = {sm}, तो x^2 + y^2 का मान क्या है?",
            str(s2),dnum(s2,[24,-24,48]),'maths.algebra.algebraic_equations',
            [f"Step 1: Solve: x = {xv}, y = {yv}.",
             f"Step 2: x^2 + y^2 = {xv}^2 + {yv}^2 = {s2}."])

    # 27. trigonometry: tan -> sin + cos
    p,q=[(3,4),(5,12),(8,15),(7,24),(20,21)][s]
    hyp=int((p*p+q*q)**0.5); ans=f"{p+q}/{hyp}"
    d1=f"{p+q}/{hyp-1}"; d2=f"{abs(p-q)}/{hyp}"; d3=f"{p+q}/{hyp+1}"
    if s%2==0:
        add(f"If tan theta = {p}/{q} and theta is acute, what is the value of sin theta + cos theta?",
            f"यदि tan theta = {p}/{q} और theta न्यून कोण है, तो sin theta + cos theta का मान क्या है?",
            ans,[d1,d2,d3],'maths.trigonometry.trigonometry_problems',
            [f"Step 1: Perpendicular = {p}, base = {q}, hypotenuse = {hyp}.",
             f"Step 2: ({p} + {q})/{hyp} = {ans}."])
    else:
        ans2=f"{q-p}/{hyp}"
        add(f"If tan theta = {p}/{q} and theta is acute, what is the value of cos theta - sin theta?",
            f"यदि tan theta = {p}/{q} और theta न्यून कोण है, तो cos theta - sin theta का मान क्या है?",
            ans2,[f"{p+q}/{hyp}",f"{q-p}/{hyp-1}",f"{q+p}/{hyp+1}"],'maths.trigonometry.trigonometry_problems',
            [f"Step 1: Perpendicular = {p}, base = {q}, hypotenuse = {hyp}.",
             f"Step 2: ({q} - {p})/{hyp} = {ans2}."])

    # 28. height and distance
    h,ang=[(60,30),(45,45),(75,60),(90,30),(36,60)][s]
    if ang==30: ans=f"{h}sqrt(3) m"; dists=[f"{h}sqrt(2) m",f"{h//3}sqrt(3) m",f"{h*3} m"]
    elif ang==45: ans=f"{h} m"; dists=[f"{h}sqrt(3) m",f"{h}sqrt(2) m",f"{h//2} m"]
    else: ans=f"{h//3}sqrt(3) m"; dists=[f"{h}sqrt(3) m",f"{h} m",f"{h//2} m"]
    if s%2==0:
        add(f"The angle of elevation of the top of a tower from a point on the ground is {ang} degrees. If the height of the tower is {h} m, find the distance of the point from the foot of the tower.",
            f"जमीन पर एक बिंदु से मीनार के शिखर का उन्नयन कोण {ang} डिग्री है। यदि मीनार की ऊँचाई {h} मीटर है, तो बिंदु की मीनार के आधार से दूरी ज्ञात कीजिए।",
            ans,dists,'maths.trigonometry.trigonometry_problems',
            [f"Step 1: tan {ang} = height/distance.",
             f"Step 2: Distance = {ans}."])
    else:
        add(f"The angle of elevation of the top of a tower from a point {ans} away from its foot is {ang} degrees. What is the height of the tower?",
            f"मीनार के आधार से {ans} दूर एक बिंदु से मीनार के शिखर का उन्नयन कोण {ang} डिग्री है। मीनार की ऊँचाई क्या है?",
            f"{h} m",[f"{h}sqrt(3) m",f"{h}sqrt(2) m",f"{h//2} m"],'maths.trigonometry.trigonometry_problems',
            [f"Step 1: tan {ang} = height/distance.",
             f"Step 2: Height = {h} m."])

    # 29. divisibility by 9 -> min A+B
    tmpl=[('6A7281B',9),('4A6391B',9),('8A4253B',9),('2A7596B',9),('7A3826B',9)][s]
    t,mod=tmpl
    best=None; worst=None
    for A in range(10):
        for B in range(10):
            num=int(t.replace('A',str(A)).replace('B',str(B)))
            if num%mod==0:
                if best is None or A+B<best[0]: best=(A+B,A,B)
                if worst is None or A+B>worst[0]: worst=(A+B,A,B)
    ans=str(best[0])
    if s%2==0:
        add(f"The 7-digit number {t} is divisible by {mod}. What is the minimum value of (A + B)?",
            f"7 अंकों की संख्या {t} {mod} से विभाज्य है। (A + B) का न्यूनतम मान क्या है?",
            ans,dnum(best[0],[1,2,3]),'maths.number_system.number_system_problems',
            [f"Step 1: Divisiblity by 9: digit sum must be a multiple of 9.",
             f"Step 2: Min A+B = {best[0]} (A = {best[1]}, B = {best[2]})."])
    else:
        add(f"The 7-digit number {t} is divisible by {mod}. What is the maximum value of (A + B)?",
            f"7 अंकों की संख्या {t} {mod} से विभाज्य है। (A + B) का अधिकतम मान क्या है?",
            str(worst[0]),dnum(worst[0],[1,-1,2]),'maths.number_system.number_system_problems',
            [f"Step 1: Divisibility by 9: digit sum multiple of 9.",
             f"Step 2: Max A+B = {worst[0]} (A = {worst[1]}, B = {worst[2]})."])

    # 30. median of grouped data
    freq=[(9,15,12,14,10),(6,8,10,10,6),(12,10,10,14,14),(8,12,10,10,10),(14,10,12,12,12)][s]
    N=sum(freq); half=N/2
    cf=0; med=None; mcls=None
    for i,f in enumerate(freq):
        if cf+f>=half:
            l=10*i; mcls=f"{l}-{l+10}"; med=l+(half-cf)*10/f; break
        cf+=f
    assert abs(med-round(med))<1e-9,(s,med)
    med=int(round(med))
    if s%2==0:
        add(f"Find the median of the following grouped data. Class intervals (0-10, 10-20, 20-30, 30-40, 40-50) have frequencies {', '.join(map(str,freq))} respectively.",
            f"निम्नलिखित समूहीकृत आंकड़ों का माध्यक ज्ञात कीजिए। वर्ग अंतराल (0-10, 10-20, 20-30, 30-40, 40-50) की बारंबारताएँ क्रमशः {', '.join(map(str,freq))} हैं।",
            str(med),dnum(med,[2,-2,4]),'maths.statistics.statistics_problems',
            [f"Step 1: N = {N}, N/2 = {fnum(half)}, median class located.",
             f"Step 2: Median = L + (N/2 - cf)/f x h = {med}."])
    else:
        add(f"The frequencies of the class intervals 0-10, 10-20, 20-30, 30-40 and 40-50 are {', '.join(map(str,freq))} respectively. Which is the median class?",
            f"वर्ग अंतराल 0-10, 10-20, 20-30, 30-40 और 40-50 की बारंबारताएँ क्रमशः {', '.join(map(str,freq))} हैं। माध्यक वर्ग कौन-सा है?",
            mcls,[x for x in ['0-10','10-20','20-30','30-40','40-50'] if x!=mcls][:3],'maths.statistics.statistics_problems',
            [f"Step 1: N = {N}, N/2 = {fnum(half)}.",
             f"Step 2: Cumulative frequency se median class {mcls} hai."])

    return Q

KEYS=['maths.simple_interest.simple_interest_problems','maths.compound_interest.compound_interest_problems',
'maths.profit_and_loss.profit_loss_problems','maths.partnership.partnership_problems','maths.age.age_problems',
'maths.ratio.ratio_and_proportion_problems','maths.alligation.alligation_problems',
'maths.pipes_and_cisterns.pipes_and_cisterns_problems','maths.time_and_work.time_and_work_problems',
'maths.train.train_speed_problems','maths.average.average_problems','maths.boats_and_streams.boat_stream_problems',
'maths.percentage.percentage_problems','maths.discount.discount_problems',
'maths.mensuration_2d.plane_mensuration_problems','maths.mensuration_3d.solid_mensuration_problems',
'maths.statistics.statistics_problems','maths.algebra.algebraic_equations',
'maths.trigonometry.trigonometry_problems','maths.number_system.number_system_problems']

os.makedirs(OUT,exist_ok=True)
for s in range(5):
    Q=build_set(s)
    assert len(Q)==30,(s,len(Q))
    off=(s*6)%30
    Q=Q[off:]+Q[:off]
    seq=[(i+s)%4 for i in range(30)]
    out=[]
    for i,(item,idx) in enumerate(zip(Q,seq),1):
        dist=[]
        for x in item['dist']:
            if x!=item['ans'] and x not in dist: dist.append(x)
        assert len(dist)>=3,(s,i,item['dist'])
        assert len(set(dist))==len(dist),(s,i,dist)
        opts=[]; it=iter(dist)
        for j in range(4):
            opts.append(item['ans'] if j==idx else next(it))
        assert len(set(opts))==4,(s,i,opts)
        assert item['tag'] in KEYS,(s,i,item['tag'])
        steps=[re.sub(r'^Step \d+: ', '', t) for t in item['steps']]+[f"Atah, sahi vikalp '{item['ans']}' hai."]
        e='\n'.join(f"Step {k}: {t}" for k,t in enumerate(steps,1))
        out.append(dict(p_id=f"rrb_alp_math_s{s+1}_{i:02d}",qe=item['qe'],qh=item['qh'],oe=opts,oh=opts,a=idx,e=e,topic_tag=item['tag']))
    p=f"{OUT}/set{s+1}.json"
    json.dump(out,open(p,'w'),ensure_ascii=False,indent=2); open(p,'a').write('\n')
    print(p,len(out))
