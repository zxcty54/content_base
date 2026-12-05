import json, os, re, math
from decimal import Decimal
from fractions import Fraction

OUT='sectional_mock/ssc/gd/mathematics'

def fnum(v):
    if isinstance(v,float):
        if abs(v-round(v))<1e-9: return str(int(round(v)))
        s=f"{v:.4f}".rstrip('0').rstrip('.')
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

def pick(pool,correct,k=3):
    out=[]
    for x in pool:
        if x!=correct and x not in out: out.append(x)
    assert len(out)>=k,(pool,correct)
    return out[:k]

def build_set(s):
    Q=[]
    def add(qe,qh,ans,dist,tag,steps):
        Q.append(dict(qe=qe,qh=qh,ans=ans,dist=list(dist),tag=tag,steps=steps))

    # 1. BODMAS simplification
    expr=['84 + 39 - 47 + (28 + 16) x 2 - 63','96 - 38 + 14 x 3 - 72 / 6 + (9 of 4)',
          '72 + 58 - 46 + (33 + 19) x 2 - 81','63 - 27 + 15 x 2 - 48 / 8 + (12 of 3)',
          '91 + 46 - 68 + (24 + 37) x 2 - 57'][s]
    e=expr.replace(' x ','*').replace(' / ','//').replace(' of ','*')
    val=eval(e)
    assert isinstance(val,int) or float(val).is_integer()
    val=int(val)
    add(f"Simplify: {expr} = ?",f"सरल कीजिए: {expr} = ?",str(val),dnum(val,[4,-4,8]),
        'maths.arithmetic.arithmetic_problems',
        ["Step 1: BODMAS ke anusaar pehle bracket, phir x aur /, phir + aur -.",
         f"Step 2: {expr} = {val}."])

    # 2. decimals
    exprs=['0.5 x 0.3 + 0.9 - 0.55','420 + 42.005 + 4.2005 + 0.42005','1.2 x 0.4 + 2.75 - 0.35',
           '0.8 x 0.25 + 1.6 - 0.45','0.625 / 0.00625'][s]
    expr=exprs
    if '/' in expr:
        a,b=[Decimal(x.strip()) for x in expr.split('/')]
        vald=a/b
    else:
        e=expr.replace(' x ','*')
        vald=Decimal(str(eval(e)))
    vald=vald.normalize()
    val=format(vald,'f')
    add(f"Simplify: {expr} = ?",f"सरल कीजिए: {expr} = ?",val,
        [x for x in ['0.5','0.55','0.65','10','100','1000','2.88','2.78','1.35','1.45','466.62555','466.62055'] if x!=val][:3],
        'maths.arithmetic.arithmetic_problems',
        ["Step 1: Dashamlav ke sthaan gin kar sawdhaani se jod-ghatao karo.",
         f"Step 2: Uttar = {val}."])

    # 3. fraction comparison
    opts=[[['8/15','21/40','14/27','4/7'],['5/9','7/12','3/5','9/16'],
           ['11/16','13/20','7/10','15/22'],['6/11','9/17','5/8','13/21'],
           ['17/25','11/16','13/19','19/28']][s]][0]
    grp=[0,1,2,0,1][s]
    fv=lambda x: Fraction(int(x.split('/')[0]),int(x.split('/')[1]))
    if grp==0:
        ans=max(opts,key=fv)
        add(f"Which of the following fractions is the greatest? {', '.join(opts)}",
            f"निम्नलिखित में से कौन-सी भिन्न सबसे बड़ी है? {', '.join(opts)}",
            ans,[x for x in opts if x!=ans][:3],'maths.arithmetic.arithmetic_problems',
            ["Step 1: Har bhinn ka dashamlav maan nikalo.",
             f"Step 2: Sabse bada maan {ans} ka hai."])
    elif grp==1:
        ans=min(opts,key=fv)
        add(f"Which of the following fractions is the smallest? {', '.join(opts)}",
            f"निम्नलिखित में से कौन-सी भिन्न सबसे छोटी है? {', '.join(opts)}",
            ans,[x for x in opts if x!=ans][:3],'maths.arithmetic.arithmetic_problems',
            ["Step 1: Har bhinn ka dashamlav maan nikalo.",
             f"Step 2: Sabse chhota maan {ans} ka hai."])
    else:
        asc=sorted(opts,key=fv)
        ans=' < '.join(asc)
        pool=[]
        for k in range(3):
            t=asc[:]
            t[k],t[k+1]=t[k+1],t[k]
            pool.append(' < '.join(t))
        add(f"Arrange the following fractions in ascending order: {', '.join(opts)}",
            f"निम्नलिखित भिन्नों को आरोही क्रम में व्यवस्थित कीजिए: {', '.join(opts)}",
            ans,pick(pool,ans),'maths.arithmetic.arithmetic_problems',
            ["Step 1: Har bhinn ka dashamlav maan nikalo.",
             f"Step 2: Arohi kram = {ans}."])

    # 4. square roots
    vals=[(90.25,6.25,2.25,0.25),(72.25,12.25,4.00,0.64),(56.25,9.00,1.44,0.36),(110.25,16.00,6.25,0.81),(42.25,4.00,2.56,0.16)][s]
    grp=[0,1,2,0,1][s]
    roots=[math.sqrt(v) for v in vals]
    if grp==0:
        tot=roots[0]+roots[1]-roots[2]+roots[3]
        ans=fnum(round(tot,2))
        add("Simplify: sqrt({}) + sqrt({}) - sqrt({}) + sqrt({}) = ?".format(*[fnum(v) for v in vals]),
            "सरल कीजिए: sqrt({}) + sqrt({}) - sqrt({}) + sqrt({}) = ?".format(*[fnum(v) for v in vals]),
            ans,[fnum(round(tot+1,2)),fnum(round(tot-1,2)),fnum(round(tot+2,2))],'maths.arithmetic.arithmetic_problems',
            ["Step 1: Har perfect square ka vargmul nikalo.",
             f"Step 2: Yog-phal = {ans}."])
    elif grp==1:
        tot=roots[1]+roots[2]
        ans=fnum(round(tot,2))
        add(f"Simplify: sqrt({fnum(vals[1])}) + sqrt({fnum(vals[2])}) = ?",
            f"सरल कीजिए: sqrt({fnum(vals[1])}) + sqrt({fnum(vals[2])}) = ?",
            ans,[fnum(round(tot+1,2)),fnum(round(tot-1,2)),fnum(round(tot+2,2))],'maths.arithmetic.arithmetic_problems',
            ["Step 1: Dono perfect squares ka vargmul nikalo.",
             f"Step 2: {fnum(roots[1])} + {fnum(roots[2])} = {ans}."])
    else:
        tot=roots[0]-roots[1]+roots[3]
        ans=fnum(round(tot,2))
        add(f"Simplify: sqrt({fnum(vals[0])}) - sqrt({fnum(vals[1])}) + sqrt({fnum(vals[3])}) = ?",
            f"सरल कीजिए: sqrt({fnum(vals[0])}) - sqrt({fnum(vals[1])}) + sqrt({fnum(vals[3])}) = ?",
            ans,[fnum(round(tot+1,2)),fnum(round(tot-1,2)),fnum(round(tot+2,2))],'maths.arithmetic.arithmetic_problems',
            ["Step 1: Har perfect square ka vargmul nikalo.",
             f"Step 2: {fnum(roots[0])} - {fnum(roots[1])} + {fnum(roots[3])} = {ans}."])

    # 5. percentage
    p,total=[(40,500),(30,420),(25,640),(45,800),(60,250)][s]
    left=total*(100-p)//100
    if s%2==0:
        add(f"{p}% of {total} eggs are rotten. How many eggs are NOT rotten?",
            f"{total} अंडों में से {p}% सड़े हुए हैं। कितने अंडे सड़े नहीं हैं?",
            str(left),dnum(left,[10,-10,20]),'maths.percentage.percentage_problems',
            [f"Step 1: Sade ande = {p}% of {total} = {total*p//100}.",
             f"Step 2: Bache ande = {total} - {total*p//100} = {left}."])
    else:
        pp,ff=[(0,0),(65,420),(0,0),(60,480),(0,0)][s]
        appeared=ff*100//(100-pp)
        assert appeared*(100-pp)//100==ff
        add(f"In an examination, {pp}% of the candidates passed and {ff} candidates failed. How many candidates appeared for the examination?",
            f"एक परीक्षा में {pp}% उम्मीदवार पास हुए और {ff} उम्मीदवार फेल हुए। परीक्षा में कुल कितने उम्मीदवार शामिल हुए?",
            str(appeared),dnum(appeared,[100,-100,200]),'maths.percentage.percentage_problems',
            [f"Step 1: Fail hue candidates ka pratishat = 100 - {pp} = {100-pp}%.",
             f"Step 2: Kul = {ff} x 100/{100-pp} = {appeared}."])

    # 6. profit/loss
    CP,loss=[(5000,30),(4800,40),(7200,25),(3600,20),(9000,35)][s]
    SP=CP*(100-loss)//100
    if s%2==0:
        add(f"The cost price of an article is Rs. {CP:,} and the loss percentage is {loss}%. What is the selling price?",
            f"एक वस्तु का क्रय मूल्य Rs. {CP:,} है और हानि प्रतिशत {loss}% है। विक्रय मूल्य क्या है?",
            money(SP),dnum(SP,[200,-200,400],money),'maths.profit_and_loss.profit_loss_problems',
            [f"Step 1: SP = CP x (100 - loss%)/100.",
             f"Step 2: {CP:,} x {100-loss}/100 = Rs. {SP:,}."])
    else:
        add(f"The selling price of an article is Rs. {SP:,} and the loss percentage is {loss}%. What is the cost price?",
            f"एक वस्तु का विक्रय मूल्य Rs. {SP:,} है और हानि प्रतिशत {loss}% है। क्रय मूल्य क्या है?",
            money(CP),dnum(CP,[500,-500,1000],money),'maths.profit_and_loss.profit_loss_problems',
            [f"Step 1: CP = SP x 100/(100 - loss%).",
             f"Step 2: {SP:,} x 100/{100-loss} = Rs. {CP:,}."])

    # 7. profit percent from SP:CP
    a,b=[(5,4),(7,5),(9,8),(11,10),(6,5)][s]
    pr=round((a-b)*100/b,2)
    ans=fnum(pr)+'%'
    if s%2==0:
        add(f"The ratio of the selling price of an article to its cost price is {a} : {b}. What is the profit percentage?",
            f"किसी वस्तु के विक्रय मूल्य और क्रय मूल्य का अनुपात {a} : {b} है। लाभ प्रतिशत क्या है?",
            ans,[fnum(pr+5)+'%',fnum(pr-5)+'%',fnum(pr+10)+'%'],'maths.profit_and_loss.profit_loss_problems',
            [f"Step 1: Let SP = {a}x, CP = {b}x.",
             f"Step 2: Profit% = ({a}-{b})/{b} x 100 = {ans}."])
    else:
        cp,sp=[(0,0),(800,920),(0,0),(1250,1375),(0,0)][s]
        pg=(sp-cp)*100//cp
        assert pg*cp==(sp-cp)*100
        add(f"An article is bought for Rs. {cp:,} and sold for Rs. {sp:,}. What is the profit percentage?",
            f"एक वस्तु Rs. {cp:,} में खरीदी जाती है और Rs. {sp:,} में बेची जाती है। लाभ प्रतिशत क्या है?",
            f"{pg}%",dnum(pg,[3,-3,6],lambda v:f"{v}%"),'maths.profit_and_loss.profit_loss_problems',
            [f"Step 1: Labh = {sp:,} - {cp:,} = Rs. {sp-cp:,}.",
             f"Step 2: Labh% = {sp-cp}/{cp} x 100 = {pg}%."])

    # 8. discount
    MP,d=[(9000,40),(7500,20),(6400,25),(12000,15),(4800,30)][s]
    SP=MP*(100-d)//100
    if s%2==0:
        add(f"The marked price of an article is Rs. {MP:,}. A discount of {d}% is given on it. What is the selling price?",
            f"एक वस्तु का अंकित मूल्य Rs. {MP:,} है। उस पर {d}% की छूट दी जाती है। विक्रय मूल्य क्या है?",
            money(SP),dnum(SP,[200,-200,500],money),'maths.discount.discount_problems',
            [f"Step 1: SP = MP x (100 - discount%)/100.",
             f"Step 2: {MP:,} x {100-d}/100 = Rs. {SP:,}."])
    else:
        add(f"After a discount of {d}%, the selling price of an article is Rs. {SP:,}. What is its marked price?",
            f"{d}% की छूट के बाद एक वस्तु का विक्रय मूल्य Rs. {SP:,} है। उसका अंकित मूल्य क्या है?",
            money(MP),dnum(MP,[300,-300,600],money),'maths.discount.discount_problems',
            [f"Step 1: MP = SP x 100/(100 - discount%).",
             f"Step 2: {SP:,} x 100/{100-d} = Rs. {MP:,}."])

    # 9. successive discounts
    d1,d2=[(25,20),(50,30),(10,20),(25,12),(30,20)][s]
    if s%2==1:
        mp_,a1_,a2_=[(0,0,0),(2000,20,10),(0,0,0),(5000,25,20),(0,0,0)][s]
        sp_=mp_*(100-a1_)//100*(100-a2_)//100
        add(f"The marked price of an article is Rs. {mp_:,}. Two successive discounts of {a1_}% and {a2_}% are given on it. What is the selling price?",
            f"एक वस्तु का अंकित मूल्य Rs. {mp_:,} है। उस पर {a1_}% और {a2_}% की दो क्रमिक छूटें दी जाती हैं। विक्रय मूल्य क्या है?",
            money(sp_),dnum(sp_,[100,-100,200],money),'maths.discount.discount_problems',
            [f"Step 1: Pehli chhoot ke baad = {mp_:,} x {100-a1_}/100 = Rs. {mp_*(100-a1_)//100:,}.",
             f"Step 2: Doosri chhoot ke baad = Rs. {sp_:,}."])
        eq=None
    if s%2==0:
        eq=d1+d2-d1*d2/100
    if s%2==0:
        add(f"Two successive discounts of {d1}% and {d2}% are given on an article. What is the net discount?",
            f"किसी वस्तु पर {d1}% और {d2}% की दो क्रमिक छूटें दी जाती हैं। कुल छूट क्या है?",
            fnum(eq)+'%',dnum(eq,[3,-3,6],lambda v:fnum(v)+'%'),'maths.discount.discount_problems',
            [f"Step 1: Net discount = {d1} + {d2} - {d1}x{d2}/100.",
             f"Step 2: = {fnum(eq)}%."])

    # 10. MP as % of CP, SP as % of MP
    mp,sp=[(120,90),(150,80),(140,75),(125,80),(160,70)][s]
    prof=mp*sp/100-100
    ans=fnum(round(prof,2))+'%'
    grp=[0,1,2,0,1][s]
    if grp==0:
        add(f"The marked price of an article is {mp}% of its cost price. Its selling price is {sp}% of the marked price. What is the profit percentage?",
            f"एक वस्तु का अंकित मूल्य उसके क्रय मूल्य का {mp}% है। विक्रय मूल्य अंकित मूल्य का {sp}% है। लाभ प्रतिशत क्या है?",
            ans,dnum(round(prof,2),[5,-5,10],lambda v:fnum(v)+'%'),'maths.profit_and_loss.profit_loss_problems',
            [f"Step 1: Let CP = 100; MP = {mp}; SP = {mp} x {sp}/100 = {fnum(mp*sp/100)}.",
             f"Step 2: Profit% = {fnum(mp*sp/100)} - 100 = {ans}."])
    elif grp==1:
        spv=Fraction(mp*sp,100)
        rr=Fraction(spv,100)
        ans=f"{rr.numerator}:{rr.denominator}"
        add(f"The marked price of an article is {mp}% of its cost price and its selling price is {sp}% of the marked price. What is the ratio of the selling price to the cost price?",
            f"एक वस्तु का अंकित मूल्य क्रय मूल्य का {mp}% है और विक्रय मूल्य अंकित मूल्य का {sp}% है। विक्रय मूल्य और क्रय मूल्य का अनुपात क्या है?",
            ans,[f"{rr.denominator}:{rr.numerator}",f"{mp}:100","100:"+str(sp)],'maths.profit_and_loss.profit_loss_problems',
            [f"Step 1: CP = 100, MP = {mp}, SP = {fnum(float(spv))}.",
             f"Step 2: SP : CP = {ans}."])
    else:
        add(f"The marked price of an article is {mp}% of its cost price. By what percent is the marked price above the cost price?",
            f"एक वस्तु का अंकित मूल्य उसके क्रय मूल्य का {mp}% है। अंकित मूल्य क्रय मूल्य से कितने प्रतिशत अधिक है?",
            f"{mp-100}%",dnum(mp-100,[5,-5,10],lambda v:f"{v}%"),'maths.profit_and_loss.profit_loss_problems',
            [f"Step 1: CP = 100, MP = {mp}.",
             f"Step 2: MP - CP = {mp-100}, isliye {mp-100}% adhik."])

    # 11. ratio division
    ratio,S=[([1,3,5,4],52),([2,3,4,5],70),([3,4,5,6],90),([1,2,4,5],60),([2,5,3,6],80)][s]
    tot=sum(ratio); x=S//tot
    parts=[r*x for r in ratio]
    diff=max(parts)-min(parts)
    if s%2==0:
        add(f"Four numbers are in the ratio {':'.join(map(str,ratio))}. Their sum is {S}. What is the difference between the largest and the smallest number?",
            f"चार संख्याएँ {':'.join(map(str,ratio))} के अनुपात में हैं। उनका योग {S} है। सबसे बड़ी और सबसे छोटी संख्या का अंतर क्या है?",
            str(diff),dnum(diff,[2,-2,4]),'maths.ratio.ratio_and_proportion_problems',
            [f"Step 1: Total parts = {tot}, ek part = {S}/{tot} = {x}.",
             f"Step 2: Sabse badi - sabse chhoti = {max(parts)} - {min(parts)} = {diff}."])
    else:
        r3=[(0,0,0),(2,3,4),(0,0,0),(3,4,5),(0,0,0)][s]
        s3=[0,63,0,96,0][s]
        tot3=sum(r3); x3=s3//tot3
        assert x3*tot3==s3
        parts3=[r*x3 for r in r3]
        add(f"Three numbers are in the ratio {':'.join(map(str,r3))}. Their sum is {s3}. What is the largest number?",
            f"तीन संख्याएँ {':'.join(map(str,r3))} के अनुपात में हैं। उनका योग {s3} है। सबसे बड़ी संख्या क्या है?",
            str(max(parts3)),dnum(max(parts3),[4,-4,8]),'maths.ratio.ratio_and_proportion_problems',
            [f"Step 1: Total parts = {tot3}, ek part = {s3}/{tot3} = {x3}.",
             f"Step 2: Sabse badi sankhya = {max(r3)} x {x3} = {max(parts3)}."])

    # 12. ratio equation
    a,b,p,q=[(4,3,5,2),(5,2,3,1),(3,4,7,3),(6,5,4,2),(2,7,5,3)][s]
    num=b*(p+q); den=a*(p-q); g=math.gcd(num,den)
    ans=f"{num//g}:{den//g}"
    grp=[0,1,2,0,1][s]
    if grp==0:
        add(f"If ({a}x + {b}y) : ({a}x - {b}y) = {p} : {q}, then what is the value of x : y?",
            f"यदि ({a}x + {b}y) : ({a}x - {b}y) = {p} : {q}, तो x : y का मान क्या है?",
            ans,[x for x in ['7:4','4:5','10:3','5:2','14:1','3:4','5:4','2:3'] if x!=ans][:3],'maths.ratio.ratio_and_proportion_problems',
            [f"Step 1: {q}({a}x + {b}y) = {p}({a}x - {b}y).",
             f"Step 2: Hissa badalne par x : y = {ans}."])
    elif grp==1:
        ansf=f"{num//g}/{den//g}"
        add(f"If ({a}x + {b}y) : ({a}x - {b}y) = {p} : {q}, then what is the value of x/y?",
            f"यदि ({a}x + {b}y) : ({a}x - {b}y) = {p} : {q}, तो x/y का मान क्या है?",
            ansf,[f"{den//g}/{num//g}",f"{p}/{q}",f"{q}/{p}"],'maths.ratio.ratio_and_proportion_problems',
            [f"Step 1: {q}({a}x + {b}y) = {p}({a}x - {b}y).",
             f"Step 2: x/y = {ansf}."])
    else:
        m_,n_=[(0,0),(0,0),(7,3),(0,0),(0,0)][s]
        aa,bb=m_+n_,m_-n_; gg=math.gcd(aa,bb)
        ans2=f"{aa//gg}:{bb//gg}"
        add(f"If (x + y) : (x - y) = {m_} : {n_}, then what is the value of x : y?",
            f"यदि (x + y) : (x - y) = {m_} : {n_}, तो x : y का मान क्या है?",
            ans2,[x for x in ['5:2','3:1','4:3','7:2','2:1'] if x!=ans2][:3],'maths.ratio.ratio_and_proportion_problems',
            [f"Step 1: {n_}(x + y) = {m_}(x - y).",
             f"Step 2: Hissa badalne par x : y = {ans2}."])

    # 13. proportion
    a0,a1,a2=[(3,40,12),(5,36,10),(2,45,8),(7,40,14),(4,60,9)][s]
    grp=[0,1,2,0,1][s]
    if grp==0:
        assert (a1*a2)%20==0,(s,a1,a2)
        x=a1*a2//20-a0
        add(f"If (x + {a0}) : {a1} :: {a2} : 20, then what is the value of x?",
            f"यदि (x + {a0}) : {a1} :: {a2} : 20, तो x का मान क्या है?",
            str(x),dnum(x,[2,-2,4]),'maths.ratio.ratio_and_proportion_problems',
            [f"Step 1: (x + {a0}) x 20 = {a1} x {a2}.",
             f"Step 2: x + {a0} = {a1*a2//20}; x = {x}."])
    elif grp==1:
        assert (a1*a2)%20==0
        x=a1*a2//20+a0
        add(f"If (x - {a0}) : {a1} :: {a2} : 20, then what is the value of x?",
            f"यदि (x - {a0}) : {a1} :: {a2} : 20, तो x का मान क्या है?",
            str(x),dnum(x,[2,-2,4]),'maths.ratio.ratio_and_proportion_problems',
            [f"Step 1: (x - {a0}) x 20 = {a1} x {a2}.",
             f"Step 2: x - {a0} = {a1*a2//20}; x = {x}."])
    else:
        p_,q_,r_=[(0,0,0),(0,0,0),(8,12,15),(0,0,0),(0,0,0)][s]
        x=p_*r_//q_
        assert x*q_==p_*r_
        add(f"If {p_} : {q_} :: x : {r_}, then what is the value of x?",
            f"यदि {p_} : {q_} :: x : {r_}, तो x का मान क्या है?",
            str(x),dnum(x,[2,-2,4]),'maths.ratio.ratio_and_proportion_problems',
            [f"Step 1: {p_} x {r_} = {q_} x x.",
             f"Step 2: x = {p_} x {r_}/{q_} = {x}."])

    # 14. average / excluded number
    n,avg,new=[(8,45,42),(10,52,50),(12,38,36),(6,64,60),(9,47,45)][s]
    excl=n*avg-(n-1)*new
    if s%2==0:
        add(f"The average of {n} numbers is {avg}. When one number is excluded, the average of the remaining numbers becomes {new}. What is the excluded number?",
            f"{n} संख्याओं का औसत {avg} है। एक संख्या हटाने पर शेष संख्याओं का औसत {new} हो जाता है। हटाई गई संख्या क्या है?",
            str(excl),dnum(excl,[5,-5,10]),'maths.average.average_problems',
            [f"Step 1: Kul yog = {n} x {avg} = {n*avg}.",
             f"Step 2: Hataayi sankhya = {n*avg} - {(n-1)*new} = {excl}."])
    else:
        nn,aa,xx,yy=[(0,0,0,0),(8,45,30,70),(0,0,0,0),(6,64,40,100),(0,0,0,0)][s]
        na=aa+(yy-xx)//nn
        assert (yy-xx)%nn==0
        add(f"The average of {nn} numbers is {aa}. If the number {xx} is replaced by {yy}, what is the new average?",
            f"{nn} संख्याओं का औसत {aa} है। यदि संख्या {xx} को {yy} से बदल दिया जाए, तो नया औसत क्या होगा?",
            str(na),dnum(na,[3,-3,5]),'maths.average.average_problems',
            [f"Step 1: Yog me badhotri = {yy} - {xx} = {yy-xx}.",
             f"Step 2: Naya average = {aa} + {yy-xx}/{nn} = {na}."])

    # 15. average speed three equal distances
    sp=[(10,30,60),(15,30,10),(12,24,8),(20,30,60),(5,15,30)][s]
    grp=[0,1,2,0,1][s]
    if grp==0:
        av=3/(sum(Fraction(1,v) for v in sp))
        assert av.denominator==1,(s,sp,av)
        av=int(av)
        add(f"A car travels three equal distances at the speeds of {sp[0]} km/h, {sp[1]} km/h and {sp[2]} km/h respectively. What is its average speed for the whole journey?",
            f"एक कार तीन समान दूरियाँ क्रमशः {sp[0]} किमी/घंटा, {sp[1]} किमी/घंटा और {sp[2]} किमी/घंटा की चाल से तय करती है। पूरी यात्रा की औसत चाल क्या है?",
            f"{av} km/h",dnum(av,[5,-5,10],lambda v:f"{v} km/h"),'maths.average.average_problems',
            ["Step 1: Barabar doori ho to average = 3/(1/v1 + 1/v2 + 1/v3).",
             f"Step 2: Average = {av} km/h."])
    elif grp==1:
        u_,v_=[(0,0),(15,30),(0,0),(0,0),(5,15)][s]
        val2=2*u_*v_/(u_+v_)
        val=fnum(round(val2,2))
        add(f"A car covers two equal distances at the speeds of {u_} km/h and {v_} km/h respectively. What is its average speed for the whole journey?",
            f"एक कार दो समान दूरियाँ क्रमशः {u_} किमी/घंटा और {v_} किमी/घंटा की चाल से तय करती है। पूरी यात्रा की औसत चाल क्या है?",
            f"{val} km/h",[fnum(round(val2+2,2))+' km/h',fnum(round(val2-2,2))+' km/h',fnum(round(val2+5,2))+' km/h'],'maths.average.average_problems',
            ["Step 1: Do barabar doori par average = 2uv/(u+v).",
             f"Step 2: 2 x {u_} x {v_}/({u_}+{v_}) = {val} km/h."])
    else:
        d1_,s1_,d2_,s2_=[(0,0,0,0),(0,0,0,0),(120,40,180,60),(0,0,0,0),(0,0,0,0)][s]
        t1_,t2_=d1_//s1_,d2_//s2_
        av3=(d1_+d2_)//(t1_+t2_)
        add(f"A car travels {d1_} km at {s1_} km/h and then {d2_} km at {s2_} km/h. What is its average speed for the whole journey?",
            f"एक कार {d1_} किमी की दूरी {s1_} किमी/घंटा की चाल से और फिर {d2_} किमी की दूरी {s2_} किमी/घंटा की चाल से तय करती है। पूरी यात्रा की औसत चाल क्या है?",
            f"{av3} km/h",dnum(av3,[5,-5,10],lambda v:f"{v} km/h"),'maths.average.average_problems',
            [f"Step 1: Samay = {d1_}/{s1_} + {d2_}/{s2_} = {t1_+t2_} ghante.",
             f"Step 2: Average = {d1_+d2_}/{t1_+t2_} = {av3} km/h."])

    # 16. work together
    a,b=[(12,24),(18,36),(20,30),(15,60),(16,48)][s]
    t=Fraction(a*b,a+b)
    assert t.denominator==1
    if s%2==0:
        add(f"A alone can complete a work in {a} days and B alone can complete it in {b} days. Working together, in how many days will they complete the work?",
            f"A अकेले एक काम {a} दिन में और B अकेले {b} दिन में पूरा कर सकता है। साथ मिलकर वे काम कितने दिन में पूरा करेंगे?",
            f"{int(t)} days",dnum(int(t),[2,-2,4],lambda v:f"{v} days"),'maths.time_and_work.time_and_work_problems',
            [f"Step 1: Ek din ka kaam = 1/{a} + 1/{b}.",
             f"Step 2: Samay = {a}x{b}/({a}+{b}) = {int(t)} din."])
    else:
        add(f"A and B together can complete a work in {int(t)} days, while A alone can complete it in {a} days. In how many days can B alone complete the work?",
            f"A और B मिलकर एक काम {int(t)} दिन में पूरा कर सकते हैं, जबकि A अकेले उसे {a} दिन में पूरा कर सकता है। B अकेले वह काम कितने दिन में पूरा करेगा?",
            f"{b} days",dnum(b,[3,-3,6],lambda v:f"{v} days"),'maths.time_and_work.time_and_work_problems',
            [f"Step 1: 1/{int(t)} - 1/{a} = 1/{b}.",
             f"Step 2: B akela {b} din me kaam karega."])

    # 17. more persons
    p1,d1,p2=[(18,45,12),(12,30,6),(20,36,4),(15,40,5),(24,50,6)][s]
    t=p1*d1//(p1+p2)
    if s%2==0:
        add(f"{p1} persons can complete a work in {d1} days. If {p2} more persons join them from the beginning, in how many days will the work be completed?",
            f"{p1} व्यक्ति एक काम {d1} दिन में पूरा कर सकते हैं। यदि शुरू से ही {p2} व्यक्ति और उनके साथ जुड़ जाएँ, तो काम कितने दिन में पूरा होगा?",
            f"{t} days",dnum(t,[3,-3,6],lambda v:f"{v} days"),'maths.time_and_work.time_and_work_problems',
            [f"Step 1: Kul kaam = {p1} x {d1} = {p1*d1} person-days.",
             f"Step 2: Samay = {p1*d1}/{p1+p2} = {t} din."])
    else:
        m1,h1,dd1,m2,h2=[(0,0,0,0,0),(12,8,15,10,9),(0,0,0,0,0),(15,6,12,12,9),(0,0,0,0,0)][s]
        tot_work=m1*h1*dd1
        assert tot_work%(m2*h2)==0
        days=tot_work//(m2*h2)
        add(f"{m1} men working {h1} hours a day can finish a work in {dd1} days. How many days will {m2} men working {h2} hours a day take to finish the same work?",
            f"{m1} आदमी प्रतिदिन {h1} घंटे काम करके एक काम {dd1} दिन में पूरा करते हैं। वही काम {m2} आदमी प्रतिदिन {h2} घंटे काम करके कितने दिन में पूरा करेंगे?",
            f"{days} days",dnum(days,[2,-2,4],lambda v:f"{v} days"),'maths.time_and_work.time_and_work_problems',
            [f"Step 1: Kul kaam = {m1} x {h1} x {dd1} = {tot_work} man-hours.",
             f"Step 2: Din = {tot_work}/({m2} x {h2}) = {days}."])

    # 18. pipes with drain
    a,b,c=[(12,18,9),(8,24,12),(12,6,5),(30,20,15),(24,12,9)][s]
    net=Fraction(1,a)+Fraction(1,b)-Fraction(1,c)
    t=1/net
    assert t.denominator==1
    if s%2==0:
        add(f"Two pipes can fill a tank in {a} hours and {b} hours respectively, while a third pipe can empty the full tank in {c} hours. If all three pipes are opened together when the tank is empty, in how many hours will the tank be filled?",
            f"दो पाइप एक टंकी को क्रमशः {a} घंटे और {b} घंटे में भर सकते हैं, जबकि तीसरा पाइप भरी टंकी को {c} घंटे में खाली कर सकता है। खाली टंकी में तीनों पाइप एक साथ खोलने पर टंकी कितने घंटे में भरेगी?",
            f"{int(t)} hours",dnum(int(t),[4,-4,8],lambda v:f"{v} hours"),'maths.pipes_and_cisterns.pipes_and_cisterns_problems',
            [f"Step 1: Ek ghante ka net kaam = 1/{a} + 1/{b} - 1/{c}.",
             f"Step 2: Samay = {int(t)} ghante."])
    else:
        p1,p2=[(0,0),(12,6),(0,0),(20,30),(0,0)][s]
        tt=Fraction(p1*p2,p1+p2)
        assert tt.denominator==1
        add(f"Two pipes can fill a tank in {p1} hours and {p2} hours respectively. If both pipes are opened together, in how many hours will the tank be filled?",
            f"दो पाइप एक टंकी को क्रमशः {p1} घंटे और {p2} घंटे में भर सकते हैं। दोनों पाइप एक साथ खोलने पर टंकी कितने घंटे में भरेगी?",
            f"{int(tt)} hours",dnum(int(tt),[1,-1,2],lambda v:f"{v} hours"),'maths.pipes_and_cisterns.pipes_and_cisterns_problems',
            [f"Step 1: Ek ghante ka kaam = 1/{p1} + 1/{p2}.",
             f"Step 2: Samay = {p1} x {p2}/({p1} + {p2}) = {int(tt)} ghante."])

    # 19. train pole + platform
    t1,t2,plat=[(20,40,400),(15,35,400),(10,30,500),(12,30,360),(18,42,480)][s]
    # L = v*t1 ; L+plat = v*t2 -> v = plat/(t2-t1)
    v=plat//(t2-t1); L=v*t1; kmh=v*18//5
    if s%2==0:
        add(f"A train crosses a standing pole in {t1} seconds and a platform {plat} m long in {t2} seconds. What is the speed of the train?",
            f"एक ट्रेन खड़े खंभे को {t1} सेकंड में और {plat} मीटर लंबे प्लेटफॉर्म को {t2} सेकंड में पार करती है। ट्रेन की चाल क्या है?",
            f"{kmh} km/h",dnum(kmh,[9,-9,18],lambda v:f"{v} km/h"),'maths.train.train_speed_problems',
            [f"Step 1: Platform ki extra doori {plat} m, extra samay {t2-t1} s => speed = {v} m/s.",
             f"Step 2: {v} x 18/5 = {kmh} km/h."])
    else:
        L1,L2,v1,v2=[(0,0,0,0),(120,180,54,36),(0,0,0,0),(140,160,50,22),(0,0,0,0)][s]
        rel=(v1+v2)*5//18
        sec=(L1+L2)//rel
        add(f"Two trains of lengths {L1} m and {L2} m are running towards each other at {v1} km/h and {v2} km/h respectively. How long will they take to cross each other?",
            f"{L1} मीटर और {L2} मीटर लंबी दो ट्रेनें क्रमशः {v1} किमी/घंटा और {v2} किमी/घंटा की चाल से एक-दूसरे की ओर चल रही हैं। वे एक-दूसरे को पार करने में कितना समय लेंगी?",
            f"{sec} seconds",dnum(sec,[2,-2,4],lambda v:f"{v} seconds"),'maths.train.train_speed_problems',
            [f"Step 1: Saapeksh chaal = ({v1} + {v2}) x 5/18 = {rel} m/s.",
             f"Step 2: Samay = ({L1} + {L2})/{rel} = {sec} seconds."])

    # 20. boats
    D,u,dn=[(48,4,3),(60,6,4),(72,6,4),(40,5,4),(90,9,6)][s]
    up=D/u; down=D/dn; stream=(down-up)/2
    if s%2==0:
        add(f"A boat covers {D} km upstream in {u} hours and the same distance downstream in {dn} hours. What is the speed of the stream?",
            f"एक नाव {D} किमी धारा के विपरीत {u} घंटे में और वही दूरी धारा के साथ {dn} घंटे में तय करती है। धारा की चाल क्या है?",
            f"{fnum(stream)} km/h",dnum(stream,[1,-1,2],lambda v:f"{fnum(v)} km/h"),'maths.boats_and_streams.boat_stream_problems',
            [f"Step 1: Upstream = {fnum(up)}, downstream = {fnum(down)} km/h.",
             f"Step 2: Stream = ({fnum(down)} - {fnum(up)})/2 = {fnum(stream)} km/h."])
    else:
        still,flow,dist=[(0,0,0),(12,3,45),(0,0,0),(10,2,48),(0,0,0)][s]
        tt=dist//(still+flow)
        assert tt*(still+flow)==dist
        add(f"The speed of a boat in still water is {still} km/h and the speed of the stream is {flow} km/h. How much time will the boat take to cover {dist} km downstream?",
            f"शांत जल में नाव की चाल {still} किमी/घंटा है और धारा की चाल {flow} किमी/घंटा है। नाव को {dist} किमी धारा के साथ जाने में कितना समय लगेगा?",
            f"{tt} hours",dnum(tt,[1,-1,2],lambda v:f"{v} hours"),'maths.boats_and_streams.boat_stream_problems',
            [f"Step 1: Downstream speed = {still} + {flow} = {still+flow} km/h.",
             f"Step 2: Samay = {dist}/{still+flow} = {tt} ghante."])

    # 21. LCM/HCF relation (which can be HCF)
    lcm,opts,ans=[(84,['12','16','18','24'],'12'),(72,['16','20','24','28'],'24'),(90,['18','20','25','35'],'18'),
                  (120,['25','30','36','45'],'30'),(150,['20','25','35','45'],'25')][s]
    if s%2==0:
        add(f"The LCM of two numbers is {lcm}. Which of the following can be their HCF? {', '.join(opts)}",
            f"दो संख्याओं का LCM {lcm} है। निम्नलिखित में से कौन उनका HCF हो सकता है? {', '.join(opts)}",
            ans,[x for x in opts if x!=ans][:3],'maths.hcf_and_lcm.hcf_and_lcm_problems',
            [f"Step 1: HCF hamesha LCM ko poori tarah divide karta hai.",
             f"Step 2: {lcm} sirf {ans} se divide hota hai, isliye HCF = {ans}."])
    else:
        hh,ll,aa=[(0,0,0),(6,180,36),(0,0,0),(12,240,48),(0,0,0)][s]
        bb=hh*ll//aa
        assert bb*aa==hh*ll
        add(f"The HCF of two numbers is {hh} and their LCM is {ll}. If one of the numbers is {aa}, what is the other number?",
            f"दो संख्याओं का HCF {hh} और LCM {ll} है। यदि उनमें से एक संख्या {aa} है, तो दूसरी संख्या क्या है?",
            str(bb),dnum(bb,[6,-6,12]),'maths.hcf_and_lcm.hcf_and_lcm_problems',
            [f"Step 1: Dono sankhyaon ka guna = HCF x LCM = {hh*ll}.",
             f"Step 2: Doosri sankhya = {hh*ll}/{aa} = {bb}."])

    # 22. LCM of numbers
    nums,ans=[([12,15,20],60),([8,12,18],72),([10,15,25],150),([6,9,15],90),([14,21,35],210)][s]
    grp=[0,1,2,0,1][s]
    if grp==0:
        lq=("Find the LCM of " if s%2==0 else "Determine the LCM of ")
        lh=("" if s%2==0 else "")
        add(lq+f"{', '.join(map(str,nums))}." if s%2==0 else lq+f"{', '.join(map(str,nums))}.",f"{', '.join(map(str,nums))} का LCM ज्ञात कीजिए।" if s%2==0 else f"{', '.join(map(str,nums))} का लघुत्तम समापवर्त्य (LCM) निकालिए।",
            str(ans),dnum(ans,[30,-15,60]),'maths.hcf_and_lcm.hcf_and_lcm_problems',
            ["Step 1: Teeno sankhyaon ke abhaajya gunankhand likho.",
             f"Step 2: Sabse chhota common guna = {ans}."])
    elif grp==1:
        hh=math.gcd(math.gcd(nums[0],nums[1]),nums[2])
        add(f"Find the HCF of {', '.join(map(str,nums))}.",f"{', '.join(map(str,nums))} का HCF ज्ञात कीजिए।",
            str(hh),dnum(hh,[1,2,3]),'maths.hcf_and_lcm.hcf_and_lcm_problems',
            ["Step 1: Teeno sankhyaon ke common abhaajya gunankhand likho.",
             f"Step 2: Sabse bada common guna = {hh}."])
    else:
        add(f"Find the smallest number which is exactly divisible by {', '.join(map(str,nums))}.",
            f"वह सबसे छोटी संख्या ज्ञात कीजिए जो {', '.join(map(str,nums))} से पूरी तरह विभाजित हो।",
            str(ans),dnum(ans,[30,-15,60]),'maths.hcf_and_lcm.hcf_and_lcm_problems',
            [f"Step 1: Aisa number teeno ka LCM hota hai.",
             f"Step 2: LCM = {ans}."])

    # 23. square
    a,kind=[(12,'perimeter'),(15,'area'),(9,'perimeter'),(11,'area'),(14,'perimeter')][s]
    ans=4*a if kind=='perimeter' else a*a
    if s%2==0:
        add(f"The side of a square is {a} cm. What is its {kind}?",f"एक वर्ग की भुजा {a} सेमी है। उसका {('परिमाप' if kind=='perimeter' else 'क्षेत्रफल')} क्या है?",
            f"{ans} {'cm' if kind=='perimeter' else 'cm2'}",dnum(ans,[4,-4,8],lambda v:f"{v} {'cm' if kind=='perimeter' else 'cm2'}"),
            'maths.mensuration_2d.plane_mensuration_problems',
            [f"Step 1: Square ka {'parimap = 4 x side' if kind=='perimeter' else 'kshetrafal = side^2'}.",
             f"Step 2: Uttar = {ans}."])
    else:
        ln,br=[(0,0),(18,12),(0,0),(22,15),(0,0)][s]
        ar=ln*br
        add(f"The length of a rectangle is {ln} cm and its breadth is {br} cm. What is its area?",
            f"एक आयत की लंबाई {ln} सेमी और चौड़ाई {br} सेमी है। उसका क्षेत्रफल क्या है?",
            f"{ar} cm2",dnum(ar,[20,-20,40],lambda v:f"{v} cm2"),'maths.mensuration_2d.plane_mensuration_problems',
            [f"Step 1: Area = lambai x chaudai.",
             f"Step 2: {ln} x {br} = {ar} cm2."])

    # 24. rhombus
    per,diag=[(68,16),(52,24),(40,12),(100,14),(68,30)][s]
    grp=[0,1,2,0,1][s]
    if grp==0:
        side=per//4; other=2*math.isqrt(side*side-(diag//2)**2); area=diag*other//2
        add(f"The perimeter of a rhombus is {per} cm and one of its diagonals is {diag} cm. Find the area of the rhombus.",
            f"एक समचतुर्भुज का परिमाप {per} सेमी है और उसका एक विकर्ण {diag} सेमी है। समचतुर्भुज का क्षेत्रफल ज्ञात कीजिए।",
            f"{area} cm2",dnum(area,[20,-20,40],lambda v:f"{v} cm2"),'maths.mensuration_2d.plane_mensuration_problems',
            [f"Step 1: Side = {per}/4 = {side}; doosra aadha vikarn = sqrt({side}^2 - {diag//2}^2) = {other//2}.",
             f"Step 2: Area = 1/2 x {diag} x {other} = {area} cm2."])
    elif grp==1:
        d1_,d2_=[(0,0),(24,10),(0,0),(0,0),(30,16)][s]
        area2=d1_*d2_//2
        add(f"The diagonals of a rhombus are {d1_} cm and {d2_} cm. Find its area.",
            f"एक समचतुर्भुज के विकर्ण {d1_} सेमी और {d2_} सेमी हैं। उसका क्षेत्रफल ज्ञात कीजिए।",
            f"{area2} cm2",dnum(area2,[20,-20,40],lambda v:f"{v} cm2"),'maths.mensuration_2d.plane_mensuration_problems',
            [f"Step 1: Area = 1/2 x d1 x d2.",
             f"Step 2: 1/2 x {d1_} x {d2_} = {area2} cm2."])
    else:
        sd,dg=[(0,0),(0,0),(10,12),(0,0),(0,0)][s]
        oth=2*math.isqrt(sd*sd-(dg//2)**2); ar3=dg*oth//2
        add(f"The side of a rhombus is {sd} cm and one of its diagonals is {dg} cm. Find the area of the rhombus.",
            f"एक समचतुर्भुज की भुजा {sd} सेमी और एक विकर्ण {dg} सेमी है। समचतुर्भुज का क्षेत्रफल ज्ञात कीजिए।",
            f"{ar3} cm2",dnum(ar3,[20,-20,40],lambda v:f"{v} cm2"),'maths.mensuration_2d.plane_mensuration_problems',
            [f"Step 1: Doosra aadha vikarn = sqrt({sd}^2 - {dg//2}^2) = {oth//2}.",
             f"Step 2: Area = 1/2 x {dg} x {oth} = {ar3} cm2."])

    # 25. circle area
    r=[7,14,21,28,3.5][s]
    area=22/7*r*r
    ans=fnum(area)+' cm2'
    if s%2==0:
        add(f"Find the area of a circle of radius {fnum(r)} cm. (Take pi = 22/7)",
            f"{fnum(r)} सेमी त्रिज्या वाले वृत्त का क्षेत्रफल ज्ञात कीजिए। (pi = 22/7 लें)",
            ans,[fnum(area*2)+' cm2',fnum(area/2)+' cm2',fnum(area+77)+' cm2'],'maths.mensuration_2d.plane_mensuration_problems',
            [f"Step 1: Area = 22/7 x r^2.",f"Step 2: 22/7 x {fnum(r)}^2 = {ans}."])
    else:
        rr=[0,21,0,14,0][s]
        cir=fnum(2*22/7*rr)+' cm'
        add(f"Find the circumference of a circle of radius {rr} cm. (Take pi = 22/7)",
            f"{rr} सेमी त्रिज्या वाले वृत्त की परिधि ज्ञात कीजिए। (pi = 22/7 लें)",
            cir,[fnum(22/7*rr*rr)+' cm',fnum(2*22/7*rr+22)+' cm',fnum(2*22/7*rr-22)+' cm'],'maths.mensuration_2d.plane_mensuration_problems',
            [f"Step 1: Paridhi = 2 x 22/7 x r.",f"Step 2: 2 x 22/7 x {rr} = {cir}."])

    # 26. cube volume
    a=[6,8,5,9,12][s]
    vol=a**3; sa=6*a*a
    if s%2==0:
        add(f"Find the volume of a cube whose side is {a} cm.",f"उस घन का आयतन ज्ञात कीजिए जिसकी भुजा {a} सेमी है।",
            f"{vol} cm3",dnum(vol,[a*a,-a*a,2*a*a],lambda v:f"{v} cm3"),'maths.mensuration_3d.solid_mensuration_problems',
            [f"Step 1: Volume = side^3.",f"Step 2: {a}^3 = {vol} cm3."])
    else:
        l_,b_,h_=[(0,0,0),(12,8,5),(0,0,0),(10,7,6),(0,0,0)][s]
        vv=l_*b_*h_
        add(f"Find the volume of a cuboid whose length, breadth and height are {l_} cm, {b_} cm and {h_} cm respectively.",
            f"उस घनाभ का आयतन ज्ञात कीजिए जिसकी लंबाई, चौड़ाई और ऊँचाई क्रमशः {l_} सेमी, {b_} सेमी और {h_} सेमी है।",
            f"{vv} cm3",dnum(vv,[30,-30,60],lambda v:f"{v} cm3"),'maths.mensuration_3d.solid_mensuration_problems',
            [f"Step 1: Volume = lambai x chaudai x unchai.",
             f"Step 2: {l_} x {b_} x {h_} = {vv} cm3."])

    # 27. sum of series
    n=[30,40,25,50,36][s]
    tot=n*(n+1)//2
    if s%2==0:
        add(f"What is the value of 1 + 2 + 3 + ... + {n}?",f"1 + 2 + 3 + ... + {n} का मान क्या है?",
            str(tot),dnum(tot,[10,-10,25]),'maths.number_system.number_system_problems',
            [f"Step 1: Yog = n(n+1)/2.",f"Step 2: {n} x {n+1}/2 = {tot}."])
    else:
        k=[0,20,0,25,0][s]
        odd_sum=k*k
        add(f"What is the sum of the first {k} odd natural numbers?",f"प्रथम {k} विषम प्राकृत संख्याओं का योग क्या है?",
            str(odd_sum),dnum(odd_sum,[10,-10,25]),'maths.number_system.number_system_problems',
            [f"Step 1: Pehli n visham sankhyaon ka yog = n^2.",
             f"Step 2: {k}^2 = {odd_sum}."])

    # 28. simple interest
    P,r,t=[(5000,8,3),(7200,5,4),(8400,10,2),(9600,12,3),(12500,8,2)][s]
    si=P*r*t//100
    if s%2==0:
        add(f"Find the simple interest on Rs. {P:,} at {r}% per annum for {t} years.",
            f"Rs. {P:,} पर {r}% वार्षिक दर से {t} वर्ष का साधारण ब्याज ज्ञात कीजिए।",
            money(si),dnum(si,[100,-100,200],money),'maths.simple_interest.simple_interest_problems',
            [f"Step 1: SI = P x R x T / 100.",
             f"Step 2: {P:,} x {r} x {t}/100 = Rs. {si:,}."])
    else:
        pp,ss,tt=[(0,0,0),(6000,1440,4),(0,0,0),(7500,2250,3),(0,0,0)][s]
        rr=ss*100//(pp*tt)
        assert rr*pp*tt==ss*100
        add(f"At what rate percent per annum will Rs. {pp:,} give a simple interest of Rs. {ss:,} in {tt} years?",
            f"किस वार्षिक दर से Rs. {pp:,} पर {tt} वर्ष में Rs. {ss:,} का साधारण ब्याज मिलेगा?",
            f"{rr}%",dnum(rr,[2,-2,3],lambda v:f"{v}%"),'maths.simple_interest.simple_interest_problems',
            [f"Step 1: R = SI x 100/(P x T).",
             f"Step 2: {ss:,} x 100/({pp:,} x {tt}) = {rr}%."])

    # 29. compound interest
    P,r=[(10000,10),(8000,5),(15000,10),(12000,20),(25000,4)][s]
    ci=int(P*((1+r/100)**2))-P
    if s%2==0:
        add(f"Find the compound interest on Rs. {P:,} at {r}% per annum for 2 years.",
            f"Rs. {P:,} पर {r}% वार्षिक दर से 2 वर्ष का चक्रवृद्धि ब्याज ज्ञात कीजिए।",
            money(ci),dnum(ci,[100,-100,200],money),'maths.compound_interest.compound_interest_problems',
            [f"Step 1: A = P(1 + r/100)^2.",
             f"Step 2: CI = A - P = Rs. {ci:,}."])
    else:
        amt=int(P*((1+r/100)**2))
        add(f"Find the amount on Rs. {P:,} at {r}% per annum compounded annually for 2 years.",
            f"Rs. {P:,} पर {r}% वार्षिक दर से 2 वर्ष का चक्रवृद्धि मिश्रधन ज्ञात कीजिए। (वार्षिक संयोजन)",
            money(amt),dnum(amt,[100,-100,200],money),'maths.compound_interest.compound_interest_problems',
            [f"Step 1: A = P(1 + r/100)^2.",
             f"Step 2: A = Rs. {amt:,}."])

    # 30. ages
    ratio,after,mult=[(3,10,2),(4,10,3),(5,12,2),(4,12,2),(6,10,4)][s]
    if s%2==1:
        aa_,bb_,tt_,cc_,dd_=[(0,0,0,0,0),(3,2,10,4,3),(0,0,0,0,0),(7,5,5,4,3),(0,0,0,0,0)][s]
        xx_=tt_*(cc_-dd_)//(dd_*aa_-cc_*bb_)
        assert xx_*(dd_*aa_-cc_*bb_)==tt_*(cc_-dd_)
        age_a=aa_*xx_
        add(f"The present ages of A and B are in the ratio {aa_}:{bb_}. After {tt_} years, the ratio of their ages will become {cc_}:{dd_}. What is the present age of A?",
            f"A और B की वर्तमान आयु का अनुपात {aa_}:{bb_} है। {tt_} वर्ष बाद उनकी आयु का अनुपात {cc_}:{dd_} हो जाएगा। A की वर्तमान आयु क्या है?",
            f"{age_a} years",dnum(age_a,[5,-5,10],lambda v:f"{v} years"),'maths.age.age_problems',
            [f"Step 1: A = {aa_}x, B = {bb_}x; ({aa_}x + {tt_})/({bb_}x + {tt_}) = {cc_}/{dd_}.",
             f"Step 2: x = {xx_}, A ki aayu = {age_a} years."])
        return Q
    # father = ratio*son; after `after` yrs: ratio*son+after = mult*(son+after)
    son=after*(mult-1)//(ratio-mult); dad=ratio*son
    add(f"A father is {ratio} times as old as his son. After {after} years, he will be {mult} times as old as his son. What is the son's present age?",
        f"एक पिता अपने बेटे की {ratio} गुना आयु का है। {after} वर्ष बाद वह अपने बेटे की {mult} गुना आयु का होगा। बेटे की वर्तमान आयु क्या है?",
        f"{son} years",dnum(son,[2,-2,4],lambda v:f"{v} years"),'maths.age.age_problems',
        [f"Step 1: Son = x, father = {ratio}x; {ratio}x + {after} = {mult}(x + {after}).",
         f"Step 2: x = {son} years."])

    return Q

KEYS=['maths.arithmetic.arithmetic_problems','maths.percentage.percentage_problems','maths.profit_and_loss.profit_loss_problems',
'maths.discount.discount_problems','maths.ratio.ratio_and_proportion_problems','maths.average.average_problems',
'maths.time_and_work.time_and_work_problems','maths.pipes_and_cisterns.pipes_and_cisterns_problems',
'maths.train.train_speed_problems','maths.boats_and_streams.boat_stream_problems','maths.hcf_and_lcm.hcf_and_lcm_problems',
'maths.mensuration_2d.plane_mensuration_problems','maths.mensuration_3d.solid_mensuration_problems',
'maths.number_system.number_system_problems','maths.simple_interest.simple_interest_problems',
'maths.compound_interest.compound_interest_problems','maths.age.age_problems']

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
        opts=[]; it=iter(dist)
        for j in range(4):
            opts.append(item['ans'] if j==idx else next(it))
        assert len(set(opts))==4,(s,i,opts)
        assert item['tag'] in KEYS,(s,i,item['tag'])
        steps=[re.sub(r'^Step \d+: ','',t) for t in item['steps']]+[f"Atah, sahi vikalp '{item['ans']}' hai."]
        e='\n'.join(f"Step {k}: {t}" for k,t in enumerate(steps,1))
        out.append(dict(p_id=f"ssc_gd_math_s{s+1}_{i:02d}",qe=item['qe'],qh=item['qh'],oe=opts,oh=opts,a=idx,e=e,topic_tag=item['tag']))
    p=f"{OUT}/set{s+1}.json"
    json.dump(out,open(p,'w'),ensure_ascii=False,indent=2); open(p,'a').write('\n')
    print(p,len(out))
