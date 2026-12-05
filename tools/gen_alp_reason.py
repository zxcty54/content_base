import json, os, re, itertools, random
from fractions import Fraction

OUT='sectional_mock/rrb/alp/reasoning'
AL='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
def L(i): return AL[(i-1)%26]
def ordn(n):
    if 11<=n%100<=13: return f"{n}th"
    return f"{n}"+{1:'st',2:'nd',3:'rd'}.get(n%10,'th')
def fnum(v):
    if isinstance(v,float) and abs(v-round(v))<1e-9: return str(int(round(v)))
    return str(v)
def mutants(word,k=8):
    out=[]
    for i in range(len(word)):
        for d in (1,2,3):
            ch=L(AL.index(word[i])+1+d)
            cand=word[:i]+ch+word[i+1:]
            if cand!=word and cand not in out: out.append(cand)
    return out[:k]

def pick(pool,correct,k=3):
    out=[]
    for x in pool:
        if x!=correct and x not in out: out.append(x)
    assert len(out)>=k,(pool,correct)
    return out[:k]

def uniq(names, clues, n):
    cnt=0; sol=None
    for p in itertools.permutations(range(n)):
        pos={nm:p.index(i) for i,nm in enumerate(names)}
        if all(f(pos) for f in clues):
            cnt+=1; sol=p
            if cnt>1: return cnt,None
    return cnt,sol


import re as _re
_VARY=[
 (r"^What should come in place of the question mark \(\?\) in the given series\? ",
  "Find the next term in the series: ",
  r"^दी गई श्रेणी में प्रश्नवाचक चिह्न \(\?\) के स्थान पर क्या आएगा\? ",
  "श्रेणी में अगला पद ज्ञात कीजिए: "),
 (r"^What should come in place of the question mark \(\?\) in the given series based on the English alphabetical order\? ",
  "Complete the letter series based on the English alphabet: ",
  r"^अंग्रेज़ी वर्णमाला के क्रम पर आधारित दी गई श्रेणी में प्रश्नवाचक चिह्न \(\?\) के स्थान पर क्या आएगा\? ",
  "अंग्रेज़ी वर्णमाला के क्रम पर आधारित श्रेणी पूरी कीजिए: "),
 (r"^(\S+) is related to (\S+) in a certain way based on the English alphabetical order\. In the same way, (\S+) is related to which of the following\?$",
  r"Following the same letter relation as \1 : \2, which cluster replaces \3?",
  r"^(\S+) का (\S+) से अंग्रेज़ी वर्णमाला के क्रम पर आधारित एक निश्चित संबंध है। उसी प्रकार (\S+) का संबंध निम्नलिखित में से किससे है\?$",
  r"अंग्रेज़ी वर्णमाला के क्रम पर \1 : \2 जैसा संबंध है। उसी तरह \3 के स्थान पर कौन-सा समूह आएगा?"),
 (r"^In a certain code language, ('[^']*') is coded as ('[^']*') and ('[^']*') is coded as ('[^']*')\. What is the code for ('[^']*')\?$",
  r"In a code, \1 is \2 and \3 is \4. Find the code for \5.",
  r"^किसी कूट भाषा में ('[^']*') को ('[^']*') और ('[^']*') को ('[^']*') लिखा जाता है। ('[^']*') का कूट क्या है\?$",
  r"एक कूट में \1 = \2 और \3 = \4 है। \5 का कूट ज्ञात कीजिए।"),
 (r"^In a certain code language, (.*)\. How is ('[^']*') coded in the given language\?$",
  r"In a code, \1. What is the code of \2?",
  r"^किसी कूट भाषा में, (.*) लिखा जाता है। दी गई भाषा में ('[^']*') का कूट क्या है\?$",
  r"एक कूट में, \1 लिखा जाता है। \2 का कूट क्या है?"),
 (r"^If ('[^']*') is coded as (\d+) by adding the positions of its letters in the English alphabet, what is the code for ('[^']*')\?$",
  r"The letter positions of \1 add up to \2. What is the code for \3?",
  r"^यदि अंग्रेज़ी वर्णमाला में अक्षरों के स्थान जोड़कर ('[^']*') को (\d+) के रूप में कूटबद्ध किया जाता है, तो ('[^']*') का कूट क्या है\?$",
  r"\1 के अक्षर-स्थानों का योग \2 है। \3 का कूट क्या होगा?"),
 (r"^If ('A' stands for .*), what is the value of: (.*)\?$",
  r"Given \1, evaluate: \2.",
  r"^यदि ('A' का अर्थ .*) है, तो (.*) का मान क्या है\?$",
  r"\1 है; \2 का मान ज्ञात कीजिए।"),
 (r"^If (\d+) is added to each odd digit and (\d+) is subtracted from each even digit in the number (\d+), what is the new number\?$",
  r"In the number \3, add \1 to every odd digit and subtract \2 from every even digit. What number is obtained?",
  r"^यदि संख्या (\d+) के प्रत्येक विषम अंक में (\d+) जोड़ा जाए और प्रत्येक सम अंक से (\d+) घटाया जाए, तो नई संख्या क्या होगी\?$",
  r"संख्या \1 में प्रत्येक विषम अंक में \2 जोड़िए और प्रत्येक सम अंक से \3 घटाइए। नई संख्या क्या होगी?"),
 (r"^Each of the digits in the number (\d+) is arranged in descending order from left to right\. What is the difference between the new number and the number formed by arranging the same digits in ascending order\?$",
  r"Arrange the digits of \1 in descending order, and also in ascending order. What is the difference between the two numbers?",
  r"^संख्या (\d+) के प्रत्येक अंक को बाएँ से दाएँ अवरोही क्रम में व्यवस्थित किया जाता है। नई संख्या और उन्हीं अंकों को आरोही क्रम में रखकर बनी संख्या का अंतर क्या है\?$",
  r"संख्या \1 के अंकों को अवरोही और आरोही क्रम में लिखिए। दोनों संख्याओं का अंतर क्या है?"),
 (r"^Five three-digit numbers are given: ([0-9, ]+)\. If the first and second digits of each number are interchanged, which number will be the largest\?$",
  r"Interchange the first two digits of each of these numbers: \1. Which number is the largest now?",
  r"^पाँच तीन अंकों की संख्याएँ दी गई हैं: ([0-9, ]+)। यदि प्रत्येक संख्या के पहले और दूसरे अंक को आपस में बदल दिया जाए, तो कौन-सी संख्या सबसे बड़ी होगी\?$",
  r"इन संख्याओं के पहले दो अंक आपस में बदलिए: \1। अब कौन-सी संख्या सबसे बड़ी है?"),
 (r"^Three of the following four letter-clusters are alike in a certain way and one is different\. Select the odd letter-cluster: (.*)$",
  r"In the following four letter-clusters, three share a pattern. Which one is different? \1",
  r"^दिए गए चार अक्षर-समूहों में से तीन किसी प्रकार समान हैं और एक भिन्न है। विषम अक्षर-समूह चुनिए: (.*)$",
  r"निम्नलिखित चार अक्षर-समूहों में से तीन एक ही पैटर्न पर हैं। कौन-सा भिन्न है? \1"),
 (r"^Each vowel in the word (\S+) is changed to the letter immediately following it in the English alphabet\. What is the new word formed\?$",
  r"Change every vowel of \1 to the next alphabet letter. Which new word is formed?",
  r"^शब्द (\S+) के प्रत्येक स्वर को अंग्रेज़ी वर्णमाला में उसके ठीक बाद आने वाले अक्षर से बदल दिया जाता है। बना नया शब्द क्या है\?$",
  r"शब्द \1 के प्रत्येक स्वर को उसके अगले अक्षर से बदलिए। नया शब्द क्या बनेगा?"),
 (r"^If each letter in the word (\S+) is arranged in the English alphabetical order, how many letters will remain at their original positions\?$",
  r"Arrange the letters of \1 alphabetically. How many stay in their original places?",
  r"^यदि शब्द (\S+) के प्रत्येक अक्षर को अंग्रेज़ी वर्णमाला के क्रम में व्यवस्थित किया जाए, तो कितने अक्षर अपने मूल स्थान पर रहेंगे\?$",
  r"शब्द \1 के अक्षरों को वर्णमाला क्रम में रखिए। कितने अक्षर अपने मूल स्थान पर रहेंगे?"),
 (r"^(\d+) is related to (\d+) following a certain logic\. Following the same logic, (\d+) is related to which number\?$",
  r"If \1 : \2 under a rule, then \3 : ?",
  r"^(\d+) का (\d+) से एक निश्चित तर्क के आधार पर संबंध है। उसी तर्क से (\d+) का संबंध किस संख्या से है\?$",
  r"यदि \1 : \2 एक नियम से है, तो \3 : ?"),
 (r"^In a row of students, A is (\d+)th from the left and B is (\d+)th from the right\. If A and B interchange their positions, A becomes (\d+)th from the left\. How many students are there in the row\?$",
  r"A is \1th from the left and B is \2th from the right end of a row. After they swap places, A is \3th from the left. Find the total number of students.",
  r"^विद्यार्थियों की एक पंक्ति में A बाएँ से (\d+)th और B दाएँ से (\d+)th स्थान पर है। A और B अपना स्थान बदल लेते हैं, तो A बाएँ से (\d+)th हो जाता है। पंक्ति में कितने विद्यार्थी हैं\?$",
  r"एक पंक्ति में A बाएँ से \1th और B दाएँ छोर से \2th स्थान पर है। स्थान बदलने पर A बाएँ से \3th हो जाता है। कुल विद्यार्थी ज्ञात कीजिए।"),
]

