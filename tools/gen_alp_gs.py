import json, os, re

OUT='sectional_mock/rrb/alp/general_science'

def build_set(s):
    Q=[]
    def add(qe,qh,ans,dist,tag,fact):
        Q.append(dict(qe=qe,qh=qh,ans=ans,dist=list(dist),tag=tag,
                      steps=[fact,f"Atah, sahi vikalp '{ans}' hai."]))

    # 1. SI units
    q,ph,a,pool=[("force","बल","newton",["newton","pascal","joule","watt","ampere"]),
                 ("pressure","दाब","pascal",["pascal","newton","joule","watt","volt"]),
                 ("energy","ऊर्जा","joule",["joule","newton","watt","ampere","ohm"]),
                 ("power","शक्ति","watt",["watt","joule","newton","volt","pascal"]),
                 ("electric current","विद्युत धारा","ampere",["ampere","volt","ohm","watt","joule"])][s]
    add(f"The SI unit of {q} is:",f"{ph} का SI मात्रक है:",a,[x for x in pool if x!=a][:3],
        'physics.measurement.units_and_instruments',f"{q} ka SI matrak {a} hai.")

    # 2. instruments
    q,ph,a,pool=[("atmospheric pressure","वायुमंडलीय दाब","barometer",["barometer","ammeter","hygrometer","anemometer"]),
                 ("electric current","विद्युत धारा","ammeter",["ammeter","voltmeter","barometer","seismograph"]),
                 ("humidity","आर्द्रता","hygrometer",["hygrometer","anemometer","barometer","ammeter"]),
                 ("earthquakes","भूकंप","seismograph",["seismograph","barometer","hygrometer","voltmeter"]),
                 ("wind speed","हवा की गति","anemometer",["anemometer","hygrometer","ammeter","barometer"])][s]
    add(f"Which instrument is used to measure {q}?",f"{ph} मापने के लिए कौन-सा यंत्र प्रयोग होता है?",a,
        [x for x in pool if x!=a][:3],'physics.measurement.units_and_instruments',f"{ph} ke liye {a} use hota hai.")

    # 3. sound
    q,ph,a,opts=[("If the frequency of a sound wave increases while its speed remains constant, its wavelength will:","यदि ध्वनि तरंग की आवृत्ति बढ़ जाए और चाल स्थिर रहे, तो उसकी तरंगदैर्ध्य:","decrease",["decrease","increase","remain the same","become zero"]),
                 ("Sound travels fastest in which of the following?","निम्नलिखित में से ध्वनि सबसे तेज़ किसमें चलती है?","steel",["steel","water","air","vacuum"]),
                 ("An echo is heard 2 seconds after a sound is produced. If the speed of sound is 340 m/s, how far is the reflecting surface?","ध्वनि उत्पन्न होने के 2 सेकंड बाद प्रतिध्वनि सुनाई देती है। यदि ध्वनि की चाल 340 मी/से है, तो परावर्तक सतह कितनी दूर है?","340 m",["340 m","680 m","170 m","760 m"]),
                 ("A tuning fork is struck harder. Which of the following increases?","स्वरक (ट्यूनिंग फोर्क) को ज़ोर से बजाया जाता है। निम्नलिखित में से क्या बढ़ता है?","loudness",["loudness","pitch","wavelength","speed"]),
                 ("Sound cannot travel through:","ध्वनि किसमें नहीं चल सकती?","vacuum",["vacuum","water","steel","air"])][s]
    add(q,ph,a,[x for x in opts if x!=a][:3],'physics.waves.sound_and_wave_motion',
        "Dhvani ki chaal, aavritti aur tarangdhairya ke sambandh ya madhyam ke gun par ye tathya aadharit hai.")

    # 4. refraction / optics
    q,ph,a,opts=[("A pencil appears bent when partially immersed in a glass of water. Which phenomenon causes this?","पानी से आधे भरे गिलास में रखी पेंसिल मुड़ी हुई दिखती है। यह किस परिघटना के कारण होता है?","refraction",["refraction","reflection","dispersion","diffraction"]),
                 ("The refractive index of water is 1.33. What does this value indicate?","पानी का अपवर्तनांक 1.33 है। यह मान क्या दर्शाता है?","Light travels slower in water than in vacuum",["Light travels slower in water than in vacuum","Light travels faster in water than in vacuum","Water absorbs all light","Light cannot pass through water"]),
                 ("The twinkling of stars is caused by:","तारों का टिमटिमाना किसके कारण होता है?","atmospheric refraction",["atmospheric refraction","reflection from clouds","dispersion by dust","total internal reflection"]),
                 ("A concave lens always forms an image that is:","अवतल लेंस सदैव कैसा प्रतिबिम्ब बनाता है?","virtual, erect and diminished",["virtual, erect and diminished","real, inverted and magnified","real, erect and same size","virtual, inverted and enlarged"]),
                 ("A convex lens is used as a magnifying glass when the object is placed:","उत्तल लेंस को आवर्धक लेंस के रूप में तब उपयोग करते हैं जब वस्तु रखी हो:","within its focal length",["within its focal length","at its centre of curvature","beyond twice its focal length","at infinity"])][s]
    add(q,ph,a,[x for x in opts if x!=a][:3],'physics.optics.light_and_optics',
        "Prakash ke apvartan aur lens ke gun par ye tathya aadharit hai.")

    # 5. lens power numeric
    f,pw=[(50,2),(25,4),(20,5),(-40,-2.5),(100,1)][s]
    ans=f"{pw} D"
    cand=[]
    for v in (pw+1,pw+2,pw+3,pw*2,1):
        t=f"{v} D"
        if t!=ans and t not in cand: cand.append(t)
    add(f"The focal length of a lens is {f} cm. What is its power?",f"एक लेंस की फोकस दूरी {f} सेमी है। उसकी क्षमता क्या है?",
        ans,cand[:3],'physics.optics.light_and_optics',
        f"Power = 1/f (metre me) = 1/{f/100} = {pw} dioptre.")

    # 6. mirrors
    q,ph,a,opts=[("Which mirror is used as a reflector in vehicle headlights?","वाहनों की हेडलाइट में परावर्तक के रूप में कौन-सा दर्पण प्रयोग होता है?","concave mirror",["concave mirror","convex mirror","plane mirror","cylindrical mirror"]),
                 ("A convex mirror is preferred as a rear-view mirror because it:","उत्तल दर्पण को पीछे देखने वाले दर्पण के रूप में इसलिए पसंद किया जाता है क्योंकि वह:","gives a wider field of view",["gives a wider field of view","forms a magnified real image","shows the image closer than it is","absorbs extra light"]),
                 ("An object is placed 3 m in front of a plane mirror. How far behind the mirror is its image?","एक वस्तु समतल दर्पण से 3 मीटर आगे रखी है। उसका प्रतिबिम्ब दर्पण के कितना पीछे बनेगा?","3 m",["3 m","1.5 m","6 m","9 m"]),
                 ("When an object is placed at the centre of curvature of a concave mirror, the image formed is:","जब वस्तु अवतल दर्पण के वक्रता केंद्र पर रखी जाती है, तो बनने वाला प्रतिबिम्ब होता है:","real, inverted and of the same size",["real, inverted and of the same size","virtual, erect and magnified","real, inverted and diminished","virtual, erect and diminished"]),
                 ("A convex mirror always forms an image that is:","उत्तल दर्पण सदैव कैसा प्रतिबिम्ब बनाता है?","virtual, erect and diminished",["virtual, erect and diminished","real, inverted and magnified","real, erect and same size","virtual, inverted and enlarged"])][s]
    add(q,ph,a,[x for x in opts if x!=a][:3],'physics.optics.light_and_optics',
        "Darpann ke prakar aur unke pratibimb ke gun is tathya ka aadhar hain.")

    # 7. simple machines
    q,ph,a,opts=[("Which type of lever has the load between the fulcrum and the effort?","किस प्रकार के उत्तोलक में भार आधार और प्रयास के बीच होता है?","second class lever",["second class lever","first class lever","third class lever","inclined plane"]),
                 ("A pair of scissors is an example of which class of lever?","कैंची किस वर्ग के उत्तोलक का उदाहरण है?","first class lever",["first class lever","second class lever","third class lever","inclined plane"]),
                 ("A fishing rod is an example of which class of lever?","मछली पकड़ने की छड़ी किस वर्ग के उत्तोलक का उदाहरण है?","third class lever",["third class lever","first class lever","second class lever","pulley"]),
                 ("A single fixed pulley is mainly used to:","एकल स्थिर घिरनी मुख्य रूप से किसलिए प्रयोग होती है?","change the direction of the applied force",["change the direction of the applied force","reduce the weight of the load","increase the work done","multiply the force by four"]),
                 ("A ramp used to push a load into a truck is an example of:","ट्रक में भार चढ़ाने के लिए प्रयोग होने वाला ढलान किसका उदाहरण है?","inclined plane",["inclined plane","pulley","wheel and axle","screw"])][s]
    add(q,ph,a,[x for x in opts if x!=a][:3],'physics.mechanics.force_and_motion',
        "Sadharan yantron ke gun is tathya ka aadhar hain.")

    # 8. work energy
    q,ph,a,opts=[("A coolie carries a load on his head and walks horizontally. What is the work done by the force of gravity on the load?","एक कुली सिर पर भार लेकर क्षैतिज चलता है। भार पर गुरुत्व बल द्वारा किया गया कार्य क्या है?","zero",["zero","positive","negative","equal to the weight"]),
                 ("The SI unit of work is:","कार्य का SI मात्रक है:","joule",["joule","watt","newton","pascal"]),
                 ("A force of 20 N moves a box through 4 m in the direction of the force. What is the work done?","20 N का बल एक बक्से को बल की दिशा में 4 मीटर चलाता है। किया गया कार्य क्या है?","80 J",["80 J","5 J","24 J","100 J"]),
                 ("If the displacement is perpendicular to the applied force, the work done is:","यदि विस्थापन लगाए गए बल के लंबवत है, तो किया गया कार्य है:","zero",["zero","maximum","negative","infinite"]),
                 ("Power is defined as:","शक्ति को किस प्रकार परिभाषित किया जाता है?","work done per unit time",["work done per unit time","force per unit area","work done per unit force","energy stored per unit mass"])][s]
    add(q,ph,a,[x for x in opts if x!=a][:3],'physics.mechanics.work_energy_power',
        "Karya, urja aur shakti ki paribhasha is tathya ka aadhar hai.")

    # 9. circular motion
    q,ph,a,opts=[("In uniform circular motion, the acceleration of the body is directed:","एकसमान वृत्तीय गति में पिंड का त्वरण किस दिशा में होता है?","towards the centre",["towards the centre","along the tangent","away from the centre","opposite to the velocity"]),
                 ("In uniform circular motion, which quantity remains constant?","एकसमान वृत्तीय गति में कौन-सी राशि स्थिर रहती है?","speed",["speed","velocity","acceleration","momentum"]),
                 ("The force that keeps a planet moving around the Sun is:","किसी ग्रह को सूर्य के चारों ओर गतिमान रखने वाला बल है:","gravitational force",["gravitational force","frictional force","magnetic force","elastic force"]),
                 ("A body moving in a circle at constant speed has:","वृत्त में स्थिर चाल से चलते पिंड का:","changing velocity",["changing velocity","constant velocity","zero acceleration","constant momentum"]),
                 ("The SI unit of angular speed is:","कोणीय चाल का SI मात्रक है:","radian per second",["radian per second","metre per second","degree per second","revolution per minute"])][s]
    add(q,ph,a,[x for x in opts if x!=a][:3],'physics.motion.kinematics',
        "Vartiya gati me disha badalti rehti hai, isliye vegh badalta hai.")

    # 10. electric power numeric P=I^2 R
    I,R=[(4,2.5),(3,5),(5,1),(4,2),(2,5)][s]
    Pv=I*I*R; P=int(Pv) if float(Pv).is_integer() else round(Pv,2)
    eq=(f"A current of {I} A flows through a resistor of {R} ohm. What is the power dissipated?" if s%2==0
        else f"Find the power dissipated when {I} A flows through a {R} ohm resistor.")
    eh=(f"{R} ओम के प्रतिरोध से {I} A धारा बहती है। व्यय हुई शक्ति क्या है?" if s%2==0
        else f"{R} ओम के प्रतिरोध से {I} A धारा बहने पर व्यय शक्ति ज्ञात कीजिए।")
    add(eq, eh,
        f"{P} W",[f"{P+5} W",f"{P-5} W",f"{P*2} W"],'physics.electricity.current_electricity',
        f"P = I^2 x R = {I}^2 x {R} = {P} W.")

    # 11. electricity basics
    q,ph,a,opts=[("A fuse wire should have:","फ्यूज़ तार में क्या गुण होना चाहिए?","a low melting point",["a low melting point","a very high melting point","high resistance and high melting point","zero resistance"]),
                 ("The filament of an electric bulb is made of:","विद्युत बल्ब का तंतु किसका बना होता है?","tungsten",["tungsten","copper","aluminium","nichrome"]),
                 ("One unit of electrical energy is equal to:","विद्युत ऊर्जा की एक यूनिट किसके बराबर है?","1 kWh",["1 kWh","1 Wh","1 J","1 kW"]),
                 ("The resistance of a wire is directly proportional to its:","तार का प्रतिरोध उसकी किस राशि के समानुपाती होता है?","length",["length","area of cross-section","temperature only","material colour"]),
                 ("Earthing of an electrical appliance protects a person from:","विद्युत उपकरण की अर्थिंग व्यक्ति को किससे बचाती है?","electric shock",["electric shock","short circuit only","power failure","voltage fluctuation"])][s]
    add(q,ph,a,[x for x in opts if x!=a][:3],'physics.electricity.current_electricity',
        "Vidyut dhara aur upkaranon ki suraksha se juda tathya hai.")

    # 12. magnetism
    q,ph,a,opts=[("Outside a bar magnet, the magnetic field lines run:","छड़ चुंबक के बाहर चुंबकीय क्षेत्र रेखाएँ किस ओर चलती हैं?","from the north pole to the south pole",["from the north pole to the south pole","from the south pole to the north pole","from the centre to the poles","randomly in all directions"]),
                 ("Two like magnetic poles placed near each other will:","दो समान चुंबकीय ध्रुव पास रखने पर:","repel each other",["repel each other","attract each other","remain stationary","lose their magnetism"]),
                 ("The core of an electromagnet is usually made of:","विद्युत चुंबक का क्रोड सामान्यतः किसका बना होता है?","soft iron",["soft iron","steel","copper","aluminium"]),
                 ("The magnetic field of a bar magnet is strongest:","छड़ चुंबक का चुंबकीय क्षेत्र सबसे प्रबल कहाँ होता है?","at its poles",["at its poles","at its centre","midway between pole and centre","everywhere equally"]),
                 ("A freely suspended bar magnet always comes to rest pointing:","स्वतंत्र रूप से लटकाया गया छड़ चुंबक सदैव किस दिशा में रुकता है?","north-south",["north-south","east-west","north-east","south-west"])][s]
    add(q,ph,a,[x for x in opts if x!=a][:3],'physics.magnetism.magnetic_fields',
        "Chumbak ke gun aur kshetr rekhaon ki disha is tathya ka aadhar hai.")

    # 13. pressure numeric
    F,A=[(200,0.5),(60,0.2),(150,0.3),(90,0.9),(500,0.25)][s]
    P=int(F/A)
    pq=(f"A force of {F} N acts on an area of {A} m2. What is the pressure exerted?" if s%2==0
        else f"Calculate the pressure when a force of {F} N acts on an area of {A} m2.")
    ph=(f"{A} m2 क्षेत्रफल पर {F} N का बल लगता है। उत्पन्न दाब क्या है?" if s%2==0
        else f"{A} m2 क्षेत्रफल पर {F} N का बल लगने से उत्पन्न दाब ज्ञात कीजिए।")
    add(pq, ph,
        f"{P} Pa",[f"{P+50} Pa",f"{P-50} Pa",f"{P*2} Pa"],'physics.mechanics.force_and_motion',
        f"Pressure = F/A = {F}/{A} = {P} Pa.")

    # 14. gravitation
    q,ph,a,opts=[("A person has a mass of 60 kg on the Earth. What is his weight on the Moon?","पृथ्वी पर एक व्यक्ति का द्रव्यमान 60 किग्रा है। चंद्रमा पर उसका भार क्या होगा?","100 N",["100 N","600 N","60 N","360 N"]),
                 ("The SI unit of acceleration due to gravity is:","गुरुत्वीय त्वरण का SI मात्रक है:","m/s2",["m/s2","N","kg","m/s"]),
                 ("When a body is taken from the Earth to the Moon, which quantity remains unchanged?","पिंड को पृथ्वी से चंद्रमा पर ले जाने पर कौन-सी राशि अपरिवर्तित रहती है?","mass",["mass","weight","gravitational force","acceleration due to gravity"]),
                 ("In free fall, the acceleration of a body depends on:","मुक्त पतन में पिंड का त्वरण किस पर निर्भर करता है?","the acceleration due to gravity only",["the acceleration due to gravity only","its mass","its volume","its shape"]),
                 ("The gravitational force between two bodies acts:","दो पिंडों के बीच गुरुत्वाकर्षण बल किस दिशा में कार्य करता है?","along the line joining their centres",["along the line joining their centres","perpendicular to the line joining their centres","away from both bodies","along their surfaces"])][s]
    add(q,ph,a,[x for x in opts if x!=a][:3],'physics.mechanics.gravitation',
        "Gurutvakarshan aur bhaar-dravyamaan ka sambandh is tathya ka aadhar hai.")

    # 15. acid base
    q,ph,a,opts=[("Which gas is released when dilute hydrochloric acid reacts with sodium carbonate?","तनु हाइड्रोक्लोरिक अम्ल सोडियम कार्बोनेट से क्रिया करता है, तो कौन-सी गैस निकलती है?","carbon dioxide",["carbon dioxide","hydrogen","oxygen","nitrogen"]),
                 ("Which gas is produced when a dilute acid reacts with a metal such as zinc?","तनु अम्ल जिंक जैसी धातु से क्रिया करता है, तो कौन-सी गैस बनती है?","hydrogen",["hydrogen","carbon dioxide","oxygen","chlorine"]),
                 ("Carbon dioxide turns lime water:","कार्बन डाइऑक्साइड चूने के पानी को कैसा बनाती है?","milky",["milky","clear and blue","yellow","colourless and acidic"]),
                 ("The pH of a solution is 3. The solution is:","किसी विलयन का pH 3 है। विलयन है:","acidic",["acidic","basic","neutral","amphoteric"]),
                 ("An antacid tablet neutralises excess stomach acid because it is:","एंटासिड गोली पेट के अतिरिक्त अम्ल को उदासीन करती है क्योंकि वह है:","a base",["a base","an acid","a salt","a catalyst"])][s]
    add(q,ph,a,[x for x in opts if x!=a][:3],'chemistry.acids_bases.acids_bases_salts',
        "Amal, kshar aur unki kirya is tathya ka aadhar hai.")

    # 16. ethanol
    q,ph,a,opts=[("Ethanol oxidises in the presence of hot alkaline KMnO4 to form:","एथेनॉल गर्म क्षारीय KMnO4 की उपस्थिति में ऑक्सीकृत होकर क्या बनाता है?","ethanoic acid",["ethanoic acid","ethane","ethene","ethanol"]),
                 ("What is produced when ethanol reacts with sodium?","एथेनॉल सोडियम से क्रिया करता है, तो क्या बनता है?","sodium ethoxide and hydrogen",["sodium ethoxide and hydrogen","sodium ethanoate and water","ethene and hydrogen","ethanol and sodium hydroxide"]),
                 ("The chemical formula of ethanol is:","एथेनॉल का रासायनिक सूत्र है:","C2H5OH",["C2H5OH","CH3OH","C2H4","CH3COOH"]),
                 ("Ethanoic acid is the main component of:","एथेनोइक अम्ल किसका मुख्य घटक है?","vinegar",["vinegar","lime water","ethanol","glucose"]),
                 ("Denatured alcohol is ethanol to which:","विकृत एथेनॉल (डिनेचर्ड अल्कोहल) वह एथेनॉल है जिसमें:","a small amount of a poisonous substance is added",["a small amount of a poisonous substance is added","water is added","sugar is added","oxygen is added"])][s]
    add(q,ph,a,[x for x in opts if x!=a][:3],'chemistry.organic_chemistry.carbon_compounds',
        "Ethanol ke oxikaran aur abhikriyaon par ye tathya aadharit hai.")

    # 17. metallurgy
    q,ph,a,opts=[("Why are impurities removed from ores before extraction of the metal?","धातु निष्कर्षण से पहले अयस्कों से अशुद्धियाँ क्यों हटाई जाती हैं?","Impurities interfere with the extraction and reduce the yield of metal",["Impurities interfere with the extraction and reduce the yield of metal","Impurities increase the strength of the metal","Impurities make the ore lighter","Impurities help in the reduction of the ore"]),
                 ("Bauxite is an ore of:","बॉक्साइट किस धातु का अयस्क है?","aluminium",["aluminium","iron","copper","zinc"]),
                 ("Hematite is an ore of:","हेमेटाइट किस धातु का अयस्क है?","iron",["iron","aluminium","silver","lead"]),
                 ("Roasting of an ore involves heating it:","अयस्क का भर्जन (रोस्टिंग) करने में उसे गर्म किया जाता है:","strongly in the presence of air",["strongly in the presence of air","in the absence of air","with water","with an acid"]),
                 ("Galvanisation is the coating of iron with:","गैल्वनीकरण में लोहे पर किसकी परत चढ़ाई जाती है?","zinc",["zinc","copper","tin","aluminium"])][s]
    add(q,ph,a,[x for x in opts if x!=a][:3],'chemistry.metals_and_compounds.metallurgy',
        "Dhatu nishkarshan aur ayask shuddhikaran is tathya ka aadhar hai.")

    # 18. sublimation
    q,ph,a,opts=[("Which of the following does NOT undergo sublimation?","निम्नलिखित में से कौन ऊर्ध्वपातन नहीं करता?","sodium chloride",["sodium chloride","camphor","naphthalene","iodine"]),
                 ("Camphor disappears on standing in an open container because it:","खुले बर्तन में रखा कपूर धीरे-धीरे गायब हो जाता है क्योंकि वह:","sublimes",["sublimes","melts","dissolves in air","reacts with oxygen"]),
                 ("Dry ice is solid:","शुष्क बर्फ (ड्राई आइस) ठोस किसकी होती है?","carbon dioxide",["carbon dioxide","water","ammonia","sulphur dioxide"]),
                 ("Iodine on heating changes directly into:","आयोडीन गर्म करने पर सीधे किसमें बदल जाती है?","violet vapours",["violet vapours","a colourless liquid","a white solid","a green gas"]),
                 ("Naphthalene balls kept in clothes gradually become smaller due to:","कपड़ों में रखी नैफ्थलीन की गोलियाँ धीरे-धीरे छोटी होती जाती हैं, इसका कारण है:","sublimation",["sublimation","melting","evaporation","condensation"])][s]
    add(q,ph,a,[x for x in opts if x!=a][:3],'chemistry.matter.states_and_mixtures',
        "Urdhvpatan me thos seedha gas ban jata hai, drav nahi.")

    # 19. metals reactivity
    q,ph,a,opts=[("Which of the following is the most reactive metal?","निम्नलिखित में से सबसे अधिक क्रियाशील धातु कौन-सी है?","potassium",["potassium","iron","copper","gold"]),
                 ("Which metal reacts vigorously with cold water?","कौन-सी धातु ठंडे पानी से तेज़ी से क्रिया करती है?","sodium",["sodium","copper","silver","gold"]),
                 ("Copper does not react with dilute hydrochloric acid because:","तनु हाइड्रोक्लोरिक अम्ल से ताँबा क्रिया नहीं करता क्योंकि:","copper is less reactive than hydrogen",["copper is less reactive than hydrogen","copper is more reactive than hydrogen","copper is a non-metal","copper dissolves in acids only when heated"]),
                 ("Brass is an alloy of:","पीतल किसकी मिश्रधातु है?","copper and zinc",["copper and zinc","copper and tin","iron and carbon","aluminium and magnesium"]),
                 ("Rusting of iron requires:","लोहे में जंग लगने के लिए आवश्यक है:","both oxygen and moisture",["both oxygen and moisture","only oxygen","only moisture","only carbon dioxide"])][s]
    add(q,ph,a,[x for x in opts if x!=a][:3],'chemistry.metals_and_compounds.metal_properties_and_compounds',
        "Dhatuon ki kiryashilta aur mishradhatu is tathya ka aadhar hai.")

    # 20. periodic table
    q,ph,a,opts=[("Elements of group 1 of the modern periodic table are called:","आधुनिक आवर्त सारणी के समूह 1 के तत्व कहलाते हैं:","alkali metals",["alkali metals","noble gases","halogens","transition metals"]),
                 ("Noble gases are placed in which group of the modern periodic table?","उत्कृष्ट गैसें आधुनिक आवर्त सारणी के किस समूह में रखी गई हैं?","Group 18",["Group 18","Group 1","Group 2","Group 17"]),
                 ("The atomic number of an element is equal to the number of:","किसी तत्व की परमाणु संख्या किसकी संख्या के बराबर होती है?","protons",["protons","neutrons","nucleons","electrons in the outermost shell"]),
                 ("Isotopes of an element have the same number of:","किसी तत्व के समस्थानिकों में किसकी संख्या समान होती है?","protons",["protons","neutrons","nucleons","mass number"]),
                 ("Mendeleev arranged the elements in the periodic table on the basis of:","मेंडेलीफ ने आवर्त सारणी में तत्वों को किस आधार पर व्यवस्थित किया?","atomic mass",["atomic mass","atomic number","valency","density"])][s]
    add(q,ph,a,[x for x in opts if x!=a][:3],'chemistry.periodic_table.element_classification',
        "Aavart sarni aur parmanu sanrachna is tathya ka aadhar hai.")

    # 21. solutions colloids
    q,ph,a,opts=[("Milk is an example of:","दूध किसका उदाहरण है?","a colloid",["a colloid","a true solution","a suspension","a compound"]),
                 ("In a salt solution, the solute is:","नमक के विलयन में विलेय है:","salt",["salt","water","both salt and water","neither"]),
                 ("The Tyndall effect is shown by:","टिंडल प्रभाव किसके द्वारा दिखाया जाता है?","colloids",["colloids","true solutions","pure liquids","gases only"]),
                 ("A 10% (mass by mass) solution contains:","10% (द्रव्यमान-द्रव्यमान) विलयन में होता है:","10 g solute in 100 g solution",["10 g solute in 100 g solution","10 g solute in 100 g solvent","10 g solvent in 100 g solution","10 g solute in 1 litre solvent"]),
                 ("Particles of a suspension:","निलंबन (सस्पेंशन) के कण:","settle down on standing",["settle down on standing","never settle","are invisible even under a microscope","pass through filter paper"])][s]
    add(q,ph,a,[x for x in opts if x!=a][:3],'chemistry.physical_chemistry.solutions_and_concentration',
        "Vilyan, kolid aur nilamban ke gun is tathya ka aadhar hai.")

    # 22. plant tissue
    q,ph,a,opts=[("Which tissue helps aquatic plants to float?","कौन-सा ऊतक जलीय पौधों को तैरने में सहायता करता है?","aerenchyma",["aerenchyma","sclerenchyma","xylem","phloem"]),
                 ("Which plant tissue provides mechanical strength?","कौन-सा पादप ऊतक यांत्रिक मजबूती प्रदान करता है?","sclerenchyma",["sclerenchyma","parenchyma","phloem","epidermis"]),
                 ("Xylem mainly transports:","जाइलम मुख्य रूप से क्या परिवहन करता है?","water and minerals",["water and minerals","food","hormones","oxygen"]),
                 ("The opening and closing of stomata is controlled by:","रंध्रों के खुलने और बंद होने को कौन नियंत्रित करता है?","guard cells",["guard cells","companion cells","sieve tubes","tracheids"]),
                 ("Meristematic tissue is responsible for:","विभज्योतक ऊतक किसके लिए उत्तरदायी है?","growth of the plant",["growth of the plant","transport of food","storage of starch","protection from insects"])][s]
    add(q,ph,a,[x for x in opts if x!=a][:3],'bio.botany.plant_transport',
        "Paudh ke ऊतक aur unke karya is tathya ka aadhar hai.")

    # 23. phloem
    q,ph,a,opts=[("How do companion cells contribute to the function of sieve tubes?","सहचर कोशिकाएँ चालनी नलिकाओं के कार्य में कैसे योगदान देती हैं?","They provide energy for the transport of food",["They provide energy for the transport of food","They transport water","They store chlorophyll","They form the cell wall"]),
                 ("Phloem is mainly responsible for the transport of:","फ्लोएम मुख्य रूप से किसके परिवहन के लिए उत्तरदायी है?","food prepared in leaves",["food prepared in leaves","water from roots","minerals from soil","oxygen"]),
                 ("The movement of food through phloem is:","फ्लोएम के माध्यम से भोजन का परिवहन होता है:","bidirectional",["bidirectional","always upward","always downward","only during the night"]),
                 ("At maturity, sieve tubes lack:","परिपक्वता पर चालनी नलिकाओं में किसका अभाव होता है?","a nucleus",["a nucleus","a cell wall","cytoplasm","a plasma membrane"]),
                 ("Phloem fibres are mainly:","फ्लोएम तंतु मुख्य रूप से होते हैं:","dead and thick-walled",["dead and thick-walled","living and thin-walled","photosynthetic","conducting"])][s]
    add(q,ph,a,[x for x in opts if x!=a][:3],'bio.botany.phloem_translocation',
        "Phloem khady padarth ka parivahan karta hai; sahchar koshikaein urja deti hain.")

    # 24. photosynthesis
    q,ph,a,opts=[("Photosynthesis takes place in which part of the plant cell?","प्रकाश संश्लेषण पादप कोशिका के किस भाग में होता है?","chloroplast",["chloroplast","mitochondria","nucleus","ribosome"]),
                 ("Which gas is released during photosynthesis?","प्रकाश संश्लेषण के दौरान कौन-सी गैस निकलती है?","oxygen",["oxygen","carbon dioxide","nitrogen","hydrogen"]),
                 ("Chlorophyll absorbs light most strongly in which regions of the spectrum?","क्लोरोफिल स्पेक्ट्रम के किन क्षेत्रों में प्रकाश सबसे अधिक अवशोषित करता है?","red and blue",["red and blue","green and yellow","infrared only","ultraviolet only"]),
                 ("Gaseous exchange in leaves mainly occurs through:","पत्तियों में गैसीय विनिमय मुख्य रूप से किसके द्वारा होता है?","stomata",["stomata","xylem","phloem","root hairs"]),
                 ("The raw materials used in photosynthesis are:","प्रकाश संश्लेषण में प्रयुक्त कच्चे पदार्थ हैं:","carbon dioxide and water",["carbon dioxide and water","oxygen and glucose","nitrogen and water","carbon dioxide and oxygen"])][s]
    add(q,ph,a,[x for x in opts if x!=a][:3],'bio.botany.photosynthesis',
        "Prakash sanshleshan ki kirya aur uske utpad is tathya ka aadhar hai.")

    # 25. reproduction
    q,ph,a,opts=[("Where does gametogenesis occur in human males and females respectively?","मानव पुरुषों और महिलाओं में युग्मकजनन क्रमशः कहाँ होता है?","testes and ovaries",["testes and ovaries","ovaries and testes","testes and uterus","prostate and ovaries"]),
                 ("Pollination is followed by:","परागण के बाद होता है:","fertilisation",["fertilisation","germination","transpiration","photosynthesis"]),
                 ("Which of the following is NOT a method of vegetative propagation?","निम्नलिखित में से कौन वानस्पतिक प्रवर्धन की विधि नहीं है?","pollination",["pollination","cutting","layering","grafting"]),
                 ("After fertilisation, the ovule develops into a:","निषेचन के बाद बीजांड विकसित होता है:","seed",["seed","fruit","flower","leaf"]),
                 ("Sperm are transported from the testes through the:","शुक्राणु वृषण से किसके माध्यम से जाते हैं?","vas deferens",["vas deferens","ureter","fallopian tube","urethra only"])][s]
    add(q,ph,a,[x for x in opts if x!=a][:3],'bio.human_physiology.reproductive_system',
        "Manav evam paudh prajanan ki kirya is tathya ka aadhar hai.")

    # 26. digestion NOT-type
    q,ph,a,opts=[("Which of the following is NOT an organ of the human digestive system?","निम्नलिखित में से कौन मानव पाचन तंत्र का अंग नहीं है?","kidney",["kidney","liver","pancreas","stomach"]),
                 ("Which of the following is NOT an enzyme?","निम्नलिखित में से कौन एंजाइम नहीं है?","bile",["bile","pepsin","trypsin","amylase"]),
                 ("Which of the following is NOT a part of the small intestine?","निम्नलिखित में से कौन छोटी आंत का भाग नहीं है?","colon",["colon","duodenum","jejunum","ileum"]),
                 ("Which of the following is NOT a digestive juice?","निम्नलिखित में से कौन पाचक रस नहीं है?","insulin",["insulin","gastric juice","bile","pancreatic juice"]),
                 ("Which of the following is NOT a function of the liver?","निम्नलिखित में से कौन यकृत का कार्य नहीं है?","secretion of insulin",["secretion of insulin","secretion of bile","storage of glycogen","detoxification of harmful substances"])][s]
    add(q,ph,a,[x for x in opts if x!=a][:3],'bio.human_physiology.digestive_system',
        "Question me NOT wala vikalp dhoondhna hai; baaki teen sahi shreni ke hain.")

    # 27. circulation respiration
    q,ph,a,opts=[("Exchange of gases in the lungs takes place in the:","फेफड़ों में गैसों का विनिमय कहाँ होता है?","alveoli",["alveoli","bronchi","trachea","diaphragm"]),
                 ("Oxygen is mainly carried in the blood by:","रक्त में ऑक्सीजन मुख्य रूप से किसके द्वारा पहुँचाई जाती है?","haemoglobin",["haemoglobin","plasma","platelets","white blood cells"]),
                 ("Which chamber of the heart pumps oxygenated blood to the whole body?","हृदय का कौन-सा कक्ष ऑक्सीजनयुक्त रक्त पूरे शरीर में पंप करता है?","left ventricle",["left ventricle","right ventricle","left atrium","right atrium"]),
                 ("The normal resting breathing rate of an adult is about:","वयस्क की सामान्य विश्राम अवस्था में श्वसन दर लगभग होती है:","15-18 times per minute",["15-18 times per minute","5-8 times per minute","30-40 times per minute","60-70 times per minute"]),
                 ("Arteries are blood vessels that:","धमनियाँ वे रक्त वाहिकाएँ हैं जो:","carry blood away from the heart",["carry blood away from the heart","carry blood towards the heart","contain valves only","exchange gases directly"])][s]
    add(q,ph,a,[x for x in opts if x!=a][:3],'bio.human_physiology.circulatory_system',
        "Rakt parisancharan aur shwasan ki kirya is tathya ka aadhar hai.")

    # 28. endocrine
    q,ph,a,opts=[("Insulin is secreted by the:","इंसुलिन किसके द्वारा स्रावित होता है?","pancreas",["pancreas","liver","thyroid","adrenal gland"]),
                 ("Thyroxine synthesis requires which element?","थायरॉक्सिन के संश्लेषण के लिए कौन-सा तत्व आवश्यक है?","iodine",["iodine","iron","calcium","zinc"]),
                 ("Adrenaline is secreted mainly by the:","एड्रेनालिन मुख्य रूप से किसके द्वारा स्रावित होता है?","adrenal glands",["adrenal glands","thyroid gland","pancreas","pituitary gland"]),
                 ("Growth hormone is secreted by the:","वृद्धि हार्मोन किसके द्वारा स्रावित होता है?","pituitary gland",["pituitary gland","thyroid gland","adrenal gland","pancreas"]),
                 ("Diabetes mellitus is caused by a deficiency of:","डायबिटीज मेलिटस किसकी कमी से होता है?","insulin",["insulin","thyroxine","adrenaline","growth hormone"])][s]
    add(q,ph,a,[x for x in opts if x!=a][:3],'bio.human_physiology.endocrine_system',
        "Antah-sravi granthiyan aur unke hormone is tathya ka aadhar hain.")

    # 29. cell NOT-type
    q,ph,a,opts=[("Which of the following is NOT part of the fluid mosaic model of the plasma membrane?","निम्नलिखित में से कौन प्लाज्मा झिल्ली के तरल मोज़ेक मॉडल का भाग नहीं है?","nucleus",["nucleus","phospholipid bilayer","integral proteins","cholesterol"]),
                 ("Which organelle is called the powerhouse of the cell?","किस अंगक को कोशिका का ऊर्जा गृह कहा जाता है?","mitochondria",["mitochondria","ribosome","lysosome","Golgi body"]),
                 ("Which of the following is NOT found in a plant cell?","निम्नलिखित में से कौन पादप कोशिका में नहीं पाया जाता?","centriole",["centriole","cell wall","chloroplast","large vacuole"]),
                 ("The plant cell wall is mainly made of:","पादप कोशिका भित्ति मुख्य रूप से किसकी बनी होती है?","cellulose",["cellulose","chitin","protein","lipid"]),
                 ("Ribosomes are the site of:","राइबोसोम किसका स्थल हैं?","protein synthesis",["protein synthesis","photosynthesis","lipid storage","DNA replication"])][s]
    add(q,ph,a,[x for x in opts if x!=a][:3],'bio.cell_biology.cell_structure',
        "Koshika ke angak aur unke karya is tathya ka aadhar hain.")

    # 30. classification
    q,ph,a,opts=[("The cell wall of fungi is made of:","कवक की कोशिका भित्ति किसकी बनी होती है?","chitin",["chitin","cellulose","peptidoglycan","protein"]),
                 ("Organisms of kingdom Monera are:","जीव जगत मोनेरा के जीव हैं:","prokaryotic",["prokaryotic","eukaryotic","multicellular","acellular"]),
                 ("Algae are classified as:","शैवाल किस रूप में वर्गीकृत किए जाते हैं?","photosynthetic thallophytes",["photosynthetic thallophytes","non-photosynthetic fungi","vascular plants","prokaryotes"]),
                 ("Viruses are considered acellular because they:","वायरस को अकोशिकीय माना जाता है क्योंकि वे:","lack a cellular structure",["lack a cellular structure","have many cells","contain chlorophyll","reproduce by seeds"]),
                 ("Lichen is a symbiotic association of:","लाइकेन किसका सहजीवी संबंध है?","algae and fungi",["algae and fungi","algae and bacteria","fungi and roots","bacteria and roots"])][s]
    add(q,ph,a,[x for x in opts if x!=a][:3],'bio.taxonomy.classification',
        "Jiv vargikaran ke lakshan is tathya ka aadhar hain.")

    return Q

