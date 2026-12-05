import json, os, re
OUT='sectional_mock/rrb/ntpc/reasoning'
A='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
def L(i): return A[(i-1)%26]
def pick(pool, correct, k=3):
    out=[]
    for x in pool:
        if x!=correct and x not in out: out.append(x)
    assert len(out)>=k,(pool,correct)
    return out[:k]
def build_set(s):
    Q=[]
    def add(qe,qh,ans,dist,tag,steps):
        Q.append(dict(qe=qe,qh=qh,ans=str(ans),dist=[str(x) for x in dist],tag=tag,steps=steps))

    # 1 arithmetic series
    a,d=[(7,5),(12,7),(9,6),(15,8),(11,4)][s]
    terms=[a+i*d for i in range(5)]; ans=a+5*d
    if s%2==0:
        add("Find the next term of the series: "+", ".join(map(str,terms))+", ?",
            "श्रेणी का अगला पद ज्ञात कीजिए: "+", ".join(map(str,terms))+", ?",
            ans,pick([ans-2,ans+3,ans-d,ans+d,ans+6],ans),'reasoning.number_series.number_series',
            [f"Step 1: Har pad me {d} ka antar hai.",f"Step 2: {terms[-1]} + {d} = {ans}."])
    else:
        add("What is the sixth term of the series "+", ".join(map(str,terms))+"?",
            "श्रेणी "+", ".join(map(str,terms))+" का छठा पद क्या है?",
            ans,pick([ans-2,ans+3,ans-d,ans+d,ans+6],ans),'reasoning.number_series.number_series',
            [f"Step 1: Samantar antar {d} hai.",f"Step 2: Chhatha pad = {terms[-1]} + {d} = {ans}."])

    # 2 geometric series
    a2,k=[(3,2),(2,3),(5,2),(4,3),(7,2)][s]
    t2=[a2*(k**i) for i in range(4)]; ans2=a2*(k**4)
    if s%2==0:
        add("Complete the series: "+", ".join(map(str,t2))+", ?",
            "श्रेणी पूरी कीजिए: "+", ".join(map(str,t2))+", ?",
            ans2,pick([ans2-k,ans2+k,ans2//2,ans2*2,ans2-1],ans2),'reasoning.number_series.number_series',
            [f"Step 1: Har pad pichle pad ka {k} guna hai.",f"Step 2: {t2[-1]} x {k} = {ans2}."])
    else:
        add("Which number continues the pattern "+", ".join(map(str,t2))+"?",
            "कौन-सी संख्या पैटर्न "+", ".join(map(str,t2))+" को आगे बढ़ाती है?",
            ans2,pick([ans2-k,ans2+k,ans2//2,ans2*2,ans2-1],ans2),'reasoning.number_series.number_series',
            [f"Step 1: Ratio {k} constant hai.",f"Step 2: Agla pad {ans2} hai."])

    # 3 letter series forward
    st,sk=[(1,2),(2,3),(4,2),(3,4),(5,3)][s]
    ls=[L(st+i*sk) for i in range(5)]; ansl=L(st+5*sk)
    if s%2==0:
        add("Complete the letter series: "+", ".join(ls)+", ?",
            "अक्षर श्रेणी पूरी कीजिए: "+", ".join(ls)+", ?",
            ansl,pick(list(A),ansl),'reasoning.alphabetical_series.letter_patterns',
            [f"Step 1: Har akshar {sk} sthaan aage hai.",f"Step 2: {ls[-1]} + {sk} = {ansl}."])
    else:
        add("Which letter should replace the question mark in "+", ".join(ls)+", ?",
            ", ".join(ls)+", ? में प्रश्नवाचक चिह्न के स्थान पर कौन-सा अक्षर आएगा?",
            ansl,pick(list(A),ansl),'reasoning.alphabetical_series.letter_patterns',
            [f"Step 1: Kram {sk} akshar ka hai.",f"Step 2: Uttar {ansl} hai."])

    # 4 letter series backward
    st2,sk2=[(24,2),(22,3),(20,2),(25,3),(19,4)][s]
    ls2=[L(st2-i*sk2) for i in range(5)]; ansl2=L(st2-5*sk2)
    if s%2==0:
        add("Find the next letter in the series: "+", ".join(ls2)+", ?",
            "श्रेणी में अगला अक्षर ज्ञात कीजिए: "+", ".join(ls2)+", ?",
            ansl2,pick(list(A),ansl2),'reasoning.alphabetical_series.letter_patterns',
            [f"Step 1: Har baar {sk2} akshar peeche.",f"Step 2: {ls2[-1]} - {sk2} = {ansl2}."])
    else:
        add("The series "+", ".join(ls2)+" continues with which letter?",
            "श्रेणी "+", ".join(ls2)+" किस अक्षर के साथ आगे बढ़ेगी?",
            ansl2,pick(list(A),ansl2),'reasoning.alphabetical_series.letter_patterns',
            [f"Step 1: Pattern me {sk2} ka ghatav hai.",f"Step 2: Agla akshar {ansl2}."])

    # 5 number analogy
    x,m,c=[(4,2,1),(3,3,2),(5,2,3),(6,2,1),(2,5,3)][s]
    b=x*m+c; z=7 if s!=4 else 9; ansn=z*m+c
    if s%2==0:
        add(f"If {x} : {b}, then {z} : ?",
            f"यदि {x} : {b} है, तो {z} : ?",
            ansn,pick([ansn+1,ansn-1,ansn+2,ansn-2,ansn+5,b],ansn),'reasoning.numeric_analogy.number_relationships',
            [f"Step 1: Pattern = number x {m} + {c}.",f"Step 2: {z} x {m} + {c} = {ansn}."])
    else:
        add(f"Find the missing number: {x} : {b} :: {z} : ?",
            f"अनुपस्थित संख्या ज्ञात कीजिए: {x} : {b} :: {z} : ?",
            ansn,pick([ansn+1,ansn-1,ansn+2,ansn-2,ansn+5,b],ansn),'reasoning.numeric_analogy.number_relationships',
            [f"Step 1: {b} = {x} x {m} + {c}.",f"Step 2: Isi niyam se {z} x {m} + {c} = {ansn}."])

    # 6 letter cluster analogy
    a3,sh=[(1,2),(2,4),(3,3),(5,2),(7,5)][s]
    pair=f"{L(a3)}{L(a3+1)}"; pair2=f"{L(a3+sh)}{L(a3+sh+1)}"
    c3=a3+2*sh; q3=f"{L(c3)}{L(c3+1)}"; ans3=f"{L(c3+sh)}{L(c3+sh+1)}"
    if s%2==0:
        add(f"{pair} : {pair2} :: {q3} : ?",
            f"{pair} : {pair2} :: {q3} : ?",
            ans3,pick([f"{L(c3+1)}{L(c3+2)}",f"{L(c3+sh-1)}{L(c3+sh)}",f"{L(c3+2*sh)}{L(c3+2*sh+1)}",q3],ans3),
            'reasoning.letter_pairing.alphabetical_pairs',
            [f"Step 1: Pehle jode ke dono akshar {sh} sthaan aage hain.",f"Step 2: Isliye uttar {ans3} hai."])
    else:
        add(f"Select the pair that completes the analogy {pair} : {pair2} :: {q3} : ?",
            f"अनुरूपता {pair} : {pair2} :: {q3} : ? पूरी करने वाला युग्म चुनिए।",
            ans3,pick([f"{L(c3+1)}{L(c3+2)}",f"{L(c3+sh-1)}{L(c3+sh)}",f"{L(c3+2*sh)}{L(c3+2*sh+1)}",q3],ans3),
            'reasoning.letter_pairing.alphabetical_pairs',
            [f"Step 1: Har jode me {sh} ka antar hai.",f"Step 2: Chhaya gaya yugm {ans3} hai."])

    # 7 odd number out
    groups=[([8,27,64,125,100],100),([2,3,5,7,9],9),([4,9,16,25,30],30),
            ([6,10,14,18,21],21),([11,13,17,19,21],21)]
    nums,bad=groups[s]
    if s%2==0:
        add("Which number does not belong to the group? "+", ".join(map(str,nums)),
            "कौन-सी संख्या समूह से संबंधित नहीं है? "+", ".join(map(str,nums)),
            bad,pick([x for x in nums if x!=bad],bad),'reasoning.odd_one_out.odd_one_out',
            [f"Step 1: Baaki sabhi sankhyaon me saman gun hai.",f"Step 2: {bad} is niyam ko nahi follow karta."])
    else:
        add("Three of the following five numbers share a property. Select the different number: "+", ".join(map(str,nums)),
            "निम्नलिखित पाँच संख्याओं में से तीन में एक गुण समान है। भिन्न संख्या चुनिए: "+", ".join(map(str,nums)),
            bad,pick([x for x in nums if x!=bad],bad),'reasoning.odd_one_out.odd_one_out',
            [f"Step 1: Saman gun wale numbers chhantte hain.",f"Step 2: {bad} bhinn hai."])

    # 8 letter coding
    words=[('CAT','DOG'),('PEN','CUP'),('BOOK','TREE'),('FAN','BAG'),('SUN','MAT')]
    shifts=[1,2,1,3,2]
    src,tgt=words[s]; sh2=shifts[s]
    code=''.join(chr((ord(ch)-65+sh2)%26+65) for ch in tgt)
    if s%2==0:
        add(f"In a certain code, {src} is written as "+''.join(chr((ord(ch)-65+sh2)%26+65) for ch in src)+f". How is {tgt} written in that code?",
            f"किसी कूट भाषा में {src} को "+''.join(chr((ord(ch)-65+sh2)%26+65) for ch in src)+f" लिखा जाता है। उस कूट में {tgt} कैसे लिखा जाएगा?",
            code,pick([''.join(chr((ord(ch)-65+sh2+o)%26+65) for ch in tgt) for o in (1,-1,2,3,-2) if o!=0],code),
            'reasoning.coding.letter_coding',
            [f"Step 1: Har akshar {sh2} sthaan aage badha hai.",f"Step 2: {tgt} ka code {code} hai."])
    else:
        add(f"If {src} is coded as "+''.join(chr((ord(ch)-65+sh2)%26+65) for ch in src)+f", what will be the code of {tgt}?",
            f"यदि {src} का कूट "+''.join(chr((ord(ch)-65+sh2)%26+65) for ch in src)+f" है, तो {tgt} का कूट क्या होगा?",
            code,pick([''.join(chr((ord(ch)-65+sh2+o)%26+65) for ch in tgt) for o in (1,-1,2,3,-2) if o!=0],code),
            'reasoning.coding.letter_coding',
            [f"Step 1: Code me har akshar {sh2} aage hai.",f"Step 2: Isliye {tgt} = {code}."])

    # 9 number coding
    n0,mult=[(4,5),(5,6),(3,7),(6,4),(7,5)][s]
    ans9=n0*mult
    if s%2==0:
        add(f"If {n0} is coded as {ans9}, then 8 is coded as:",
            f"यदि {n0} का कूट {ans9} है, तो 8 का कूट क्या होगा?",
            str(8*mult),pick([str(8*mult+mult),str(8*mult-mult),str(8+mult),str(8*mult+1)],str(8*mult)),
            'reasoning.coding.number_coding',
            [f"Step 1: Sankhya ko {mult} se guna kiya gaya hai.",f"Step 2: 8 x {mult} = {8*mult}."])
    else:
        add(f"In a code, each number is multiplied by {mult}. If {n0} is written as {ans9}, what is the code of 8?",
            f"एक कूट में प्रत्येक संख्या को {mult} से गुणा किया जाता है। यदि {n0} का कूट {ans9} है, तो 8 का कूट क्या है?",
            str(8*mult),pick([str(8*mult+mult),str(8*mult-mult),str(8+mult),str(8*mult+1)],str(8*mult)),
            'reasoning.coding.number_coding',
            [f"Step 1: Niyam = sankhya x {mult}.",f"Step 2: 8 x {mult} = {8*mult}."])

    # 10 blood relations
    rel=[("P is Q's mother and Q is R's brother. How is P related to R?","mother",["aunt","sister","grandmother"]),
         ("A is B's son and B is C's daughter. How is A related to C?","grandson",["son","nephew","brother"]),
         ("X is Y's sister and Y is Z's father. How is X related to Z?","aunt",["mother","sister","grandmother"]),
         ("M is N's wife and N is O's son. How is M related to O?","daughter-in-law",["daughter","sister","mother"]),
         ("R is S's brother and S is T's mother. How is R related to T?","uncle",["father","brother","grandfather"])]
    q,a10,d10=rel[s]
    if s%2==0:
        add(q,q,a10,pick(d10,a10),'reasoning.blood_relations.family_relationships',
            [f"Step 1: Rishton ka vriksh banayein.",f"Step 2: Is sambandh me {a10} sahi hai."])
    else:
        add("Read the information carefully and answer: "+q,
            "जानकारी ध्यान से पढ़िए और उत्तर दीजिए: "+q,
            a10,pick(d10,a10),'reasoning.blood_relations.family_relationships',
            [f"Step 1: Parivar ke sadasya ke roop me dekhein.",f"Step 2: Uttar {a10} hai."])

    # 11 direction
    dx,dy,dist,dirn=[(0,4,5,'north-east'),(3,0,5,'south-west'),(8,6,10,'north-east'),(12,0,13,'north-west'),(0,8,10,'south-west')][s]
    if s==0:
        desc="3 km north, then 4 km east"
    elif s==1:
        desc="4 km south, then 3 km west"
    elif s==2:
        desc="6 km east, then 8 km north"
    elif s==3:
        desc="5 km north, then 12 km west"
    else:
        desc="8 km west, then 6 km south"
    if s%2==0:
        add(f"A man walks {desc}. How far is he from his starting point?",
            f"एक व्यक्ति {desc} चलता है। वह अपने प्रारंभिक स्थान से कितनी दूर है?",
            f"{dist} km",pick([f"{dist+2} km",f"{dist-2} km",f"{dist+5} km",f"{dist*2} km"],f"{dist} km"),
            'reasoning.direction_sense.direction_and_distance',
            [f"Step 1: Dono dishaayein lambavat hain, isliye Pythagoras lagayein.",f"Step 2: sqrt({dist*dist}) = {dist} km."])
    else:
        add(f"A person goes {desc}. In which direction is he from the starting point?",
            f"एक व्यक्ति {desc} जाता है। वह प्रारंभिक स्थान से किस दिशा में है?",
            dirn,pick(['north-west','south-east','north-east','south-west'],dirn),
            'reasoning.direction_sense.direction_and_distance',
            [f"Step 1: Dishaon ka nirikshan karein.",f"Step 2: Parinaam {dirn} hai."])

    # 12 ranking
    total,top=[(40,12),(50,18),(35,9),(60,25),(45,31)][s]
    bottom=total-top+1
    if s%2==0:
        add(f"In a class of {total} students, A is ranked {top}th from the top. What is A's rank from the bottom?",
            f"{total} विद्यार्थियों की कक्षा में A ऊपर से {top}वें स्थान पर है। नीचे से A का स्थान क्या है?",
            f"{bottom}th",pick([f"{bottom+2}th",f"{bottom-2}th",f"{top}th"],f"{bottom}th"),
            'reasoning.ranking.position_and_order',
            [f"Step 1: Rank from bottom = Total - Rank from top + 1.",f"Step 2: = {total} - {top} + 1 = {bottom}."])
    else:
        add(f"A is {top}th from the top and {bottom}th from the bottom in a class. How many students are in the class?",
            f"एक कक्षा में A ऊपर से {top}वें और नीचे से {bottom}वें स्थान पर है। कक्षा में कुल कितने विद्यार्थी हैं?",
            f"{total}",pick([str(total+2),str(total-2),str(top+bottom)],str(total)),
            'reasoning.ranking.position_and_order',
            [f"Step 1: Total = Top rank + Bottom rank - 1.",f"Step 2: = {top} + {bottom} - 1 = {total}."])

    # 13 linear seating
    orders=[list('ABCDE'),list('BCDEA'),list('CDEAB'),list('DEABC'),list('EABCD')]
    order=orders[s]; fixed=order[1]; ansr=order[2]
    if s%2==0:
        add(f"Five friends sit in a row facing north in the order {', '.join(order)} from left to right. Who sits immediately to the right of {fixed}?",
            f"पाँच मित्र उत्तर की ओर मुँह करके बाएँ से दाएँ {', '.join(order)} के क्रम में बैठे हैं। {fixed} के ठीक दाएँ कौन बैठा है?",
            ansr,pick([x for x in order if x not in (fixed,ansr)],ansr),'reasoning.puzzles.arrangement_puzzles',
            [f"Step 1: Row me {fixed} ke baad ka vyakti dekhein.",f"Step 2: Uttar {ansr} hai."])
    else:
        add(f"In a row facing north, five persons are seated from left to right as {', '.join(order)}. Who is second to the left of {order[3]}?",
            f"उत्तर की ओर मुँह करके बैठे पाँच व्यक्तियों का बाएँ से दाएँ क्रम {', '.join(order)} है। {order[3]} के बाएँ दूसरा कौन है?",
            order[1],pick([x for x in order if x not in (order[1],order[3])],order[1]),'reasoning.puzzles.arrangement_puzzles',
            [f"Step 1: {order[3]} se do sthaan baayein ginein.",f"Step 2: Uttar {order[1]} hai."])

    # 14 syllogism
    syl=[("All roses are flowers. All flowers are plants.","All roses are plants.",["Some roses are not plants.","All plants are roses.","Some plants are not flowers."]),
         ("Some cats are dogs. All dogs are animals.","Some cats are animals.",["All cats are animals.","No cat is an animal.","All animals are cats."]),
         ("No pen is a pencil. Some pencils are erasers.","Some erasers are not pens.",["All erasers are pens.","No eraser is a pencil.","Some pens are erasers."]),
         ("All birds have wings. All sparrows are birds.","All sparrows have wings.",["Some sparrows do not have wings.","All winged animals are sparrows.","No bird has wings."]),
         ("Some books are novels. All novels are stories.","Some books are stories.",["All books are stories.","No story is a book.","All stories are novels."])]
    stm,con,opts=syl[s]
    if s%2==0:
        add(f"Statements: {stm} Conclusion: Which of the following definitely follows?",
            f"कथन: {stm} निष्कर्ष: निम्नलिखित में से कौन-सा निश्चित रूप से निकलता है?",
            con,pick(opts,con),'reasoning.syllogism.logical_conclusions',
            [f"Step 1: Statements ka Venn diagram banayein.",f"Step 2: Sirf '{con}' nishchit roop se sach hai."])
    else:
        add(f"Read the statements and select the conclusion that logically follows. {stm}",
            f"कथन पढ़िए और तार्किक रूप से निकलने वाला निष्कर्ष चुनिए। {stm}",
            con,pick(opts,con),'reasoning.syllogism.logical_conclusions',
            [f"Step 1: Diye gaye kathon ka samuh banayein.",f"Step 2: '{con}' hi valid conclusion hai."])

    # 15 dice
    top=[2,5,1,6,3][s]
    if s%2==0:
        add(f"A standard die has numbers 1 to 6, and opposite faces always add up to 7. If {top} is on the top face, what is on the bottom face?",
            f"एक मानक पासे पर 1 से 6 तक संख्याएँ हैं और विपरीत फलकों का योग सदैव 7 होता है। यदि ऊपरी फलक पर {top} है, तो निचले फलक पर क्या होगा?",
            str(7-top),pick([str(x) for x in range(1,7)],str(7-top)),
            'reasoning.logical_reasoning.general_problems',
            [f"Step 1: Opposite faces ka yog 7 hai.",f"Step 2: 7 - {top} = {7-top}."])
    else:
        add(f"In a die, the sum of the numbers on opposite faces is 7. When the face showing {top} is at the top, which number lies at the bottom?",
            f"एक पासे में विपरीत फलकों की संख्याओं का योग 7 है। जब {top} वाला फलक ऊपर है, तो नीचे कौन-सी संख्या होगी?",
            str(7-top),pick([str(x) for x in range(1,7)],str(7-top)),
            'reasoning.logical_reasoning.general_problems',
            [f"Step 1: Ulte phalak ka yog 7 hota hai.",f"Step 2: Uttar {7-top} hai."])

    # 16 clock
    times=[('3:00',90),('4:30',45),('6:00',180),('2:20',50),('5:30',15)]
    tm,ang=times[s]
    if s%2==0:
        add(f"What is the angle between the hour hand and the minute hand at {tm}?",
            f"{tm} बजे घंटे की सुई और मिनट की सुई के बीच कितना कोण होता है?",
            f"{ang} degrees",pick([f"{ang+15} degrees",f"{ang-15} degrees",f"{ang+30} degrees"],f"{ang} degrees"),
            'reasoning.clock_and_calendar.clock_and_calendar',
            [f"Step 1: Angle = |30H - 5.5M|.",f"Step 2: {tm} ke liye angle = {ang} degrees."])
    else:
        add(f"Find the smaller angle formed by the hands of a clock at {tm}.",
            f"{tm} बजे घड़ी की सुइयों से बनने वाला छोटा कोण ज्ञात कीजिए।",
            f"{ang} degrees",pick([f"{ang+15} degrees",f"{ang-15} degrees",f"{ang+30} degrees"],f"{ang} degrees"),
            'reasoning.clock_and_calendar.clock_and_calendar',
            [f"Step 1: Ghante ki sui = 30H + 0.5M, minute ki sui = 6M.",f"Step 2: Antar = {ang} degrees."])

    # 17 calendar
    days=['Monday','Tuesday','Sunday','Friday','Wednesday']
    offs=[45,100,63,75,38]
    di=days.index(days[s]); newday=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'][(di+offs[s])%7]
    if s%2==0:
        add(f"If today is {days[s]}, what day will it be after {offs[s]} days?",
            f"यदि आज {days[s]} है, तो {offs[s]} दिन बाद कौन-सा दिन होगा?",
            newday,pick(['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'],newday),
            'reasoning.clock_and_calendar.clock_and_calendar',
            [f"Step 1: {offs[s]} ko 7 se divide karein: shesh {offs[s]%7}.",f"Step 2: {days[s]} se {offs[s]%7} din aage = {newday}."])
    else:
        add(f"Today is {days[s]}. Which day of the week falls {offs[s]} days from now?",
            f"आज {days[s]} है। आज से {offs[s]} दिन बाद सप्ताह का कौन-सा दिन होगा?",
            newday,pick(['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'],newday),
            'reasoning.clock_and_calendar.clock_and_calendar',
            [f"Step 1: {offs[s]} = 7 x {offs[s]//7} + {offs[s]%7}.",f"Step 2: {offs[s]%7} din aage {newday} hoga."])

    # 18 alphabet position
    mpos,kpos=[(10,5),(8,3),(6,4),(12,2),(4,6)][s]
    apos=L(mpos+kpos)
    if s%2==0:
        add(f"Which letter is {kpos}th to the right of the {mpos}th letter from the left in the English alphabet?",
            f"अंग्रेज़ी वर्णमाला में बाएँ से {mpos}वें अक्षर के {kpos}वें स्थान दाईं ओर कौन-सा अक्षर है?",
            apos,pick(list(A),apos),'reasoning.alphabetical_series.letter_patterns',
            [f"Step 1: Sthaan = {mpos} + {kpos} = {mpos+kpos}.",f"Step 2: {mpos+kpos}va akshar {apos} hai."])
    else:
        add(f"Starting from the {mpos}th letter of the alphabet, move {kpos} letters to the right. Which letter do you reach?",
            f"वर्णमाला के {mpos}वें अक्षर से शुरू करके {kpos} अक्षर दाईं ओर बढ़ें। आप किस अक्षर पर पहुँचेंगे?",
            apos,pick(list(A),apos),'reasoning.alphabetical_series.letter_patterns',
            [f"Step 1: {mpos} + {kpos} = {mpos+kpos}.",f"Step 2: Uttar {apos} hai."])

    # 19 symbolic operations
    exprs=[('6 + 3 x 2',16),('8 + 4 - 2',16),('10 - 5 + 3',6),('12 + 6 / 3',75),('15 / 3 x 2',16)]
    expr,eans=exprs[s]
    if s%2==0:
        add(f"If '+' means 'x', '-' means '/', 'x' means '-' and '/' means '+', find the value of: {expr}",
            f"यदि '+' का अर्थ 'x', '-' का अर्थ '/', 'x' का अर्थ '-' और '/' का अर्थ '+' है, तो मान ज्ञात कीजिए: {expr}",
            str(eans),pick([str(eans+2),str(eans-2),str(eans+6),str(eans*2)],str(eans)),
            'reasoning.logical_reasoning.general_problems',
            [f"Step 1: Chinhon ko badalkar likhein.",f"Step 2: Mulya = {eans}."])
    else:
        add(f"After replacing '+' by 'x', '-' by '/', 'x' by '-' and '/' by '+', what is the value of {expr}?",
            f"'+' को 'x', '-' को '/', 'x' को '-' और '/' को '+' से बदलने पर {expr} का मान क्या है?",
            str(eans),pick([str(eans+2),str(eans-2),str(eans+6),str(eans*2)],str(eans)),
            'reasoning.logical_reasoning.general_problems',
            [f"Step 1: Naye chinh lagayein.",f"Step 2: Uttar {eans}."])

    # 20 missing number matrix
    mats=[([2,3,5],[4,5,9],[6,7,13],13),([3,4,12],[5,6,30],[7,8,56],56),
          ([4,2,2],[9,3,3],[16,4,4],4),([5,3,8],[7,4,11],[9,5,14],14),([6,2,12],[8,3,24],[10,4,40],40)]
    r1,r2,r3,mans=mats[s]
    grid=f"{r1[0]}  {r1[1]}  {r1[2]}; {r2[0]}  {r2[1]}  {r2[2]}; {r3[0]}  {r3[1]}  ?"
    if s%2==0:
        add(f"Find the missing number in the grid: {grid}",
            f"ग्रिड में अनुपस्थित संख्या ज्ञात कीजिए: {grid}",
            str(mans),pick([str(mans+2),str(mans-2),str(mans+5),str(r3[1])],str(mans)),
            'reasoning.logical_reasoning.general_problems',
            [f"Step 1: Pratyek row me pehli do sankhyaon se teesri banti hai.",f"Step 2: Uttar {mans} hai."])
    else:
        add(f"Study the pattern and select the number that replaces the question mark: {grid}",
            f"पैटर्न देखिए और प्रश्नवाचक चिह्न के स्थान पर आने वाली संख्या चुनिए: {grid}",
            str(mans),pick([str(mans+2),str(mans-2),str(mans+5),str(r3[1])],str(mans)),
            'reasoning.logical_reasoning.general_problems',
            [f"Step 1: Har row ka niyam ek jaisa hai.",f"Step 2: Missing number {mans}."])


    # 21 odd word out
    wsets=[(['Apple','Banana','Mango','Carrot'],'Carrot'),(['Cricket','Hockey','Football','Chess'],'Chess'),
           (['Delhi','Mumbai','Chennai','Nepal'],'Nepal'),(['Rose','Lotus','Lily','Mango'],'Mango'),
           (['Iron','Copper','Zinc','Wood'],'Wood')]
    ws,badw=wsets[s]
    if s%2==0:
        add("Select the word that is different from the other three: "+", ".join(ws),
            "उन तीन से भिन्न शब्द चुनिए: "+", ".join(ws),
            badw,pick([x for x in ws if x!=badw],badw),'reasoning.odd_one_out.odd_one_out',
            [f"Step 1: Teen shabd ek hi shreni ke hain.",f"Step 2: {badw} bhinn shreni ka hai."])
    else:
        add("Three of the following words belong to one category. Which word does not? "+", ".join(ws),
            "निम्नलिखित में से तीन शब्द एक श्रेणी के हैं। कौन-सा शब्द नहीं है? "+", ".join(ws),
            badw,pick([x for x in ws if x!=badw],badw),'reasoning.odd_one_out.odd_one_out',
            [f"Step 1: Saman shreni ke shabd alag karein.",f"Step 2: {badw} is shreni me nahi aata."])

    # 22 dictionary order
    drows=[(['Apple','Apricot','Avocado','Banana'],'Apple','Avocado'),
           (['Cat','Car','Cow','Cup'],'Car','Cow'),
           (['Blue','Black','Brown','Blush'],'Black','Blush'),
           (['Moon','Mars','Mountain','Mercury'],'Mars','Moon'),
           (['Tree','Train','Truck','Triangle'],'Train','Triangle')]
    wrds,first,third=drows[s]
    if s%2==0:
        add("Which of the following words comes first in dictionary order? "+", ".join(wrds),
            "निम्नलिखित में से कौन-सा शब्द शब्दकोश के क्रम में पहले आता है? "+", ".join(wrds),
            first,pick([x for x in wrds if x!=first],first),'reasoning.logical_reasoning.general_problems',
            [f"Step 1: Shabdon ko varnamala kram me lagayein.",f"Step 2: Pehla shabd {first} hai."])
    else:
        add("If the words "+", ".join(wrds)+" are arranged alphabetically, which word comes third?",
            "यदि शब्दों "+", ".join(wrds)+" को वर्णानुक्रम में लगाया जाए, तो तीसरा शब्द कौन-सा होगा?",
            third,pick([x for x in wrds if x!=third],third),'reasoning.logical_reasoning.general_problems',
            [f"Step 1: Alphabetical order banayein.",f"Step 2: Teesra shabd {third} hai."])

    # 23 letter count
    lrows=[('BANANA','A',3),('COMMITTEE','T',2),('SUCCESS','S',3),('MISSISSIPPI','S',4),('ENGINEERING','E',3)]
    w,ch,cnt=lrows[s]
    if s%2==0:
        add(f"How many times does the letter '{ch}' appear in the word {w}?",
            f"शब्द {w} में अक्षर '{ch}' कितनी बार आता है?",
            str(cnt),pick([str(cnt+1),str(cnt-1),str(cnt+2)],str(cnt)),
            'reasoning.logical_reasoning.general_problems',
            [f"Step 1: {w} ke pratyek akshar ko ginein.",f"Step 2: '{ch}' {cnt} baar aata hai."])
    else:
        add(f"Count the number of occurrences of the letter '{ch}' in {w}.",
            f"{w} में अक्षर '{ch}' की संख्या गिनिए।",
            str(cnt),pick([str(cnt+1),str(cnt-1),str(cnt+2)],str(cnt)),
            'reasoning.logical_reasoning.general_problems',
            [f"Step 1: Shabd ko sthaan ke hisaab se likhein.",f"Step 2: Kul {cnt} baar."])

    # 24 cube painting
    n=[3,4,5,6,7][s]
    if s%2==0:
        two=12*(n-2)
        add(f"A cube of side {n} cm is painted on all faces and then cut into smaller cubes of side 1 cm. How many small cubes have exactly two faces painted?",
            f"{n} सेमी भुजा वाले घन को सभी फलकों पर रंगकर 1 सेमी भुजा वाले छोटे घनों में काटा जाता है। कितने छोटे घनों के ठीक दो फलक रंगे होंगे?",
            str(two),pick([str(two+12),str(two-12),str(8),str(6*(n-2)**2)],str(two)),
            'reasoning.logical_reasoning.general_problems',
            [f"Step 1: Do phalak range hue cubes kinaron par hote hain.",f"Step 2: 12 x ({n} - 2) = {two}."])
    else:
        one=6*(n-2)**2
        add(f"A cube of side {n} cm is painted and cut into 1 cm cubes. How many small cubes have exactly one face painted?",
            f"{n} सेमी भुजा वाला घन रंगकर 1 सेमी के घनों में काटा जाता है। कितने छोटे घनों का ठीक एक फलक रंगा होगा?",
            str(one),pick([str(one+6),str(one-6),str(12*(n-2)),str(8)],str(one)),
            'reasoning.logical_reasoning.general_problems',
            [f"Step 1: Ek phalak range cubes phalak ke beech me hote hain.",f"Step 2: 6 x ({n}-2)^2 = {one}."])

    # 25 circular seating
    base=list('ABCDEF'); shift=s%6
    arr=base[shift:]+base[:shift]; tgt=arr[0]; opp=arr[3]
    if s%2==0:
        add(f"Six friends sit around a circular table facing the centre in the clockwise order {', '.join(arr)}. Who sits directly opposite {tgt}?",
            f"छह मित्र एक गोल मेज़ के चारों ओर केंद्र की ओर मुँह करके {', '.join(arr)} क्रम में (घड़ी की दिशा में) बैठे हैं। {tgt} के ठीक विपरीत कौन बैठा है?",
            opp,pick([x for x in arr if x!=opp],opp),'reasoning.puzzles.arrangement_puzzles',
            [f"Step 1: Chhah logon me opposite sthaan 3 sthaan door hota hai.",f"Step 2: {tgt} ke 3 sthaan baad {opp} hai."])
    else:
        add(f"Six persons are seated symmetrically around a circular table in the order {', '.join(arr)}. Who is seated across the table from {arr[1]}?",
            f"छह व्यक्ति गोल मेज़ के चारों ओर {', '.join(arr)} क्रम में बैठे हैं। {arr[1]} के सामने कौन बैठा है?",
            arr[4],pick([x for x in arr if x!=arr[4]],arr[4]),'reasoning.puzzles.arrangement_puzzles',
            [f"Step 1: Opposite seat 3 position aage hai.",f"Step 2: Uttar {arr[4]} hai."])

    # 26 alphabetical arrangement of letters
    words=[('ORANGE','G'),('PLANET','L'),('SILVER','L'),('GARDEN','E'),('WINTER','N')]
    wd,thirdl=words[s]
    if s%2==0:
        add(f"If the letters of the word {wd} are arranged in alphabetical order, which letter comes third?",
            f"यदि शब्द {wd} के अक्षरों को वर्णमाला क्रम में लगाया जाए, तो तीसरा अक्षर कौन-सा होगा?",
            thirdl,pick(list(A),thirdl),'reasoning.logical_reasoning.general_problems',
            [f"Step 1: {wd} ke aksharon ko alphabetical kram me likhein.",f"Step 2: Teesra akshar {thirdl} hai."])
    else:
        add(f"Arrange the letters of {wd} alphabetically. Which letter stands in the third position?",
            f"{wd} के अक्षरों को वर्णानुक्रम में लगाइए। तीसरे स्थान पर कौन-सा अक्षर है?",
            thirdl,pick(list(A),thirdl),'reasoning.logical_reasoning.general_problems',
            [f"Step 1: Varnamala kram banayein.",f"Step 2: Teesra akshar {thirdl}."])

    # 27 inequality
    ineq=[("A > B and B > C","A > C",["A < C","A = C","C > A"]),
          ("P >= Q and Q = R","P >= R",["P < R","P = R only","R > P"]),
          ("X < Y and Y <= Z","X < Z",["X > Z","X = Z","Z < X"]),
          ("M > N and N >= O","M > O",["M < O","M = O","O > M"]),
          ("A <= B and B < C","A < C",["A > C","A = C","C < A"])]
    stm,c27,opts27=ineq[s]
    if s%2==0:
        add(f"Statements: {stm}. Which conclusion is definitely true?",
            f"कथन: {stm}। कौन-सा निष्कर्ष निश्चित रूप से सत्य है?",
            c27,pick(opts27,c27),'reasoning.inequality.coded_inequalities',
            [f"Step 1: Dono sambandhon ko jodein.",f"Step 2: {c27} nishchit roop se sach hai."])
    else:
        add(f"If {stm}, then which of the following must hold?",
            f"यदि {stm} है, तो निम्नलिखित में से कौन-सा अवश्य सत्य होगा?",
            c27,pick(opts27,c27),'reasoning.inequality.coded_inequalities',
            [f"Step 1: Asamantaon ka kram banayein.",f"Step 2: Uttar {c27}."])

    # 28 ranking interchange
    tot2,p2,k2=[(40,15,5),(50,20,6),(35,10,4),(60,25,8),(45,12,10)][s]
    pos=p2+k2; rfromright=tot2-pos+1
    if s%2==0:
        add(f"In a row of {tot2} students, A is {p2}th from the left. B is {k2} places to the right of A. What is B's rank from the right?",
            f"{tot2} विद्यार्थियों की पंक्ति में A बाएँ से {p2}वें स्थान पर है। B, A के {k2} स्थान दाईं ओर है। दाएँ से B का स्थान क्या है?",
            f"{rfromright}th",pick([f"{rfromright+2}th",f"{rfromright-2}th",f"{p2}th"],f"{rfromright}th"),
            'reasoning.ranking.position_and_order',
            [f"Step 1: B ka sthaan baayein se = {p2} + {k2} = {pos}.",f"Step 2: Daayein se rank = {tot2} - {pos} + 1 = {rfromright}."])
    else:
        add(f"A is {p2}th from the left in a row of {tot2}. B sits {k2} places to the right of A. What is B's position from the left?",
            f"{tot2} की पंक्ति में A बाएँ से {p2}वें स्थान पर है। B, A के {k2} स्थान दाईं ओर बैठा है। बाएँ से B का स्थान क्या है?",
            f"{pos}th",pick([f"{pos+2}th",f"{pos-2}th",f"{k2}th"],f"{pos}th"),
            'reasoning.ranking.position_and_order',
            [f"Step 1: Baayein se B = A ka sthaan + {k2}.",f"Step 2: = {p2} + {k2} = {pos}."])

    # 29 alphanumeric series
    arows=[('A1,C4,E9,G16','I25'),('B2,D5,F8,H11','J14'),('Z1,X4,V9,T16','R25'),
           ('C3,F6,I9,L12','O15'),('M2,K4,I8,G16','E32')]
    ser,ans29=arows[s]
    if s%2==0:
        add(f"Find the next term of the series: {ser}, ?",
            f"श्रेणी का अगला पद ज्ञात कीजिए: {ser}, ?",
            ans29,pick(['J25','I24','H25','K16'],ans29),'reasoning.number_series.number_series',
            [f"Step 1: Akshar aur sankhya ka alag pattern dekhein.",f"Step 2: Agla pad {ans29} hai."])
    else:
        add(f"Which term will come next in the sequence {ser}, ?",
            f"क्रम {ser}, ? में अगला पद कौन-सा आएगा?",
            ans29,pick(['J25','I24','H25','K16'],ans29),'reasoning.number_series.number_series',
            [f"Step 1: Har term me akshar aur number dono badalte hain.",f"Step 2: Uttar {ans29}."])

    # 30 height order
    puzzles=[("A is taller than B. C is taller than A. D is shorter than B. E is taller than C.",'E',['C','A','B']),
             ("P is taller than Q but shorter than R. S is shorter than Q. T is taller than R.",'T',['R','P','Q']),
             ("A is shorter than B. C is taller than B. D is shorter than A. E is shorter than D.",'C',['B','A','D']),
             ("M is taller than N. O is shorter than N. P is taller than M. Q is shorter than O.",'P',['M','N','O']),
             ("R is taller than S. T is shorter than S. U is taller than R. V is shorter than T.",'U',['R','S','T'])]
    st30,tall,others=puzzles[s]
    if s%2==0:
        add(f"{st30} Who is the tallest?",
            f"{st30} सबसे लंबा कौन है?",
            tall,pick(others,tall),'reasoning.ranking.position_and_order',
            [f"Step 1: Sabhi vyaktiyon ka lambai kram banayein.",f"Step 2: Sabse lamba {tall} hai."])
    else:
        add(f"Read the comparisons: {st30} Which person is tallest among them?",
            f"तुलनाएँ पढ़िए: {st30} इनमें सबसे लंबा कौन है?",
            tall,pick(others,tall),'reasoning.ranking.position_and_order',
            [f"Step 1: Pratyek jode ko order karein.",f"Step 2: Sabse lamba {tall} hai."])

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
        out.append(dict(p_id=f"rrb_ntpc_reason_s{s+1}_{i:02d}",qe=item['qe'],qh=item['qh'],oe=opts,oh=opts,a=idx,e=e,topic_tag=item['tag']))
    p=f"{OUT}/set{s+1}.json"
    json.dump(out,open(p,'w'),ensure_ascii=False,indent=2); open(p,'a').write('\n')
    print(p,len(out))