def _vary(Q,s):
    if s%2==0: return Q
    for q in Q:
        for ep,er,hp,hr in _VARY:
            if _re.search(ep,q['qe']): q['qe']=_re.sub(ep,er,q['qe'],count=1)
            if _re.search(hp,q['qh']): q['qh']=_re.sub(hp,hr,q['qh'],count=1)
    return Q


def build_set(s):
    Q=[]
    def add(qe,qh,ans,dist,tag,steps):
        Q.append(dict(qe=qe,qh=qh,ans=ans,dist=list(dist),tag=tag,steps=steps))

    # 1. number series x k + c
    a,k,c=[(2,3,1),(3,2,2),(4,3,-1),(2,4,3),(5,2,1)][s]
    terms=[a]
    for _ in range(4): terms.append(terms[-1]*k+c)
    ans=terms[-1]*k+c
    add("What should come in place of the question mark (?) in the given series? "+", ".join(map(str,terms))+", ?",
        "दी गई श्रेणी में प्रश्नवाचक चिह्न (?) के स्थान पर क्या आएगा? "+", ".join(map(str,terms))+", ?",
        str(ans),pick([str(ans+d) for d in (2,3,5,7,11)],str(ans)),'reasoning.number_series.number_series',
        [f"Step 1: Har term = pichla x {k} {'+' if c>0 else '-'} {abs(c)}.",
         f"Step 2: {terms[-1]} x {k} {'+' if c>0 else '-'} {abs(c)} = {ans}."])

    # 2. letter cluster series
    st,sh=[(3,7),(1,5),(6,9),(11,11),(15,13)][s]
    cl=[L(st+3*i)+chr(65+((st-1+3*i+sh)%26)) for i in range(3)]
    # simpler: each cluster is 2 letters? use 3-letter clusters advancing by 3 and shifted
    cl=[L(st+3*i)+L(st+3*i+sh)+L(st+3*i+3) for i in range(3)]
    ans=L(st+9)+L(st+9+sh)+L(st+12)
    add("What should come in place of the question mark (?) in the given series based on the English alphabetical order? "+" ".join(cl)+" ?",
        "अंग्रेज़ी वर्णमाला के क्रम पर आधारित दी गई श्रेणी में प्रश्नवाचक चिह्न (?) के स्थान पर क्या आएगा? "+" ".join(cl)+" ?",
        ans,pick([L(st+9)+L(st+9+sh+2)+L(st+12),L(st+8)+L(st+8+sh)+L(st+11),L(st+9)+L(st+9+sh)+L(st+11)],ans),
        'reasoning.alphabetical_series.letter_patterns',
        [f"Step 1: Pehla letter +3, teesra letter +3; beech wala pehle se +{sh}.",
         f"Step 2: Agla cluster = {ans}."])

    # 3. letter-cluster analogy
    sh=[-3,-2,-4,-5,-6][s]
    src=['FCBY','PLMJ','TQNK','XWTS','BDFH'][s]
    dst=''.join(L(AL.index(ch)+1+sh) for ch in src)
    qsrc=['RIVU','MKJH','QSZV','HECB','JNLK'][s]
    qdst=''.join(L(AL.index(ch)+1+sh) for ch in qsrc)
    pool=[qdst[:3]+L(AL.index(qdst[3])+3),qdst[:2]+L(AL.index(qdst[2])+4)+qdst[3],
          ''.join(L(AL.index(c)+1+sh-1) for c in qsrc),''.join(L(AL.index(c)+2+sh) for c in qsrc)]
    add(f"{src} is related to {dst} in a certain way based on the English alphabetical order. In the same way, {qsrc} is related to which of the following?",
        f"{src} का {dst} से अंग्रेज़ी वर्णमाला के क्रम पर आधारित एक निश्चित संबंध है। उसी प्रकार {qsrc} का संबंध निम्नलिखित में से किससे है?",
        qdst,pick(pool,qdst),
        'reasoning.analogy.word_analogy',
        [f"Step 1: Har letter {-sh} peeche khisak raha hai.",
         f"Step 2: {qsrc} -> {qdst}."])

    # 4. word-number coding
    words=[('CART','3167','TARP','7168','PART'),('LANE','4125','N E A L','',''),('MOST','5987','STOP','7893','POTS'),
           ('RIDE','6324','DEER','4556',''),('BAND','2871','DANK','7128','')]
    # use explicit consistent mappings
    mp=[({'C':3,'A':1,'R':6,'T':7,'P':8},'CART','TARP','PART'),
        ({'L':4,'A':1,'N':2,'E':5,'D':9},'LAND','DEAL','DANE'),
        ({'M':5,'O':9,'S':8,'T':7,'P':3},'MOST','STOP','POTS'),
        ({'R':6,'I':3,'D':2,'E':4,'K':8},'RIDE','DIRE','KID'),
        ({'B':2,'A':8,'N':7,'D':1,'K':5},'BAND','DANK','NAB')][s]
    m,w1,w2,qw=mp
    c1=''.join(str(m[c]) for c in w1); c2=''.join(str(m[c]) for c in w2)
    qc=''.join(str(m[c]) for c in qw)
    add(f"In a certain code language, '{w1}' is coded as '{c1}' and '{w2}' is coded as '{c2}'. What is the code for '{qw}'?",
        f"किसी कूट भाषा में '{w1}' को '{c1}' और '{w2}' को '{c2}' लिखा जाता है। '{qw}' का कूट क्या है?",
        qc,pick([qc[::-1],qc[:-1]+str((int(qc[-1])+1)%10),qc[1:]+qc[0]],qc),'reasoning.coding.letter_coding',
        [f"Step 1: Har letter ka ek fixed digit hai.",
         f"Step 2: {qw} -> {qc}."])

    # 5. phrase code
    ph=[("'card log data' is coded as 'sw dr ej' and 'royal card ant' is coded as 'kt sw mn'","'card log data' को 'sw dr ej' और 'royal card ant' को 'kt sw mn' लिखा जाता है","card","sw"),
        ("'gold ring pure' is coded as 'ab cd ef' and 'ring metal shine' is coded as 'cd gh ij'","'gold ring pure' को 'ab cd ef' और 'ring metal shine' को 'cd gh ij' लिखा जाता है","ring","cd"),
        ("'tree leaf green' is coded as 'pq rs tu' and 'green field open' is coded as 'tu vw xy'","'tree leaf green' को 'pq rs tu' और 'green field open' को 'tu vw xy' लिखा जाता है","green","tu"),
        ("'salt sugar taste' is coded as 'mn op qr' and 'sugar sweet white' is coded as 'op st uv'","'salt sugar taste' को 'mn op qr' और 'sugar sweet white' को 'op st uv' लिखा जाता है","sugar","op"),
        ("'book page read' is coded as 'de fg hi' and 'page turn corner' is coded as 'fg jk lm'","'book page read' को 'de fg hi' और 'page turn corner' को 'fg jk lm' लिखा जाता है","page","fg")][s]
    stem,stem_hi,word,code=ph
    add(f"In a certain code language, {stem}. How is '{word}' coded in the given language?",
        f"किसी कूट भाषा में, {stem_hi}। दी गई भाषा में '{word}' का कूट क्या है?",
        code,pick(['sw','dr','ej','kt','mn','cd','gh','ij','tu','vw','xy','op','st','uv','fg','jk','lm'],code),
        'reasoning.coding.mixed_coding',
        [f"Step 1: Dono vaakyon me common word '{word}' aur common code '{code}' hai.",
         f"Step 2: Atah '{word}' = '{code}'."])

    # 6. position sum code
    w=['CAT','DOG','SUN','BOX','PEN'][s]
    val=sum(AL.index(c)+1 for c in w)
    qw=['FAN','RAIN','STAR','LAMP','BIRD'][s]
    qv=sum(AL.index(c)+1 for c in qw)
    add(f"If '{w}' is coded as {val} by adding the positions of its letters in the English alphabet, what is the code for '{qw}'?",
        f"यदि अंग्रेज़ी वर्णमाला में अक्षरों के स्थान जोड़कर '{w}' को {val} के रूप में कूटबद्ध किया जाता है, तो '{qw}' का कूट क्या है?",
        str(qv),[str(qv+4),str(qv-3),str(qv+9)],'reasoning.coding.number_coding',
        [f"Step 1: {w} = {' + '.join(str(AL.index(c)+1) for c in w)} = {val}.",
         f"Step 2: {qw} = {' + '.join(str(AL.index(c)+1) for c in qw)} = {qv}."])

    # 7. symbol substitution
    ops=[('÷','×','+','−'),('×','÷','−','+'),('+','−','×','÷'),('−','×','÷','+')][s%4]
    # prompt: A stands for op1, B op2, C op3, D op4
    expr,dep=[('18 A 3 B 4 C 2',None),('24 B 6 A 2 C 9',None),('15 C 5 B 3 A 2',None),('36 A 6 C 4 B 2',None),('12 B 3 C 8 A 4',None)][s]
    e=expr.replace(' A ',' '+ops[0]+' ').replace(' B ',' '+ops[1]+' ').replace(' C ',' '+ops[2]+' ').replace(' D ',' '+ops[3]+' ')
    py=e.replace('÷','/').replace('×','*').replace('−','-')
    # evaluate with precedence
    val=eval(py)
    add(f"If 'A' stands for '{ops[0]}', 'B' stands for '{ops[1]}', 'C' stands for '{ops[2]}' and 'D' stands for '{ops[3]}', what is the value of: {expr}?",
        f"यदि 'A' का अर्थ '{ops[0]}', 'B' का अर्थ '{ops[1]}', 'C' का अर्थ '{ops[2]}' और 'D' का अर्थ '{ops[3]}' है, तो {expr} का मान क्या है?",
        fnum(val),pick([fnum(val+2),fnum(val-2),fnum(val+6),fnum(val-4)],fnum(val)),'reasoning.coding.mixed_coding',
        [f"Step 1: Symbols badalne par: {e}.",
         f"Step 2: BODMAS se maan = {fnum(val)}."])

    # 8. digit transformation
    rule=[(2,1,'odd +2, even -1'),(1,1,'odd +1, even -1'),(1,2,'odd -1, even +2'),(2,2,'odd +2, even -2'),(1,3,'odd +1, even -3')][s]
    rule,rname=(rule[0],rule[1]),rule[2]
    num=['4738261','5927413','6382945','7164829','8295163'][s]
    def trans(d):
        x=int(d)
        if x%2: return str((x+rule[0])%10)
        return str((x-rule[1])%10)
    new=''.join(trans(d) for d in num)
    add(f"If {rule[0]} is added to each odd digit and {rule[1]} is subtracted from each even digit in the number {num}, what is the new number?",
        f"यदि संख्या {num} के प्रत्येक विषम अंक में {rule[0]} जोड़ा जाए और प्रत्येक सम अंक से {rule[1]} घटाया जाए, तो नई संख्या क्या होगी?",
        new,[new[::-1],num[:3]+new[3:],new[:5]+num[5:]],'reasoning.number_series.number_series',
        [f"Step 1: Rule: {rname}.",f"Step 2: {num} -> {new}."])

    # 9. digit rearrangement
    num2=['5837241','6941352','7482639','8153974','9264813'][s]
    desc=''.join(sorted(num2,reverse=True)); asc=''.join(sorted(num2))
    diff=int(desc)-int(asc)
    add(f"Each of the digits in the number {num2} is arranged in descending order from left to right. What is the difference between the new number and the number formed by arranging the same digits in ascending order?",
        f"संख्या {num2} के प्रत्येक अंक को बाएँ से दाएँ अवरोही क्रम में व्यवस्थित किया जाता है। नई संख्या और उन्हीं अंकों को आरोही क्रम में रखकर बनी संख्या का अंतर क्या है?",
        str(diff),pick([str(diff+90),str(diff-90),str(diff+900)],str(diff)),'reasoning.number_series.number_series',
        [f"Step 1: Descending = {desc}, ascending = {asc}.",
         f"Step 2: {desc} - {asc} = {diff}."])

    # 10. five 3-digit numbers: interchange first two digits, largest?
    nums=[['579','513','520','297','273'],['462','381','254','719','836'],['645','728','913','506','487'],['357','294','681','742','839'],['518','607','492','735','864']][s]
    swapped=[n[1]+n[0]+n[2] for n in nums]
    best=nums[swapped.index(max(swapped))]
    add(f"Five three-digit numbers are given: {', '.join(nums)}. If the first and second digits of each number are interchanged, which number will be the largest?",
        f"पाँच तीन अंकों की संख्याएँ दी गई हैं: {', '.join(nums)}। यदि प्रत्येक संख्या के पहले और दूसरे अंक को आपस में बदल दिया जाए, तो कौन-सी संख्या सबसे बड़ी होगी?",
        best,pick(nums,best),'reasoning.number_series.number_series',
        [f"Step 1: Badalne ke baad: {', '.join(f'{n}->{w}' for n,w in zip(nums,swapped))}.",
         f"Step 2: Sabse badi = {best}."])

    # 11. odd letter-cluster out
    pat=[(2,3),(3,2),(2,4),(3,3),(2,5)][s]
    good=[(1,)+pat,(7,)+pat,(13,)+pat]
    bad=(19,pat[0]+1,pat[1])
    clusters=[L(a)+L(a+b)+L(a+b+c) for a,b,c in good]+[L(a)+L(a+b)+L(a+b+c) for a,b,c in [bad]]
    odd=clusters[-1]
    add("Three of the following four letter-clusters are alike in a certain way and one is different. Select the odd letter-cluster: "+", ".join(clusters),
        "दिए गए चार अक्षर-समूहों में से तीन किसी प्रकार समान हैं और एक भिन्न है। विषम अक्षर-समूह चुनिए: "+", ".join(clusters),
        odd,[c for c in clusters if c!=odd],'reasoning.odd_one_out.odd_one_out',
        [f"Step 1: Pehle teen me +{pat[0]} aur +{pat[1]} ka pattern hai.",
         f"Step 2: {odd} is pattern ko follow nahi karta."])

    # 12. vowel change
    words=[('TRASHED','TRBSHED'),('POINTED','PQINTED'),('HUSBAND','HYSBAND'),('JOURNEY','JQURNEX'),('BLAZING','BLBZING')][s]
    # recompute properly: each vowel -> next letter
    w0=words[0]; out=''.join(L(AL.index(c)+2) if c in 'AEIOU' else c for c in w0)
    add(f"Each vowel in the word {w0} is changed to the letter immediately following it in the English alphabet. What is the new word formed?",
        f"शब्द {w0} के प्रत्येक स्वर को अंग्रेज़ी वर्णमाला में उसके ठीक बाद आने वाले अक्षर से बदल दिया जाता है। बना नया शब्द क्या है?",
        out,pick(mutants(out),out),'reasoning.alphabetical_series.letter_patterns',
        ["Step 1: Sirf vowels A, E, I, O, U badalte hain.",
         f"Step 2: {w0} -> {out}."])

    # 13. letters unchanged after alphabetical arrangement
    word,pos=[('JUMBLED',0),('BLASTED',1),('CHEMIST',2),('FORGETS',1),('POINTED',2)][s]
    # compute programmatically
    word=['JUMBLED','BLASTED','CHEMIST','FORGETS','POINTED'][s]
    sortedw=''.join(sorted(word))
    cnt=sum(1 for a,b in zip(word,sortedw) if a==b)
    add(f"If each letter in the word {word} is arranged in the English alphabetical order, how many letters will remain at their original positions?",
        f"यदि शब्द {word} के प्रत्येक अक्षर को अंग्रेज़ी वर्णमाला के क्रम में व्यवस्थित किया जाए, तो कितने अक्षर अपने मूल स्थान पर रहेंगे?",
        str(cnt),pick(['0','1','2','3','4'],str(cnt)),'reasoning.alphabetical_series.letter_patterns',
        [f"Step 1: Alphabetical order = {sortedw}.",
         f"Step 2: {cnt} letter apne sthaan par hain."])

    # 14. marks comparison
    names=[('A','B','C','D','E','F'),('P','Q','R','S','T','U'),('K','L','M','N','O','W'),('V','W','X','Y','Z','G'),('D','E','F','G','H','I')][s]
    # fixed score orders (low to high) and published clue facts
    arr=[['C','E','A','F','B','D'],['S','P','T','Q','R','U'],['M','K','O','N','W','L'],['W','V','Z','X','G','Y'],['F','E','H','D','I','G']][s]
    # arr = scores ascending
    rank={n:i for i,n in enumerate(arr)}
    n0,n1,n2,n3,n4,n5=names
    add(f"Six students {', '.join(names[:-1])} and {names[-1]} scored different marks. {arr[1]} scored less than {arr[4]} but more than {arr[0]}. {arr[4]} was the second highest scorer. {arr[2]} did not score more than {arr[4]}. {arr[3]} did not score less than {arr[1]}. How many students scored more than {arr[2]}?",
        f"छह विद्यार्थियों {', '.join(names[:-1])} और {names[-1]} ने अलग-अलग अंक प्राप्त किए। {arr[1]} ने {arr[4]} से कम परंतु {arr[0]} से अधिक अंक प्राप्त किए। {arr[4]} दूसरा सर्वाधिक अंक पाने वाला था। {arr[2]} ने {arr[4]} से अधिक अंक नहीं पाए। {arr[3]} ने {arr[1]} से कम अंक नहीं पाए। {arr[2]} से अधिक कितने विद्यार्थियों ने अंक प्राप्त किए?",
        "3",pick(["1","2","3","4"],"3"),'reasoning.ranking.position_and_order',
        [f"Step 1: Arohi kram (kam se zyada): {', '.join(arr)}.",
         f"Step 2: {arr[2]} se zyada {', '.join(arr[3:])} ne score kiya, yani 3 log."])

    # 15. blood relation
    rel=[("Pointing to a photograph, Rohan said, 'She is the daughter of my grandfather's only son.' How is the girl related to Rohan?","फोटो की ओर इशारा करते हुए रोहन ने कहा, 'वह मेरे दादा के इकलौते बेटे की बेटी है।' वह लड़की रोहन से किस संबंध में है?","Sister"),
         ("A woman says, 'This man's mother is the only daughter of my mother.' How is the woman related to the man?","एक महिला कहती है, 'इस आदमी की माँ मेरी माँ की इकलौती बेटी है।' वह महिला उस आदमी से किस संबंध में है?","Maternal grandmother"),
         ("P is the brother of Q. Q is the daughter of R. S is the father of R. How is P related to S?","P, Q का भाई है। Q, R की बेटी है। S, R का पिता है। P, S से किस संबंध में है?","Grandson"),
         ("A is the father of B. C is the sister of A. D is the son of C. How is D related to B?","A, B का पिता है। C, A की बहन है। D, C का बेटा है। D, B से किस संबंध में है?","Cousin"),
         ("X is the mother of Y. Y is the husband of Z. W is the son of Z. How is X related to W?","X, Y की माँ है। Y, Z का पति है। W, Z का बेटा है। X, W से किस संबंध में है?","Grandmother")][s]
    q,qh,a=rel
    add(q,qh,a,pick(["Sister","Aunt","Cousin","Mother","Grandmother","Niece","Daughter"],a),'reasoning.blood_relations.family_relationships',
        [f"Step 1: Rishton ki chain banao.",f"Step 2: Sahi rishta = {a}."])

    # 16. direction sense
    dirs=[(6,'East','left',8),(9,'North','right',12),(8,'South','right',15),(12,'East','left',16),(5,'West','right',12)][s]
    d1,h1,t1,d2=dirs
    # compute final displacement in a grid (x east, y north)
    def vec(h): return {'North':(0,1),'South':(0,-1),'East':(1,0),'West':(-1,0)}[h]
    x,y=vec(h1)[0]*d1,vec(h1)[1]*d1
    turn={'North':{'left':'West','right':'East'},'South':{'left':'East','right':'West'},'East':{'left':'North','right':'South'},'West':{'left':'South','right':'North'}}
    h2c=turn[h1][t1]; x+=vec(h2c)[0]*d2; y+=vec(h2c)[1]*d2
    dist=int((x*x+y*y)**0.5)
    add(f"A man starts from point A and walks {d1} km towards {h1}. He then takes a {t1} turn and walks {d2} km. How far is he from point A?",
        f"एक व्यक्ति बिंदु A से {h1} की ओर {d1} किमी चलता है। फिर {t1} मुड़कर {d2} किमी चलता है। वह बिंदु A से कितनी दूर है?",
        f"{dist} km",pick([f"{dist+2} km",f"{dist-2} km",f"{d1+d2} km"],f"{dist} km"),'reasoning.direction_sense.direction_and_distance',
        [f"Step 1: Final position = {x} km east, {y} km north.",
         f"Step 2: Doori = sqrt({x}^2 + {y}^2) = {dist} km."])

    def fp(k, en):
        if en:
            return f"Only {k} person lives between" if k == 1 else f"Only {k} people live between"
        return f"केवल {k} व्यक्ति रहता है" if k == 1 else f"केवल {k} लोग रहते हैं"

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

    # ---------- Floor puzzle (6 floors) ----------
    fnames=['A','B','C','D','E','F']
    farr=[[0,2,5,1,4,3],[2,0,4,5,1,3],[1,2,3,5,0,4],[0,3,1,5,2,4],[2,3,0,4,5,1]][s]
    fpos={n:farr[i] for i,n in enumerate(fnames)}
    fc=[]
    for i,x in enumerate(fnames):
        for y in fnames[i+1:]:
            d=fpos[x]-fpos[y]
            if abs(d)==1:
                a,b=(x,y) if d==1 else (y,x)
                fc.append((f"{a} lives immediately above {b}",f"{a} {b} के ठीक ऊपर रहता है",(lambda a=a,b=b: lambda pos: pos[a]==pos[b]+1)()))
            else:
                k=abs(d)-1
                fc.append((fp(k, True) + f" {x} and {y}", f"{x} और {y} के बीच " + fp(k, False), (lambda x=x,y=y,k=k: lambda pos: abs(pos[x]-pos[y])==k+1)()))
    fc.append(("A lives on an even-numbered floor","A सम संख्या वाली मंज़िल पर रहता है",lambda pos: pos['A']%2==1))
    fc.append(("C does not live on the topmost floor","C सबसे ऊपर की मंज़िल पर नहीं रहता",lambda pos: pos['C']!=5))
    for n_ in fnames:
        fc.append((f"{n_} lives on floor {fpos[n_]+1}",f"{n_} मंज़िल {fpos[n_]+1} पर रहता है",(lambda n_=n_,v=fpos[n_]: lambda pos: pos[n_]==v)()))
    fc=[c for c in fc if c[2](fpos)]
    random.Random(11+s).shuffle(fc)
    fcl=prune(fnames,fc,6)
    fen=f"Six persons {', '.join(fnames[:-1])} and {fnames[-1]} live on six different floors of a building. The lowermost floor is numbered 1 and the topmost floor is numbered 6. "+" ".join(c[0]+"." for c in fcl)
    fhi=f"छह व्यक्ति {', '.join(fnames[:-1])} और {fnames[-1]} एक इमारत की छह अलग-अलग मंज़िलों पर रहते हैं। सबसे नीचे की मंज़िल 1 और सबसे ऊपर की मंज़िल 6 है। "+" ".join(c[1]+"।" for c in fcl)
    absf={c[0].split(' lives')[0] for c in fcl if 'lives on floor' in c[0]}
    pool_f=[n for n in fnames if n not in absf] or fnames
    who=pool_f[s%len(pool_f)]; fl=fpos[who]+1
    add(fen+f" On which floor does {who} live?",fhi+f" {who} किस मंज़िल पर रहता है?",
        f"Floor number {fl}",pick([f"Floor number {x}" for x in range(1,7)],f"Floor number {fl}"),'reasoning.puzzles.arrangement_puzzles',
        [f"Step 1: Floor arrangement (1 se 6): {', '.join(n for n,_ in sorted(fpos.items(),key=lambda kv:kv[1]))}.",
         f"Step 2: {who} floor {fl} par hai."])
    x=None
    for i_ in range(6):
        for j_ in range(i_+2,6):
            if abs(fpos[fnames[i_]]-fpos[fnames[j_]])>=2:
                x,y=fnames[i_],fnames[j_]; break
        if x: break
    between=abs(fpos[x]-fpos[y])-1
    add(fen+f" How many people live between {x} and {y}?",fhi+f" {x} और {y} के बीच कितने लोग रहते हैं?",
        str(between),pick(['0','1','2','3','4'],str(between)),'reasoning.puzzles.arrangement_puzzles',
        [f"Step 1: {x} floor {fpos[x]+1}, {y} floor {fpos[y]+1}.",
         f"Step 2: Beech me {between} " + ("vyakti hai." if between == 1 else "log hain.")])

    # ---------- Circular seating (7, facing centre) ----------
    cnames=['A','B','C','D','E','F','G']
    carr=[[0,3,5,1,6,2,4],[0,2,4,6,1,3,5],[0,4,1,5,2,6,3],[0,5,2,6,3,1,4],[0,6,4,2,1,5,3]][s]
    cpos={n:carr[i] for i,n in enumerate(cnames)}
    cc=[]
    for x in cnames:
        for y in cnames:
            if x==y: continue
            off=(cpos[x]-cpos[y])%7
            if off in (1,2,3):
                en={1:'immediately to the left of',2:'second to the left of',3:'third to the left of'}[off]
                hi={1:'के ठीक बाएँ',2:'के बाएँ दूसरे स्थान पर',3:'के बाएँ तीसरे स्थान पर'}[off]
            else:
                k=7-off
                en={1:'immediately to the right of',2:'second to the right of',3:'third to the right of'}[k]
                hi={1:'के ठीक दाएँ',2:'के दाएँ दूसरे स्थान पर',3:'के दाएँ तीसरे स्थान पर'}[k]
            cc.append((f"{x} sits {en} {y}.",f"{x} {y} {hi} बैठा है।",(lambda x=x,y=y,off=off: lambda pos: (pos[x]-pos[y])%7==off)()))
    cc=[c for c in cc if c[2](cpos)]
    random.Random(21+s).shuffle(cc)
    ccl=prune(cnames,cc,7,rot=True)
    cpass_en=f"Seven persons {', '.join(cnames[:-1])} and {cnames[-1]} are sitting around a circular table, facing the centre. "+" ".join(c[0] for c in ccl)
    cpass_hi=f"सात व्यक्ति {', '.join(cnames[:-1])} और {cnames[-1]} एक वृत्ताकार मेज के चारों ओर केंद्र की ओर मुख करके बैठे हैं। "+" ".join(c[1] for c in ccl)
    inv={p:n for n,p in cpos.items()}
    tgt=cnames[s%7]; a1=inv[(cpos[tgt]+2)%7]
    add(cpass_en+f" Who sits second to the left of {tgt}?",cpass_hi+f" {tgt} के बाएँ दूसरे स्थान पर कौन बैठा है?",
        a1,pick(cnames,a1),'reasoning.puzzles.arrangement_puzzles',
        [f"Step 1: Arrangement (clockwise): {', '.join(n for n,_ in sorted(cpos.items(),key=lambda kv:kv[1]))}.",
         f"Step 2: {tgt} ke baayein doosra sthaan {a1} ka hai."])
    tgt2=cnames[(s+3)%7]; a2=inv[(cpos[tgt2]-3)%7]
    add(cpass_en+f" Who sits third to the right of {tgt2}?",cpass_hi+f" {tgt2} के दाएँ तीसरे स्थान पर कौन बैठा है?",
        a2,pick(cnames,a2),'reasoning.puzzles.arrangement_puzzles',
        [f"Step 1: Arrangement (clockwise): {', '.join(n for n,_ in sorted(cpos.items(),key=lambda kv:kv[1]))}.",
         f"Step 2: {tgt2} ke daayein teesra sthaan {a2} ka hai."])

    # ---------- Linear seating (7, facing north) ----------
    lnames=['P','Q','R','S','T','U','V']
    larr=[[0,5,1,2,4,3,6],[0,2,4,6,1,3,5],[0,4,1,5,2,6,3],[0,3,5,1,6,2,4],[0,6,2,4,1,5,3]][s]
    lpos={n:larr[i] for i,n in enumerate(lnames)}
    lc=[]
    for x in lnames:
        for y in lnames:
            if x==y: continue
            off=lpos[x]-lpos[y]
            if off in (-1,-2,-3,1,2,3):
                k=abs(off)
                side='left' if off<0 else 'right'
                hi_side='बाएँ' if off<0 else 'दाएँ'
                word={1:'immediately to the',2:'second to the',3:'third to the'}[k]
                hiword={1:'के ठीक',2:'के',3:'के'}[k]+(' '+hi_side if k==1 else ' '+hi_side+' '+{2:'दूसरे',3:'तीसरे'}[k]+' स्थान पर')
                lc.append((f"{x} sits {word} {side} of {y}.",f"{x} {y} {hiword} बैठा है।",(lambda x=x,y=y,off=off: lambda pos: pos[x]-pos[y]==off)()))
    lc.append((f"{lnames[larr.index(0)]} sits at the extreme left end.",f"{lnames[larr.index(0)]} सबसे बाएँ छोर पर बैठा है।",(lambda n_=lnames[larr.index(0)]: lambda pos: pos[n_]==0)()))
    lc.append((f"{lnames[larr.index(6)]} sits at the extreme right end.",f"{lnames[larr.index(6)]} सबसे दाएँ छोर पर बैठा है।",(lambda n_=lnames[larr.index(6)]: lambda pos: pos[n_]==6)()))
    lc=[c for c in lc if c[2](lpos)]
    random.Random(31+s).shuffle(lc)
    lcl=prune(lnames,lc,7)
    lpass_en=f"Seven persons {', '.join(lnames[:-1])} and {lnames[-1]} are sitting in a straight row facing north. "+" ".join(c[0] for c in lcl)
    lpass_hi=f"सात व्यक्ति {', '.join(lnames[:-1])} और {lnames[-1]} उत्तर की ओर मुख करके एक सीधी पंक्ति में बैठे हैं। "+" ".join(c[1] for c in lcl)
    order=[n for n,_ in sorted(lpos.items(),key=lambda kv:kv[1])]
    a1=order[2]
    add(lpass_en+" Who sits third from the left end?",lpass_hi+" बाएँ छोर से तीसरे स्थान पर कौन बैठा है?",
        a1,pick(lnames,a1),'reasoning.puzzles.arrangement_puzzles',
        [f"Step 1: Row (left se right): {', '.join(order)}.",f"Step 2: Teesra = {a1}."])
    x,y=lnames[s%4],lnames[(s+3)%7]
    between=abs(lpos[x]-lpos[y])-1
    add(lpass_en+f" How many persons sit between {x} and {y}?",lpass_hi+f" {x} और {y} के बीच कितने व्यक्ति बैठे हैं?",
        str(between),pick(['0','1','2','3','4'],str(between)),'reasoning.puzzles.arrangement_puzzles',
        [f"Step 1: Row (left se right): {', '.join(order)}.",f"Step 2: Beech me {between} " + ("vyakti hai." if between == 1 else "vyakti hain.")])

    # ---------- Day scheduling (7 days) ----------
    dnames=['E','F','G','H','W','X','Y']
    days=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
    days_hi=['सोमवार','मंगलवार','बुधवार','गुरुवार','शुक्रवार','शनिवार','रविवार']
    darr=[[0,3,5,1,6,2,4],[2,0,4,6,1,3,5],[4,1,6,0,3,5,2],[1,5,0,4,6,2,3],[6,2,5,1,4,0,3]][s]
    dpos={n:darr[i] for i,n in enumerate(dnames)}
    dc=[]
    for i,x in enumerate(dnames):
        for y in dnames[i+1:]:
            diff=dpos[x]-dpos[y]
            if abs(diff)==1:
                a,b=(x,y) if diff==1 else (y,x)
                dc.append((f"{a}'s exam is immediately after {b}'s exam.",f"{a} की परीक्षा {b} की परीक्षा के ठीक बाद है।",(lambda a=a,b=b: lambda pos: pos[a]-pos[b]==1)()))
            else:
                k=abs(diff)-1
                dc.append(((f"Only {k} exam is scheduled between {x}'s exam and {y}'s exam." if k == 1 else f"Only {k} exams are scheduled between {x}'s exam and {y}'s exam."),
                       (f"{x} और {y} की परीक्षाओं के बीच केवल {k} परीक्षा है।" if k == 1 else f"{x} और {y} की परीक्षाओं के बीच केवल {k} परीक्षाएँ हैं।"),
                       (lambda x=x,y=y,k=k: lambda pos: abs(pos[x]-pos[y])==k+1)()))
    for n_ in dnames:
        dc.append((f"{n_}'s exam is on {days[dpos[n_]]}.",f"{n_} की परीक्षा {days_hi[dpos[n_]]} को है।",(lambda n_=n_,v=dpos[n_]: lambda pos: pos[n_]==v)()))
    dc=[c for c in dc if c[2](dpos)]
    random.Random(41+s).shuffle(dc)
    dcl=prune(dnames,dc,7)
    dpass_en="Each of "+", ".join(dnames[:-1])+" and "+dnames[-1]+" has an exam on a different day of a week starting from Monday. "+" ".join(c[0] for c in dcl)
    dpass_hi="सप्ताह के सोमवार से शुरू होने वाले अलग-अलग दिनों में "+", ".join(dnames[:-1])+" और "+dnames[-1]+" में से प्रत्येक की परीक्षा है। "+" ".join(c[1] for c in dcl)
    absd={c[0].split("'s exam")[0] for c in dcl if 'exam is on' in c[0]}
    pool_d=[n for n in dnames if n not in absd] or dnames
    who=pool_d[s%len(pool_d)]; dd=days[dpos[who]]
    add(dpass_en+f" Whose exam is on {dd}?",dpass_hi+f" {days_hi[dpos[who]]} को किसकी परीक्षा है?",
        who,pick(dnames,who),'reasoning.puzzles.arrangement_puzzles',
        [f"Step 1: Din kram: {', '.join(f'{days[dpos[n]]}-{n}' for n in sorted(dnames,key=lambda n:dpos[n]))}.",
         f"Step 2: {dd} ko {who} ki pariksha hai."])
    x,y=dnames[s%3],dnames[(s+4)%7]
    between=abs(dpos[x]-dpos[y])-1
    add(dpass_en+f" How many exams are scheduled between the exams of {x} and {y}?",dpass_hi+f" {x} और {y} की परीक्षाओं के बीच कितनी परीक्षाएँ हैं?",
        str(between),pick(['0','1','2','3','4'],str(between)),'reasoning.puzzles.arrangement_puzzles',
        [f"Step 1: {x} = {days[dpos[x]]}, {y} = {days[dpos[y]]}.",
         f"Step 2: Beech me {between} " + ("pariksha hai." if between == 1 else "parikshaayein hain.")])

    # 25. syllogism
    syl=[("All pens are books. Some books are red.","Conclusions: I. Some pens are red. II. Some red are books.","सभी पेन किताबें हैं। कुछ किताबें लाल हैं।","निष्कर्ष: I. कुछ पेन लाल हैं। II. कुछ लाल किताबें हैं।",["Only conclusion I follows","Only conclusion II follows","Both follow","Neither follows"],"Only conclusion II follows"),
         ("Some cats are dogs. All dogs are animals.","Conclusions: I. Some cats are animals. II. All cats are animals.","कुछ बिल्लियाँ कुत्ते हैं। सभी कुत्ते जानवर हैं।","निष्कर्ष: I. कुछ बिल्लियाँ जानवर हैं। II. सभी बिल्लियाँ जानवर हैं।",["Only conclusion I follows","Only conclusion II follows","Both follow","Neither follows"],"Only conclusion I follows"),
         ("No tree is a stone. All stones are rocks.","Conclusions: I. No tree is a rock. II. Some rocks are stones.","कोई भी पेड़ पत्थर नहीं है। सभी पत्थर चट्टानें हैं।","निष्कर्ष: I. कोई भी पेड़ चट्टान नहीं है। II. कुछ चट्टानें पत्थर हैं।",["Only conclusion I follows","Only conclusion II follows","Both follow","Neither follows"],"Only conclusion II follows"),
         ("All roses are flowers. Some flowers fade quickly.","Conclusions: I. Some roses fade quickly. II. All flowers are roses.","सभी गुलाब फूल हैं। कुछ फूल जल्दी मुरझाते हैं।","निष्कर्ष: I. कुछ गुलाब जल्दी मुरझाते हैं। II. सभी फूल गुलाब हैं।",["Only conclusion I follows","Only conclusion II follows","Both follow","Neither follows"],"Neither follows"),
         ("All engineers are graduates. Some graduates are managers.","Conclusions: I. Some engineers are managers. II. Some managers are graduates.","सभी इंजीनियर स्नातक हैं। कुछ स्नातक प्रबंधक हैं।","निष्कर्ष: I. कुछ इंजीनियर प्रबंधक हैं। II. कुछ प्रबंधक स्नातक हैं।",["Only conclusion I follows","Only conclusion II follows","Both follow","Neither follows"],"Only conclusion II follows")][s]
    st_,co,st_hi,co_hi,opts,ans=syl
    add(f"Read the statements and conclusions carefully and decide which conclusion logically follows. Statements: {st_} {co}",
        f"कथन और निष्कर्ष ध्यान से पढ़िए और तय कीजिए कि कौन-सा निष्कर्ष तार्किक रूप से निकलता है। कथन: {st_hi} {co_hi}",
        ans,opts,'reasoning.syllogism.logical_conclusions',
        ["Step 1: Venn diagram se statements ko samjho.","Step 2: Sirf wahi nishkarsh valid hai jo har sthiti me sach ho."])

    # 26. statement + assumption
    sa=[("Statement: 'Please use the side gate after 9 pm.' - A notice at an apartment complex.","Assumptions: I. People can read and understand the notice. II. The main gate may be closed after 9 pm.","कथन: 'रात 9 बजे के बाद कृपया साइड गेट का उपयोग करें।' - एक अपार्टमेंट परिसर में सूचना।","पूर्वधारणाएँ: I. लोग सूचना पढ़ और समझ सकते हैं। II. रात 9 बजे के बाद मुख्य गेट बंद हो सकता है।",["Only assumption I is implicit","Only assumption II is implicit","Both I and II are implicit","Neither is implicit"],"Both I and II are implicit"),
        ("Statement: 'Our school will remain closed tomorrow due to heavy rain.' - A message to parents.","Assumptions: I. Parents will read the message. II. Heavy rain may make travel unsafe.","कथन: 'भारी बारिश के कारण कल हमारा स्कूल बंद रहेगा।' - अभिभावकों को संदेश।","पूर्वधारणाएँ: I. अभिभावक संदेश पढ़ेंगे। II. भारी बारिश से यात्रा असुरक्षित हो सकती है।",["Only assumption I is implicit","Only assumption II is implicit","Both I and II are implicit","Neither is implicit"],"Both I and II are implicit"),
        ("Statement: 'Buy one get one free on all notebooks this week.' - A shop advertisement.","Assumptions: I. Customers are attracted by free offers. II. The shop has enough stock of notebooks.","कथन: 'इस सप्ताह सभी नोटबुक पर एक खरीदें एक मुफ्त पाएँ।' - दुकान का विज्ञापन।","पूर्वधारणाएँ: I. ग्राहक मुफ्त ऑफर से आकर्षित होते हैं। II. दुकान के पास नोटबुक का पर्याप्त स्टॉक है।",["Only assumption I is implicit","Only assumption II is implicit","Both I and II are implicit","Neither is implicit"],"Both I and II are implicit"),
        ("Statement: 'Candidates must carry a photo ID to the examination centre.' - An exam notice.","Assumptions: I. Every candidate has a photo ID. II. The ID will help verify the candidate's identity.","कथन: 'उम्मीदवारों को परीक्षा केंद्र पर फोटो पहचान पत्र ले जाना अनिवार्य है।' - परीक्षा सूचना।","पूर्वधारणाएँ: I. प्रत्येक उम्मीदवार के पास फोटो पहचान पत्र है। II. पहचान पत्र से उम्मीदवार की पहचान सत्यापित करने में मदद मिलेगी।",["Only assumption I is implicit","Only assumption II is implicit","Both I and II are implicit","Neither is implicit"],"Only assumption II is implicit"),
        ("Statement: 'Use a helmet while riding a two-wheeler.' - A traffic police appeal.","Assumptions: I. A helmet reduces the risk of head injury. II. All riders already own a helmet.","कथन: 'दोपहिया वाहन चलाते समय हेलमेट पहनें।' - यातायात पुलिस की अपील।","पूर्वधारणाएँ: I. हेलमेट सिर की चोट का खतरा कम करता है। II. सभी सवारों के पास पहले से हेलमेट है।",["Only assumption I is implicit","Only assumption II is implicit","Both I and II are implicit","Neither is implicit"],"Only assumption I is implicit")][s]
    st_,as_,st_hi,as_hi,opts,ans=sa
    add(f"In the question below, a statement is followed by two assumptions. Decide which assumption(s) is/are implicit. {st_} {as_}",
        f"नीचे एक कथन के बाद दो पूर्वधारणाएँ दी गई हैं। तय कीजिए कि कौन-सी पूर्वधारणा/पूर्वधारणाएँ निहित हैं। {st_hi} {as_hi}",
        ans,opts,'reasoning.logical_reasoning.critical_reasoning',
        ["Step 1: Statement ke liye kaun si baat zaroori maani gayi hai, dekho.","Step 2: Jo assumption statement ko meaningful banati hai, wahi implicit hai."])

    # 27. data sufficiency
    ds=[("What is the present age of Ravi?","Statements: I. Ravi is 5 years older than his sister. II. The sum of their present ages is 35 years.","रवि की वर्तमान आयु क्या है?","कथन: I. रवि अपनी बहन से 5 वर्ष बड़ा है। II. उनकी वर्तमान आयु का योग 35 वर्ष है।","Both statements together are sufficient, but neither alone is sufficient."),
        ("What is the two-digit number?","Statements: I. The sum of its digits is 9. II. The digit in the tens place is twice the digit in the units place.","दो अंकों की संख्या क्या है?","कथन: I. उसके अंकों का योग 9 है। II. दहाई के स्थान का अंक इकाई के स्थान के अंक का दोगुना है।","Both statements together are sufficient, but neither alone is sufficient."),
        ("How many students are there in the class?","Statements: I. The class teacher is 32 years old. II. The students can be arranged in 6 equal rows of 8.","कक्षा में कितने विद्यार्थी हैं?","कथन: I. कक्षा शिक्षक 32 वर्ष के हैं। II. विद्यार्थियों को 8-8 के 6 समान समूहों में बैठाया जा सकता है।","Statement II alone is sufficient, while statement I alone is not."),
        ("What is the cost of one pen?","Statements: I. Five pens and three pencils cost Rs. 90. II. Two pens and one pencil cost Rs. 35.","एक पेन का मूल्य क्या है?","कथन: I. पाँच पेन और तीन पेंसिल का मूल्य Rs. 90 है। II. दो पेन और एक पेंसिल का मूल्य Rs. 35 है।","Both statements together are sufficient, but neither alone is sufficient."),
        ("Is x greater than zero?","Statements: I. x^2 = 25. II. x is an odd number.","क्या x शून्य से बड़ा है?","कथन: I. x^2 = 25. II. x एक विषम संख्या है।","Both statements together are sufficient, but neither alone is sufficient.")][s]
    q,st_,q_hi,st_hi,ans=ds
    opts=["Statement I alone is sufficient, while statement II alone is not.","Statement II alone is sufficient, while statement I alone is not.","Both statements together are sufficient, but neither alone is sufficient.","Both statements together are not sufficient."]
    add(f"Each question is followed by two statements. Decide whether the data given in the statements are sufficient to answer the question. {q} {st_}",
        f"प्रत्येक प्रश्न के बाद दो कथन दिए गए हैं। तय कीजिए कि प्रश्न का उत्तर देने के लिए कथनों में दिया गया डेटा पर्याप्त है या नहीं। {q_hi} {st_hi}",
        ans,opts,'reasoning.logical_reasoning.general_problems',
        ["Step 1: Har statement ko alag-alag check karo.","Step 2: Dono ko milakar dekho ki answer nikalta hai ya nahi."])

    # 28. word analogy
    wa=[("Doctor : Hospital :: Teacher : ?","School"),("Bird : Nest :: Bee : ?","Hive"),("Pen : Write :: Knife : ?","Cut"),
        ("Book : Pages :: Ladder : ?","Rungs"),("Fish : Water :: Camel : ?","Desert")][s]
    q,a=wa
    add(f"Select the related word: {q}",f"संबंधित शब्द चुनिए: {q}",a,pick(["School","Hive","Cut","Rungs","Desert","Museum","Kitchen","Forest"],a),
        'reasoning.analogy.word_analogy',[f"Step 1: Pehle jodi me sthaan/upayog ka sambandh hai.",f"Step 2: Isi tarah sahi vikalp {a} hai."])

    # 29. number analogy
    na=[(11,120),(12,143),(8,63),(14,195),(9,80)][s]
    n,val=na
    add(f"{n} is related to {val} following a certain logic. Following the same logic, {n+1} is related to which number?",
        f"{n} का {val} से एक निश्चित तर्क के आधार पर संबंध है। उसी तर्क से {n+1} का संबंध किस संख्या से है?",
        str((n+1)**2-1),pick([str((n+1)**2),str((n+1)**2-2),str((n+1)**2+1)],str((n+1)**2-1)),'reasoning.numeric_analogy.number_relationships',
        [f"Step 1: {n}^2 - 1 = {val}.",f"Step 2: {n+1}^2 - 1 = {(n+1)**2-1}."])

    # 30. ranking in a row
    N,x,z,y=[(45,12,20,26),(60,18,25,36),(50,15,22,29),(40,9,16,25),(55,20,28,28)][s]
    # x from left; after interchange with person at y from right, A becomes z from left => N = z + y - 1
    N2=z+y-1
    add(f"In a row of students, A is {ordn(x)} from the left and B is {ordn(y)} from the right. If A and B interchange their positions, A becomes {ordn(z)} from the left. How many students are there in the row?",
        f"विद्यार्थियों की एक पंक्ति में A बाएँ से {ordn(x)} और B दाएँ से {ordn(y)} स्थान पर है। A और B अपना स्थान बदल लेते हैं, तो A बाएँ से {ordn(z)} हो जाता है। पंक्ति में कितने विद्यार्थी हैं?",
        str(N2),pick([str(N2-1),str(N2+1),str(N2+2)],str(N2)),'reasoning.ranking.position_and_order',
        [f"Step 1: Total = A ka naya sthaan (left se) + B ka purana sthaan (right se) - 1.",
         f"Step 2: {z} + {y} - 1 = {N2}."])

    return _vary(Q,s)

KEYS=['reasoning.number_series.number_series','reasoning.alphabetical_series.letter_patterns','reasoning.odd_one_out.odd_one_out',
'reasoning.coding.letter_coding','reasoning.coding.number_coding','reasoning.coding.mixed_coding',
'reasoning.blood_relations.family_relationships','reasoning.direction_sense.direction_and_distance',
'reasoning.ranking.position_and_order','reasoning.syllogism.logical_conclusions','reasoning.numeric_analogy.number_relationships',
'reasoning.analogy.word_analogy','reasoning.logical_reasoning.general_problems','reasoning.logical_reasoning.critical_reasoning',
'reasoning.puzzles.arrangement_puzzles']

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
        out.append(dict(p_id=f"rrb_alp_reason_s{s+1}_{i:02d}",qe=item['qe'],qh=item['qh'],oe=opts,oh=opts,a=idx,e=e,topic_tag=item['tag']))
    p=f"{OUT}/set{s+1}.json"
    json.dump(out,open(p,'w'),ensure_ascii=False,indent=2); open(p,'a').write('\n')
    print(p,len(out))
