import json, os

OUT='sectional_mock/rrb/group_d/general_science'

def build_set(s):
    Q=[]
    def add(qe,qh,ans,dist,tag,fact):
        Q.append(dict(qe=qe,qh=qh,ans=ans,dist=list(dist),tag=tag,
                      steps=[f"Step 1: {fact}",
                             f"Step 2: Atah, sahi vikalp '{ans}' hai."]))

    # 1. SI unit (direct)
    q,ph,a=[("force","बल","newton"),("pressure","दाब","pascal"),("energy","ऊर्जा","joule"),
            ("power","शक्ति","watt"),("electric current","विद्युत धारा","ampere")][s]
    add(f"The SI unit of {q} is:", f"{ph} का SI मात्रक है:", a,
        [x for x in ["newton","pascal","joule","watt","ampere","volt"] if x!=a][:3],
        'physics.measurement.units_and_instruments', f"{q} ka SI matrak {a} hai.")

    # 2. chemical symbol
    el,elh,a=[("sodium","सोडियम","Na"),("potassium","पोटैशियम","K"),("iron","लोहा","Fe"),
              ("gold","सोना","Au"),("silver","चाँदी","Ag")][s]
    add(f"The chemical symbol of {el} is:", f"{elh} का रासायनिक प्रतीक है:", a,
        [x for x in ["Na","K","Fe","Au","Ag","Cu","Pb"] if x!=a][:3],
        'chemistry.periodic_table.element_classification', f"{el} ka symbol {a} hai.")

    # 3. atomic number
    el,elh,z,opts=[("hydrogen","हाइड्रोजन","1",["1","2","6","8"]),("carbon","कार्बन","6",["4","6","8","12"]),
                   ("oxygen","ऑक्सीजन","8",["6","8","16","18"]),("sodium","सोडियम","11",["10","11","12","23"]),
                   ("iron","लोहे","26",["24","26","28","56"])][s]
    add(f"The atomic number of {el} is:", f"{elh} की परमाणु संख्या है:", z,
        [x for x in opts if x!=z],'chemistry.atomic_structure.atomic_models_and_electrons',
        f"{el} ke nucleus me {z} protons hote hain.")

    # 4. pH (application)
    q,qh,a,opts=[("A solution turns blue litmus paper red. Its pH is most likely to be:",
                  "एक विलयन नीले लिटमस पेपर को लाल कर देता है। उसका pH सबसे संभवतः कितना है?","3",["3","7","9","12"]),
                 ("A solution turns red litmus paper blue. Its pH is most likely to be:",
                  "एक विलयन लाल लिटमस पेपर को नीला कर देता है। उसका pH सबसे संभवतः कितना है?","10",["10","7","4","2"]),
                 ("Which of the following is the most acidic?",
                  "निम्नलिखित में से कौन-सा सबसे अधिक अम्लीय है?","Lemon juice (pH 2)",
                  ["Lemon juice (pH 2)","Milk (pH 6)","Pure water (pH 7)","Soap solution (pH 10)"]),
                 ("A solution has pH 7. It is:", "किसी विलयन का pH 7 है। वह है:",
                  "Neutral",["Acidic","Basic","Neutral","Amphoteric"]),
                 ("A solution of pH 12 is:", "pH 12 वाला विलयन है:",
                  "Strongly basic",["Strongly acidic","Weakly acidic","Strongly basic","Neutral"])][s]
    add(q,qh,a,[x for x in opts if x!=a],'chemistry.acids_bases.acids_bases_salts',
        f"pH 7 neutral, 7 se kam acidic aur 7 se zyada basic hota hai; is case me {a}.")

    # 5. vitamin deficiency (application)
    q,qh,a,opts=[("A person suffering from bleeding gums and delayed wound healing is most likely deficient in:",
                  "मसूड़ों से खून आने और घाव देर से भरने वाले व्यक्ति में सबसे संभवतः किसकी कमी है?","Vitamin C",
                  ["Vitamin A","Vitamin C","Vitamin D","Vitamin K"]),
                 ("A child with soft and deformed bones is most likely deficient in:",
                  "मुलायम और विकृत हड्डियों वाले बच्चे में सबसे संभवतः किसकी कमी है?","Vitamin D",
                  ["Vitamin A","Vitamin B1","Vitamin C","Vitamin D"]),
                 ("A person who cannot see properly in dim light is deficient in:",
                  "जो व्यक्ति मंद प्रकाश में ठीक से नहीं देख सकता, उसमें किसकी कमी है?","Vitamin A",
                  ["Vitamin A","Vitamin B12","Vitamin C","Vitamin D"]),
                 ("A patient is advised to include more citrus fruits in his diet. This is to prevent the deficiency of:",
                  "एक रोगी को अपने आहार में अधिक खट्टे फल शामिल करने की सलाह दी जाती है। यह किसकी कमी रोकने के लिए है?","Vitamin C",
                  ["Vitamin A","Vitamin C","Vitamin D","Vitamin K"]),
                 ("Which vitamin is essential for normal blood clotting?",
                  "सामान्य रक्त थक्के के लिए कौन-सा विटामिन आवश्यक है?","Vitamin K",
                  ["Vitamin A","Vitamin B1","Vitamin C","Vitamin K"])][s]
    add(q,qh,a,[x for x in opts if x!=a],'bio.health_and_disease.noncommunicable_diseases',
        f"Is avastha me {a} ki kami ka sambandh hai.")

    # 6. disease vector
    dis,dish,vec=[("Malaria","मलेरिया","Female Anopheles mosquito"),("Dengue","डेंगू","Aedes aegypti mosquito"),
                  ("Kala-azar","कालाजार","Sandfly"),("Sleeping sickness","स्लीपिंग सिकनेस","Tsetse fly"),
                  ("Plague","प्लेग","Rat flea")][s]
    add(f"{dis} is transmitted by:", f"{dish} किसके द्वारा फैलता है?", vec,
        [x for x in ["Female Anopheles mosquito","Aedes aegypti mosquito","Sandfly","Tsetse fly","Rat flea","Housefly"] if x!=vec][:3],
        'bio.health_and_disease.infectious_diseases', f"{dis} {vec} ke through failta hai.")

    # 7. human body superlatives
    q,qh,a,opts=[("The largest gland in the human body is:","मानव शरीर की सबसे बड़ी ग्रंथि है:","Liver",["Liver","Pancreas","Thyroid","Kidney"]),
                 ("The smallest bone in the human body is:","मानव शरीर की सबसे छोटी हड्डी है:","Stapes",["Stapes","Malleus","Incus","Femur"]),
                 ("The largest organ in the human body is:","मानव शरीर का सबसे बड़ा अंग है:","Skin",["Skin","Liver","Brain","Lungs"]),
                 ("The longest bone in the human body is:","मानव शरीर की सबसे लंबी हड्डी है:","Femur",["Femur","Tibia","Humerus","Fibula"]),
                 ("The largest artery in the human body is:","मानव शरीर की सबसे बड़ी धमनी है:","Aorta",["Aorta","Pulmonary artery","Carotid artery","Femoral artery"])][s]
    add(q,qh,a,[x for x in opts if x!=a],'bio.biology.biology_basics',
        f"Standard anatomy ke anusaar {a} hi sahi uttar hai.")

    # 8. counts
    q,qh,n,opts=[("The number of chambers in the human heart is:","मानव हृदय में कक्षों की संख्या है:","4",["2","3","4","5"]),
                 ("The number of chromosomes in a human body cell is:","मानव शरीर कोशिका में गुणसूत्रों की संख्या है:","46",["23","44","46","48"]),
                 ("The number of bones in an adult human body is:","वयस्क मानव शरीर में हड्डियों की संख्या है:","206",["186","196","206","216"]),
                 ("The number of teeth in an adult human is:","वयस्क मनुष्य में दाँतों की संख्या है:","32",["28","30","32","36"]),
                 ("The number of cranial nerves in the human body is:","मानव शरीर में कपाल तंत्रिकाओं की संख्या है:","12",["10","12","14","16"])][s]
    add(q,qh,n,[x for x in opts if x!=n],'bio.biology.biology_basics',
        f"Standard human anatomy ke anusaar ye sankhya {n} hai.")

    # 9. statement based (photosynthesis / respiration)
    st,qh_st,a=[("1. Photosynthesis takes place in the presence of sunlight. 2. Oxygen is released during photosynthesis.",
                  "1. प्रकाश संश्लेषण सूर्य के प्रकाश की उपस्थिति में होता है। 2. प्रकाश संश्लेषण में ऑक्सीजन निकलती है।","Both 1 and 2"),
                ("1. Chlorophyll is necessary for photosynthesis. 2. Carbon dioxide is released during photosynthesis.",
                  "1. प्रकाश संश्लेषण के लिए क्लोरोफिल आवश्यक है। 2. प्रकाश संश्लेषण में कार्बन डाइऑक्साइड निकलती है।","1 only"),
                ("1. Respiration in plants occurs only at night. 2. Oxygen is used during respiration.",
                  "1. पौधों में श्वसन केवल रात में होता है। 2. श्वसन में ऑक्सीजन का उपयोग होता है।","2 only"),
                ("1. Stomata help in gaseous exchange in plants. 2. Photosynthesis produces glucose.",
                  "1. रंध्र पौधों में गैसों के आदान-प्रदान में सहायक हैं। 2. प्रकाश संश्लेषण में ग्लूकोज बनता है।","Both 1 and 2"),
                ("1. Photosynthesis occurs in the mitochondria. 2. Respiration releases energy.",
                  "1. प्रकाश संश्लेषण माइटोकॉन्ड्रिया में होता है। 2. श्वसन में ऊर्जा निकलती है।","2 only")][s]
    add(f"Consider the following statements: {st} Which of the statements is/are correct?",
        f"निम्नलिखित कथनों पर विचार कीजिए: {qh_st} कौन-सा/से कथन सही है/हैं?",
        a,["1 only","2 only","Both 1 and 2","Neither 1 nor 2"],
        'bio.botany.photosynthesis', f"Kathon ka aakalan karne par sahi vikalp '{a}' nikalta hai.")

    # 10. alloy composition
    q,qh,a,opts=[("Which of the following is the correct composition of brass?","निम्नलिखित में से पीतल की सही संरचना कौन-सी है?",
                  "Copper and zinc",["Copper and zinc","Copper and tin","Iron and carbon","Tin and lead"]),
                 ("Which of the following is the correct composition of bronze?","निम्नलिखित में से कांसे की सही संरचना कौन-सी है?",
                  "Copper and tin",["Copper and zinc","Copper and tin","Iron and carbon","Tin and lead"]),
                 ("Which of the following is the correct composition of steel?","निम्नलिखित में से इस्पात की सही संरचना कौन-सी है?",
                  "Iron and carbon",["Iron and zinc","Copper and carbon","Iron and carbon","Iron and chromium"]),
                 ("Which of the following is the correct composition of solder?","निम्नलिखित में से सोल्डर की सही संरचना कौन-सी है?",
                  "Tin and lead",["Tin and zinc","Lead and copper","Copper and zinc","Tin and lead"]),
                 ("Which of the following is the correct composition of stainless steel?","निम्नलिखित में से स्टेनलेस स्टील की सही संरचना कौन-सी है?",
                  "Iron, chromium and nickel",["Iron, zinc and nickel","Copper, chromium and nickel","Iron, chromium and carbon","Iron, chromium and nickel"])][s]
    add(q,qh,a,[x for x in opts if x!=a],'chemistry.metals_and_compounds.transition_metals_and_alloys',
        f"{a} is alloy ka sahi composition hai.")

    # 11. chemical formula
    comp,comph,a=[("washing soda","धोने का सोडा","Na2CO3"),("baking soda","बेकिंग सोडा","NaHCO3"),
                  ("common salt","साधारण नमक","NaCl"),("quicklime","चूना","CaO"),
                  ("plaster of Paris","प्लास्टर ऑफ पेरिस","CaSO4.1/2H2O")][s]
    add(f"The chemical formula of {comp} is:", f"{comph} का रासायनिक सूत्र है:", a,
        [x for x in ["NaCl","NaHCO3","Na2CO3","CaO","CaSO4.1/2H2O","NaOH"] if x!=a][:3],
        'chemistry.metals_and_compounds.alkali_metal_compounds', f"{comp} ka formula {a} hai.")

    # 12. metal properties
    q,qh,a,opts=[("The best conductor of electricity among the following is:","निम्नलिखित में से विद्युत का सर्वोत्तम चालक है:",
              "Silver",["Silver","Copper","Gold","Aluminium"]),
            ("The most reactive metal among the following is:","निम्नलिखित में से सबसे अधिक क्रियाशील धातु है:",
              "Potassium",["Potassium","Iron","Zinc","Copper"]),
            ("The least reactive metal among the following is:","निम्नलिखित में से सबसे कम क्रियाशील धातु है:",
              "Gold",["Gold","Silver","Copper","Iron"]),
            ("The metal which is liquid at room temperature is:","कमरे के तापमान पर तरल धातु है:",
              "Mercury",["Mercury","Sodium","Zinc","Lead"]),
            ("The metal used for galvanisation of iron is:","लोहे पर जस्ता चढ़ाने (galvanisation) में प्रयुक्त धातु है:",
              "Zinc",["Zinc","Copper","Tin","Lead"])][s]
    add(q,qh,a,[x for x in opts if x!=a][:3],
        'chemistry.metals_and_compounds.metal_properties_and_compounds', f"Metal ki property ke hisaab se {a} sahi hai.")

    # 13. optics application
    q,qh,a,opts=[("A driver uses a mirror that always shows an erect and diminished image of the traffic behind. The mirror is:",
                  "एक चालक ऐसा दर्पण प्रयोग करता है जो पीछे के यातायात का सीधा और छोटा प्रतिबिंब दिखाता है। वह दर्पण है:",
                  "Convex mirror",["Convex mirror","Concave mirror","Plane mirror","Convex lens"]),
                 ("A student uses a lens to read very small print. The lens forms a virtual, erect and magnified image. It is:",
                  "एक छात्र बहुत छोटे अक्षर पढ़ने के लिए लेंस प्रयोग करता है। लेंस आभासी, सीधा और आवर्धित प्रतिबिंब बनाता है। वह है:",
                  "Convex lens",["Convex lens","Concave lens","Plane mirror","Concave mirror"]),
                 ("A dentist uses a mirror to see a magnified image of a tooth. The mirror is:",
                  "दंत चिकित्सक दाँत का आवर्धित प्रतिबिंब देखने के लिए दर्पण प्रयोग करते हैं। वह दर्पण है:",
                  "Concave mirror",["Concave mirror","Convex mirror","Plane mirror","Concave lens"]),
                 ("Myopia (short-sightedness) is corrected by using:","निकट दृष्टि दोष का सुधार किससे किया जाता है?",
                  "Concave lens",["Concave lens","Convex lens","Bifocal lens","Cylindrical lens"]),
                 ("A periscope works on the principle of:","पेरिस्कोप किस सिद्धांत पर कार्य करता है?",
                  "Reflection by plane mirrors",["Reflection by plane mirrors","Refraction by lenses","Dispersion by a prism","Diffraction of light"])][s]
    add(q,qh,a,[x for x in opts if x!=a],'physics.optics.light_and_optics',
        f"Prakashik upkaran ka siddhant: {a}.")

    # 14. laws
    rel,a=[("V = IR","Ohm's law"),("F = ma","Newton's second law of motion"),("H = I2Rt","Joule's law of heating"),
           ("a changing magnetic field induces an emf","Faraday's law of induction"),
           ("every action has an equal and opposite reaction","Newton's third law of motion")][s]
    add(f"Which law states that {rel}?", f"कौन-सा नियम बताता है कि {rel}?", a,
        [x for x in ["Ohm's law","Newton's second law of motion","Joule's law of heating","Faraday's law of induction","Newton's third law of motion"] if x!=a][:3],
        'physics.electricity.current_electricity' if s<3 else 'physics.mechanics.force_and_motion',
        f"{rel} {a} ka kathan hai.")

    # 15. lens power
    f=[50,25,20,100,40][s]; P=100/f
    pf=lambda x: str(int(x)) if float(x).is_integer() else str(x)
    add(f"The power of a convex lens of focal length {f} cm is:",
        f"{f} सेमी फोकस दूरी वाले उत्तल लेंस की क्षमता है:",
        f"{pf(P)} D",[f"{pf(P*2)} D",f"{pf(P/2)} D",f"{pf(P*3)} D"],'physics.optics.light_and_optics',
        f"P = 100/f(cm) = 100/{f} = {P} D.")

    # 16. electric power
    I,R=[(2,10),(3,5),(0.5,100),(4,2),(1,20)][s]; Pw=I*I*R
    add(f"A resistor of {R} ohm carries a current of {I} A. The power consumed is:",
        f"{R} ओम के प्रतिरोध में {I} A धारा बह रही है। व्यय शक्ति है:",
        f"{Pw} W",[f"{Pw+I} W",f"{Pw*2} W",f"{Pw+5} W"],'physics.electricity.current_electricity',
        f"P = I^2 x R = {I}^2 x {R} = {Pw} W.")

    # 17. time period
    fr=[50,100,25,20,250][s]; T=1/fr
    fx=lambda v: str(int(round(v,6))) if abs(v-round(v))<1e-9 else str(round(v,6))
    add(f"A sound wave has a frequency of {fr} Hz. Its time period is:",
        f"एक ध्वनि तरंग की आवृत्ति {fr} Hz है। उसका आवर्तकाल है:",
        f"{fx(T)} s",[f"{fx(T*2)} s",f"{fx(T/2)} s",f"{fx(T*3)} s"],'physics.waves.sound_and_wave_motion',
        f"T = 1/f = 1/{fr} = {T} s.")

    # 18. graph
    q,qh,a,opts=[("The slope of a distance-time graph gives:","दूरी-समय ग्राफ का ढाल देता है:","Speed",["Speed","Acceleration","Distance","Force"]),
            ("The slope of a velocity-time graph gives:","वेग-समय ग्राफ का ढाल देता है:","Acceleration",["Acceleration","Speed","Distance","Momentum"]),
            ("The area under a velocity-time graph gives:","वेग-समय ग्राफ के नीचे का क्षेत्रफल देता है:","Distance",["Distance","Acceleration","Force","Speed"]),
            ("The slope of a displacement-time graph gives:","विस्थापन-समय ग्राफ का ढाल देता है:","Velocity",["Velocity","Acceleration","Distance","Force"]),
            ("The slope of a speed-time graph gives:","चाल-समय ग्राफ का ढाल देता है:","Acceleration",["Acceleration","Speed","Distance","Velocity"])][s]
    add(q,qh,a,[x for x in opts if x!=a],'physics.motion.kinematics', f"Graph ke axes ke hisaab se {a} milta hai.")

    # 19. energy
    q,qh,a,opts=[("The energy possessed by a body due to its motion is called:","गति के कारण वस्तु में निहित ऊर्जा कहलाती है:",
              "Kinetic energy",["Kinetic energy","Potential energy","Chemical energy","Sound energy"]),
            ("The energy stored in a stretched rubber band is:","खींचे हुए रबर बैंड में संचित ऊर्जा है:",
              "Potential energy",["Potential energy","Kinetic energy","Heat energy","Light energy"]),
            ("The SI unit of work is:","कार्य का SI मात्रक है:","Joule",["Joule","Newton","Watt","Pascal"]),
            ("Mechanical energy is the sum of:","यांत्रिक ऊर्जा किन का योग है:","Kinetic and potential energy",
              ["Kinetic and potential energy","Only kinetic energy","Only potential energy","Heat and light energy"]),
            ("A raised object possesses:","ऊँचाई पर रखी वस्तु में होती है:","Potential energy",
              ["Potential energy","Kinetic energy","Chemical energy","Electrical energy"])][s]
    add(q,qh,a,[x for x in opts if x!=a],'physics.mechanics.work_energy_power', f"Definition ke anusaar {a}.")

    # 20. gravitation
    q,qh,a,opts=[("The value of acceleration due to gravity on the Earth's surface is about:","पृथ्वी की सतह पर गुरुत्वीय त्वरण का मान लगभग है:",
              "9.8 m/s2",["6.4 m/s2","8.9 m/s2","9.8 m/s2","10.8 m/s2"]),
            ("The weight of an object on the Moon is about what fraction of its weight on Earth?","चंद्रमा पर वस्तु का भार पृथ्वी के भार का लगभग कितना भाग होता है?",
              "One-sixth",["One-half","One-third","One-fourth","One-sixth"]),
            ("The escape velocity from the Earth is:","पृथ्वी से पलायन वेग है:",
              "11.2 km/s",["7.9 km/s","9.8 km/s","11.2 km/s","15.2 km/s"]),
            ("The SI unit of the universal gravitational constant G is:","गुरुत्वाकर्षण नियतांक G का SI मात्रक है:",
              "N m2/kg2",["N kg2/m2","N m2/kg2","m/s2","N/m"]),
            ("According to Newton's law of gravitation, the force is proportional to:","न्यूटन के गुरुत्वाकर्षण नियम में बल समानुपाती है:",
              "1/r2",["r2","1/r","1/r2","r"])][s]
    add(q,qh,a,[x for x in opts if x!=a],'physics.mechanics.gravitation', f"Standard gravitation fact: {a}.")

    # 21. cell division
    q,qh,a,opts=[("Gametes are formed by:","युग्मक किस विभाजन से बनते हैं?","Meiosis",["Meiosis","Mitosis","Binary fission","Budding"]),
            ("Growth of body cells takes place by:","शरीर की कोशिकाओं की वृद्धि किससे होती है?","Mitosis",["Mitosis","Meiosis","Binary fission","Budding"]),
            ("Amoeba reproduces by:","अमीबा किस विधि से प्रजनन करता है?","Binary fission",["Binary fission","Budding","Meiosis","Fragmentation"]),
            ("Yeast reproduces by:","यीस्ट किस विधि से प्रजनन करता है?","Budding",["Budding","Binary fission","Meiosis","Mitosis"]),
            ("Repair of tissues in the human body takes place by:","मानव शरीर में ऊतकों की मरम्मत किससे होती है?","Mitosis",["Mitosis","Meiosis","Binary fission","Budding"])][s]
    add(q,qh,a,[x for x in opts if x!=a],'bio.cell_biology.cell_division', f"Division type ke hisaab se {a}.")

    # 22. tissue function
    q,qh,a,opts=[("Which of the following is the correct function of xylem?","निम्नलिखित में से जाइलम का सही कार्य कौन-सा है?",
                  "Transport of water",["Transport of water","Transport of food","Photosynthesis","Protection of body surface"]),
                 ("Which of the following is the correct function of phloem?","निम्नलिखित में से फ्लोएम का सही कार्य कौन-सा है?",
                  "Transport of food",["Transport of water","Transport of food","Photosynthesis","Storage of water"]),
                 ("Which of the following is the correct function of parenchyma?","निम्नलिखित में से पैरेन्काइमा का सही कार्य कौन-सा है?",
                  "Photosynthesis",["Transport of water","Protection of body surface","Photosynthesis","Support and mechanical strength"]),
                 ("Which of the following is the correct function of epithelial tissue?","निम्नलिखित में से उपकला ऊतक का सही कार्य कौन-सा है?",
                  "Protection of body surface",["Transport of water","Photosynthesis","Movement of body parts","Protection of body surface"]),
                 ("Which of the following is the correct function of cardiac muscle?","निम्नलिखित में से हृदय पेशी का सही कार्य कौन-सा है?",
                  "Involuntary movement of heart",["Voluntary movement of arms","Transport of blood","Movement of food in alimentary canal","Involuntary movement of heart"])][s]
    add(q,qh,a,[x for x in opts if x!=a],'bio.botany.plant_transport', f"{a} is tissue ka sahi function hai.")

    # 23. blood
    q,qh,a,opts=[("The universal donor blood group is:","सर्वदाता रक्त समूह है:","O negative",["O negative","O positive","AB positive","A positive"]),
            ("The universal recipient blood group is:","सर्वग्राही रक्त समूह है:","AB positive",["AB positive","O negative","B negative","A positive"]),
            ("Oxygen in the blood is carried by:","रक्त में ऑक्सीजन ले जाता है:","Haemoglobin",["Haemoglobin","Platelets","White blood cells","Plasma"]),
            ("Blood clotting is helped by:","रक्त का थक्का जमाने में सहायक हैं:","Platelets",["Platelets","Red blood cells","White blood cells","Plasma"]),
            ("Immunity is provided by:","प्रतिरक्षा प्रदान करते हैं:","White blood cells",["White blood cells","Red blood cells","Platelets","Plasma"])][s]
    add(q,qh,a,[x for x in opts if x!=a],'bio.human_physiology.circulatory_system', f"Blood component/group: {a}.")

    # 24. respiration
    q,qh,a,opts=[("Exchange of gases in the lungs takes place in the:","फेफड़ों में गैसों का विनिमय कहाँ होता है?","Alveoli",["Alveoli","Bronchi","Trachea","Diaphragm"]),
            ("Asthma mainly affects the:","अस्थमा मुख्य रूप से किसे प्रभावित करता है?","Bronchi and bronchioles",["Alveoli","Bronchi and bronchioles","Diaphragm","Larynx"]),
            ("The muscle that helps in breathing is the:","श्वसन में सहायक मांसपेशी है:","Diaphragm",["Diaphragm","Biceps","Cardiac muscle","Abdominal muscle"]),
            ("The windpipe is also called the:","श्वासनली को किस नाम से भी जाना जाता है?","Trachea",["Trachea","Larynx","Pharynx","Bronchus"]),
            ("The voice box is the:","वाक्-यंत्र है:","Larynx",["Larynx","Trachea","Alveoli","Pharynx"])][s]
    add(q,qh,a,[x for x in opts if x!=a],'bio.human_physiology.respiratory_system', f"Respiratory system me {a} ka yahi kaam hai.")

    # 25. digestion
    q,qh,a,opts=[("Bile is secreted by the:","पित्त स्रावित करता है:","Liver",["Liver","Pancreas","Stomach","Small intestine"]),
            ("Insulin is secreted by the:","इंसुलिन स्रावित करता है:","Pancreas",["Pancreas","Liver","Kidney","Stomach"]),
            ("Bile is stored in the:","पित्त का संग्रह कहाँ होता है?","Gall bladder",["Gall bladder","Liver","Pancreas","Stomach"]),
            ("Pepsin is secreted in the:","पेप्सिन कहाँ स्रावित होता है?","Stomach",["Stomach","Mouth","Small intestine","Large intestine"]),
            ("Most of the nutrients from digested food are absorbed in the:","पचे भोजन के अधिकांश पोषक तत्व कहाँ अवशोषित होते हैं?","Small intestine",["Small intestine","Stomach","Large intestine","Oesophagus"])][s]
    add(q,qh,a,[x for x in opts if x!=a],'bio.human_physiology.digestive_system', f"Digestive system me {a} ka yahi kaam hai.")

    # 26. plant reproduction
    q,qh,a,opts=[("Pollination is the transfer of pollen from:","परागण में पराग कहाँ से कहाँ जाता है?","Anther to stigma",["Anther to stigma","Stigma to anther","Ovary to stigma","Anther to ovary"]),
            ("Fusion of male and female gametes is called:","नर और मादा युग्मकों के संलयन को कहते हैं:","Fertilisation",["Fertilisation","Pollination","Germination","Transpiration"]),
            ("Pollen is produced in the:","पराग कहाँ उत्पन्न होता है?","Stamen",["Stamen","Pistil","Ovary","Sepal"]),
            ("The ovary of a flower develops into a:","फूल का अंडाशय विकसित होता है:","Fruit",["Fruit","Seed","Flower","Leaf"]),
            ("Seeds of dandelion are dispersed by:","डंडेलियन के बीज किसके द्वारा फैलते हैं?","Wind",["Wind","Water","Animals","Gravity"])][s]
    add(q,qh,a,[x for x in opts if x!=a],'bio.botany.plant_reproduction', f"Plant reproduction ka concept: {a}.")

    # 27. statement based (agriculture)
    st,qh_st,a=[("1. Rice is a kharif crop. 2. Wheat is a rabi crop.",
                  "1. चावल खरीफ फसल है। 2. गेहूँ रबी फसल है।","Both 1 and 2"),
                ("1. Kharif crops are sown in winter. 2. Rabi crops are harvested in March-April.",
                  "1. खरीफ फसलें सर्दियों में बोई जाती हैं। 2. रबी फसलें मार्च-अप्रैल में काटी जाती हैं।","2 only"),
                ("1. Leguminous crops fix atmospheric nitrogen. 2. Crop rotation improves soil fertility.",
                  "1. दलहन फसलें वायुमंडलीय नाइट्रोजन का स्थिरीकरण करती हैं। 2. फसल चक्र मिट्टी की उर्वरता बढ़ाता है।","Both 1 and 2"),
                ("1. Mixed cropping means growing two or more crops in the same field. 2. Hybridisation is used to improve crop varieties.",
                  "1. मिश्रित फसल का अर्थ एक ही खेत में दो या अधिक फसलें उगाना है। 2. संकरण का उपयोग फसल किस्मों को सुधारने में होता है।","Both 1 and 2"),
                ("1. Poultry farming is related to fish production. 2. Apiculture is related to honeybees.",
                  "1. पोल्ट्री फार्मिंग का संबंध मछली उत्पादन से है। 2. एपिकल्चर का संबंध मधुमक्खियों से है।","2 only")][s]
    add(f"Consider the following statements: {st} Which of the statements is/are correct?",
        f"निम्नलिखित कथनों पर विचार कीजिए: {qh_st} कौन-सा/से कथन सही है/हैं?",
        a,["1 only","2 only","Both 1 and 2","Neither 1 nor 2"],
        'bio.botany.crop_improvement', f"Kathon ka aakalan karne par sahi vikalp '{a}' nikalta hai.")

    # 28. acids (application)
    q,qh,a,opts=[("Dilute hydrochloric acid is added to zinc granules. The gas evolved is:",
                  "तनु हाइड्रोक्लोरिक अम्ल जिंक के दानों में डाला जाता है। निकलने वाली गैस है:",
                  "Hydrogen",["Hydrogen","Oxygen","Carbon dioxide","Chlorine"]),
                 ("Which of the following is used to test whether a solution is acidic or basic?",
                  "विलयन अम्लीय है या क्षारीय, यह जाँचने के लिए किसका उपयोग होता है?",
                  "Litmus",["Litmus","Starch","Lime water","Common salt"]),
                 ("The reaction between hydrochloric acid and sodium hydroxide is an example of:",
                  "हाइड्रोक्लोरिक अम्ल और सोडियम हाइड्रॉक्साइड की अभिक्रिया किसका उदाहरण है?",
                  "Neutralisation",["Neutralisation","Displacement","Decomposition","Combination"]),
                 ("The acid present in the human stomach is:","मानव पेट में उपस्थित अम्ल है:",
                  "Hydrochloric acid",["Hydrochloric acid","Sulphuric acid","Nitric acid","Acetic acid"]),
                 ("Which of the following is a strong acid?","निम्नलिखित में से कौन-सा प्रबल अम्ल है?",
                  "Hydrochloric acid",["Hydrochloric acid","Acetic acid","Citric acid","Carbonic acid"])][s]
    add(q,qh,a,[x for x in opts if x!=a],'chemistry.acids_bases.acids_bases_salts',
        f"Acid-base behaviour ke anusaar {a} sahi hai.")

    # 29. sublimation (NOT type)
    q,qh,a,opts=[("Which of the following does NOT undergo sublimation?","निम्नलिखित में से कौन ऊर्ध्वपातन नहीं दर्शाता?",
                  "Sodium chloride",["Camphor","Naphthalene","Iodine","Sodium chloride"]),
                 ("Which of the following substances does not show sublimation?","निम्नलिखित में से कौन-सा पदार्थ ऊर्ध्वपातन नहीं दर्शाता?",
                  "Sand",["Camphor","Ammonium chloride","Iodine","Sand"]),
                 ("Which of the following does NOT sublime on heating?","गर्म करने पर निम्नलिखित में से कौन ऊर्ध्वपातित नहीं होता?",
                  "Copper sulphate",["Naphthalene","Camphor","Copper sulphate","Iodine"]),
                 ("Dry ice is the solid form of:","शुष्क बर्फ किसकी ठोस अवस्था है?",
                  "Carbon dioxide",["Carbon dioxide","Oxygen","Nitrogen","Sulphur dioxide"]),
                 ("Which of the following changes directly from solid to gas?","निम्नलिखित में से कौन ठोस से सीधे गैस में बदलता है?",
                  "Camphor",["Camphor","Sugar","Sand","Glass"])][s]
    add(q,qh,a,[x for x in opts if x!=a],'chemistry.matter.states_and_mixtures',
        f"Sublimation me solid seedha gas banta hai; is question ka sahi answer {a} hai.")

    # 30. concentration (NOT type + application)
    q,qh,a,opts=[("Which of the following is NOT a measure of concentration of a solution?",
                  "निम्नलिखित में से कौन-सा विलयन की सांद्रता का माप नहीं है?","Density",
                  ["Density","Molarity","Molality","Mass percentage"]),
                 ("Moles of solute per litre of solution is called:","प्रति लीटर विलयन में विलेय के मोल कहलाते हैं:",
                  "Molarity",["Molarity","Molality","Mass percentage","Parts per million"]),
                 ("Moles of solute per kilogram of solvent is called:","प्रति किलोग्राम विलायक में विलेय के मोल कहलाते हैं:",
                  "Molality",["Molality","Molarity","Normality","Mole fraction"]),
                 ("A solution contains 5 g of solute in 95 g of solvent. Its mass percentage is:",
                  "एक विलयन में 95 g विलायक में 5 g विलेय है। उसका द्रव्यमान प्रतिशत है:",
                  "5%",["4.75%","5%","5.26%","10%"]),
                 ("Parts of solute per million parts of solution is called:","विलयन के दस लाख भागों में विलेय के भाग को कहते हैं:",
                  "Parts per million",["Parts per million","Molarity","Molality","Mass percentage"])][s]
    add(q,qh,a,[x for x in opts if x!=a],'chemistry.physical_chemistry.solutions_and_concentration',
        f"Concentration term: {a}.")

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
