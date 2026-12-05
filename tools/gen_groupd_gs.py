import json, os

OUT='sectional_mock/rrb/group_d/general_science'

def fnum(v):
    if isinstance(v,float):
        v=round(v,6)
        if abs(v-round(v))<1e-9: return str(int(round(v)))
    return str(v)

def build_set(s):
    Q=[]
    def add(qe,qh,ans,dist,tag,fact):
        Q.append(dict(qe=qe,qh=qh,ans=ans,dist=list(dist),tag=tag,
                      steps=[f"Step 1: {fact}", f"Step 2: Atah, sahi vikalp '{ans}' hai."]))

    # 1 SI units
    q,ph,a=[("force","बल","newton"),("pressure","दाब","pascal"),("energy","ऊर्जा","joule"),("power","शक्ति","watt"),("electric current","विद्युत धारा","ampere")][s]
    add(f"What is the SI unit of {q}?", f"{ph} का SI मात्रक क्या है?", a,
        [x for x in ["newton","pascal","joule","watt","ampere","volt","ohm"] if x!=a][:3],
        'physics.measurement.units_and_instruments', f"{q} ka SI matrak {a} hota hai.")

    # 2 symbols
    el,elh,a=[("sodium","सोडियम का","Na"),("potassium","पोटैशियम का","K"),("iron","लोहे का","Fe"),("gold","सोने का","Au"),("silver","चाँदी का","Ag")][s]
    add(f"What is the chemical symbol of {el}?", f"{elh} रासायनिक प्रतीक क्या है?", a,
        [x for x in ["Na","K","Fe","Au","Ag","Cu","Zn","Pb"] if x!=a][:3],
        'chemistry.periodic_table.element_classification', f"{el} ka chemical symbol {a} hai.")

    # 3 atomic number (fixed option sets)
    el,elh,z,opts=[("hydrogen","हाइड्रोजन","1",["1","2","6","8"]),("carbon","कार्बन","6",["4","6","8","12"]),
                   ("oxygen","ऑक्सीजन","8",["6","8","16","18"]),("sodium","सोडियम","11",["10","11","12","23"]),
                   ("iron","लोहे","26",["24","26","28","56"])][s]
    add(f"What is the atomic number of {el}?", f"{elh} की परमाणु संख्या क्या है?", z,
        [x for x in opts if x!=z], 'chemistry.atomic_structure.atomic_models_and_electrons',
        f"{el} ke nucleus me {z} protons hote hain, isliye atomic number {z} hai.")

    # 4 pH
    sub,subh,phv=[("lemon juice","नींबू के रस","2"),("pure water","शुद्ध जल","7"),("soap solution","साबुन के घोल","10"),("milk","दूध","6"),("black coffee","ब्लैक कॉफी","5")][s]
    add(f"What is the approximate pH of {sub}?", f"{subh} का लगभग pH क्या है?", phv,
        [x for x in ["2","5","6","7","8","10","12"] if x!=phv][:3],
        'chemistry.acids_bases.acids_bases_salts', f"pH 7 neutral hota hai; {sub} ka pH lagbhag {phv} hai.")

    # 5 vitamins
    dis,dish,vit=[("night blindness","रतौंधी","Vitamin A"),("scurvy","स्कर्वी","Vitamin C"),("rickets","रिकेट्स","Vitamin D"),("beriberi","बेरीबेरी","Vitamin B1"),("bleeding disorders","रक्तस्राव विकार","Vitamin K")][s]
    add(f"Deficiency of which vitamin causes {dis}?", f"किस विटामिन की कमी से {dish} होता है?", vit,
        [x for x in ["Vitamin A","Vitamin B1","Vitamin C","Vitamin D","Vitamin K"] if x!=vit][:3],
        'bio.health_and_disease.noncommunicable_diseases', f"{dis} {vit} ki kami se hota hai.")

    # 6 vectors
    dis,dish,vec=[("malaria","मलेरिया","Female Anopheles mosquito"),("dengue","डेंगू","Aedes aegypti mosquito"),
                  ("kala-azar","कालाजार","Sandfly"),("sleeping sickness","स्लीपिंग सिकनेस","Tsetse fly"),
                  ("plague","प्लेग","Rat flea")][s]
    add(f"Which organism is the vector of {dis}?", f"{dish} का वाहक कौन-सा जीव है?", vec,
        [x for x in ["Female Anopheles mosquito","Aedes aegypti mosquito","Sandfly","Tsetse fly","Rat flea","Housefly"] if x!=vec][:3],
        'bio.health_and_disease.infectious_diseases', f"{dis} {vec} ke through failta hai.")

    # 7 superlatives
    q,qh,a,opts=[("Which is the largest gland in the human body?","मानव शरीर की सबसे बड़ी ग्रंथि कौन-सी है?","Liver",["Liver","Pancreas","Thyroid","Kidney"]),
                 ("Which is the smallest bone in the human body?","मानव शरीर की सबसे छोटी हड्डी कौन-सी है?","Stapes",["Stapes","Malleus","Incus","Femur"]),
                 ("Which is the largest organ in the human body?","मानव शरीर का सबसे बड़ा अंग कौन-सा है?","Skin",["Skin","Liver","Brain","Lungs"]),
                 ("Which is the longest bone in the human body?","मानव शरीर की सबसे लंबी हड्डी कौन-सी है?","Femur",["Femur","Tibia","Humerus","Fibula"]),
                 ("Which is the largest artery in the human body?","मानव शरीर की सबसे बड़ी धमनी कौन-सी है?","Aorta",["Aorta","Pulmonary artery","Carotid artery","Femoral artery"])][s]
    add(q,qh,a,[x for x in opts if x!=a],'bio.biology.biology_basics',f"Standard anatomy ke anusaar {a} hi sahi uttar hai.")

    # 8 counts
    q,qh,n,opts=[("How many chambers are there in the human heart?","मानव हृदय में कितने कक्ष होते हैं?","4",["2","3","4","5"]),
                 ("How many chromosomes are there in a human body cell?","मानव शरीर कोशिका में कितने गुणसूत्र होते हैं?","46",["23","44","46","48"]),
                 ("How many bones are there in an adult human body?","वयस्क मानव शरीर में कितनी हड्डियाँ होती हैं?","206",["186","196","206","216"]),
                 ("How many teeth are there in an adult human?","वयस्क मनुष्य में कितने दाँत होते हैं?","32",["28","30","32","36"]),
                 ("How many cranial nerves are there in the human body?","मानव शरीर में कितनी कपाल तंत्रिकाएँ होती हैं?","12",["10","12","14","16"])][s]
    add(q,qh,n,[x for x in opts if x!=n],'bio.biology.biology_basics',f"Standard human anatomy ke anusaar sankhya {n} hai.")

    # 9 gases
    q,qh,a=[("Which gas is released during photosynthesis?","प्रकाश संश्लेषण में कौन-सी गैस निकलती है?","Oxygen"),
            ("Which gas is absorbed during photosynthesis?","प्रकाश संश्लेषण में कौन-सी गैस ली जाती है?","Carbon dioxide"),
            ("Which gas is released during anaerobic fermentation by yeast?","यीस्ट द्वारा अवायवीय किण्वन में कौन-सी गैस निकलती है?","Carbon dioxide"),
            ("Which gas is used by plants during respiration?","पौधे श्वसन में कौन-सी गैस लेते हैं?","Oxygen"),
            ("Which gas is filled in electric bulbs?","विद्युत बल्ब में कौन-सी गैस भरी जाती है?","Argon")][s]
    add(q,qh,a,[x for x in ["Oxygen","Carbon dioxide","Argon","Nitrogen","Hydrogen"] if x!=a][:3],
        'bio.botany.photosynthesis' if s<2 else 'physics.miscellaneous.general_physics', f"Is process me gas ka role {a} hai.")

    # 10 alloys
    alloy,alloyh,a=[("brass","पीतल","Copper and zinc"),("bronze","कांसा","Copper and tin"),("steel","इस्पात","Iron and carbon"),
                    ("solder","सोल्डर","Tin and lead"),("stainless steel","स्टेनलेस स्टील","Iron, chromium and nickel")][s]
    add(f"Which metals are present in {alloy}?", f"{alloyh} में कौन-सी धातुएँ होती हैं?", a,
        [x for x in ["Copper and zinc","Copper and tin","Iron and carbon","Tin and lead","Iron, chromium and nickel","Copper and nickel"] if x!=a][:3],
        'chemistry.metals_and_compounds.transition_metals_and_alloys', f"{alloy} ka composition {a} hai.")

    # 11 formulas
    comp,comph,a=[("common salt","साधारण नमक","NaCl"),("baking soda","बेकिंग सोडा","NaHCO3"),("washing soda","धोने का सोडा","Na2CO3"),
                  ("quicklime","चूना","CaO"),("plaster of Paris","प्लास्टर ऑफ पेरिस","CaSO4.1/2H2O")][s]
    add(f"What is the chemical formula of {comp}?", f"{comph} का रासायनिक सूत्र क्या है?", a,
        [x for x in ["NaCl","NaHCO3","Na2CO3","CaO","CaSO4.1/2H2O","NaOH","CaCO3"] if x!=a][:3],
        'chemistry.metals_and_compounds.alkali_metal_compounds', f"{comp} ka formula {a} hai.")

    # 12 metals
    q,qh,a=[("Which metal is the best conductor of electricity?","कौन-सी धातु विद्युत की सर्वोत्तम चालक है?","Silver"),
            ("Which metal is the most reactive?","कौन-सी धातु सबसे अधिक क्रियाशील है?","Potassium"),
            ("Which metal is the least reactive?","कौन-सी धातु सबसे कम क्रियाशील है?","Gold"),
            ("Which metal is liquid at room temperature?","कौन-सी धातु कमरे के तापमान पर तरल है?","Mercury"),
            ("Which metal is used for galvanisation of iron?","लोहे पर जस्ता चढ़ाने (galvanisation) में कौन-सी धातु प्रयोग होती है?","Zinc")][s]
    add(q,qh,a,[x for x in ["Silver","Potassium","Gold","Mercury","Zinc","Copper","Sodium"] if x!=a][:3],
        'chemistry.metals_and_compounds.metal_properties_and_compounds', f"Metal ki property/reactivity ke hisaab se answer {a} hai.")

    # 13 optics
    q,qh,a=[("Which mirror is used as the rear-view mirror of a vehicle?","वाहन के पीछे देखने वाले दर्पण के रूप में कौन-सा दर्पण प्रयोग होता है?","Convex mirror"),
            ("Which lens is used as a magnifying glass?","आवर्धक लेंस के रूप में कौन-सा लेंस प्रयोग होता है?","Convex lens"),
            ("Which lens is used to correct myopia?","निकट दृष्टि दोष के सुधार में कौन-सा लेंस प्रयोग होता है?","Concave lens"),
            ("Which mirror is used as the reflector of a headlight?","हेडलाइट के परावर्तक के रूप में कौन-सा दर्पण प्रयोग होता है?","Concave mirror"),
            ("Which mirrors are used in a periscope?","पेरिस्कोप में कौन-से दर्पण प्रयोग होते हैं?","Plane mirrors")][s]
    add(q,qh,a,[x for x in ["Convex mirror","Convex lens","Concave lens","Concave mirror","Plane mirrors"] if x!=a][:3],
        'physics.optics.light_and_optics', f"Prakashik upkaran ke liye {a} upyukt hota hai.")

    # 14 laws
    stmt,a=[("V = IR","Ohm's law"),("F = ma","Newton's second law of motion"),("H = I2Rt","Joule's law of heating"),
            ("a changing magnetic field induces an emf","Faraday's law of induction"),
            ("every action has an equal and opposite reaction","Newton's third law of motion")][s]
    add(f"Which law is represented by: {stmt}?", f"निम्नलिखित किस नियम को दर्शाता है: {stmt}?", a,
        [x for x in ["Ohm's law","Newton's second law of motion","Joule's law of heating","Faraday's law of induction","Newton's third law of motion"] if x!=a][:3],
        'physics.electricity.current_electricity' if s<3 else 'physics.mechanics.force_and_motion', f"Relation {stmt} {a} ko darshata hai.")

    # 15 lens power
    f=[50,25,20,100,40][s]; P=100/f
    add(f"Find the power of a convex lens of focal length {f} cm.", f"{f} सेमी फोकस दूरी वाले उत्तल लेंस की क्षमता ज्ञात कीजिए।",
        f"{fnum(P)} D",[f"{fnum(P*2)} D",f"{fnum(P/2)} D",f"{fnum(P*3)} D"],'physics.optics.light_and_optics',
        f"P = 100/f(cm), isliye P = 100/{f} = {fnum(P)} D.")

    # 16 power
    I,R=[(2,10),(3,5),(0.5,100),(4,2),(1,20)][s]; Pw=I*I*R
    add(f"A resistor of {R} ohm carries a current of {fnum(I)} A. Find the power consumed.",
        f"{R} ओम के प्रतिरोध में {fnum(I)} A धारा बह रही है। व्यय शक्ति ज्ञात कीजिए।",
        f"{fnum(Pw)} W",[f"{fnum(Pw+I)} W",f"{fnum(Pw*2)} W",f"{fnum(Pw+5)} W"],'physics.electricity.current_electricity',
        f"P = I^2 x R = {fnum(I)}^2 x {R} = {fnum(Pw)} W.")

    # 17 time period
    fr=[50,100,25,20,250][s]; T=1/fr
    add(f"A sound wave has a frequency of {fr} Hz. What is its time period?", f"एक ध्वनि तरंग की आवृत्ति {fr} Hz है। उसका आवर्तकाल क्या है?",
        f"{fnum(T)} s",[f"{fnum(T*2)} s",f"{fnum(T/2)} s",f"{fnum(T*3)} s"],'physics.waves.sound_and_wave_motion',
        f"T = 1/f = 1/{fr} = {fnum(T)} s.")

    # 18 graph
    q,qh,a=[("What does the slope of a distance-time graph represent?","दूरी-समय ग्राफ का ढाल क्या दर्शाता है?","Speed"),
            ("What does the slope of a velocity-time graph represent?","वेग-समय ग्राफ का ढाल क्या दर्शाता है?","Acceleration"),
            ("What does the area under a velocity-time graph represent?","वेग-समय ग्राफ के नीचे का क्षेत्रफल क्या दर्शाता है?","Distance"),
            ("What does the slope of a speed-time graph represent?","चाल-समय ग्राफ का ढाल क्या दर्शाता है?","Acceleration"),
            ("What does the slope of a displacement-time graph represent?","विस्थापन-समय ग्राफ का ढाल क्या दर्शाता है?","Velocity")][s]
    add(q,qh,a,[x for x in ["Speed","Acceleration","Distance","Velocity","Force"] if x!=a][:3],
        'physics.motion.kinematics', f"Graph ke axes ke hisaab se {a} milta hai.")

    # 19 energy
    q,qh,a,opts=[("A moving body possesses which energy?","गतिमान वस्तु में कौन-सी ऊर्जा होती है?","Kinetic energy",["Kinetic energy","Potential energy","Chemical energy","Sound energy"]),
                 ("Energy stored in a stretched rubber band is:","खींचे हुए रबर बैंड में संचित ऊर्जा कौन-सी है?","Potential energy",["Potential energy","Kinetic energy","Heat energy","Light energy"]),
                 ("Which of the following is the SI unit of work?","कार्य का SI मात्रक कौन-सा है?","Joule",["Joule","Newton","Watt","Pascal"]),
                 ("Mechanical energy is the sum of:","यांत्रिक ऊर्जा किन दो ऊर्जाओं का योग है?","Kinetic and potential energy",["Kinetic and potential energy","Only kinetic energy","Only potential energy","Heat and light energy"]),
                 ("A raised object possesses which energy?","ऊँचाई पर रखी वस्तु में कौन-सी ऊर्जा होती है?","Potential energy",["Potential energy","Kinetic energy","Chemical energy","Electrical energy"])][s]
    add(q,qh,a,[x for x in opts if x!=a],'physics.mechanics.work_energy_power',f"Definition ke anusaar answer {a} hai.")

    # 20 gravitation
    q,qh,a,opts=[("What is the approximate value of g on the Earth's surface?","पृथ्वी की सतह पर g का लगभग मान क्या है?","9.8 m/s2",["9.8 m/s2","8.9 m/s2","10.8 m/s2","6.4 m/s2"]),
                 ("The weight of an object on the Moon is about what fraction of its weight on Earth?","चंद्रमा पर वस्तु का भार पृथ्वी के भार का लगभग कितना होता है?","One-sixth",["One-sixth","One-half","One-third","One-fourth"]),
                 ("What is the escape velocity from the Earth?","पृथ्वी से पलायन वेग कितना है?","11.2 km/s",["11.2 km/s","9.8 km/s","7.9 km/s","15.2 km/s"]),
                 ("What is the SI unit of the universal gravitational constant G?","गुरुत्वाकर्षण नियतांक G का SI मात्रक क्या है?","N m2/kg2",["N m2/kg2","N kg2/m2","m/s2","N/m"]),
                 ("According to Newton's law of gravitation, force is proportional to:","न्यूटन के गुरुत्वाकर्षण नियम में बल किसके समानुपाती है?","1/r2",["1/r2","r2","1/r","r"])][s]
    add(q,qh,a,[x for x in opts if x!=a],'physics.mechanics.gravitation',f"Standard gravitation fact: {a}.")

    # 21 cell division
    q,qh,a=[("Which cell division produces gametes?","कौन-सा कोशिका विभाजन युग्मक बनाता है?","Meiosis"),
            ("Which cell division is responsible for growth of body cells?","शरीर की कोशिकाओं की वृद्धि के लिए कौन-सा विभाजन जिम्मेदार है?","Mitosis"),
            ("Amoeba reproduces by which method?","अमीबा किस विधि से प्रजनन करता है?","Binary fission"),
            ("Yeast reproduces by which method?","यीस्ट किस विधि से प्रजनन करता है?","Budding"),
            ("Which cell division is responsible for repair of tissues?","ऊतकों की मरम्मत के लिए कौन-सा विभाजन जिम्मेदार है?","Mitosis")][s]
    add(q,qh,a,[x for x in ["Meiosis","Mitosis","Binary fission","Budding","Fragmentation"] if x!=a][:3],
        'bio.cell_biology.cell_division', f"Division type ke hisaab se sahi answer {a} hai.")

    # 22 tissues
    q,qh,a,opts=[("Which tissue transports water in plants?","पौधों में जल का परिवहन कौन-सा ऊतक करता है?","Xylem",["Xylem","Phloem","Parenchyma","Sclerenchyma"]),
                 ("Which tissue transports food in plants?","पौधों में भोजन का परिवहन कौन-सा ऊतक करता है?","Phloem",["Phloem","Xylem","Collenchyma","Parenchyma"]),
                 ("Which tissue performs photosynthesis?","कौन-सा ऊतक प्रकाश संश्लेषण करता है?","Parenchyma",["Parenchyma","Xylem","Phloem","Sclerenchyma"]),
                 ("Which tissue protects the body surface?","शरीर की सतह की रक्षा कौन-सा ऊतक करता है?","Epithelial tissue",["Epithelial tissue","Connective tissue","Muscle tissue","Nervous tissue"]),
                 ("Which muscle is involuntary and found in the heart?","कौन-सी मांसपेशी अनैच्छिक है और हृदय में पाई जाती है?","Cardiac muscle",["Cardiac muscle","Skeletal muscle","Smooth muscle","Voluntary muscle"])][s]
    add(q,qh,a,[x for x in opts if x!=a],'bio.botany.plant_transport',f"Tissue ka function: {a}.")

    # 23 blood (per-variant options)
    q,qh,a,opts=[("Which blood group is called the universal donor?","किस रक्त समूह को सर्वदाता कहा जाता है?","O negative",["O negative","AB positive","A positive","O positive"]),
                 ("Which blood group is called the universal recipient?","किस रक्त समूह को सर्वग्राही कहा जाता है?","AB positive",["AB positive","O negative","B negative","A positive"]),
                 ("Which component of blood carries oxygen?","रक्त का कौन-सा घटक ऑक्सीजन ले जाता है?","Haemoglobin",["Haemoglobin","Platelets","White blood cells","Plasma"]),
                 ("Which blood cells help in clotting?","कौन-सी रक्त कोशिकाएँ थक्का जमाने में मदद करती हैं?","Platelets",["Platelets","Red blood cells","White blood cells","Plasma"]),
                 ("Which blood cells provide immunity?","कौन-सी रक्त कोशिकाएँ प्रतिरक्षा प्रदान करती हैं?","White blood cells",["White blood cells","Red blood cells","Platelets","Plasma"])][s]
    add(q,qh,a,[x for x in opts if x!=a],'bio.human_physiology.circulatory_system',f"Blood ke component/group ki property: {a}.")

    # 24 respiration
    q,qh,a=[("Where does exchange of gases take place in the lungs?","फेफड़ों में गैसों का विनिमय कहाँ होता है?","Alveoli"),
            ("Asthma mainly affects which part of the respiratory system?","अस्थमा श्वसन तंत्र के किस भाग को मुख्य रूप से प्रभावित करता है?","Bronchi and bronchioles"),
            ("Which muscle helps in breathing?","श्वसन में कौन-सी मांसपेशी मदद करती है?","Diaphragm"),
            ("Which tube is called the windpipe?","किस नली को श्वासनली कहा जाता है?","Trachea"),
            ("Which organ is called the voice box?","किस अंग को वाक्-यंत्र कहा जाता है?","Larynx")][s]
    add(q,qh,a,[x for x in ["Alveoli","Bronchi and bronchioles","Diaphragm","Trachea","Larynx"] if x!=a][:3],
        'bio.human_physiology.respiratory_system', f"Respiratory system me {a} ka yahi kaam hai.")

    # 25 digestion (organs only)
    q,qh,a=[("Which organ secretes bile?","कौन-सा अंग पित्त स्रावित करता है?","Liver"),
            ("Which organ secretes insulin?","कौन-सा अंग इंसुलिन स्रावित करता है?","Pancreas"),
            ("Which organ stores bile?","कौन-सा अंग पित्त का संग्रह करता है?","Gall bladder"),
            ("Pepsin is secreted in which part of the digestive system?","पेप्सिन पाचन तंत्र के किस भाग में स्रावित होता है?","Stomach"),
            ("Which organ absorbs most of the nutrients from digested food?","पचे हुए भोजन से अधिकांश पोषक तत्व कौन-सा अंग अवशोषित करता है?","Small intestine")][s]
    add(q,qh,a,[x for x in ["Liver","Pancreas","Gall bladder","Stomach","Small intestine"] if x!=a][:3],
        'bio.human_physiology.digestive_system', f"Digestive system me {a} ka yahi kaam hai.")

    # 26 plant reproduction
    q,qh,a,opts=[("Transfer of pollen from anther to stigma is called:","परागकोष से वर्तिकाग्र तक पराग के स्थानांतरण को क्या कहते हैं?","Pollination",["Pollination","Fertilisation","Germination","Dispersal"]),
                 ("Fusion of male and female gametes is called:","नर और मादा युग्मकों के संलयन को क्या कहते हैं?","Fertilisation",["Fertilisation","Pollination","Germination","Transpiration"]),
                 ("Which part of a flower produces pollen?","फूल का कौन-सा भाग पराग उत्पन्न करता है?","Stamen",["Stamen","Pistil","Ovary","Sepal"]),
                 ("The ovary of a flower develops into:","फूल का अंडाशय किसमें विकसित होता है?","Fruit",["Fruit","Seed","Flower","Leaf"]),
                 ("Which agent disperses seeds of dandelion?","डंडेलियन के बीज किस कारक से फैलते हैं?","Wind",["Wind","Water","Animals","Gravity"])][s]
    add(q,qh,a,[x for x in opts if x!=a],'bio.botany.plant_reproduction',f"Plant reproduction ka concept: {a}.")

    # 27 agriculture
    q,qh,a,opts=[("Growing wheat and mustard together on the same field is called:","एक ही खेत में गेहूँ और सरसों साथ उगाना क्या कहलाता है?","Mixed cropping",["Mixed cropping","Crop rotation","Intercropping","Monocropping"]),
                 ("Rice is which type of crop?","चावल किस प्रकार की फसल है?","Kharif crop",["Kharif crop","Rabi crop","Zaid crop","Perennial crop"]),
                 ("Wheat is which type of crop?","गेहूँ किस प्रकार की फसल है?","Rabi crop",["Rabi crop","Kharif crop","Zaid crop","Cash crop"]),
                 ("Growing a legume crop to restore soil nitrogen is called:","मिट्टी में नाइट्रोजन लौटाने के लिए दलहन उगाना क्या कहलाता है?","Crop rotation",["Crop rotation","Mixed cropping","Monocropping","Intercropping"]),
                 ("Crossing two genetically different plants is called:","दो भिन्न पौधों को संकरित करना क्या कहलाता है?","Hybridisation",["Hybridisation","Mutation","Selection","Grafting"])][s]
    add(q,qh,a,[x for x in opts if x!=a],'bio.botany.crop_improvement',f"Krishi practice: {a}.")

    # 28 acids
    q,qh,a,opts=[("Which acid does not give hydrogen gas with metals due to its oxidising nature?","कौन-सा अम्ल अपनी ऑक्सीकारक प्रकृति के कारण धातुओं से हाइड्रोजन गैस नहीं देता?","Nitric acid",["Nitric acid","Hydrochloric acid","Sulphuric acid","Acetic acid"]),
                 ("Zn + CuSO4 -> ZnSO4 + Cu is an example of:","Zn + CuSO4 -> ZnSO4 + Cu किसका उदाहरण है?","Displacement reaction",["Displacement reaction","Combination reaction","Decomposition reaction","Neutralisation reaction"]),
                 ("Reaction between an acid and a base is called:","अम्ल और क्षार की अभिक्रिया को क्या कहते हैं?","Neutralisation",["Neutralisation","Oxidation","Reduction","Displacement"]),
                 ("Dilute hydrochloric acid reacts with zinc to produce:","तनु हाइड्रोक्लोरिक अम्ल जिंक से क्रिया करके क्या देता है?","Hydrogen gas",["Hydrogen gas","Oxygen gas","Carbon dioxide gas","Chlorine gas"]),
                 ("Acids turn blue litmus paper into:","अम्ल नीले लिटमस पेपर को किस रंग में बदलते हैं?","Red",["Red","Blue","Green","Colourless"])][s]
    add(q,qh,a,[x for x in opts if x!=a],'chemistry.acids_bases.acids_bases_salts',f"Acid-base behaviour: {a}.")

    # 29 sublimation
    q,qh,a,opts=[("Which of the following substances undergoes sublimation?","निम्नलिखित में से कौन-सा पदार्थ ऊर्ध्वपातन दर्शाता है?","Camphor",["Camphor","Sugar","Sand","Glass"]),
                 ("Which solid changes directly into vapour on heating?","कौन-सा ठोस गर्म करने पर सीधे वाष्प में बदलता है?","Naphthalene",["Naphthalene","Copper","Sodium chloride","Iron"]),
                 ("Which of the following is a sublimating substance?","निम्नलिखित में से कौन-सा ऊर्ध्वपातन पदार्थ है?","Iodine",["Iodine","Graphite","Aluminium","Chalk"]),
                 ("Dry ice is the solid form of:","शुष्क बर्फ किसकी ठोस अवस्था है?","Carbon dioxide",["Carbon dioxide","Oxygen","Nitrogen","Sulphur dioxide"]),
                 ("Which of the following sublimes on heating?","गर्म करने पर निम्नलिखित में से कौन ऊर्ध्वपातित होता है?","Ammonium chloride",["Ammonium chloride","Sodium chloride","Calcium carbonate","Copper sulphate"])][s]
    add(q,qh,a,[x for x in opts if x!=a],'chemistry.matter.states_and_mixtures',f"Sublimation me solid seedha gas banta hai: {a}.")

    # 30 concentration
    q,qh,a=[("Which of the following is NOT a measure of concentration of a solution?","निम्नलिखित में से कौन-सा विलयन की सांद्रता का माप नहीं है?","Density"),
            ("Which term expresses moles of solute per litre of solution?","प्रति लीटर विलयन में मोल्स को कौन-सा पद व्यक्त करता है?","Molarity"),
            ("Which term expresses moles of solute per kilogram of solvent?","प्रति किलोग्राम विलायक में मोल्स को कौन-सा पद व्यक्त करता है?","Molality"),
            ("Mass of solute per 100 g of solution is called:","100 ग्राम विलयन में विलेय का द्रव्यमान क्या कहलाता है?","Mass percentage"),
            ("Parts of solute per million parts of solution is called:","विलयन के दस लाख भागों में विलेय के भाग को क्या कहते हैं?","Parts per million")][s]
    add(q,qh,a,[x for x in ["Density","Molarity","Molality","Mass percentage","Parts per million"] if x!=a][:3],
        'chemistry.physical_chemistry.solutions_and_concentration', f"Concentration term: {a}.")

    return Q

os.makedirs(OUT,exist_ok=True)
for s in range(5):
    Q=build_set(s)
    assert len(Q)==30,(s,len(Q))
    out=[]
    for i,(item,idx) in enumerate(zip(Q,[(i+s)%4 for i in range(30)]),1):
        dist=[]
        for x in item['dist']:
            if x!=item['ans'] and x not in dist: dist.append(x)
        assert len(dist)>=3,(s,i,dist)
        opts=[]; it=iter(dist)
        for j in range(4): opts.append(item['ans'] if j==idx else next(it))
        assert len(set(opts))==4,(s,i,opts)
        e='\n'.join(item['steps'])
        out.append(dict(p_id=f"rrb_groupd_gs_s{s+1}_{i:02d}",qe=item['qe'],qh=item['qh'],oe=opts,oh=opts,a=idx,e=e,topic_tag=item['tag']))
    p=f"{OUT}/set{s+1}.json"
    json.dump(out,open(p,'w'),ensure_ascii=False,indent=2); open(p,'a').write('\n')
    print(p,len(out))
