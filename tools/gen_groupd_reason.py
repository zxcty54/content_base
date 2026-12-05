import json, math, os, re

OUT='sectional_mock/rrb/group_d/reasoning'
A='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
def L(i): return A[(i-1)%26]
def fnum(v):
    if isinstance(v,float) and abs(v-round(v))<1e-9: return str(int(round(v)))
    return str(v)
def ordn(n):
    if 11 <= n%100 <= 13: return f"{n}th"
    return f"{n}" + {1:'st',2:'nd',3:'rd'}.get(n%10,'th')

def pick(pool, correct, k=3):
    out=[]
    for x in pool:
        if x!=correct and x not in out: out.append(x)
    assert len(out)>=k,(pool,correct)
    return out[:k]

def build_set(s):
    Q=[]
    def add(qe,qh,ans,dist,tag,steps):
        Q.append(dict(qe=qe,qh=qh,ans=ans,dist=list(dist),tag=tag,steps=steps))

    a,d=[(5,7),(8,6),(11,9),(13,8),(17,12)][s]
    terms=[a+i*d for i in range(5)]; ans=a+5*d
    s1="What should come in place of the question mark (?) in the given series? " if s%2==0 else "Find the next term in the series: "
    h1="दी गई श्रेणी में प्रश्नवाचक चिह्न (?) के स्थान पर क्या आएगा? " if s%2==0 else "श्रेणी में अगला पद ज्ञात कीजिए: "
    add(s1+", ".join(map(str,terms))+", ?",
        h1+", ".join(map(str,terms))+", ?",
        str(ans),[str(ans-2),str(ans+3),str(ans-7)],'reasoning.number_series.number_series',
        [f"Step 1: Har term me {d} jud raha hai.",f"Step 2: {terms[-1]} + {d} = {ans}."])

    a,k,c=[(2,3,1),(3,2,2),(4,2,3),(5,3,1),(2,4,2)][s]
    terms=[a]
    for _ in range(4): terms.append(terms[-1]*k+c)
    ans=terms[-1]*k+c
    s2="Complete the series: " if s%2==0 else "Which number will come next in the series? "
    h2="श्रेणी पूरी कीजिए: " if s%2==0 else "श्रेणी में अगली संख्या कौन-सी होगी? "
    add(s2+", ".join(map(str,terms))+", ?",
        h2+", ".join(map(str,terms))+", ?",
        str(ans),[str(ans+terms[-1]),str(ans-5),str(ans+7)],'reasoning.number_series.number_series',
        [f"Step 1: Har term = pichla x {k} + {c}.",f"Step 2: {terms[-1]} x {k} + {c} = {ans}."])

    x,pa,mb=[(100,6,2),(80,9,3),(150,12,4),(64,5,1),(200,15,5)][s]
    terms=[x]
    for i in range(4): terms.append(terms[-1]+(pa if i%2==0 else -mb))
    ans=terms[-1]+pa
    s3="Find the missing number in the series: " if s%2==0 else "Fill in the blank: "
    h3="श्रेणी में अनुपस्थित संख्या ज्ञात कीजिए: " if s%2==0 else "रिक्त स्थान भरिए: "
    add(s3+", ".join(map(str,terms))+", ?",
        h3+", ".join(map(str,terms))+", ?",
        str(ans),[str(ans+pa),str(ans-mb),str(ans+2)],'reasoning.number_series.number_series',
        [f"Step 1: Series me +{pa} aur -{mb} baari-baari ho raha hai.",f"Step 2: Agla +{pa}: {terms[-1]} + {pa} = {ans}."])

    st_i,sk=[(1,2),(2,3),(3,2),(4,3),(5,4)][s]
    letters=[L(st_i+i*sk) for i in range(5)]; ans=L(st_i+5*sk)
    add("Complete the series: "+", ".join(letters)+", ?","श्रेणी पूरी कीजिए: "+", ".join(letters)+", ?",
        ans,pick(list(A),ans),'reasoning.alphabetical_series.letter_patterns',
        [f"Step 1: Har letter {sk} aage hai.",f"Step 2: {letters[-1]} + {sk} = {ans}."])

    st_i,sk=[(24,2),(22,3),(20,2),(25,3),(19,4)][s]
    letters=[L(st_i-i*sk) for i in range(5)]; ans=L(st_i-5*sk)
    add("Complete the series: "+", ".join(letters)+", ?","श्रेणी पूरी कीजिए: "+", ".join(letters)+", ?",
        ans,pick(list(A),ans),'reasoning.alphabetical_series.letter_patterns',
        [f"Step 1: Har letter {sk} peeche hai.",f"Step 2: {letters[-1]} - {sk} = {ans}."])

    def trio(st,a1,a2): return L(st)+L(st+a1)+L(st+a1+a2)
    base=[(1,2,3),(6,2,3),(11,2,3)]
    oddd=[(16,2,4),(18,3,3),(20,1,3),(14,3,2),(17,2,5)][s]
    clusters=[trio(*x) for x in base]+[trio(*oddd)]
    odd=clusters[-1]
    lq=("Three of the following four letter-clusters are alike in a certain way and one is different. Select the odd letter-cluster: "
        if s%2==0 else "In the following four letter-clusters, three share a common pattern. Which letter-cluster is different? ")
    lh=("दिए गए चार अक्षर-समूहों में से तीन किसी प्रकार समान हैं और एक भिन्न है। विषम अक्षर-समूह चुनिए: "
        if s%2==0 else "निम्नलिखित चार अक्षर-समूहों में से तीन एक ही पैटर्न पर हैं। कौन-सा अक्षर-समूह भिन्न है? ")
    add(lq+", ".join(clusters),
        lh+", ".join(clusters),
        odd,[c for c in clusters if c!=odd],'reasoning.odd_one_out.odd_one_out',
        ["Step 1: Pehle teen me +2, phir +3 ka pattern hai.",f"Step 2: {odd} me ye pattern nahi hai."])

    word,shift=[('TRAIN',1),('PLANE',2),('CLOUD',1),('STORM',2),('MOUSE',3)][s]
    code=''.join(L(A.index(ch)+1+shift) for ch in word)
    qword=['BIRD','GAME','RIVER','LIGHT','TABLE'][s]
    qcode=''.join(L(A.index(ch)+1+shift) for ch in qword)
    d1=qcode[:-1]+L(A.index(qcode[-1])+2)
    d2=qcode[:-1]+L(A.index(qcode[-1]))
    d3=''.join(L(A.index(ch)) for ch in qword)
    cq=(f"In a certain code language, '{word}' is coded as '{code}'. How will '{qword}' be coded?" if s%2==0
        else f"If '{word}' is written as '{code}' in a code, what is the code for '{qword}'?")
    ch=(f"किसी कूट भाषा में '{word}' को '{code}' लिखा जाता है। '{qword}' कैसे लिखा जाएगा?" if s%2==0
        else f"यदि किसी कूट में '{word}' को '{code}' लिखा जाता है, तो '{qword}' का कूट क्या होगा?")
    add(cq, ch,
        qcode,[d1,d2,d3],'reasoning.coding.letter_coding',
        [f"Step 1: Har letter {shift} aage badha hai.",f"Step 2: {qword} me +{shift} = {qcode}."])

    word=['CAT','DOG','SUN','BOX','PEN'][s]
    val=sum(A.index(ch)+1 for ch in word)
    qword=['FAN','RAIN','STAR','LAMP','BIRD'][s]
    qval=sum(A.index(ch)+1 for ch in qword)
    nq=(f"If {word} is coded as {val} (sum of letter positions), what is the code for {qword}?" if s%2==0
        else f"The code of {word} is {val}, obtained by adding the letter positions. Find the code of {qword}.")
    nh=(f"यदि {word} को {val} (अक्षर-स्थानों का योग) के रूप में कूटबद्ध किया जाता है, तो {qword} का कूट क्या है?" if s%2==0
        else f"{word} का कूट {val} है, जो अक्षर-स्थानों को जोड़कर मिलता है। {qword} का कूट ज्ञात कीजिए।")
    add(nq, nh,
        str(qval),[str(qval-4),str(qval+5),str(qval-9)],'reasoning.coding.number_coding',
        [f"Step 1: {word} = {' + '.join(str(A.index(c)+1) for c in word)} = {val}.",f"Step 2: {qword} = {' + '.join(str(A.index(c)+1) for c in qword)} = {qval}."])

    m1,m2,op1,op2=[('+','-','x','/'),('-','+','/','x'),('x','+','-','/'),('/','-','x','+'),('+','x','-','/')][s]
    x1,b,c=[(8,6,2),(12,4,3),(9,3,2),(16,8,4),(20,5,2)][s]
    val=eval(f"{x1} {m1} {b} {m2} {c}".replace("x","*"))
    val_s=fnum(val)
    expr=f"{x1} {op1} {b} {op2} {c}"
    new_expr=f"{x1} {m1} {b} {m2} {c}"
    vi=int(round(val))
    add(f"If '{op1}' means '{m1}' and '{op2}' means '{m2}', find the value of: {expr}",
        f"यदि '{op1}' का अर्थ '{m1}' और '{op2}' का अर्थ '{m2}' है, तो मान ज्ञात कीजिए: {expr}",
        val_s,[str(abs(vi+3)),str(abs(vi-4)),str(abs(vi*2))],'reasoning.coding.mixed_coding',
        [f"Step 1: Symbols badalne par: {new_expr}.",f"Step 2: BODMAS se maan = {val_s}."])

    names=[['A','B','C'],['P','Q','R'],['X','Y','Z'],['K','L','M'],['R','S','T']][s]
    n1,n2,n3=names
    add(f"{n1} is the sister of {n2}. {n3} is the mother of {n2}. How is {n1} related to {n3}?",
        f"{n1}, {n2} की बहन है। {n3}, {n2} की माँ है। {n1} का {n3} से क्या संबंध है?",
        "Daughter",pick(["Daughter","Sister","Niece","Mother","Aunt"],"Daughter"),
        'reasoning.blood_relations.family_relationships',
        [f"Step 1: {n3} {n2} ki maa hai aur {n1} {n2} ki behen.",f"Step 2: Isliye {n1} {n3} ki daughter hai."])
    add(f"Pointing to a photo, {n1} said, 'She is the daughter of my mother's only son.' How is the girl related to {n1}?",
        f"तस्वीर की ओर इशारा करते हुए {n1} ने कहा, 'वह मेरी माँ के इकलौते पुत्र की बेटी है।' वह लड़की {n1} से कैसे संबंधित है?",
        "Niece",pick(["Niece","Daughter","Sister","Cousin","Aunt"],"Niece"),
        'reasoning.blood_relations.family_relationships',
        ["Step 1: Mother's only son = speaker ka bhai.",f"Step 2: Us ki beti = {n1} ki niece."])
    add(f"{n1}'s father is the only son of {n3}. How is {n3} related to {n1}?",
        f"{n1} के पिता {n3} के इकलौते पुत्र हैं। {n3} का {n1} से क्या संबंध है?",
        "Grandmother",pick(["Grandmother","Mother","Aunt","Sister","Grandfather"],"Grandmother"),
        'reasoning.blood_relations.family_relationships',
        [f"Step 1: {n3} ke iklote putra = {n1} ke pita.",f"Step 2: Isliye {n3} {n1} ki grandmother hain."])

    e,nn=[(8,6),(12,5),(9,12),(7,24),(15,8)][s]
    dist=math.hypot(e,nn); ds=fnum(dist)
    dq=(f"A man walks {e} km East, then turns left and walks {nn} km. How far is he from the start?" if s%2==0
        else f"A man goes {e} km East and then turns left, covering {nn} km. What is his distance from the starting point?")
    dh=(f"एक व्यक्ति {e} किमी पूर्व, फिर बाएँ मुड़कर {nn} किमी चलता है। वह प्रारंभ से कितनी दूर है?" if s%2==0
        else f"एक व्यक्ति {e} किमी पूर्व जाकर बाएँ मुड़ता है और {nn} किमी चलता है। प्रारंभ बिंदु से उसकी दूरी क्या है?")
    add(dq, dh,
        f"{ds} km",[f"{fnum(dist+2)} km",f"{fnum(abs(nn-e))} km",f"{e+nn} km"],
        'reasoning.direction_sense.direction_and_distance',
        [f"Step 1: East {e} aur North {nn} se right triangle.",f"Step 2: sqrt({e}^2 + {nn}^2) = {ds} km."])

    paths=[('North',3,'East',4,'South',3),('South',5,'West',12,'North',5),('East',6,'North',8,'West',6),('West',9,'South',12,'East',9),('North',7,'West',24,'South',7)][s]
    d1,l1,d2,l2,d3,l3=paths
    vec={'North':(0,1),'South':(0,-1),'East':(1,0),'West':(-1,0)}
    x=y=0
    for dr,ln in ((d1,l1),(d2,l2),(d3,l3)):
        dx,dy=vec[dr]; x+=dx*ln; y+=dy*ln
    disp=fnum(math.hypot(x,y))
    cands=[f"{fnum(math.hypot(x,y)+3)} km",f"{fnum(abs(x)+abs(y))} km",f"{fnum(math.hypot(x,y)*2)} km",f"{fnum(math.hypot(x,y)+1)} km"]
    cands=[c2 for c2 in cands if c2!=f"{disp} km"]
    add(f"A man walks {l1} km {d1}, then {l2} km {d2}, then {l3} km {d3}. How far is he from the starting point?",
        f"एक व्यक्ति {l1} किमी {d1}, फिर {l2} किमी {d2}, फिर {l3} किमी {d3} चलता है। प्रारंभ से कितनी दूर है?",
        f"{disp} km",cands[:3],'reasoning.direction_sense.direction_and_distance',
        [f"Step 1: Net East-West = {x} km, North-South = {y} km.",f"Step 2: Distance = sqrt({x}^2 + {y}^2) = {disp} km."])

    dirs=['North','East','South','West']
    start_i,turns=[(0,[90,-180]),(2,[90,-90]),(1,[-90,180]),(3,[90,90]),(0,[90,-90])][s]
    ang=start_i*90
    for t in turns: ang=(ang+t)%360
    ansdir=dirs[(ang//90)%4]
    tw=' and '.join(f"{abs(t)}° {'clockwise' if t>0 else 'anticlockwise'}" for t in turns)
    turn_txt=f"turns {turns[0]}° clockwise and then {abs(turns[1])}° anticlockwise" if turns[0]>0 else f"turns {abs(turns[0])}° anticlockwise and then {turns[1]}° clockwise"
    add(f"A man is facing {dirs[start_i]}. He turns {abs(turns[0])}° {'clockwise' if turns[0]>0 else 'anticlockwise'} and then {abs(turns[1])}° {'clockwise' if turns[1]>0 else 'anticlockwise'}. Which direction is he facing now?",
        f"एक व्यक्ति {dirs[start_i]} की ओर मुख किया है। वह {abs(turns[0])}° {'दक्षिणावर्त' if turns[0]>0 else 'वामावर्त'} और फिर {abs(turns[1])}° {'दक्षिणावर्त' if turns[1]>0 else 'वामावर्त'} मुड़ता है। अब किस दिशा में है?",
        ansdir,pick(['North','South','East','West','North-East','South-West'],ansdir),
        'reasoning.direction_sense.direction_and_distance',
        [f"Step 1: Start {dirs[start_i]} se {abs(turns[0])}° {'clockwise' if turns[0]>0 else 'anticlockwise'} = {dirs[(start_i*90+turns[0])//90%4] if (start_i*90+turns[0])%90==0 else 'beech ki disha'}.",
         f"Step 2: Uske baad {abs(turns[1])}° {'clockwise' if turns[1]>0 else 'anticlockwise'} mool roop se {ansdir} deta hai."])

    top,bot=[(58,6),(21,7),(35,9),(42,11),(27,13)][s]
    total=top+bot-1
    rq=(f"A student ranked {top}th from the top and {bot}th from the bottom. How many students are in the class?" if s%2==0
        else f"In a class, a student is {top}th from the top and {bot}th from the bottom. Find the total number of students.")
    rh=(f"एक विद्यार्थी ऊपर से {top}वें और नीचे से {bot}वें स्थान पर है। कक्षा में कुल कितने विद्यार्थी हैं?" if s%2==0
        else f"एक कक्षा में एक विद्यार्थी ऊपर से {top}वें और नीचे से {bot}वें स्थान पर है। कुल विद्यार्थियों की संख्या ज्ञात कीजिए।")
    add(rq, rh,
        str(total),[str(total-2),str(total+3),str(top+bot)],'reasoning.ranking.position_and_order',
        ["Step 1: Total = top rank + bottom rank - 1.",f"Step 2: {top} + {bot} - 1 = {total}."])
    lft,rgt=[(7,9),(9,12),(13,9),(15,11),(8,14)][s]
    tot2=lft+rgt-1
    kq=(f"A is {lft}th from the left and {rgt}th from the right in a row. How many students are in the row?" if s%2==0
        else f"In a row, A is {lft}th from the left end and {rgt}th from the right end. What is the total number of students in the row?")
    kh=(f"एक पंक्ति में A बाएँ से {lft}वें और दाएँ से {rgt}वें स्थान पर है। पंक्ति में कितने विद्यार्थी हैं?" if s%2==0
        else f"एक पंक्ति में A बाएँ छोर से {lft}वें और दाएँ छोर से {rgt}वें स्थान पर है। पंक्ति में कुल कितने विद्यार्थी हैं?")
    add(kq, kh,
        str(tot2),[str(tot2-1),str(tot2+1),str(tot2+2)],'reasoning.ranking.position_and_order',
        ["Step 1: Total = left + right - 1.",f"Step 2: {lft} + {rgt} - 1 = {tot2}."])

    syl=[
     ("All roses are flowers. All flowers are plants.","All roses are plants.",["All roses are plants.","Some roses are plants.","All plants are roses.","No rose is a plant."],"Roses flowers ke andar aur flowers plants ke andar hain, isliye saare roses plants hain."),
     ("Some doctors are teachers. All teachers are graduates.","Some doctors are graduates.",["Some doctors are graduates.","All doctors are graduates.","No doctor is a graduate.","All graduates are doctors."],"Jo doctors teachers hain wo graduates bhi hain."),
     ("No pen is a pencil. All pencils are erasers.","Some erasers are not pens.",["Some erasers are not pens.","No eraser is a pen.","All pens are erasers.","Some pencils are pens."],"Pencils erasers hain aur pens nahi, isliye kuch erasers pens nahi hain."),
     ("All cars are vehicles. All vehicles have wheels.","All cars have wheels.",["All cars have wheels.","Some cars have no wheels.","All wheels are cars.","No car has wheels."],"Cars vehicles ke andar aur vehicles wheels wale hain."),
     ("Some birds are penguins. All penguins are swimmers.","Some birds are swimmers.",["Some birds are swimmers.","All birds are swimmers.","No penguin is a bird.","All swimmers are birds."],"Jo birds penguins hain wo swimmers bhi hain.")
    ][s]
    stm,corr,opts,why=syl
    add(f"Statements: {stm} Which conclusion definitely follows?",
        f"कथन: {stm} कौन-सा निष्कर्ष निश्चित रूप से निकलता है?",
        corr,pick(opts,corr),'reasoning.syllogism.logical_conclusions',
        ["Step 1: Statements ko Venn diagram se samjhein.",f"Step 2: {why}"])

    a1,c1=[(4,64),(3,27),(5,125),(6,216),(2,8)][s]
    a2=a1+2; ans=a2**3
    aq=(f"Select the related number: {a1} : {c1} :: {a2} : ?" if s%2==0
        else f"Choose the number that completes the analogy: {a1} : {c1} :: {a2} : ?")
    ah=(f"संबंधित संख्या चुनिए: {a1} : {c1} :: {a2} : ?" if s%2==0
        else f"वह संख्या चुनिए जो सादृश्य पूरा करती है: {a1} : {c1} :: {a2} : ?")
    add(aq, ah,
        str(ans),[str(ans-10),str(ans+12),str(a2*a2)],'reasoning.numeric_analogy.number_relationships',
        [f"Step 1: {a1}^3 = {c1}.",f"Step 2: {a2}^3 = {ans}."])

    l1,l2=[('AB','EF'),('CD','GH'),('EF','IJ'),('GH','KL'),('IJ','MN')][s]
    off=A.index(l2[0])-A.index(l1[0])
    tgt=['PQ','RS','TU','UV','WX'][s]
    ans=''.join(L(A.index(ch)+1+off) for ch in tgt)
    tq=(f"Select the related letter-cluster: {l1} : {l2} :: {tgt} : ?" if s%2==0
        else f"Complete the letter-cluster analogy: {l1} : {l2} :: {tgt} : ?")
    th=(f"संबंधित अक्षर-समूह चुनिए: {l1} : {l2} :: {tgt} : ?" if s%2==0
        else f"अक्षर-समूह का सादृश्य पूरा कीजिए: {l1} : {l2} :: {tgt} : ?")
    add(tq, th,
        ans,[ans[0]+L(A.index(ans[1])+2),ans[0]+L(A.index(ans[1])),L(A.index(ans[0])+2)+ans[1]],
        'reasoning.analogy.word_analogy',
        [f"Step 1: Dono letters {off} aage hain.",f"Step 2: {tgt} + {off} = {ans}."])

    seqs=['7 A 3 K 9 M 4 P 8 R 2 T','5 B 8 D 1 F 6 H 3 J 9 L','4 C 7 E 2 G 9 I 5 K 8 M','9 N 3 Q 6 S 1 U 7 W 2 Y','2 Z 8 X 4 V 6 T 1 R 9 P']
    seq=seqs[s].split()
    cnt=sum(1 for i in range(len(seq)-1) if seq[i].isdigit() and seq[i+1].isalpha())
    add(f"Study the arrangement and answer: {seqs[s]} How many digits are immediately followed by a letter?",
        f"व्यवस्था का अध्ययन करें: {seqs[s]}\nकितने अंकों के तुरंत बाद अक्षर आता है?",
        str(cnt),[str(cnt+1),str(cnt-1),str(cnt+2)],'reasoning.logical_reasoning.general_problems',
        ["Step 1: Har digit ke baad wala element dekhein.",f"Step 2: Aise {cnt} sthaan hain."])

    arr,odd=[([2,3,5,9],9),([4,9,16,20],20),([8,27,64,100],100),([11,13,17,21],21),([16,25,36,45],45)][s]
    oq=("Find the odd one out: " if s%2==0 else "Which number does not belong to the group? ")
    oh=("विषम संख्या चुनिए: " if s%2==0 else "कौन-सी संख्या समूह में नहीं आती? ")
    add(oq+", ".join(map(str,arr)),
        oh+", ".join(map(str,arr)),
        str(odd),[str(x) for x in arr if x!=odd],'reasoning.odd_one_out.odd_one_out',
        ["Step 1: Baaki teen ek hi pattern (square/cube/prime) follow karte hain.",f"Step 2: {odd} fit nahi hota."])

    starts=[('A1','C3','E5'),('B2','D4','F6'),('C3','E5','G7'),('D4','F6','H8'),('E5','G7','I9')][s]
    ans=L(ord(starts[-1][0])-64+2)+str(int(starts[-1][1])+2)
    add("Complete the series: "+", ".join(starts)+", ?",
        "श्रेणी पूरी कीजिए: "+", ".join(starts)+", ?",
        ans,[L(ord(ans[0])-64+1)+ans[1:],ans[0]+str(int(ans[1:])+1),L(ord(ans[0])-64+2)+ans[1:]],
        'reasoning.alphabetical_series.letter_patterns',
        ["Step 1: Letter aur number dono +2 badh rahe hain.",f"Step 2: Agla term = {ans}."])

    pairs=[("Doctor","Hospital","Teacher","School"),("Bird","Nest","Bee","Hive"),("Pen","Write","Knife","Cut"),("Book","Library","Painting","Museum"),("Fish","Water","Camel","Desert")]
    w1,w2,w3,w4=pairs[s]
    add(f"Select the related word: {w1} : {w2} :: {w3} : ?",
        f"संबंधित शब्द चुनिए: {w1} : {w2} :: {w3} : ?",
        w4,pick(["School","Hive","Cut","Museum","Desert","Office","Garden"],w4),
        'reasoning.analogy.word_analogy',
        [f"Step 1: {w1} ka sthaan/kaam {w2} se juda hai.",f"Step 2: Usi tarah {w3} ke liye {w4} sahi hai."])

    # digit manipulation: odd/even transformation
    num,newnum,wrong = [
        ("24583671","13674582",["13674528","24683782","13563471"]),
        ("38146259","47235160",["47235169","48146259","36235160"]),
        ("52719438","61820347",["61820374","52719438","61710347"]),
        ("67428315","58317426",["58317462","67428315","58417326"]),
        ("81947263","72038154",["72038145","81947263","72138154"]),
    ][s]
    dq2=(f"If 1 is added to each odd digit and 1 is subtracted from each even digit in the number {num}, what is the new number?" if s%2==0
         else f"In the number {num}, 1 is added to every odd digit and 1 is subtracted from every even digit. What number is obtained?")
    add(dq2,
        f"यदि संख्या {num} के प्रत्येक विषम अंक में 1 जोड़ा जाए और प्रत्येक सम अंक से 1 घटाया जाए, तो नई संख्या क्या होगी?",
        newnum,wrong,'reasoning.number_series.number_series',
        [f"Step 1: Har digit par rule lagao: odd +1, even -1.",
         f"Step 2: {num} -> {newnum}."])

    # digit counting
    num2,cnt = [("74528319",3),("62849153",4),("93476208",5),("56710834",4),("81293705",3)][s]
    d2=[str(cnt-1),str(cnt+1),str(cnt+2)]
    eq2=(f"How many even digits are there in the number {num2}?" if s%2==0
         else f"Count the even digits in the number {num2}.")
    add(eq2,
        f"संख्या {num2} में कितने सम अंक हैं?",
        str(cnt),[x for x in d2 if x!=str(cnt)][:3],'reasoning.number_series.number_series',
        [f"Step 1: Even digits: {', '.join(ch for ch in num2 if int(ch)%2==0)}.",
         f"Step 2: Total even digits = {cnt}."])

    import itertools

    # ---------- Circular seating (6 persons, facing the centre) ----------
    circ = [
        (['A','B','C','D','E','F'], [0,1,2,3,4,5],
         "A sits opposite D. B sits immediately to the left of A. C sits immediately to the right of D. E sits second to the right of A.",
         "A, D के विपरीत बैठा है। B, A के ठीक बाएँ बैठा है। C, D के ठीक दाएँ बैठा है। E, A के दाएँ दूसरे स्थान पर बैठा है।",
         "Who sits second to the left of D?", "D के बाएँ दूसरे स्थान पर कौन बैठा है?", "F",
         "Who sits opposite B?", "B के विपरीत कौन बैठा है?", "E"),
        (['P','Q','R','S','T','U'], [0,5,2,3,4,1],
         "P sits opposite S. Q sits immediately to the right of P. R sits second to the left of P. T sits immediately to the left of S.",
         "P, S के विपरीत बैठा है। Q, P के ठीक दाएँ बैठा है। R, P के बाएँ दूसरे स्थान पर बैठा है। T, S के ठीक बाएँ बैठा है।",
         "Who sits second to the right of P?", "P के दाएँ दूसरे स्थान पर कौन बैठा है?", "T",
         "Who sits opposite R?", "R के विपरीत कौन बैठा है?", "Q"),
        (['K','L','M','N','O','P'], [0,4,2,3,1,5],
         "K sits opposite N. L sits second to the right of K. M sits immediately to the right of N. O sits immediately to the left of K.",
         "K, N के विपरीत बैठा है। L, K के दाएँ दूसरे स्थान पर बैठा है। M, N के ठीक दाएँ बैठा है। O, K के ठीक बाएँ बैठा है।",
         "Who sits third to the left of L?", "L के बाएँ तीसरे स्थान पर कौन बैठा है?", "O",
         "Who sits opposite M?", "M के विपरीत कौन बैठा है?", "P"),
        (['V','W','X','Y','Z','G'], [0,1,2,3,4,5],
         "V sits opposite Y. W sits immediately to the left of V. X sits immediately to the right of Y. Z sits opposite W.",
         "V, Y के विपरीत बैठा है। W, V के ठीक बाएँ बैठा है। X, Y के ठीक दाएँ बैठा है। Z, W के विपरीत बैठा है।",
         "Who sits second to the left of Z?", "Z के बाएँ दूसरे स्थान पर कौन बैठा है?", "V",
         "Who sits opposite X?", "X के विपरीत कौन बैठा है?", "G"),
        (['D','E','F','G','H','I'], [0,1,2,3,4,5],
         "D sits opposite G. E sits immediately to the left of D. F sits second to the left of D. H sits opposite E.",
         "D, G के विपरीत बैठा है। E, D के ठीक बाएँ बैठा है। F, D के बाएँ दूसरे स्थान पर बैठा है। H, E के विपरीत बैठा है।",
         "Who sits second to the right of H?", "H के दाएँ दूसरे स्थान पर कौन बैठा है?", "F",
         "Who sits opposite E?", "E के विपरीत कौन बैठा है?", "H"),
    ]
    cn, carr, ccl_en, ccl_hi, cq1en, cq1hi, ca1, cq2en, cq2hi, ca2 = circ[s]

    def csolve():
        out=[]
        for p in itertools.permutations(range(6)):
            if p[0]!=0: continue
            i={n:p.index(k) for k,n in enumerate(cn)}
            if s==0:
                ok=(i['A']-i['D'])%6==3 and i['B']==(i['A']+1)%6 and i['C']==(i['D']-1)%6 and i['E']==(i['A']-2)%6
            elif s==1:
                ok=(i['P']-i['S'])%6==3 and i['Q']==(i['P']-1)%6 and i['R']==(i['P']+2)%6 and i['T']==(i['S']+1)%6
            elif s==2:
                ok=(i['K']-i['N'])%6==3 and i['L']==(i['K']-2)%6 and i['M']==(i['N']-1)%6 and i['O']==(i['K']+1)%6
            elif s==3:
                ok=(i['V']-i['Y'])%6==3 and i['W']==(i['V']+1)%6 and i['X']==(i['Y']-1)%6 and i['Z']==(i['W']-3)%6
            else:
                ok=(i['D']-i['G'])%6==3 and i['E']==(i['D']+1)%6 and i['F']==(i['D']+2)%6 and i['H']==(i['E']-3)%6
            if ok: out.append(p)
        return out

    csols=csolve()
    assert len(csols)==1 and list(csols[0])==carr, (s, csols)

    cpass_en=f"Six persons {', '.join(cn[:-1])} and {cn[-1]} are sitting around a circular table, facing the centre. {ccl_en}"
    cpass_hi=f"छह व्यक्ति {', '.join(cn[:-1])} और {cn[-1]} एक वृत्ताकार मेज के चारों ओर केंद्र की ओर मुख करके बैठे हैं। {ccl_hi}"
    cstep=f"Step 1: Clues se arrangement (clockwise): {', '.join(cn[i] for i in carr)}."
    add(cpass_en+' '+cq1en, cpass_hi+' '+cq1hi, ca1, [n for n in cn if n!=ca1][:3],
        'reasoning.puzzles.arrangement_puzzles', [cstep, f"Step 2: {ca1} ka sthaan sawaal ke anusaar sahi hai."])
    add(cpass_en+' '+cq2en, cpass_hi+' '+cq2hi, ca2, [n for n in cn if n!=ca2][:3],
        'reasoning.puzzles.arrangement_puzzles', [cstep, f"Step 2: {ca2} ka sthaan sawaal ke anusaar sahi hai."])

    # ---------- Linear seating (7 persons, facing north) ----------
    lin = [
        (['A','B','C','D','E','F','G'], [2,0,4,1,5,3,6],
         "C sits at the extreme left end and G at the extreme right end. A sits immediately to the right of C. B sits immediately to the right of E. D sits immediately to the left of G. F sits between B and D.",
         "C सबसे बाएँ छोर पर और G सबसे दाएँ छोर पर बैठा है। A, C के ठीक दाएँ बैठा है। B, E के ठीक दाएँ बैठा है। D, G के ठीक बाएँ बैठा है। F, B और D के बीच बैठा है।",
         "Who sits third to the left of D?", "D के बाएँ तीसरे स्थान पर कौन बैठा है?", "E",
         "How many persons sit between A and F?", "A और F के बीच कितने व्यक्ति बैठे हैं?", "2"),
        (['P','Q','R','S','T','U','V'], [0,5,1,2,4,3,6],
         "P sits at the extreme left end and V at the extreme right end. Q sits second to the right of P. R sits immediately to the right of Q. U sits immediately to the right of P. T sits immediately to the left of S.",
         "P सबसे बाएँ छोर पर और V सबसे दाएँ छोर पर बैठा है। Q, P के दूसरे स्थान पर दाएँ बैठा है। R, Q के ठीक दाएँ बैठा है। U, P के ठीक दाएँ बैठा है। T, S के ठीक बाएँ बैठा है।",
         "Who sits second to the right of U?", "U के दाएँ दूसरे स्थान पर कौन बैठा है?", "R",
         "How many persons sit between Q and V?", "Q और V के बीच कितने व्यक्ति बैठे हैं?", "3"),
        (['K','L','M','N','O','P','Q'], [2,0,4,1,5,3,6],
         "M sits at the extreme left end and Q at the extreme right end. K sits immediately to the right of M. L sits immediately to the right of O. P sits immediately to the right of L. N sits immediately to the left of Q.",
         "M सबसे बाएँ छोर पर और Q सबसे दाएँ छोर पर बैठा है। K, M के ठीक दाएँ बैठा है। L, O के ठीक दाएँ बैठा है। P, L के ठीक दाएँ बैठा है। N, Q के ठीक बाएँ बैठा है।",
         "Who sits fourth from the right end?", "दाएँ छोर से चौथे स्थान पर कौन बैठा है?", "L",
         "How many persons sit between K and P?", "K और P के बीच कितने व्यक्ति बैठे हैं?", "2"),
        (['V','W','X','Y','Z','G','H'], [1,0,3,2,5,4,6],
         "W sits at the extreme left end and H at the extreme right end. V sits immediately to the right of W. X sits immediately to the right of Y. G sits immediately to the right of X. Z sits immediately to the left of H.",
         "W सबसे बाएँ छोर पर और H सबसे दाएँ छोर पर बैठा है। V, W के ठीक दाएँ बैठा है। X, Y के ठीक दाएँ बैठा है। G, X के ठीक दाएँ बैठा है। Z, H के ठीक बाएँ बैठा है।",
         "Who sits second to the left of Z?", "Z के बाएँ दूसरे स्थान पर कौन बैठा है?", "X",
         "How many persons sit between Y and H?", "Y और H के बीच कितने व्यक्ति बैठे हैं?", "3"),
        (['D','E','F','G','H','I','J'], [2,0,4,1,5,3,6],
         "F sits at the extreme left end and J at the extreme right end. D sits immediately to the right of F. E sits immediately to the right of H. I sits immediately to the right of E. G sits immediately to the left of J.",
         "F सबसे बाएँ छोर पर और J सबसे दाएँ छोर पर बैठा है। D, F के ठीक दाएँ बैठा है। E, H के ठीक दाएँ बैठा है। I, E के ठीक दाएँ बैठा है। G, J के ठीक बाएँ बैठा है।",
         "Who sits immediately to the right of H?", "H के ठीक दाएँ कौन बैठा है?", "E",
         "How many persons sit between D and G?", "D और G के बीच कितने व्यक्ति बैठे हैं?", "3"),
    ]
    ln, larr, lcl_en, lcl_hi, lq1en, lq1hi, la1, lq2en, lq2hi, la2 = lin[s]

    def lsolve():
        out=[]
        for p in itertools.permutations(range(7)):
            i={n:p.index(k) for k,n in enumerate(ln)}
            if s==0:
                ok=i['C']==0 and i['G']==6 and i['A']==i['C']+1 and i['B']==i['E']+1 and i['D']==i['G']-1 and i['B']<i['F']<i['D']
            elif s==1:
                ok=i['P']==0 and i['V']==6 and i['Q']==i['P']+2 and i['R']==i['Q']+1 and i['U']==i['P']+1 and i['T']==i['S']-1
            elif s==2:
                ok=i['M']==0 and i['Q']==6 and i['K']==i['M']+1 and i['L']==i['O']+1 and i['P']==i['L']+1 and i['N']==i['Q']-1
            elif s==3:
                ok=i['W']==0 and i['H']==6 and i['V']==i['W']+1 and i['X']==i['Y']+1 and i['G']==i['X']+1 and i['Z']==i['H']-1
            else:
                ok=i['F']==0 and i['J']==6 and i['D']==i['F']+1 and i['E']==i['H']+1 and i['I']==i['E']+1 and i['G']==i['J']-1
            if ok: out.append(p)
        return out

    lsols=lsolve()
    assert len(lsols)==1 and list(lsols[0])==larr, (s, lsols)

    lpass_en=f"Seven persons {', '.join(ln[:-1])} and {ln[-1]} are sitting in a straight row facing north. {lcl_en}"
    lpass_hi=f"सात व्यक्ति {', '.join(ln[:-1])} और {ln[-1]} उत्तर की ओर मुख करके एक सीधी पंक्ति में बैठे हैं। {lcl_hi}"
    lstep=f"Step 1: Clues se arrangement (left se right): {', '.join(ln[i] for i in larr)}."
    add(lpass_en+' '+lq1en, lpass_hi+' '+lq1hi, la1, [n for n in ln if n!=la1][:3],
        'reasoning.puzzles.arrangement_puzzles', [lstep, f"Step 2: {la1} ka sthaan sawaal ke anusaar sahi hai."])
    add(lpass_en+' '+lq2en, lpass_hi+' '+lq2hi, la2, [x for x in ['1','2','3','4'] if x!=la2][:3],
        'reasoning.puzzles.arrangement_puzzles', [lstep, f"Step 2: Beech me {la2} vyakti baithte hain."])

    return Q

KEYS=['reasoning.number_series.number_series','reasoning.alphabetical_series.letter_patterns','reasoning.odd_one_out.odd_one_out',
'reasoning.coding.letter_coding','reasoning.coding.number_coding','reasoning.coding.mixed_coding',
'reasoning.blood_relations.family_relationships','reasoning.direction_sense.direction_and_distance',
'reasoning.ranking.position_and_order','reasoning.syllogism.logical_conclusions','reasoning.numeric_analogy.number_relationships',
'reasoning.analogy.word_analogy','reasoning.logical_reasoning.general_problems','reasoning.puzzles.arrangement_puzzles']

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
            if x != item['ans'] and x not in dist: dist.append(x)
        k=1
        while len(dist)<3 and str(item['ans']).lstrip('-').isdigit():
            cand=str(int(item['ans'])+k)
            if cand!=item['ans'] and cand not in dist: dist.append(cand)
            k+=1
        assert len(set(dist))==len(dist),(s,i,dist)
        assert len(dist)>=3,(s,i,dist)
        opts=[]; it=iter(dist)
        for j in range(4):
            opts.append(item['ans'] if j==idx else next(it))
        assert len(set(opts))==4,(s,i,opts)
        assert item['tag'] in KEYS,(s,i,item['tag'])
        steps=[re.sub(r'^Step \d+: ', '', t) for t in item['steps']]+[f"Atah, sahi vikalp '{item['ans']}' hai."]
        e='\n'.join(f"Step {k}: {t}" for k,t in enumerate(steps,1))
        out.append(dict(p_id=f"rrb_groupd_reason_s{s+1}_{i:02d}",qe=item['qe'],qh=item['qh'],oe=opts,oh=opts,a=idx,e=e,topic_tag=item['tag']))
    p=f"{OUT}/set{s+1}.json"
    json.dump(out,open(p,'w'),ensure_ascii=False,indent=2); open(p,'a').write('\n')
    print(p,len(out))
