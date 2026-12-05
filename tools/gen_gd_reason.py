import json, os, re, itertools, random

OUT='sectional_mock/ssc/gd/reasoning'
AL='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
def L(i): return AL[(i-1)%26]
def ordn(n):
    if 11<=n%100<=13: return f"{n}th"
    return f"{n}"+{1:'st',2:'nd',3:'rd'}.get(n%10,'th')
def pick(pool,correct,k=3):
    out=[]
    for x in pool:
        if x!=correct and x not in out: out.append(x)
    assert len(out)>=k,(pool,correct)
    return out[:k]

def weekday(y,m,d):
    if m<3: m+=12; y-=1
    K=y%100; J=y//100
    h=(d+13*(m+1)//5+K+K//4+J//4+5*J)%7
    return ['Saturday','Sunday','Monday','Tuesday','Wednesday','Thursday','Friday'][h]

def is_leap(y): return (y%4==0 and y%100!=0) or y%400==0

def same_cal(y):
    z=y+1
    while True:
        if is_leap(z)==is_leap(y) and weekday(z,1,1)==weekday(y,1,1): return z
        z+=1


import re as _re
_GVARY=[
 (r"^([A-Z]{2}) : ([A-Z]{2}) :: ([A-Z]{2}) : \?$",
  r"Complete the letter pair: \1 : \2 :: \3 : ?",
  r"^([A-Z]{2}) : ([A-Z]{2}) :: ([A-Z]{2}) : \?$",
  r"अक्षर युग्म पूरा कीजिए: \1 : \2 :: \3 : ?"),
 (r"^Three of the following four letter-clusters are alike in a certain way and one is different\. Select the odd letter-cluster: (.*)$",
  r"In the following four letter-clusters, three follow one pattern. Which one is different? \1",
  r"^दिए गए चार अक्षर-समूहों में से तीन किसी प्रकार समान हैं और एक भिन्न है। विषम अक्षर-समूह चुनिए: (.*)$",
  r"निम्नलिखित चार अक्षर-समूहों में से तीन एक ही पैटर्न पर हैं। कौन-सा भिन्न है? \1"),
 (r"^Find the missing number in the series: (.*)$",
  r"Which number completes the series: \1",
  r"^श्रेणी में गायब संख्या ज्ञात कीजिए: (.*)$",
  r"श्रेणी पूरी करने वाली संख्या चुनिए: \1"),
 (r"^Identify the wrong number in the following series: (.*)$",
  r"Find the term that does not fit the series: \1",
  r"^निम्नलिखित श्रेणी में गलत संख्या पहचानिए: (.*)$",
  r"श्रेणी में वह पद ज्ञात कीजिए जो पैटर्न से मेल नहीं खाता: \1"),
 (r"^In a certain code language, ('[^']*') is coded as ('[^']*')\. How will ('[^']*') be coded in the same code language\?$",
  r"If \1 is written as \2 in a code, how would \3 be written?",
  r"^किसी कूट भाषा में ('[^']*') को ('[^']*') लिखा जाता है। उसी कूट भाषा में ('[^']*') कैसे लिखा जाएगा\?$",
  r"यदि किसी कूट में \1 को \2 लिखा जाता है, तो \3 कैसे लिखा जाएगा?"),
 (r"^In a certain code language, ('[^']*') is coded as (\d+)\. How will ('[^']*') be coded in the same code language\?$",
  r"If \1 is coded as \2, what is the code of \3?",
  r"^किसी कूट भाषा में ('[^']*') को (\d+) लिखा जाता है। उसी कूट भाषा में ('[^']*') कैसे लिखा जाएगा\?$",
  r"यदि \1 का कूट \2 है, तो \3 का कूट क्या होगा?"),
 (r"^Which of the following words cannot be formed using the letters of the word ('[^']*')\? (.*)$",
  r"From the letters of \1, which word cannot be formed? \2",
  r"^निम्नलिखित में से कौन-सा शब्द ('[^']*') के अक्षरों का प्रयोग करके नहीं बनाया जा सकता\? (.*)$",
  r"\1 के अक्षरों से कौन-सा शब्द नहीं बनाया जा सकता? \2"),
 (r"^What is the angle between the hour hand and the minute hand of a clock at (\d{1,2}:\d{2})\?$",
  r"Find the angle between the hour and minute hands at \1.",
  r"^(\d{1,2}:\d{2}) बजे घड़ी की घंटे और मिनट की सुइयों के बीच का कोण क्या है\?$",
  r"\1 बजे घंटे और मिनट की सुइयों के बीच का कोण ज्ञात कीजिए।"),
 (r"^In a row of (\d+) students, A is (\d+)th from the left end\. What is his position from the right end\?$",
  r"A is \2th from the left end in a row of \1 students. Find the position from the right end.",
  r"^(\d+) विद्यार्थियों की एक पंक्ति में A बाएँ छोर से (\d+)th स्थान पर है। दाएँ छोर से उसका स्थान क्या है\?$",
  r"\1 विद्यार्थियों की पंक्ति में A बाएँ छोर से \2th स्थान पर है। दाएँ छोर से स्थान ज्ञात कीजिए।"),
 (r"^Three of the following four numbers are alike in a certain way and one is different\. Select the odd number: (.*)$",
  r"Which number is different from the other three? \1",
  r"^निम्नलिखित चार संख्याओं में से तीन किसी प्रकार समान हैं और एक भिन्न है। विषम संख्या चुनिए: (.*)$",
  r"इनमें से कौन-सी संख्या बाकी तीन से भिन्न है? \1"),
 (r"^(\d+) is related to (\d+) following a certain logic\. Following the same logic, (\d+) is related to which number\?$",
  r"If \1 : \2 under a rule, then \3 : ?",
  r"^(\d+) का (\d+) से एक निश्चित तर्क के आधार पर संबंध है। उसी तर्क से (\d+) का संबंध किस संख्या से है\?$",
  r"यदि \1 : \2 एक नियम से है, तो \3 : ?"),
 (r"^The calendar for the year (\d+) will be the same as which of the following years\? (.*)$",
  r"Which of these years has the same calendar as \1? \2",
  r"^वर्ष (\d+) का कैलेंडर निम्नलिखित में से किस वर्ष के समान होगा\? (.*)$",
  r"किस वर्ष का कैलेंडर \1 के समान है? \2"),
]

def _gvary(Q,s):
    if s%2==0: return Q
    for q in Q:
        for ep,er,hp,hr in _GVARY:
            if _re.search(ep,q['qe']): q['qe']=_re.sub(ep,er,q['qe'],count=1)
            if _re.search(hp,q['qh']): q['qh']=_re.sub(hp,hr,q['qh'],count=1)
    return Q

def build_set(s):
    Q=[]
    def add(qe,qh,ans,dist,tag,steps):
        Q.append(dict(qe=qe,qh=qh,ans=ans,dist=list(dist),tag=tag,steps=steps))

    # 1. letter series
    start,steps_,n=[('T',-2,7),('M',-3,6),('F',4,6),('K',-4,6),('C',5,6)][s]
    seq=[L(AL.index(start)+1+i*steps_) for i in range(5)]
    ans=L(AL.index(start)+1+5*steps_)
    add("A series is given with one term missing. Select the correct alternative that will complete the series: "+", ".join(seq)+", ?",
        "एक श्रेणी दी गई है जिसमें एक पद गायब है। श्रेणी पूरी करने वाला सही विकल्प चुनिए: "+", ".join(seq)+", ?",
        ans,pick([L(AL.index(ans)+k) for k in (1,-1,2,-2,3)],ans),'reasoning.alphabetical_series.letter_patterns',
        [f"Step 1: Har term pichhle term se {abs(steps_)} sthaan {'peeche' if steps_<0 else 'aage'} hai.",
         f"Step 2: Agla term = {ans}."])

    # 2. letter cluster analogy
    sh,pair=[(2,('UV','ST')),(3,('HK','EH')),(-4,('AE','EI')),(2,('PL','NJ')),(-3,('DG','GJ'))][s]
    w1,w2=pair
    q1=['AB','KL','RS','WX','EF'][s]
    q2=''.join(L(AL.index(c)+1-sh) for c in q1)
    add(f"{w1} : {w2} :: {q1} : ?",f"{w1} : {w2} :: {q1} : ?",q2,
        pick([q2[::-1],''.join(L(AL.index(c)+1-sh+1) for c in q1),''.join(L(AL.index(c)+1+sh) for c in q1)],q2),
        'reasoning.analogy.word_analogy',
        [f"Step 1: Doosre cluster ke letters pehle se {abs(sh)} {'peeche' if sh>0 else 'aage'} hain.",
         f"Step 2: {q1} -> {q2}."])

    # 3. odd letter cluster
    pat=[(2,3),(3,2),(2,4),(3,3),(2,5)][s]
    def tri(st,a,b): return L(st)+L(st+a)+L(st+a+b)
    good=[tri(1,pat[0],pat[1]),tri(7,pat[0],pat[1]),tri(13,pat[0],pat[1])]
    bad=tri(19,pat[0]+1,pat[1])
    clusters=good+[bad]; oddc=bad
    random.Random(3+s).shuffle(clusters)
    add("Three of the following four letter-clusters are alike in a certain way and one is different. Select the odd letter-cluster: "+", ".join(clusters),
        "दिए गए चार अक्षर-समूहों में से तीन किसी प्रकार समान हैं और एक भिन्न है। विषम अक्षर-समूह चुनिए: "+", ".join(clusters),
        oddc,[c for c in clusters if c!=oddc],'reasoning.odd_one_out.odd_one_out',
        [f"Step 1: Pehle teen me +{pat[0]}, phir +{pat[1]} ka pattern hai.",
         f"Step 2: {oddc} is pattern ko follow nahi karta."])

    # 4. number series missing
    a,d=[(789,-24),(608,-16),(325,15),(601,-4),(500,-25)][s]
    terms=[a+i*d for i in range(4)]; ans=a+4*d
    add("Find the missing number in the series: "+", ".join(map(str,terms))+", ?",
        "श्रेणी में गायब संख्या ज्ञात कीजिए: "+", ".join(map(str,terms))+", ?",
        str(ans),pick([str(ans+d),str(ans-d),str(ans+2*d)],str(ans)),'reasoning.number_series.number_series',
        [f"Step 1: Har term pichhle term se {abs(d)} {'kam' if d<0 else 'zyada'} hai.",
         f"Step 2: {terms[-1]} {'-' if d<0 else '+'} {abs(d)} = {ans}."])

    # 5. wrong number in series
    base,dd,corrupt=[(3,4,6),(7,6,-6),(5,7,6),(2,5,-6),(11,3,6)][s]
    ci=[3,4,2,3,4][s]
    seq=[base+i*dd for i in range(6)]
    right=seq[ci]
    for delta in (corrupt,5,-5,7,-7,9,-9):
        if right+delta not in seq:
            corrupt=delta; break
    wrongval=right+corrupt
    seq[ci]=wrongval
    add("Identify the wrong number in the following series: "+", ".join(map(str,seq)),
        "निम्नलिखित श्रेणी में गलत संख्या पहचानिए: "+", ".join(map(str,seq)),
        str(wrongval),pick([str(x) for x in seq],str(wrongval)),'reasoning.number_series.number_series',
        [f"Step 1: Series {base} se shuru, har baar {dd} badh rahi hai.",
         f"Step 2: {ci+1}va term {right} hona chahiye tha, isliye {wrongval} galat hai."])

    # 6. letter-number series
    st=[2,3,4,5,6][s]
    gaps=[3,5,7,9,11]
    pos=[0]
    for g in gaps[:3]: pos.append(pos[-1]+g)
    letters=[L(st+p) for p in pos]
    nums=[2,6,12,20]
    ans_letter=L(st+sum(gaps[:4]))
    add(f"Find the missing term in the series: {letters[0]}{nums[0]}, {letters[1]}{nums[1]}, {letters[2]}{nums[2]}, {letters[3]}{nums[3]}, ?",
        f"श्रेणी में गायब पद ज्ञात कीजिए: {letters[0]}{nums[0]}, {letters[1]}{nums[1]}, {letters[2]}{nums[2]}, {letters[3]}{nums[3]}, ?",
        f"{ans_letter}30",pick([f"{L(AL.index(ans_letter)+1)}30",f"{ans_letter}28",f"{ans_letter}32",f"{L(AL.index(ans_letter)+2)}30"],f"{ans_letter}30"),
        'reasoning.alphabetical_series.letter_patterns',
        ["Step 1: Letters ke beech ka antar 3, 5, 7, 9 badh raha hai; numbers 2, 6, 12, 20 = n(n+1).",
         f"Step 2: Agla term = {ans_letter}30."])

    # 7. letter coding
    word,shift,kw=[('QUIP',2,'KALE'),('BITE',3,'GAME'),('LOLL',2,'YARN'),('VISE',4,'TWIN'),('CAST',3,'LOAD')][s]
    def code(w,sh): return ''.join(L(AL.index(c)+1+sh+(i%2)) for i,c in enumerate(w))
    cword=code(word,shift); cans=code(kw,shift)
    add(f"In a certain code language, '{word}' is coded as '{cword}'. How will '{kw}' be coded in the same code language?",
        f"किसी कूट भाषा में '{word}' को '{cword}' लिखा जाता है। उसी कूट भाषा में '{kw}' कैसे लिखा जाएगा?",
        cans,pick([cans[::-1],''.join(L(AL.index(c)+1+shift) for c in kw),''.join(L(AL.index(c)+2+shift) for c in kw)],cans),
        'reasoning.coding.letter_coding',
        ["Step 1: Har letter apne sthaan ke hisaab se aage badhta hai (+%d, phir +%d)."%(shift,shift+1),
         f"Step 2: {kw} -> {cans}."])

    # 8. number coding (letter sum)
    w=['CAST','TAPES','MIND','RAIN','LOAD'][s]
    val=sum(AL.index(c)+1 for c in w)
    qw=['LOAD','MIND','CAST','TAPES','RAIN'][s]
    qv=sum(AL.index(c)+1 for c in qw)
    add(f"In a certain code language, '{w}' is coded as {val}. How will '{qw}' be coded in the same code language?",
        f"किसी कूट भाषा में '{w}' को {val} लिखा जाता है। उसी कूट भाषा में '{qw}' कैसे लिखा जाएगा?",
        str(qv),pick([str(qv+5),str(qv-5),str(qv+10),str(val)],str(qv)),'reasoning.coding.number_coding',
        [f"Step 1: Har letter ke sthaan ka yog = {val}.",
         f"Step 2: {qw} = {qv}."])

    # 9. dictionary order
    words=[['General','Generate','Generic','Gender','Generosity'],
           ['Maternal','Maternity','Material','Mathematics','Mate'],
           ['Nation','Nautical','Native','Nature','Naval'],
           ['Plain','Plan','Plant','Plane','Plate'],
           ['Sense','Senior','Sensible','Sentence','Sentiment']][s]
    order=sorted(range(len(words)),key=lambda i:words[i])
    ans=''.join(str(i+1) for i in order)
    pool=[]
    for k in range(3):
        perm=order[:]
        perm[k],perm[k+1]=perm[k+1],perm[k]
        pool.append(''.join(str(i+1) for i in perm))
    add(f"Arrange the given words in the sequence in which they occur in the dictionary: "+", ".join(f"{i+1}. {w}" for i,w in enumerate(words)),
        f"दिए गए शब्दों को शब्दकोश में आने वाले क्रम के अनुसार व्यवस्थित कीजिए: "+", ".join(f"{i+1}. {w}" for i,w in enumerate(words)),
        ans,pick(pool,ans),'reasoning.alphabetical_series.letter_patterns',
        ["Step 1: Pehle pehla akshar, phir aage ke akshar compare karo.",
         f"Step 2: Sahi kram = {ans}."])

    # 10. word formation
    base,opts,ans=[('ENVIRONMENT',['ENTER','MENTOR','VIRTUE','MINOR'],'VIRTUE'),
                   ('ADMINISTRATION',['MIND','RAIN','STATION','MOTOR'],'MOTOR'),
                   ('CATASTROPHE',['TEACH','STAR','CHASE','CREDIT'],'CREDIT'),
                   ('CONGRATULATIONS',['GROAN','CAUTION','ACTION','GRAND'],'GRAND'),
                   ('EQUALIZATION',['ZONE','LION','QUITE','LAZY'],'LAZY')][s]
    random.Random(10+s).shuffle(opts)
    add(f"Which of the following words cannot be formed using the letters of the word '{base}'? {', '.join(opts)}",
        f"निम्नलिखित में से कौन-सा शब्द '{base}' के अक्षरों का प्रयोग करके नहीं बनाया जा सकता? {', '.join(opts)}",
        ans,[x for x in opts if x!=ans][:3],'reasoning.alphabetical_series.letter_patterns',
        [f"Step 1: '{base}' me maujood letters aur unki sankhya gino.",
         f"Step 2: '{ans}' ke letters is shabd me nahi hain, isliye ye nahi ban sakta."])

    # 11. calendar day
    dates=[(2020,3,18),(2019,8,15),(2021,1,26),(2018,10,2),(2022,5,9)][s]
    y,m,d=dates; day=weekday(y,m,d)
    add(f"What was the day of the week on {d} {['January','February','March','April','May','June','July','August','September','October','November','December'][m-1]} {y}?",
        f"{d} {['जनवरी','फरवरी','मार्च','अप्रैल','मई','जून','जुलाई','अगस्त','सितंबर','अक्टूबर','नवंबर','दिसंबर'][m-1]} {y} को सप्ताह का कौन-सा दिन था?",
        day,pick(['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'],day),'reasoning.clock_and_calendar.clock_and_calendar',
        ["Step 1: Di gayi taareekh ka din Zeller ke sutra se nikalo.",
         f"Step 2: {d}/{m}/{y} = {day}."])

    # 12. clock angle
    times=[(2,50),(7,20),(3,40),(9,35),(5,15)][s]
    h,mi=times
    ang=abs(30*h-5.5*mi); ang=min(ang,360-ang)
    add(f"What is the angle between the hour hand and the minute hand of a clock at {h}:{mi:02d}?",
        f"{h}:{mi:02d} बजे घड़ी की घंटे और मिनट की सुइयों के बीच का कोण क्या है?",
        f"{int(ang) if ang==int(ang) else ang} degrees",pick([f"{int(ang)+10} degrees",f"{int(ang)-10} degrees",f"{int(ang)+20} degrees"],f"{int(ang) if ang==int(ang) else ang} degrees"),
        'reasoning.clock_and_calendar.clock_and_calendar',
        ["Step 1: Angle = |30H - 5.5M|.",
         f"Step 2: |30 x {h} - 5.5 x {mi}| = {ang} degrees."])

    # 13. ranking row
    N,pos,right=[(45,12,18),(60,25,22),(50,8,30),(40,17,15),(55,20,26)][s]
    ansr=N-pos+1
    add(f"In a row of {N} students, A is {ordn(pos)} from the left end. What is his position from the right end?",
        f"{N} विद्यार्थियों की एक पंक्ति में A बाएँ छोर से {ordn(pos)} स्थान पर है। दाएँ छोर से उसका स्थान क्या है?",
        ordn(ansr),pick([ordn(ansr+1),ordn(ansr-1),ordn(pos)],ordn(ansr)),'reasoning.ranking.position_and_order',
        ["Step 1: Right se sthaan = Total - Left se sthaan + 1.",
         f"Step 2: {N} - {pos} + 1 = {ansr}."])

    # 14. blood relation
    rel=[("Pointing to a boy, Meena said, 'He is the son of my grandfather's only son.' How is the boy related to Meena?","Brother"),
         ("A is the father of B. C is the mother of B. D is the brother of A. How is D related to C?","Brother-in-law"),
         ("P is the son of Q. Q is the sister of R. R is the father of S. How is P related to S?","Cousin"),
         ("X is the wife of Y. Z is the mother of Y. W is the daughter of Z. How is W related to X?","Sister-in-law"),
         ("M is the daughter of N. N is the son of O. P is the wife of O. How is M related to P?","Granddaughter")][s]
    q,a=rel
    add(q,q,a,pick(["Brother","Sister","Cousin","Uncle","Aunt","Brother-in-law","Sister-in-law","Granddaughter","Grandson"],a),
        'reasoning.blood_relations.family_relationships',
        ["Step 1: Rishton ki chain banao.","Step 2: Sahi rishta = %s."%a])

    # 15. direction
    d1,h1,t1,d2=[(6,'North','right',8),(9,'East','left',12),(8,'South','left',15),(5,'West','right',12),(12,'North','left',16)][s]
    vec={'North':(0,1),'South':(0,-1),'East':(1,0),'West':(-1,0)}
    turn={'North':{'left':'West','right':'East'},'South':{'left':'East','right':'West'},'East':{'left':'North','right':'South'},'West':{'left':'South','right':'North'}}
    x,y=vec[h1][0]*d1,vec[h1][1]*d1
    h2=turn[h1][t1]; x+=vec[h2][0]*d2; y+=vec[h2][1]*d2
    dist=int((x*x+y*y)**0.5)
    add(f"A person walks {d1} km towards {h1}. He then takes a {t1} turn and walks {d2} km. How far is he from the starting point?",
        f"एक व्यक्ति {h1} की ओर {d1} किमी चलता है। फिर {t1} मुड़कर {d2} किमी चलता है। वह प्रारंभिक बिंदु से कितनी दूर है?",
        f"{dist} km",pick([f"{dist+2} km",f"{dist-2} km",f"{d1+d2} km"],f"{dist} km"),'reasoning.direction_sense.direction_and_distance',
        [f"Step 1: Final position = {x} km east, {y} km north.",
         f"Step 2: Doori = sqrt({x}^2 + {y}^2) = {dist} km."])

    # helpers for puzzles
    def count_sols(names, cluefns, n, rot=False):
        sols=set()
        for p in itertools.permutations(range(n)):
            pos={nm:p.index(i) for i,nm in enumerate(names)}
            if all(f(pos) for f in cluefns):
                if rot:
                    b=pos[names[0]]
                    sols.add(tuple((pos[nm]-b)%n for nm in names))
                else:
                    sols.add(p)
        return len(sols)

    def prune(names, clues, n, rot=False):
        cur=clues[:]
        assert count_sols(names,[c[2] for c in cur],n,rot)==1
        i=len(cur)-1
        while i>=0:
            trial=cur[:i]+cur[i+1:]
            if count_sols(names,[c[2] for c in trial],n,rot)==1:
                cur=trial
            i-=1
        return cur

    # 16. linear 5 facing south
    n5=[['S','G','H','A','B'],['M','R','T','K','P'],['N','D','V','J','L'],['C','F','W','Q','Z'],['B','E','U','Y','O']][s]
    a5=[[1,4,0,3,2],[0,2,4,1,3],[4,1,3,0,2],[2,0,4,3,1],[3,1,4,2,0]][s]
    p5={n:a5[i] for i,n in enumerate(n5)}
    c5=[]
    for i,x in enumerate(n5):
        for y in n5[i+1:]:
            d=p5[x]-p5[y]
            if abs(d)==1:
                aa,bb=(x,y) if d==1 else (y,x)
                # facing south: left = +1 (right side in row is -x?)
                c5.append((f"{aa} sits immediately to the left of {bb}",f"{aa} {bb} के ठीक बाएँ बैठा है",(lambda aa=aa,bb=bb: lambda pos: pos[aa]==pos[bb]+1)()))
            else:
                k=abs(d)-1
                c5.append((f"Only {k} " + ("person sits" if k == 1 else "persons sit") + f" between {x} and {y}",f"{x} और {y} " + (f"के बीच केवल {k} व्यक्ति बैठा है" if k == 1 else f"के बीच केवल {k} व्यक्ति बैठे हैं"),(lambda x=x,y=y,k=k: lambda pos: abs(pos[x]-pos[y])==k+1)()))
    c5=[c for c in c5 if c[2](p5)]
    random.Random(5+s).shuffle(c5)
    c5l=prune(n5,c5,5)
    p5en="Five teachers "+", ".join(n5[:-1])+" and "+n5[-1]+" are sitting in a row facing south. "+" ".join(c[0]+"." for c in c5l)
    p5hi="पाँच शिक्षक "+", ".join(n5[:-1])+" और "+n5[-1]+" दक्षिण की ओर मुख करके एक पंक्ति में बैठे हैं। "+" ".join(c[1]+"।" for c in c5l)
    # facing south: left of a person is higher index in our arrangement (pos+1)
    inv5={p:n for n,p in p5.items()}
    who=inv5[2]
    ans5=inv5[p5[who]-2]
    add(p5en+f" Who sits second to the right of {who}?",p5hi+f" {who} के दाएँ दूसरे स्थान पर कौन बैठा है?",
        ans5,pick(n5,ans5),'reasoning.puzzles.arrangement_puzzles',
        [f"Step 1: Arrangement (left se right, south facing): {', '.join(n for n,_ in sorted(p5.items(),key=lambda kv:kv[1]))}.",
         f"Step 2: Sahi vyakti = {ans5}."])

    # 17-18. linear 7 north (2 questions)
    l7=[['A','B','C','D','E','F','G'],['P','Q','R','S','T','U','V'],['M','N','O','K','L','J','I'],['B','C','D','E','F','G','H'],['R','S','T','W','X','Y','Z']][s]
    la=[[0,5,1,3,6,2,4],[2,0,5,1,4,6,3],[1,4,0,5,2,6,3],[3,0,6,2,5,1,4],[0,4,2,6,1,5,3]][s]
    lp={n:la[i] for i,n in enumerate(l7)}
    lc=[]
    for i,x in enumerate(l7):
        for y in l7[i+1:]:
            d=lp[x]-lp[y]
            if abs(d)==1:
                aa,bb=(x,y) if d==1 else (y,x)
                lc.append((f"{aa} sits immediately to the right of {bb}",f"{aa} {bb} के ठीक दाएँ बैठा है",(lambda aa=aa,bb=bb: lambda pos: pos[aa]==pos[bb]+1)()))
            else:
                k=abs(d)-1
                lc.append((f"Only {k} " + ("person sits" if k == 1 else "persons sit") + f" between {x} and {y}",f"{x} और {y} " + (f"के बीच केवल {k} व्यक्ति बैठा है" if k == 1 else f"के बीच केवल {k} व्यक्ति बैठे हैं"),(lambda x=x,y=y,k=k: lambda pos: abs(pos[x]-pos[y])==k+1)()))
    lc=[c for c in lc if c[2](lp)]
    random.Random(17+s).shuffle(lc)
    lcl=prune(l7,lc,7)
    l7en="Seven persons "+", ".join(l7[:-1])+" and "+l7[-1]+" are sitting in a straight row facing north. "+" ".join(c[0]+"." for c in lcl)
    l7hi="सात व्यक्ति "+", ".join(l7[:-1])+" और "+l7[-1]+" उत्तर की ओर मुख करके एक सीधी पंक्ति में बैठे हैं। "+" ".join(c[1]+"।" for c in lcl)
    order=[n for n,_ in sorted(lp.items(),key=lambda kv:kv[1])]
    add(l7en+" Who sits third from the right end?",l7hi+" दाएँ छोर से तीसरे स्थान पर कौन बैठा है?",
        order[-3],pick(l7,order[-3]),'reasoning.puzzles.arrangement_puzzles',
        [f"Step 1: Row (left se right): {', '.join(order)}.",f"Step 2: Dayein se teesra = {order[-3]}."])
    add(l7en+" Who sits at the extreme right end?",l7hi+" सबसे दाएँ छोर पर कौन बैठा है?",
        order[-1],pick(l7,order[-1]),'reasoning.puzzles.arrangement_puzzles',
        [f"Step 1: Row (left se right): {', '.join(order)}.",
         f"Step 2: Dayein chor par {order[-1]} hai."])

    # 19-20. circular 7 facing centre
    c7=[['A','B','C','D','E','F','G'],['K','L','M','N','O','P','Q'],['R','S','T','U','V','W','X'],['C','D','E','F','G','H','I'],['M','N','P','Q','R','S','T']][s]
    ca=[[0,3,5,1,6,2,4],[0,2,4,6,1,3,5],[0,4,1,5,2,6,3],[0,5,2,6,3,1,4],[0,6,4,2,1,5,3]][s]
    cp={n:ca[i] for i,n in enumerate(c7)}
    cc=[]
    for x in c7:
        for y in c7:
            if x==y: continue
            off=(cp[x]-cp[y])%7
            if off in (1,2,3):
                en={1:'immediately to the left of',2:'second to the left of',3:'third to the left of'}[off]
                hi={1:'के ठीक बाएँ',2:'के बाएँ दूसरे स्थान पर',3:'के बाएँ तीसरे स्थान पर'}[off]
            else:
                k=7-off
                en={1:'immediately to the right of',2:'second to the right of',3:'third to the right of'}[k]
                hi={1:'के ठीक दाएँ',2:'के दाएँ दूसरे स्थान पर',3:'के दाएँ तीसरे स्थान पर'}[k]
            cc.append((f"{x} sits {en} {y}.",f"{x} {y} {hi} बैठा है।",(lambda x=x,y=y,off=off: lambda pos: (pos[x]-pos[y])%7==off)()))
    cc=[c for c in cc if c[2](cp)]
    random.Random(19+s).shuffle(cc)
    ccl=prune(c7,cc,7,rot=True)
    c7en="Seven persons "+", ".join(c7[:-1])+" and "+c7[-1]+" are sitting around a circular table, facing the centre. "+" ".join(c[0] for c in ccl)
    c7hi="सात व्यक्ति "+", ".join(c7[:-1])+" और "+c7[-1]+" एक वृत्ताकार मेज के चारों ओर केंद्र की ओर मुख करके बैठे हैं। "+" ".join(c[1] for c in ccl)
    inv={p:n for n,p in cp.items()}
    t1=c7[s%7]; ans1=inv[(cp[t1]+2)%7]
    add(c7en+f" Who sits second to the left of {t1}?",c7hi+f" {t1} के बाएँ दूसरे स्थान पर कौन बैठा है?",
        ans1,pick(c7,ans1),'reasoning.puzzles.arrangement_puzzles',
        [f"Step 1: Arrangement (clockwise): {', '.join(n for n,_ in sorted(cp.items(),key=lambda kv:kv[1]))}.",
         f"Step 2: Sahi uttar {ans1}."])
    t2=c7[(s+3)%7]; ans2=inv[(cp[t2]-3)%7]
    add(c7en+f" Who sits third to the right of {t2}?",c7hi+f" {t2} के दाएँ तीसरे स्थान पर कौन बैठा है?",
        ans2,pick(c7,ans2),'reasoning.puzzles.arrangement_puzzles',
        [f"Step 1: Arrangement (clockwise): {', '.join(n for n,_ in sorted(cp.items(),key=lambda kv:kv[1]))}.",
         f"Step 2: Sahi uttar {ans2}."])

    # 21. circular 7 facing outside
    co=[['P','Q','R','S','T','U','V'],['A','B','C','D','E','F','G'],['K','L','M','N','O','P','Q'],['R','S','T','U','V','W','X'],['C','D','E','F','G','H','I']][s]
    coa=[[0,2,4,6,1,3,5],[0,3,6,2,5,1,4],[0,4,1,5,2,6,3],[0,6,5,4,3,2,1],[0,5,3,1,6,4,2]][s]
    cop={n:coa[i] for i,n in enumerate(co)}
    occ=[]
    for x in co:
        for y in co:
            if x==y: continue
            off=(cop[x]-cop[y])%7
            # facing outside: left is clockwise? left of y is (pos-1)
            if off in (1,2,3):
                en={1:'immediately to the right of',2:'second to the right of',3:'third to the right of'}[off]
                hi={1:'के ठीक दाएँ',2:'के दाएँ दूसरे स्थान पर',3:'के दाएँ तीसरे स्थान पर'}[off]
            else:
                k=7-off
                en={1:'immediately to the left of',2:'second to the left of',3:'third to the left of'}[k]
                hi={1:'के ठीक बाएँ',2:'के बाएँ दूसरे स्थान पर',3:'के बाएँ तीसरे स्थान पर'}[k]
            occ.append((f"{x} sits {en} {y}.",f"{x} {y} {hi} बैठा है।",(lambda x=x,y=y,off=off: lambda pos: (pos[x]-pos[y])%7==off)()))
    occ=[c for c in occ if c[2](cop)]
    random.Random(21+s).shuffle(occ)
    occl=prune(co,occ,7,rot=True)
    coen="Seven persons "+", ".join(co[:-1])+" and "+co[-1]+" are sitting around a circular table, facing outside the centre. "+" ".join(c[0] for c in occl)
    cohi="सात व्यक्ति "+", ".join(co[:-1])+" और "+co[-1]+" एक वृत्ताकार मेज के चारों ओर केंद्र से बाहर की ओर मुख करके बैठे हैं। "+" ".join(c[1] for c in occl)
    inv2={p:n for n,p in cop.items()}
    t3=co[s%7]; ans3=inv2[(cop[t3]-2)%7]
    add(coen+f" Who sits second to the left of {t3}?",cohi+f" {t3} के बाएँ दूसरे स्थान पर कौन बैठा है?",
        ans3,pick(co,ans3),'reasoning.puzzles.arrangement_puzzles',
        [f"Step 1: Bahar mukh hone par baayein-daayein ulta hota hai; arrangement: {', '.join(n for n,_ in sorted(cop.items(),key=lambda kv:kv[1]))}.",
         f"Step 2: Sahi uttar {ans3}."])

    # 22. floor puzzle 6
    fnames=[['A','B','C','D','E','F'],['P','Q','R','S','T','U'],['K','L','M','N','O','W'],['V','W','X','Y','Z','G'],['D','E','F','G','H','I']][s]
    fa=[[0,2,5,1,4,3],[2,0,4,5,1,3],[1,2,3,5,0,4],[0,3,1,5,2,4],[2,3,0,4,5,1]][s]
    fp={n:fa[i] for i,n in enumerate(fnames)}
    fc=[]
    for i,x in enumerate(fnames):
        for y in fnames[i+1:]:
            d=fp[x]-fp[y]
            if abs(d)==1:
                aa,bb=(x,y) if d==1 else (y,x)
                fc.append((f"{aa} lives immediately above {bb}",f"{aa} {bb} के ठीक ऊपर रहता है",(lambda aa=aa,bb=bb: lambda pos: pos[aa]==pos[bb]+1)()))
            else:
                k=abs(d)-1
                fc.append((f"Only {k} " + ("person lives" if k == 1 else "people live") + f" between {x} and {y}",f"{x} और {y} " + (f"के बीच केवल {k} व्यक्ति रहता है" if k == 1 else f"के बीच केवल {k} लोग रहते हैं"),(lambda x=x,y=y,k=k: lambda pos: abs(pos[x]-pos[y])==k+1)()))
    fc=[c for c in fc if c[2](fp)]
    random.Random(22+s).shuffle(fc)
    fcl=prune(fnames,fc,6)
    fen="Six persons "+", ".join(fnames[:-1])+" and "+fnames[-1]+" live on six different floors of a building. The lowermost floor is numbered 1 and the topmost floor is numbered 6. "+" ".join(c[0]+"." for c in fcl)
    fhi="छह व्यक्ति "+", ".join(fnames[:-1])+" और "+fnames[-1]+" एक इमारत की छह अलग-अलग मंज़िलों पर रहते हैं। सबसे नीचे की मंज़िल 1 और सबसे ऊपर की मंज़िल 6 है। "+" ".join(c[1]+"।" for c in fcl)
    who=sorted(fnames,key=lambda n:fp[n])[s%6]; fl=fp[who]+1
    add(fen+f" On which floor does {who} live?",fhi+f" {who} किस मंज़िल पर रहता है?",
        f"Floor number {fl}",pick([f"Floor number {k}" for k in range(1,7)],f"Floor number {fl}"),'reasoning.puzzles.arrangement_puzzles',
        [f"Step 1: Floor arrangement (1 se 6): {', '.join(n for n,_ in sorted(fp.items(),key=lambda kv:kv[1]))}.",
         f"Step 2: {who} floor {fl} par hai."])

    # 23. syllogism
    syl=[("All roses are flowers. Some flowers are red.","Conclusions: I. Some roses are red. II. Some red are flowers.","सभी गुलाब फूल हैं। कुछ फूल लाल हैं।","निष्कर्ष: I. कुछ गुलाब लाल हैं। II. कुछ लाल फूल हैं।",["Only conclusion I follows","Only conclusion II follows","Both follow","Neither follows"],"Only conclusion II follows"),
         ("Some boys are players. All players are singers.","Conclusions: I. Some boys are singers. II. All boys are singers.","कुछ लड़के खिलाड़ी हैं। सभी खिलाड़ी गायक हैं।","निष्कर्ष: I. कुछ लड़के गायक हैं। II. सभी लड़के गायक हैं।",["Only conclusion I follows","Only conclusion II follows","Both follow","Neither follows"],"Only conclusion I follows"),
         ("No pen is a pencil. All pencils are erasers.","Conclusions: I. No pen is an eraser. II. Some erasers are pencils.","कोई पेन पेंसिल नहीं है। सभी पेंसिल इरेज़र हैं।","निष्कर्ष: I. कोई पेन इरेज़र नहीं है। II. कुछ इरेज़र पेंसिल हैं।",["Only conclusion I follows","Only conclusion II follows","Both follow","Neither follows"],"Only conclusion II follows"),
         ("All chairs are tables. All tables are furniture.","Conclusions: I. All chairs are furniture. II. Some furniture are chairs.","सभी कुर्सियाँ मेज़ हैं। सभी मेज़ फर्नीचर हैं।","निष्कर्ष: I. सभी कुर्सियाँ फर्नीचर हैं। II. कुछ फर्नीचर कुर्सियाँ हैं।",["Only conclusion I follows","Only conclusion II follows","Both follow","Neither follows"],"Both follow"),
         ("Some trees are green. All green things are plants.","Conclusions: I. Some trees are plants. II. All plants are trees.","कुछ पेड़ हरे हैं। सभी हरी चीज़ें पौधे हैं।","निष्कर्ष: I. कुछ पेड़ पौधे हैं। II. सभी पौधे पेड़ हैं।",["Only conclusion I follows","Only conclusion II follows","Both follow","Neither follows"],"Only conclusion I follows")][s]
    st_,co,st_hi,co_hi,opts,ans=syl
    add(f"Read the statements and conclusions and decide which conclusion logically follows. Statements: {st_} {co}",
        f"कथन और निष्कर्ष पढ़िए और तय कीजिए कि कौन-सा निष्कर्ष तार्किक रूप से निकलता है। कथन: {st_hi} {co_hi}",
        ans,opts,'reasoning.syllogism.logical_conclusions',
        ["Step 1: Statements ko Venn diagram ki tarah socho.","Step 2: Sirf wahi nishkarsh valid hai jo har sthiti me sach ho."])

    # 24. statement + assumption
    sa=[("Statement: 'Please keep the library silent.' - A notice in a reading room.","Assumptions: I. People can read the notice. II. Silence helps readers concentrate.","कथन: 'कृपया पुस्तकालय में शांति रखें।' - वाचन कक्ष में सूचना।","पूर्वधारणाएँ: I. लोग सूचना पढ़ सकते हैं। II. शांति से पाठकों को ध्यान केंद्रित करने में मदद मिलती है।",["Only assumption I is implicit","Only assumption II is implicit","Both I and II are implicit","Neither is implicit"],"Both I and II are implicit"),
        ("Statement: 'Use the mobile app to book your train ticket.' - A railway advertisement.","Assumptions: I. Passengers have access to a mobile phone. II. Online booking is convenient for passengers.","कथन: 'अपनी ट्रेन टिकट बुक करने के लिए मोबाइल ऐप का उपयोग करें।' - रेलवे का विज्ञापन।","पूर्वधारणाएँ: I. यात्रियों के पास मोबाइल फोन है। II. ऑनलाइन बुकिंग यात्रियों के लिए सुविधाजनक है।",["Only assumption I is implicit","Only assumption II is implicit","Both I and II are implicit","Neither is implicit"],"Both I and II are implicit"),
        ("Statement: 'Do not use plastic bags.' - A public notice.","Assumptions: I. Plastic bags harm the environment. II. People may stop using plastic bags if reminded.","कथन: 'प्लास्टिक बैग का उपयोग न करें।' - एक सार्वजनिक सूचना।","पूर्वधारणाएँ: I. प्लास्टिक बैग पर्यावरण को नुकसान पहुँचाते हैं। II. याद दिलाने पर लोग प्लास्टिक बैग का उपयोग बंद कर सकते हैं।",["Only assumption I is implicit","Only assumption II is implicit","Both I and II are implicit","Neither is implicit"],"Both I and II are implicit"),
        ("Statement: 'Candidates should reach the centre 30 minutes before the exam.' - An exam notice.","Assumptions: I. Candidates may be late if not told. II. Extra time is needed for verification.","कथन: 'उम्मीदवारों को परीक्षा से 30 मिनट पहले केंद्र पहुँचना चाहिए।' - परीक्षा सूचना।","पूर्वधारणाएँ: I. बताए बिना उम्मीदवार देर कर सकते हैं। II. सत्यापन के लिए अतिरिक्त समय चाहिए।",["Only assumption I is implicit","Only assumption II is implicit","Both I and II are implicit","Neither is implicit"],"Both I and II are implicit"),
        ("Statement: 'Plant more trees to reduce air pollution.' - An awareness campaign.","Assumptions: I. Trees help reduce air pollution. II. Everyone will plant a tree.","कथन: 'वायु प्रदूषण कम करने के लिए अधिक पेड़ लगाएँ।' - एक जागरूकता अभियान।","पूर्वधारणाएँ: I. पेड़ वायु प्रदूषण कम करने में मदद करते हैं। II. हर व्यक्ति पेड़ लगाएगा।",["Only assumption I is implicit","Only assumption II is implicit","Both I and II are implicit","Neither is implicit"],"Only assumption I is implicit")][s]
    st_,as_,st_hi,as_hi,opts,ans=sa
    add(f"In the question below, a statement is followed by two assumptions. Decide which assumption(s) is/are implicit. {st_} {as_}",
        f"नीचे एक कथन के बाद दो पूर्वधारणाएँ दी गई हैं। तय कीजिए कि कौन-सी पूर्वधारणा/पूर्वधारणाएँ निहित हैं। {st_hi} {as_hi}",
        ans,opts,'reasoning.logical_reasoning.critical_reasoning',
        ["Step 1: Statement ko meaningful banane wali baat dhundo.","Step 2: Wahi assumption implicit hai."])

    # 25. marks comparison
    names=[('A','B','C','D','E','F'),('P','Q','R','S','T','U'),('K','L','M','N','O','W'),('V','W','X','Y','Z','G'),('D','E','F','G','H','I')][s]
    arr=[['C','E','A','F','B','D'],['S','P','T','Q','R','U'],['M','K','O','N','W','L'],['W','V','Z','X','G','Y'],['F','E','H','D','I','G']][s]
    add(f"Six students {', '.join(names[:-1])} and {names[-1]} scored different marks. {arr[1]} scored less than {arr[4]} but more than {arr[0]}. {arr[4]} was the second highest scorer. {arr[2]} did not score more than {arr[4]}. {arr[3]} did not score less than {arr[1]}. How many students scored more than {arr[2]}?",
        f"छह विद्यार्थियों {', '.join(names[:-1])} और {names[-1]} ने अलग-अलग अंक प्राप्त किए। {arr[1]} ने {arr[4]} से कम परंतु {arr[0]} से अधिक अंक पाए। {arr[4]} दूसरा सर्वाधिक अंक पाने वाला था। {arr[2]} ने {arr[4]} से अधिक अंक नहीं पाए। {arr[3]} ने {arr[1]} से कम अंक नहीं पाए। {arr[2]} से अधिक कितने विद्यार्थियों ने अंक पाए?",
        "3",pick(['1','2','3','4'],'3'),'reasoning.ranking.position_and_order',
        [f"Step 1: Arohi kram: {', '.join(arr)}.",f"Step 2: {arr[2]} se zyada 3 log hain."])

    # 26. alphabet position
    k,from_end=[(10,4),(12,5),(9,3),(15,6),(11,2)][s]
    # 4th to the left of 10th from right
    idx=26-from_end+1-k  # 1-based position from left
    ans=AL[idx-1]
    add(f"Which letter is {ordn(k)} to the left of the {ordn(from_end)} letter from the right in the English alphabet?",
        f"अंग्रेज़ी वर्णमाला में दाएँ से {ordn(from_end)} अक्षर के {ordn(k)} बाएँ कौन-सा अक्षर है?",
        ans,pick([L(AL.index(ans)+d) for d in (1,-1,2,-2)],ans),'reasoning.letter_pairing.alphabetical_pairs',
        [f"Step 1: Dayein se {from_end}va letter = {AL[26-from_end]}.",
         f"Step 2: Uske {k} baayein = {ans}."])

    # 27. odd number out
    sets,ans=[([121,144,169,180],'180'),([64,125,216,243],'243'),([81,100,121,150],'150'),
              ([25,36,49,60],'60'),([8,27,64,100],'100')][s]
    random.Random(27+s).shuffle(sets)
    add(f"Three of the following four numbers are alike in a certain way and one is different. Select the odd number: {', '.join(map(str,sets))}",
        f"निम्नलिखित चार संख्याओं में से तीन किसी प्रकार समान हैं और एक भिन्न है। विषम संख्या चुनिए: {', '.join(map(str,sets))}",
        ans,[str(x) for x in sets if str(x)!=ans],'reasoning.odd_one_out.odd_one_out',
        ["Step 1: Teeno sankhyaayein kisi ke varg/ghan hain.",
         f"Step 2: {ans} is pattern me nahi hai."])

    # 28. number analogy
    a,b=[(7,64),(9,100),(5,36),(12,169),(8,81)][s]
    add(f"{a} is related to {b} following a certain logic. Following the same logic, {a+1} is related to which number?",
        f"{a} का {b} से एक निश्चित तर्क के आधार पर संबंध है। उसी तर्क से {a+1} का संबंध किस संख्या से है?",
        str((a+2)**2),pick([str((a+2)**2+2),str((a+2)**2-2),str((a+1)**2)],str((a+2)**2)),'reasoning.numeric_analogy.number_relationships',
        [f"Step 1: {a} + 1 = {a+1}; ({a+1})^2 = {b}.",
         f"Step 2: {a+2}^2 = {(a+2)**2}."])

    # 29. word analogy
    wa=[("Pen : Write :: Knife : ?","Cut"),("Bird : Fly :: Fish : ?","Swim"),("Doctor : Hospital :: Teacher : ?","School"),
        ("Book : Read :: Song : ?","Listen"),("Cow : Calf :: Dog : ?","Puppy")][s]
    q,ans=wa
    add(f"Select the related word: {q}",f"संबंधित शब्द चुनिए: {q}",ans,
        pick(["Cut","Swim","School","Listen","Puppy","Hive","Kitchen","Garden"],ans),'reasoning.analogy.word_analogy',
        ["Step 1: Pehle jodi me kaam ya sambandh dekho.",f"Step 2: Sahi vikalp {ans} hai."])

    # 30. calendar repetition
    y=[2011,2015,2018,2009,2013][s]
    ny=same_cal(y)
    opts=[ny, ny+1, ny+6, ny-1]
    add(f"The calendar for the year {y} will be the same as which of the following years? {', '.join(map(str,opts))}",
        f"वर्ष {y} का कैलेंडर निम्नलिखित में से किस वर्ष के समान होगा? {', '.join(map(str,opts))}",
        str(ny),[str(x) for x in opts if x!=ny][:3],'reasoning.clock_and_calendar.clock_and_calendar',
        [f"Step 1: Same calendar ke liye 1 January ka din aur leap/non-leap same hona chahiye.",
         f"Step 2: Agla aisa varsh {ny} hai."])

    return _gvary(Q,s)

KEYS=['reasoning.alphabetical_series.letter_patterns','reasoning.analogy.word_analogy','reasoning.odd_one_out.odd_one_out',
'reasoning.number_series.number_series','reasoning.coding.letter_coding','reasoning.coding.number_coding',
'reasoning.clock_and_calendar.clock_and_calendar','reasoning.ranking.position_and_order',
'reasoning.blood_relations.family_relationships','reasoning.direction_sense.direction_and_distance',
'reasoning.puzzles.arrangement_puzzles','reasoning.syllogism.logical_conclusions',
'reasoning.logical_reasoning.critical_reasoning','reasoning.numeric_analogy.number_relationships',
'reasoning.letter_pairing.alphabetical_pairs']

os.makedirs(OUT,exist_ok=True)
for s in range(5):
    Q=build_set(s)
    assert len(Q)==30,(s,len(Q))
    seq=[(i+s)%4 for i in range(30)]
    out=[]
    for i,(item,idx) in enumerate(zip(Q,seq),1):
        dist=[]
        for x in item['dist']:
            if x!=item['ans'] and x not in dist: dist.append(x)
        assert len(dist)>=3,(s,i,item['ans'],item['dist'])
        opts=[]; it=iter(dist)
        for j in range(4):
            opts.append(item['ans'] if j==idx else next(it))
        assert len(set(opts))==4,(s,i,opts)
        assert item['tag'] in KEYS,(s,i,item['tag'])
        steps=[re.sub(r'^Step \d+: ','',t) for t in item['steps']]+[f"Atah, sahi vikalp '{item['ans']}' hai."]
        e='\n'.join(f"Step {k}: {t}" for k,t in enumerate(steps,1))
        out.append(dict(p_id=f"ssc_gd_reason_s{s+1}_{i:02d}",qe=item['qe'],qh=item['qh'],oe=opts,oh=opts,a=idx,e=e,topic_tag=item['tag']))
    p=f"{OUT}/set{s+1}.json"
    json.dump(out,open(p,'w'),ensure_ascii=False,indent=2); open(p,'a').write('\n')
    print(p,len(out))