KEYS=['physics.measurement.units_and_instruments','physics.waves.sound_and_wave_motion',
'physics.optics.light_and_optics','physics.mechanics.force_and_motion','physics.mechanics.work_energy_power',
'physics.motion.kinematics','physics.electricity.current_electricity','physics.magnetism.magnetic_fields',
'physics.mechanics.gravitation','chemistry.acids_bases.acids_bases_salts','chemistry.organic_chemistry.carbon_compounds',
'chemistry.metals_and_compounds.metallurgy','chemistry.matter.states_and_mixtures',
'chemistry.metals_and_compounds.metal_properties_and_compounds','chemistry.periodic_table.element_classification',
'chemistry.physical_chemistry.solutions_and_concentration','bio.botany.plant_transport','bio.botany.phloem_translocation',
'bio.botany.photosynthesis','bio.human_physiology.reproductive_system','bio.human_physiology.digestive_system',
'bio.human_physiology.circulatory_system','bio.human_physiology.endocrine_system','bio.cell_biology.cell_structure',
'bio.taxonomy.classification']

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
        steps=[re.sub(r'^Step \d+: ','',t) for t in item['steps']]
        e='\n'.join(f"Step {k}: {t}" for k,t in enumerate(steps,1))
        out.append(dict(p_id=f"rrb_alp_gs_s{s+1}_{i:02d}",qe=item['qe'],qh=item['qh'],oe=opts,oh=opts,a=idx,e=e,topic_tag=item['tag']))
    p=f"{OUT}/set{s+1}.json"
    json.dump(out,open(p,'w'),ensure_ascii=False,indent=2); open(p,'a').write('\n')
    print(p,len(out))
