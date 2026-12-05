import json, os, math, re
from fractions import Fraction
OUT='sectional_mock/rrb/ntpc_graduate/mathematics'
def money(v): return f"Rs. {int(round(v)):,}"
def fn(v):
    if isinstance(v,float):
        if abs(v-round(v))<1e-9: return str(int(round(v)))
        return f"{v:.2f}".rstrip('0').rstrip('.')
    return str(v)
def dn(ans, ds):
    out=[]
    for x in ds:
        s=str(x)
        if s!=str(ans) and s not in out: out.append(s)
    assert len(out)>=3,(ans,ds)
    return out[:3]
def build_set(s):
    Q=[]
    def add(qe,qh,ans,dist,tag,steps):
        Q.append(dict(qe=qe,qh=qh,ans=str(ans),dist=[str(x) for x in dist],tag=tag,steps=steps))

    # 1 successive percentage
    x,y=[(20,10),(25,12),(15,8),(30,20),(12,5)][s]
    net=x-y-x*y/100
    if s%2==0:
        add(f"A number is increased by {x}% and then the result is decreased by {y}%. What is the net percentage change?",
            f"किसी संख्या को {x}% बढ़ाकर फिर {y}% घटा दिया जाता है। शुद्ध प्रतिशत परिवर्तन क्या है?",
            f"{fn(net)}%",dn(f"{fn(net)}%",[f"{fn(net+1)}%",f"{fn(net+2)}%",f"{fn(net+3)}%",f"{fn(x-y)}%"]),'maths.percentage.percentage_problems',
            [f"Step 1: Net = {x} - {y} - {x}x{y}/100.",f"Step 2: = {fn(net)}%."])
    else:
        val=(100+x)*(100-y)/100
        add(f"A price of Rs. 100 is first raised by {x}% and then reduced by {y}%. What is the final price?",
            f"Rs. 100 का मूल्य पहले {x}% बढ़ाया जाता है और फिर {y}% घटाया जाता है। अंतिम मूल्य क्या है?",
            money(val),dn(money(val),[money(val+2),money(val-2),money(100+x-y)]),'maths.percentage.percentage_problems',
            [f"Step 1: Final = 100 x ({100+x}/100) x ({100-y}/100).",f"Step 2: = {money(val)}."])

    # 2 profit and loss
    cp,sp=[(720,864),(1250,1125),(840,1008),(1600,1440),(960,1152)][s]
    pct=(sp-cp)*100//cp
    if s%2==0:
        add(f"An article purchased for Rs. {cp:,} is sold for Rs. {sp:,}. Find the profit or loss percentage.",
            f"Rs. {cp:,} में खरीदी गई वस्तु Rs. {sp:,} में बेची जाती है। लाभ या हानि प्रतिशत ज्ञात कीजिए।",
            f"{abs(pct)}% {'profit' if pct>0 else 'loss'}",
            [f"{abs(pct)}% {'loss' if pct>0 else 'profit'}",f"{abs(pct)+5}% {'profit' if pct>0 else 'loss'}",f"{abs(pct)+3}% {'profit' if pct>0 else 'loss'}"],
            'maths.profit_and_loss.profit_loss_problems',
            [f"Step 1: Difference = {sp-cp}.",f"Step 2: {abs(sp-cp)}/{cp} x 100 = {abs(pct)}%."])
    else:
        npc=cp*(100+pct)//100
        kind='profit' if pct>0 else 'loss'
        add(f"Find the selling price of an article costing Rs. {cp:,} when it is sold at a {kind} of {abs(pct)}%.",
            f"Rs. {cp:,} लागत वाली वस्तु को {abs(pct)}% {'लाभ' if pct>0 else 'हानि'} पर बेचने पर विक्रय मूल्य ज्ञात कीजिए।",
            money(npc),dn(money(npc),[money(npc+40),money(npc-40),money(cp)]),'maths.profit_and_loss.profit_loss_problems',
            [f"Step 1: SP = CP x ({100+pct})/100.",f"Step 2: = {money(npc)}."])

    # 3 markup and discount
    m,d=[(40,20),(50,30),(25,10),(60,25),(30,15)][s]
    cp3=1000; mp=cp3*(100+m)//100; sp3=mp*(100-d)//100; prof=(sp3-cp3)*100/cp3
    if s%2==0:
        add(f"A shopkeeper marks an article {m}% above its cost price and allows a discount of {d}%. Find his profit percentage.",
            f"एक दुकानदार वस्तु का अंकित मूल्य लागत से {m}% अधिक रखता है और {d}% छूट देता है। उसका लाभ प्रतिशत ज्ञात कीजिए।",
            f"{fn(prof)}%",dn(f"{fn(prof)}%",[f"{fn(prof+2)}%",f"{m-d}%",f"{fn(prof+4)}%"]),'maths.discount.discount_problems',
            [f"Step 1: MP = 1000 x {100+m}/100 = {mp}.",f"Step 2: SP = {mp} x {100-d}/100 = {sp3}; profit = {fn(prof)}%."])
    else:
        add(f"The marked price of an item is {m}% above cost. After a {d}% discount it sells for {money(sp3)}. Find the cost price.",
            f"किसी वस्तु का अंकित मूल्य लागत से {m}% अधिक है। {d}% छूट के बाद वह {money(sp3)} में बिकती है। लागत मूल्य ज्ञात कीजिए।",
            money(cp3),dn(money(cp3),[money(cp3+100),money(cp3-100),money(sp3)]),'maths.discount.discount_problems',
            [f"Step 1: SP = CP x ({100+m}/100) x ({100-d}/100).",f"Step 2: CP = {money(cp3)}."])

    # 4 CI - SI difference
    P,R=[(8000,10),(12500,8),(6000,15),(10000,12),(15000,20)][s]
    diff=P*(R/100)**2
    if s%2==0:
        add(f"Find the difference between compound interest and simple interest on Rs. {P:,} for 2 years at {R}% per annum.",
            f"Rs. {P:,} पर {R}% वार्षिक दर से 2 वर्ष के चक्रवृद्धि ब्याज और साधारण ब्याज का अंतर ज्ञात कीजिए।",
            money(diff),dn(money(diff),[money(diff+50),money(diff-50),money(diff*2)]),'maths.compound_interest.compound_interest_problems',
            [f"Step 1: Difference = P(R/100)^2.",f"Step 2: = {P} x ({R}/100)^2 = {money(diff)}."])
    else:
        ci=P*((100+R)/100)**2-P
        add(f"Find the compound interest on Rs. {P:,} for 2 years at {R}% per annum, compounded annually.",
            f"Rs. {P:,} पर {R}% वार्षिक दर से 2 वर्ष का चक्रवृद्धि ब्याज ज्ञात कीजिए (वार्षिक संयोजन)।",
            money(ci),dn(money(ci),[money(ci+100),money(ci-100),money(P*R*2//100)]),'maths.compound_interest.compound_interest_problems',
            [f"Step 1: A = P(1 + R/100)^2.",f"Step 2: CI = {money(ci)}."])

    # 5 simple interest
    P5,R5,T5=[(12000,8,3),(9000,10,2),(15000,6,4),(7500,12,2),(18000,5,3)][s]
    si=P5*R5*T5//100
    if s%2==0:
        add(f"Find the simple interest on Rs. {P5:,} at {R5}% per annum for {T5} years.",
            f"Rs. {P5:,} पर {R5}% वार्षिक दर से {T5} वर्ष का साधारण ब्याज ज्ञात कीजिए।",
            money(si),dn(money(si),[money(si+120),money(si-120),money(si*2)]),'maths.simple_interest.simple_interest_problems',
            [f"Step 1: SI = P x R x T/100.",f"Step 2: = {money(si)}."])
    else:
        add(f"The simple interest on a sum at {R5}% per annum for {T5} years is {money(si)}. Find the sum.",
            f"किसी राशि पर {R5}% वार्षिक दर से {T5} वर्ष का साधारण ब्याज {money(si)} है। राशि ज्ञात कीजिए।",
            money(P5),dn(money(P5),[money(P5+1000),money(P5-1000),money(si*2)]),'maths.simple_interest.simple_interest_problems',
            [f"Step 1: P = SI x 100/(R x T).",f"Step 2: = {money(P5)}."])

    # 6 partnership
    ia,ta,ib,tb,T=[(5000,12,8000,6,10800),(12000,8,9000,12,10200),(15000,6,10000,9,10500),(8000,9,6000,12,7200),(20000,5,15000,8,11000)][s]
    A=ia*ta; B=ib*tb; ash=T*A//(A+B)
    if s%2==0:
        add(f"A invests Rs. {ia:,} for {ta} months and B invests Rs. {ib:,} for {tb} months. If the total profit is Rs. {T:,}, find A's share.",
            f"A ने Rs. {ia:,} को {ta} महीनों के लिए और B ने Rs. {ib:,} को {tb} महीनों के लिए निवेश किया। कुल लाभ Rs. {T:,} है। A का हिस्सा ज्ञात कीजिए।",
            money(ash),dn(money(ash),[money(ash+200),money(ash-200),money(ash+400)]),'maths.partnership.partnership_problems',
            [f"Step 1: Ratio = {A} : {B}.",f"Step 2: A's share = {T} x {A}/{A+B} = {money(ash)}."])
    else:
        g=math.gcd(A,B)
        add(f"A invests Rs. {ia:,} for {ta} months and B invests Rs. {ib:,} for {tb} months. In what ratio will they share the profit?",
            f"A ने Rs. {ia:,} को {ta} महीनों के लिए और B ने Rs. {ib:,} को {tb} महीनों के लिए निवेश किया। लाभ किस अनुपात में बंटेगा?",
            f"{A//g} : {B//g}",[f"{B//g} : {A//g}",f"{ia} : {ib}",f"{ta} : {tb}",f"{A//g+1} : {B//g}"],'maths.partnership.partnership_problems',
            [f"Step 1: Capital-months = {A} and {B}.",f"Step 2: Ratio = {A//g} : {B//g}."])

    # 7 mixture
    total,ratio_m,ratio_w=[(80,5,3),(120,7,5),(60,2,1),(90,5,4),(150,7,3)][s]
    milk=total*ratio_m//(ratio_m+ratio_w)
    if s%2==0:
        add(f"A mixture of {total} litres contains milk and water in the ratio {ratio_m} : {ratio_w}. Find the quantity of milk.",
            f"{total} लीटर मिश्रण में दूध और पानी {ratio_m} : {ratio_w} के अनुपात में हैं। दूध की मात्रा ज्ञात कीजिए।",
            f"{milk} litres",dn(f"{milk} litres",[f"{milk+5} litres",f"{milk-5} litres",f"{total-milk} litres"]),'maths.mixture.mixture_problems',
            [f"Step 1: Milk part = {ratio_m}/{ratio_m+ratio_w}.",f"Step 2: = {milk} litres."])
    else:
        addm=milk-(total-milk)
        add(f"A mixture of {total} litres has milk and water in the ratio {ratio_m} : {ratio_w}. How much water must be added to make the ratio 1 : 1?",
            f"{total} लीटर मिश्रण में दूध और पानी {ratio_m} : {ratio_w} में हैं। अनुपात 1 : 1 करने के लिए कितना पानी मिलाना होगा?",
            f"{addm} litres",dn(f"{addm} litres",[f"{addm+5} litres",f"{addm-5} litres",f"{milk} litres"]),'maths.mixture.mixture_problems',
            [f"Step 1: Water = {total-milk} L, milk = {milk} L.",f"Step 2: Barabar karne ke liye {addm} L paani milayein."])

    # 8 average
    arr=[(11,14,17,20,23,26),(12,18,24,30,36,42),(5,9,13,17,21,25),(21,24,27,30,33,36),(8,16,24,32,40,48)][s]
    avg=sum(arr)//6
    if s%2==0:
        add(f"Find the average of the numbers {', '.join(map(str,arr))}.",
            f"संख्याओं {', '.join(map(str,arr))} का औसत ज्ञात कीजिए।",
            str(avg),dn(avg,[avg+2,avg-2,avg+4]),'maths.average.average_problems',
            [f"Step 1: Sum = {sum(arr)}.",f"Step 2: Average = {sum(arr)}/6 = {avg}."])
    else:
        add(f"The average of six numbers is {avg}. If a seventh number equal to {avg+12} is included, what is the new average?",
            f"छह संख्याओं का औसत {avg} है। यदि {avg+12} के बराबर सातवीं संख्या शामिल की जाए, तो नया औसत क्या होगा?",
            f"{fn((avg*6+avg+12)/7)}",dn(fn((avg*6+avg+12)/7),[fn((avg*6+avg+12)/7+1),fn((avg*6+avg+12)/7-1),str(avg)]),'maths.average.average_problems',
            [f"Step 1: New sum = {avg*6} + {avg+12}.",f"Step 2: New average = {avg*6+avg+12}/7 = {fn((avg*6+avg+12)/7)}."])

    # 9 ages
    S,m=[(60,3),(55,4),(72,5),(48,2),(84,3)][s]
    son=S//(m+1)
    m2,n2,k2=[(3,2,6),(4,3,10),(5,3,8),(4,2,6),(5,4,10)][s]
    son2=k2*(n2-1)//(m2-n2)
    if s%2==0:
        add(f"The sum of the present ages of a father and his son is {S} years. The father is {m} times as old as the son. Find the son's age.",
            f"पिता और पुत्र की वर्तमान आयु का योग {S} वर्ष है। पिता पुत्र से {m} गुना बड़ा है। पुत्र की आयु ज्ञात कीजिए।",
            f"{son} years",dn(f"{son} years",[f"{son+2} years",f"{son-2} years",f"{son*2} years"]),'maths.age.age_problems',
            [f"Step 1: Son = x, father = {m}x.",f"Step 2: {m+1}x = {S} => x = {son}."])
    else:
        add(f"A father is {m2} times as old as his son. After {k2} years he will be {n2} times as old as the son. Find the son's present age.",
            f"पिता अपने पुत्र से {m2} गुना बड़ा है। {k2} वर्ष बाद वह पुत्र से {n2} गुना बड़ा होगा। पुत्र की वर्तमान आयु ज्ञात कीजिए।",
            f"{son2} years",dn(f"{son2} years",[f"{son2+2} years",f"{son2-2} years",f"{son2*2} years"]),'maths.age.age_problems',
            [f"Step 1: {m2}x + {k2} = {n2}(x + {k2}).",f"Step 2: x = {son2} years."])

    # 10 ratio
    T,a,b=[(1440,5,7),(960,3,5),(1200,7,5),(840,4,3),(1800,2,7)][s]
    if s%2==0:
        add(f"Rs. {T:,} is divided between A and B in the ratio {a} : {b}. Find B's share.",
            f"Rs. {T:,} को A और B में {a} : {b} के अनुपात में बाँटा जाता है। B का हिस्सा ज्ञात कीजिए।",
            money(T*b//(a+b)),dn(money(T*b//(a+b)),[money(T*a//(a+b)),money(T*b//(a+b)+40),money(T*b//(a+b)-40)]),'maths.ratio.ratio_and_proportion_problems',
            [f"Step 1: Total parts = {a+b}.",f"Step 2: B = {T} x {b}/{a+b} = {money(T*b//(a+b))}."])
    else:
        sh=T*b//(a+b)
        add(f"In the ratio {a} : {b}, B's share is {money(sh)}. Find the total amount.",
            f"{a} : {b} के अनुपात में B का हिस्सा {money(sh)} है। कुल राशि ज्ञात कीजिए।",
            money(T),dn(money(T),[money(T+100),money(T-100),money(sh*2)]),'maths.ratio.ratio_and_proportion_problems',
            [f"Step 1: {b} parts = {sh}.",f"Step 2: Total = {sh} x {a+b}/{b} = {money(T)}."])

    # 11 time and work
    da,db=[(12,24),(15,10),(20,30),(9,18),(8,24)][s]
    t=da*db//(da+db)
    if s%2==0:
        add(f"A can finish a work in {da} days and B in {db} days. Working together, in how many days will they finish it?",
            f"A एक कार्य {da} दिनों में और B {db} दिनों में पूरा कर सकता है। साथ मिलकर कितने दिनों में पूरा करेंगे?",
            f"{t} days",dn(f"{t} days",[f"{t+2} days",f"{t-2} days",f"{da+db} days"]),'maths.time_and_work.time_and_work_problems',
            [f"Step 1: 1/{da} + 1/{db} = {da+db}/{da*db}.",f"Step 2: Time = {t} days."])
    else:
        add(f"A and B together complete a task in {t} days. If B alone takes {db} days, how long will A alone take?",
            f"A और B मिलकर एक कार्य {t} दिनों में पूरा करते हैं। यदि B अकेला {db} दिन लेता है, तो A अकेला कितने दिन लेगा?",
            f"{da} days",dn(f"{da} days",[f"{da+2} days",f"{da-2} days",f"{db-t} days"]),'maths.time_and_work.time_and_work_problems',
            [f"Step 1: 1/A = 1/{t} - 1/{db}.",f"Step 2: A alone = {da} days."])

    # 12 pipes
    pf,pe=[(12,18),(10,15),(8,12),(15,20),(6,9)][s]
    tt=pf*pe//(pe-pf)
    if s%2==0:
        add(f"A pipe fills a tank in {pf} hours while a drain empties it in {pe} hours. If both are opened, how long will the tank take to fill?",
            f"एक पाइप टंकी को {pf} घंटे में भरता है और एक निकास उसे {pe} घंटे में खाली करता है। दोनों खोलने पर टंकी कितने घंटे में भरेगी?",
            f"{tt} hours",dn(f"{tt} hours",[f"{tt+2} hours",f"{tt-2} hours",f"{pe-pf} hours"]),'maths.pipes_and_cisterns.pipes_and_cisterns_problems',
            [f"Step 1: Net = 1/{pf} - 1/{pe} = {pe-pf}/{pf*pe}.",f"Step 2: Time = {tt} hours."])
    else:
        add(f"A pipe can fill a tank in {pf} hours. A leak empties it in {pe} hours. What part of the tank is filled in one hour when both work?",
            f"एक पाइप टंकी को {pf} घंटे में भर सकता है। एक रिसाव उसे {pe} घंटे में खाली करता है। दोनों के साथ एक घंटे में टंकी का कितना भाग भरेगा?",
            f"1/{tt}",dn(f"1/{tt}",[f"1/{pf}",f"1/{pe}",f"1/{pf+pe}"]),'maths.pipes_and_cisterns.pipes_and_cisterns_problems',
            [f"Step 1: 1/{pf} - 1/{pe} = 1/{tt}.",f"Step 2: Itna bhag bharega."])

    # 13 train relative speed
    L1,L2,sp1,sp2=[(120,150,40,50),(150,100,60,40),(200,160,30,50),(180,120,45,35),(250,150,20,30)][s]
    rel=sp1+sp2
    if s%2==0:
        add(f"Two trains of lengths {L1} m and {L2} m move towards each other at {sp1} m/s and {sp2} m/s. How long will they take to cross each other?",
            f"{L1} मीटर और {L2} मीटर लंबी दो रेलगाड़ियाँ {sp1} मी/से और {sp2} मी/से की चाल से एक-दूसरे की ओर चलती हैं। एक-दूसरे को पार करने में कितना समय लगेगा?",
            f"{fn((L1+L2)/rel)} s",dn(fn((L1+L2)/rel),[fn((L1+L2)/rel+1),fn((L1+L2)/rel-1),fn((L1+L2)/(sp2-sp1) if sp2!=sp1 else 1)]),'maths.train.train_speed_problems',
            [f"Step 1: Relative speed = {rel} m/s.",f"Step 2: Time = {L1+L2}/{rel} = {fn((L1+L2)/rel)} s."])
    else:
        add(f"A train {L1} m long crosses another train {L2} m long moving in the opposite direction at {sp2} m/s in {fn((L1+L2)/rel)} seconds. Find the speed of the first train.",
            f"{L1} मीटर लंबी एक रेलगाड़ी विपरीत दिशा में {sp2} मी/से से चलती {L2} मीटर लंबी रेलगाड़ी को {fn((L1+L2)/rel)} सेकंड में पार करती है। पहली रेलगाड़ी की चाल ज्ञात कीजिए।",
            f"{sp1} m/s",dn(f"{sp1} m/s",[f"{sp1+2} m/s",f"{sp1-2} m/s",f"{sp1+sp2} m/s"]),'maths.train.train_speed_problems',
            [f"Step 1: Relative speed = {L1+L2}/{fn((L1+L2)/rel)} = {rel} m/s.",f"Step 2: First train = {rel} - {sp2} = {sp1} m/s."])

    # 14 boats
    B,S,d=[(12,4,64),(15,5,80),(18,6,96),(20,4,96),(10,2,48)][s]
    if s%2==0:
        add(f"The speed of a boat in still water is {B} km/h and the stream flows at {S} km/h. How long will it take to cover {d} km upstream?",
            f"शांत जल में नाव की चाल {B} किमी/घंटा और धारा की चाल {S} किमी/घंटा है। धारा के विपरीत {d} किमी जाने में कितना समय लगेगा?",
            f"{d//(B-S)} hours",dn(f"{d//(B-S)} hours",[f"{d//(B+S)} hours",f"{d//(B-S)+1} hours",f"{d//(B-S)-1} hours"]),'maths.boats_and_streams.boat_stream_problems',
            [f"Step 1: Upstream speed = {B} - {S} = {B-S} km/h.",f"Step 2: Time = {d}/{B-S} = {d//(B-S)} hours."])
    else:
        add(f"A boat covers {d} km downstream in {d//(B+S)} hours and the same distance upstream in {d//(B-S)} hours. Find the speed of the stream.",
            f"एक नाव {d} किमी धारा के साथ {d//(B+S)} घंटे में और उतनी ही दूरी धारा के विपरीत {d//(B-S)} घंटे में तय करती है। धारा की चाल ज्ञात कीजिए।",
            f"{S} km/h",dn(f"{S} km/h",[f"{S+1} km/h",f"{S-1} km/h",f"{B} km/h"]),'maths.boats_and_streams.boat_stream_problems',
            [f"Step 1: Downstream = {B+S}, upstream = {B-S}.",f"Step 2: Stream = ({B+S} - {B-S})/2 = {S} km/h."])

    # 15 area of path
    l,b,w=[(30,20,4),(40,25,5),(24,18,3),(50,30,6),(36,22,4)][s]
    area=l*b-(l-2*w)*(b-2*w)
    if s%2==0:
        add(f"A rectangular garden {l} m by {b} m has a path of uniform width {w} m running inside along its boundary. Find the area of the path.",
            f"{l} मीटर x {b} मीटर के आयताकार बगीचे के अंदर चारों ओर {w} मीटर चौड़ा समान पथ है। पथ का क्षेत्रफल ज्ञात कीजिए।",
            f"{area} m2",dn(f"{area} m2",[f"{area+20} m2",f"{area-20} m2",f"{l*b} m2"]),'maths.mensuration_2d.plane_mensuration_problems',
            [f"Step 1: Inner dimensions = {l-2*w} x {b-2*w}.",f"Step 2: Path area = {l*b} - {(l-2*w)*(b-2*w)} = {area} m2."])
    else:
        cost=area*15
        add(f"A path of width {w} m runs inside a {l} m by {b} m rectangular park. Find the cost of paving it at Rs. 15 per square metre.",
            f"{l} मीटर x {b} मीटर के आयताकार पार्क के अंदर {w} मीटर चौड़ा पथ है। Rs. 15 प्रति वर्ग मीटर की दर से पथ बनाने की लागत ज्ञात कीजिए।",
            money(cost),dn(money(cost),[money(cost+150),money(cost-150),money(l*b*15)]),'maths.mensuration_2d.plane_mensuration_problems',
            [f"Step 1: Path area = {area} m2.",f"Step 2: Cost = {area} x 15 = {money(cost)}."])

    # 16 cone
    r,h=[(7,24),(14,48),(21,28),(5,12),(6,8)][s]
    vol=22/7*r*r*h/3
    if s%2==0:
        add(f"Find the volume of a cone of radius {fn(r)} cm and height {h} cm. (Take pi = 22/7)",
            f"{fn(r)} सेमी त्रिज्या और {h} सेमी ऊँचाई वाले शंकु का आयतन ज्ञात कीजिए। (pi = 22/7 लें)",
            f"{fn(vol)} cm3",dn(f"{fn(vol)} cm3",[f"{fn(vol+154)} cm3",f"{fn(vol-154)} cm3",f"{fn(vol*2)} cm3"]),'maths.mensuration_3d.solid_mensuration_problems',
            [f"Step 1: V = 22/7 x r^2 x h/3.",f"Step 2: = {fn(vol)} cm3."])
    else:
        slant=int(math.isqrt(r*r+h*h))
        csa=22/7*r*slant
        add(f"Find the curved surface area of a cone of radius {fn(r)} cm and height {h} cm. (Take pi = 22/7)",
            f"{fn(r)} सेमी त्रिज्या और {h} सेमी ऊँचाई वाले शंकु का वक्र पृष्ठीय क्षेत्रफल ज्ञात कीजिए। (pi = 22/7 लें)",
            f"{fn(csa)} cm2",dn(f"{fn(csa)} cm2",[f"{fn(csa+154)} cm2",f"{fn(csa-154)} cm2",f"{fn(csa*2)} cm2"]),'maths.mensuration_3d.solid_mensuration_problems',
            [f"Step 1: Slant height = sqrt({fn(r)}^2 + {h}^2) = {slant} cm.",f"Step 2: CSA = 22/7 x {fn(r)} x {slant} = {fn(csa)} cm2."])

    # 17 sphere
    r=[7,14,21,28,35][s]
    if s%2==0:
        v=4/3*22/7*r**3
        add(f"Find the volume of a sphere of radius {fn(r)} cm. (Take pi = 22/7)",
            f"{fn(r)} सेमी त्रिज्या वाले गोले का आयतन ज्ञात कीजिए। (pi = 22/7 लें)",
            f"{fn(v)} cm3",dn(f"{fn(v)} cm3",[f"{fn(v+308)} cm3",f"{fn(v-308)} cm3",f"{fn(v*2)} cm3"]),'maths.mensuration_3d.solid_mensuration_problems',
            [f"Step 1: V = 4/3 x 22/7 x r^3.",f"Step 2: = {fn(v)} cm3."])
    else:
        a=4*22/7*r*r
        add(f"Find the total surface area of a sphere of radius {fn(r)} cm. (Take pi = 22/7)",
            f"{fn(r)} सेमी त्रिज्या वाले गोले का संपूर्ण पृष्ठीय क्षेत्रफल ज्ञात कीजिए। (pi = 22/7 लें)",
            f"{fn(a)} cm2",dn(f"{fn(a)} cm2",[f"{fn(a+308)} cm2",f"{fn(a-308)} cm2",f"{fn(a*2)} cm2"]),'maths.mensuration_3d.solid_mensuration_problems',
            [f"Step 1: TSA = 4 x 22/7 x r^2.",f"Step 2: = {fn(a)} cm2."])

    # 18 x + 1/x
    k=[5,4,6,3,7][s]
    if s%2==0:
        add(f"If x + 1/x = {k}, find the value of x^2 + 1/x^2.",
            f"यदि x + 1/x = {k} है, तो x^2 + 1/x^2 का मान ज्ञात कीजिए।",
            str(k*k-2),dn(k*k-2,[k*k,k*k-4,k*k+2]),'maths.algebra.algebraic_equations',
            [f"Step 1: x^2 + 1/x^2 = (x + 1/x)^2 - 2.",f"Step 2: = {k*k} - 2 = {k*k-2}."])
    else:
        add(f"If x + 1/x = {k}, find x^3 + 1/x^3.",
            f"यदि x + 1/x = {k} है, तो x^3 + 1/x^3 ज्ञात कीजिए।",
            str(k**3-3*k),dn(k**3-3*k,[k**3,k**3-3,k**3+3*k]),'maths.algebra.algebraic_equations',
            [f"Step 1: x^3 + 1/x^3 = k^3 - 3k.",f"Step 2: = {k**3} - {3*k} = {k**3-3*k}."])

    # 19 quadratic roots
    a1,b1=[(5,6),(7,12),(9,20),(4,3),(11,30)][s]
    ss=a1; pp=b1; ansq=ss*ss-2*pp
    if s%2==0:
        add(f"If alpha and beta are the roots of a quadratic equation with alpha + beta = {ss} and alpha beta = {pp}, find alpha^2 + beta^2.",
            f"यदि किसी द्विघात समीकरण के मूल alpha और beta हैं, जहाँ alpha + beta = {ss} और alpha beta = {pp}, तो alpha^2 + beta^2 ज्ञात कीजिए।",
            str(ansq),dn(ansq,[ansq+5,ansq-5,ss*ss+2*pp]),'maths.algebra.algebraic_equations',
            [f"Step 1: alpha^2 + beta^2 = (alpha+beta)^2 - 2alpha beta.",f"Step 2: = {ss*ss} - {2*pp} = {ansq}."])
    else:
        add(f"The sum of the roots of a quadratic equation is {ss} and their product is {pp}. Find the sum of the squares of the roots.",
            f"किसी द्विघात समीकरण के मूलों का योग {ss} और गुणनफल {pp} है। मूलों के वर्गों का योग ज्ञात कीजिए।",
            str(ansq),dn(ansq,[ansq+5,ansq-5,ss*ss+2*pp]),'maths.algebra.algebraic_equations',
            [f"Step 1: Sum of squares = S^2 - 2P.",f"Step 2: = {ansq}."])

    # 20 trigonometry
    p,q=[(3,4),(5,12),(8,15),(7,24),(20,21)][s]
    hyp=int(math.isqrt(p*p+q*q))
    if s%2==0:
        add(f"If sin theta = {p}/{hyp}, find cos theta (theta is acute).",
            f"यदि sin theta = {p}/{hyp} है, तो cos theta ज्ञात कीजिए (theta न्यून कोण है)।",
            f"{q}/{hyp}",[f"{p}/{hyp}",f"{hyp}/{q}",f"{q}/{p}"],'maths.trigonometry.trigonometry_problems',
            [f"Step 1: cos^2 = 1 - sin^2.",f"Step 2: cos theta = {q}/{hyp}."])
    else:
        add(f"If tan theta = {p}/{q}, find sin theta + cos theta (theta is acute).",
            f"यदि tan theta = {p}/{q} है, तो sin theta + cos theta ज्ञात कीजिए (theta न्यून कोण है)।",
            f"{p+q}/{hyp}",[f"{p+q}/{hyp+1}",f"{abs(p-q)}/{hyp}",f"{p}/{hyp}"],'maths.trigonometry.trigonometry_problems',
            [f"Step 1: Perpendicular = {p}, base = {q}, hypotenuse = {hyp}.",f"Step 2: sin + cos = {p+q}/{hyp}."])

    # 21 height and distance
    H,ang=[(30,30),(45,45),(60,60),(20,30),(100,45)][s]
    dist=round(H/math.tan(math.radians(ang)),2)
    L,ang2=[(30,30),(60,60),(20,30),(100,60),(50,30)][s]
    ht=round(L*math.tan(math.radians(ang2)),2)
    if s%2==0:
        add(f"A tower is {H} m high. The angle of elevation of its top from a point on the ground is {ang} degrees. Find the distance of the point from the foot of the tower.",
            f"एक मीनार {H} मीटर ऊँची है। भूमि पर एक बिंदु से उसके शिखर का उन्नयन कोण {ang} डिग्री है। बिंदु की मीनार के आधार से दूरी ज्ञात कीजिए।",
            f"{fn(dist)} m",dn(f"{fn(dist)} m",[f"{fn(dist+5)} m",f"{fn(dist-5)} m",f"{fn(H*2)} m",f"{fn(dist+10)} m"]),'maths.trigonometry.trigonometry_problems',
            [f"Step 1: tan {ang} = {H}/distance.",f"Step 2: Distance = {fn(dist)} m."])
    else:
        add(f"The shadow of a tower is {L} m long when the angle of elevation of the Sun is {ang2} degrees. Find the height of the tower.",
            f"जब सूर्य का उन्नयन कोण {ang2} डिग्री है, तो एक मीनार की छाया {L} मीटर लंबी है। मीनार की ऊँचाई ज्ञात कीजिए।",
            f"{fn(ht)} m",dn(f"{fn(ht)} m",[f"{fn(ht+5)} m",f"{fn(ht-5)} m",f"{fn(L)} m",f"{fn(ht+10)} m"]),'maths.trigonometry.trigonometry_problems',
            [f"Step 1: Height = shadow x tan {ang2}.",f"Step 2: = {fn(ht)} m."])

    # 22 statistics
    arr=[(12,15,18,21,24),(20,24,28,32,36),(5,10,15,20,25),(11,13,15,17,19),(30,35,40,45,50)][s]
    mean=sum(arr)//5
    med=[(12,15,18,21,24,27,30),(20,24,28,32,36,40,44),(5,10,15,20,25,30,35),(11,13,15,17,19,21,23),(30,35,40,45,50,55,60)][s]
    if s%2==0:
        add(f"Find the mean of the observations {', '.join(map(str,arr))}.",
            f"प्रेक्षणों {', '.join(map(str,arr))} का माध्य ज्ञात कीजिए।",
            str(mean),dn(mean,[mean+2,mean-2,mean+4]),'maths.statistics.statistics_problems',
            [f"Step 1: Sum = {sum(arr)}.",f"Step 2: Mean = {sum(arr)}/5 = {mean}."])
    else:
        m=med[3]
        add(f"Find the median of the observations {', '.join(map(str,med))}.",
            f"प्रेक्षणों {', '.join(map(str,med))} का माध्यक ज्ञात कीजिए।",
            str(m),dn(m,[m+2,m-2,m+4]),'maths.statistics.statistics_problems',
            [f"Step 1: Observations ascending order me hain.",f"Step 2: 4th observation {m} median hai."])

    # 23 probability
    red,blue=[(5,3),(7,5),(4,6),(9,3),(6,4)][s]
    tot=red+blue
    if s%2==0:
        add(f"A bag contains {red} red and {blue} blue balls. One ball is drawn at random. Find the probability that it is red.",
            f"एक थैले में {red} लाल और {blue} नीली गेंदें हैं। एक गेंद यादृच्छया निकाली जाती है। उसके लाल होने की प्रायिकता ज्ञात कीजिए।",
            str(Fraction(red,tot)),[str(Fraction(blue,tot)),str(Fraction(red,tot+1)),"1/2"],'maths.probability.probability_problems',
            [f"Step 1: Total balls = {tot}.",f"Step 2: P(red) = {red}/{tot}."])
    else:
        add(f"A bag has {red} red and {blue} blue balls. A ball is drawn at random. What is the probability that it is not blue?",
            f"एक थैले में {red} लाल और {blue} नीली गेंदें हैं। एक गेंद यादृच्छया निकाली जाती है। उसके नीली न होने की प्रायिकता क्या है?",
            str(Fraction(red,tot)),[str(Fraction(blue,tot)),str(Fraction(red,tot+1)),str(Fraction(red+1,tot))],'maths.probability.probability_problems',
            [f"Step 1: P(not blue) = P(red).",f"Step 2: = {red}/{tot}."])

    # 24 combinatorics
    n,r=[(6,2),(7,3),(8,2),(5,2),(9,3)][s]
    if s%2==0:
        add(f"A committee of {r} has to be chosen from {n} people. In how many ways can this be done?",
            f"{n} लोगों में से {r} सदस्यों की एक समिति कितने तरीकों से चुनी जा सकती है?",
            str(math.comb(n,r)),dn(math.comb(n,r),[math.comb(n,r)+5,math.comb(n,r)-5,n*r]),'maths.combinatorics.counting_and_arrangements',
            [f"Step 1: Selection = C({n},{r}).",f"Step 2: = {math.comb(n,r)}."])
    else:
        add(f"In how many ways can {n} different books be arranged in a row on a shelf?",
            f"{n} अलग-अलग पुस्तकों को एक पंक्ति में कितने तरीकों से रखा जा सकता है?",
            str(math.factorial(n)),dn(math.factorial(n),[math.factorial(n)+10,math.factorial(n)-10,math.factorial(n-1)]),'maths.combinatorics.counting_and_arrangements',
            [f"Step 1: Arrangements = {n}!.",f"Step 2: = {math.factorial(n)}."])

    # 25 number system
    d,nums=[(11,[1001,1332,14642,1728]),(12,[1440,1730,2166,2025]),(15,[1125,1352,1577,1820]),(18,[1296,1450,1625,1730]),(24,[1440,1206,1682,1802])][s]
    good=[x for x in nums if x%d==0][0]
    if s%2==0:
        add(f"Which of the following numbers is exactly divisible by {d}? {', '.join(map(str,nums))}",
            f"निम्नलिखित में से कौन-सी संख्या {d} से पूर्णतः विभाज्य है? {', '.join(map(str,nums))}",
            str(good),[str(x) for x in nums if x!=good],'maths.number_system.number_system_problems',
            [f"Step 1: {good}/{d} = {good//d}.",f"Step 2: Baaki sankhyaon me shesh bachta hai."])
    else:
        add(f"Find the smallest number among the following that is divisible by {d}: {', '.join(map(str,nums))}",
            f"निम्नलिखित में से {d} से विभाज्य सबसे छोटी संख्या ज्ञात कीजिए: {', '.join(map(str,nums))}",
            str(min([x for x in nums if x%d==0])),[str(x) for x in nums if x%d!=0],'maths.number_system.number_system_problems',
            [f"Step 1: Har sankhya ko {d} se divide karein.",f"Step 2: Sabse chhoti divisible sankhya {min([x for x in nums if x%d==0])} hai."])

    # 26 HCF LCM
    h,L,one=[(16,480,32),(12,720,48),(18,900,36),(24,1080,120),(15,600,75)][s]
    other=h*L//one
    if s%2==0:
        add(f"The HCF of two numbers is {h} and their LCM is {L}. If one number is {one}, find the other number.",
            f"दो संख्याओं का HCF {h} और LCM {L} है। यदि एक संख्या {one} है, तो दूसरी संख्या ज्ञात कीजिए।",
            str(other),dn(other,[other+10,other-10,other*2]),'maths.hcf_and_lcm.hcf_and_lcm_problems',
            [f"Step 1: Other = HCF x LCM / given number.",f"Step 2: = {other}."])
    else:
        add(f"The product of two numbers is {h*L} and their HCF is {h}. Find their LCM.",
            f"दो संख्याओं का गुणनफल {h*L} है और उनका HCF {h} है। उनका LCM ज्ञात कीजिए।",
            str(L),dn(L,[L+12,L-12,L*2]),'maths.hcf_and_lcm.hcf_and_lcm_problems',
            [f"Step 1: HCF x LCM = product.",f"Step 2: LCM = {h*L}/{h} = {L}."])

    # 27 simplification
    a,b,c=[(1,2,3),(2,3,4),(3,4,5),(1,3,4),(2,5,6)][s]
    num=a*b+b*c+c*a; den=a*b*c
    ans=f"{num}/{den}"
    if s%2==0:
        add(f"Simplify: 1/{a} + 1/{b} + 1/{c}",
            f"सरल कीजिए: 1/{a} + 1/{b} + 1/{c}",
            ans,[f"{num+1}/{den}",f"{num}/{den+1}",f"1/{a+b+c}"],'maths.arithmetic.arithmetic_problems',
            [f"Step 1: LCM = {den}.",f"Step 2: = {ans}."])
    else:
        add(f"Find the value of 1/{a} + 1/{b} + 1/{c}.",
            f"1/{a} + 1/{b} + 1/{c} का मान ज्ञात कीजिए।",
            ans,[f"{num+1}/{den}",f"{num}/{den+1}",f"1/{a+b+c}"],'maths.arithmetic.arithmetic_problems',
            [f"Step 1: Saman har banayein.",f"Step 2: = {ans}."])

    # 28 average speed
    u,v=[(20,30),(30,60),(40,60),(12,24),(10,15)][s]
    av=2*u*v//(u+v)
    if s%2==0:
        add(f"A car covers a certain distance at {u} km/h and returns along the same route at {v} km/h. Find its average speed for the whole journey.",
            f"एक कार कुछ दूरी {u} किमी/घंटा की चाल से तय करती है और उसी मार्ग से {v} किमी/घंटा की चाल से वापस आती है। पूरी यात्रा की औसत चाल ज्ञात कीजिए।",
            f"{av} km/h",dn(f"{av} km/h",[f"{av+5} km/h",f"{av-5} km/h",f"{av+8} km/h",f"{(u+v)//2} km/h"]),'maths.arithmetic.arithmetic_problems',
            [f"Step 1: Average speed = 2uv/(u+v).",f"Step 2: = {av} km/h."])
    else:
        add(f"Find the average speed of a journey in which equal distances are covered at {u} km/h and {v} km/h.",
            f"उस यात्रा की औसत चाल ज्ञात कीजिए जिसमें बराबर दूरियाँ {u} किमी/घंटा और {v} किमी/घंटा की चाल से तय की जाती हैं।",
            f"{av} km/h",dn(f"{av} km/h",[f"{av+5} km/h",f"{av-5} km/h",f"{av+8} km/h",f"{(u+v)//2} km/h"]),'maths.arithmetic.arithmetic_problems',
            [f"Step 1: Harmonic mean = 2uv/(u+v).",f"Step 2: = {av} km/h."])

    # 29 successive discount equivalent
    d1,d2=[(20,10),(25,20),(30,20),(15,10),(40,25)][s]
    eq=d1+d2-d1*d2/100
    if s%2==0:
        add(f"Two successive discounts of {d1}% and {d2}% are given on an article. What single discount is equivalent to them?",
            f"किसी वस्तु पर {d1}% और {d2}% की दो क्रमिक छूटें दी जाती हैं। इनके समतुल्य एकल छूट क्या है?",
            f"{fn(eq)}%",dn(f"{fn(eq)}%",[f"{fn(eq+2)}%",f"{fn(eq-2)}%",f"{fn(eq+4)}%",f"{d1+d2}%"]),'maths.discount.discount_problems',
            [f"Step 1: Equivalent = d1 + d2 - d1d2/100.",f"Step 2: = {fn(eq)}%."])
    else:
        add(f"What single discount is equivalent to two successive discounts of {d1}% and {d2}%?",
            f"{d1}% और {d2}% की दो क्रमिक छूटों के समतुल्य एकल छूट क्या होगी?",
            f"{fn(eq)}%",dn(f"{fn(eq)}%",[f"{fn(eq+2)}%",f"{fn(eq-2)}%",f"{fn(eq+4)}%",f"{d1+d2}%"]),'maths.discount.discount_problems',
            [f"Step 1: Net discount = {d1} + {d2} - {d1}x{d2}/100.",f"Step 2: = {fn(eq)}%."])

    # 30 SI rate from doubling
    T=[5,10,4,20,25][s]
    rate=100//T
    if s%2==0:
        add(f"A sum of money doubles itself in {T} years at simple interest. Find the annual rate of interest.",
            f"कोई राशि साधारण ब्याज पर {T} वर्षों में दोगुनी हो जाती है। वार्षिक ब्याज दर ज्ञात कीजिए।",
            f"{rate}%",dn(f"{rate}%",[f"{rate+2}%",f"{rate-2}%",f"{100//(T+1)}%"]),'maths.simple_interest.simple_interest_problems',
            [f"Step 1: Interest = principal in {T} years.",f"Step 2: Rate = 100/{T} = {rate}% per annum."])
    else:
        add(f"At what annual rate of simple interest will a sum double itself in {T} years?",
            f"किस वार्षिक साधारण ब्याज दर से कोई राशि {T} वर्षों में दोगुनी होगी?",
            f"{rate}%",dn(f"{rate}%",[f"{rate+2}%",f"{rate-2}%",f"{100//(T+1)}%"]),'maths.simple_interest.simple_interest_problems',
            [f"Step 1: 100 = R x {T}.",f"Step 2: R = {rate}%."])
    return Q

KEYS=set(json.load(open('revision/topic_tags.json'))['tags'])
os.makedirs(OUT,exist_ok=True)
for s in range(5):
    Q=build_set(s)
    assert len(Q)==30,(s,len(Q))
    off=(s*6)%30
    Q=Q[off:]+Q[:off]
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
        out.append(dict(p_id=f"rrb_ntpcgrad_math_s{s+1}_{i:02d}",qe=item['qe'],qh=item['qh'],oe=opts,oh=opts,a=idx,e=e,topic_tag=item['tag']))
    p=f"{OUT}/set{s+1}.json"
    json.dump(out,open(p,'w'),ensure_ascii=False,indent=2); open(p,'a').write('\n')
    print(p,len(out))
