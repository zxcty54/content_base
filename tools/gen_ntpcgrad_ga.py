import json, os, re
OUT='sectional_mock/rrb/ntpc_graduate/general_awareness'
def build_set(s):
    Q=[]
    def add(qe,qh,ans,dist,tag,steps):
        Q.append(dict(qe=qe,qh=qh,ans=str(ans),dist=[str(x) for x in dist],tag=tag,steps=steps))
    def addf(fe,fh,rows,tag):
        subj,subjh,ans,dists=rows[s]
        add((fe[s%2].format(subj))[0].upper()+(fe[s%2].format(subj))[1:],fh[s%2].format(subjh),ans,dists,tag,
            [(f"{subj} se jude tathya yaad rakhein.")[0].upper()+(f"{subj} se jude tathya yaad rakhein.")[1:],f"Sahi uttar {ans} hai."])

    # 1 currencies
    addf(["What is the currency of {}?","{} uses which currency?"],
         ["{} की मुद्रा क्या है?","{} में कौन-सी मुद्रा प्रयोग होती है?"],
         [("the United Kingdom","यूनाइटेड किंगडम","Pound Sterling",["Euro","Dollar","Franc"]),
          ("China","चीन","Yuan",["Yen","Won","Ringgit"]),
          ("Bangladesh","बांग्लादेश","Taka",["Rupee","Kyat","Riel"]),
          ("the United Arab Emirates","संयुक्त अरब अमीरात","Dirham",["Riyal","Dinar","Pound"]),
          ("Thailand","थाईलैंड","Baht",["Dong","Ringgit","Peso"])],
         'economy.international_economy.international_organizations')

    # 2 capitals of countries
    addf(["What is the capital of {}?","The capital city of {} is:"],
         ["{} की राजधानी क्या है?","{} की राजधानी है:"],
         [("Australia","ऑस्ट्रेलिया","Canberra",["Sydney","Melbourne","Perth"]),
          ("Canada","कनाडा","Ottawa",["Toronto","Vancouver","Montreal"]),
          ("Brazil","ब्राज़ील","Brasilia",["Rio de Janeiro","Sao Paulo","Salvador"]),
          ("Japan","जापान","Tokyo",["Osaka","Kyoto","Yokohama"]),
          ("Kenya","केन्या","Nairobi",["Mombasa","Kisumu","Nakuru"])],
         'geography.indian_geography.states_and_union_territories')

    # 3 peaks and countries
    addf(["{} is located in which country?","In which country is {} situated?"],
         ["{} किस देश की सबसे ऊँची चोटी है?","{} किस देश में स्थित है?"],
         [("Mount Fuji","माउंट फ़ूजी","Japan",["China","South Korea","Taiwan"]),
          ("K2","के2","Pakistan",["India","Afghanistan","China"]),
          ("Kamet","कामेत","India",["Nepal","Bhutan","China"]),
          ("Denali","डेनाली","United States",["Canada","Mexico","Russia"]),
          ("Aconcagua","एकांकागुआ","Argentina",["Chile","Peru","Brazil"])],
         'geography.physical_geography.earth_structure_and_landforms')

    # 4 rivers and continents
    addf(["The {} is the longest river of which continent?","{} flows through which continent?"],
         ["{} किस महाद्वीप की सबसे लंबी नदी है?","{} किस महाद्वीप में बहती है?"],
         [("Nile","नील","Africa",["Asia","Europe","South America"]),
          ("Amazon","अमेज़न","South America",["Africa","North America","Asia"]),
          ("Yangtze","यांग्त्ज़े","Asia",["Europe","Africa","Australia"]),
          ("Missouri","मिसौरी","North America",["South America","Europe","Asia"]),
          ("Volga","वोल्गा","Europe",["Asia","Africa","North America"])],
         'geography.physical_geography.rivers_and_drainage')

    # 5 deserts and continents
    addf(["The {} desert is located in which continent?","{} is a desert of which continent?"],
         ["{} रेगिस्तान किस महाद्वीप में है?","{} किस महाद्वीप का रेगिस्तान है?"],
         [("Sahara","सहारा","Africa",["Asia","Australia","South America"]),
          ("Thar","थार","Asia",["Africa","Europe","North America"]),
          ("Gobi","गोबी","Asia",["Europe","Africa","South America"]),
          ("Atacama","अटाकामा","South America",["North America","Africa","Asia"]),
          ("Kalahari","कालाहारी","Africa",["Australia","Asia","Europe"])],
         'geography.physical_geography.earth_structure_and_landforms')

    # 6 cities on rivers
    addf(["{} is situated on the bank of which river?","Which river flows through {}?"],
         ["{} किस नदी के किनारे स्थित है?","{} किस नदी के किनारे बसा है?"],
         [("Agra","आगरा","Yamuna",["Ganga","Gomti","Chambal"]),
          ("Varanasi","वाराणसी","Ganga",["Yamuna","Son","Ghaghara"]),
          ("Nashik","नासिक","Godavari",["Krishna","Kaveri","Tapi"]),
          ("Cuttack","कटक","Mahanadi",["Brahmani","Baitarani","Subarnarekha"]),
          ("Surat","सूरत","Tapi",["Narmada","Mahi","Sabarmati"])],
         'geography.physical_geography.rivers_and_drainage')

    # 7 biosphere reserves
    addf(["{} is located in which state?","In which state is {} situated?"],
         ["{} किस राज्य में स्थित है?","{} किस राज्य में है?"],
         [("Nokrek Biosphere Reserve","नोकरेक जैवमंडल रिज़र्व","Meghalaya",["Assam","Nagaland","Manipur"]),
          ("Sundarbans Biosphere Reserve","सुंदरबन जैवमंडल रिज़र्व","West Bengal",["Odisha","Assam","Bihar"]),
          ("Nanda Devi Biosphere Reserve","नंदा देवी जैवमंडल रिज़र्व","Uttarakhand",["Himachal Pradesh","Sikkim","Arunachal Pradesh"]),
          ("Gulf of Mannar Biosphere Reserve","मन्नार की खाड़ी जैवमंडल रिज़र्व","Tamil Nadu",["Kerala","Andhra Pradesh","Odisha"]),
          ("Simlipal Biosphere Reserve","सिमलीपाल जैवमंडल रिज़र्व","Odisha",["Jharkhand","West Bengal","Chhattisgarh"])],
         'geography.environment.soils_forests_and_land_use')

    # 8 GI products
    addf(["{} has a GI tag from which state?","{} is a GI-tagged product of which state?"],
         ["{} को किस राज्य से GI टैग मिला है?","{} किस राज्य का GI उत्पाद है?"],
         [("Darjeeling tea","दार्जिलिंग चाय","West Bengal",["Assam","Sikkim","Arunachal Pradesh"]),
          ("Kanchipuram silk","कांचीपुरम रेशम","Tamil Nadu",["Kerala","Karnataka","Andhra Pradesh"]),
          ("Mysore sandalwood","मैसूर चंदन","Karnataka",["Tamil Nadu","Kerala","Maharashtra"]),
          ("Pashmina shawl","पश्मीना शॉल","Jammu and Kashmir",["Himachal Pradesh","Uttarakhand","Punjab"]),
          ("Nagpur orange","नागपुर संत्रा","Maharashtra",["Madhya Pradesh","Gujarat","Chhattisgarh"])],
         'geography.economic_geography.minerals_and_resources')

    # 9 books and authors
    addf(["Who wrote {}?","{} was written by which author?"],
         ["{} किसने लिखी है?","{} के लेखक कौन हैं?"],
         [("Malgudi Days","मालगुडी डेज़","R.K. Narayan",["Mulk Raj Anand","Raja Rao","Anita Desai"]),
          ("Train to Pakistan","ट्रेन टू पाकिस्तान","Khushwant Singh",["Salman Rushdie","Amitav Ghosh","Vikram Seth"]),
          ("The God of Small Things","द गॉड ऑफ स्मॉल थिंग्स","Arundhati Roy",["Kiran Desai","Jhumpa Lahiri","Anita Nair"]),
          ("Midnight's Children","मिडनाइट्स चिल्ड्रन","Salman Rushdie",["Vikram Seth","Shashi Tharoor","Amitav Ghosh"]),
          ("The White Tiger","द व्हाइट टाइगर","Aravind Adiga",["Vikas Swarup","Chetan Bhagat","Anurag Mathur"])],
         'general_awareness.static_gk.books_authors_and_awards')

    # 10 awards and fields
    addf(["{} is given in which field?","{} is associated with which field?"],
         ["{} किस क्षेत्र में दिया जाता है?","{} पुरस्कार किस क्षेत्र से जुड़ा है?"],
         [("Pulitzer Prize","पुलित्ज़र पुरस्कार","Journalism",["Cinema","Music","Mathematics"]),
          ("Oscar","ऑस्कर","Cinema",["Music","Literature","Science"]),
          ("Booker Prize","बुकर पुरस्कार","Literature",["Cinema","Sports","Mathematics"]),
          ("Grammy Award","ग्रैमी पुरस्कार","Music",["Cinema","Literature","Peace"]),
          ("Abel Prize","एबेल पुरस्कार","Mathematics",["Medicine","Peace","Literature"])],
         'general_awareness.static_gk.books_authors_and_awards')

    # 11 inventions
    addf(["{} was invented by:","Who invented {}?"],
         ["{} का आविष्कार किसने किया?","{} के आविष्कारक कौन हैं?"],
         [("the telegraph","टेलीग्राफ","Samuel Morse",["Alexander Graham Bell","Thomas Edison","Nikola Tesla"]),
          ("the mercury barometer","पारा-बैरोमीटर","Evangelista Torricelli",["Galileo Galilei","Isaac Newton","Blaise Pascal"]),
          ("penicillin","पेनिसिलिन","Alexander Fleming",["Louis Pasteur","Robert Koch","Edward Jenner"]),
          ("the printing press","छापाखाना","Johannes Gutenberg",["Leonardo da Vinci","William Caxton","Benjamin Franklin"]),
          ("the World Wide Web","वर्ल्ड वाइड वेब","Tim Berners-Lee",["Bill Gates","Steve Jobs","Vint Cerf"])],
         'physics.miscellaneous.general_physics')

    # 12 SI units
    addf(["What is the SI unit of {}?","Which SI unit measures {}?"],
         ["{} का SI मात्रक क्या है?","{} को किस SI मात्रक में मापा जाता है?"],
         [("energy","ऊर्जा","joule",["newton","watt","pascal"]),
          ("electrical resistance","विद्युत प्रतिरोध","ohm",["volt","ampere","watt"]),
          ("capacitance","धारिता","farad",["henry","tesla","weber"]),
          ("magnetic flux","चुंबकीय फ्लक्स","weber",["tesla","henry","gauss"]),
          ("luminous intensity","ज्योति तीव्रता","candela",["lumen","lux","watt"])],
         'physics.measurement.units_and_instruments')

    # 13 chemical symbols
    addf(["What is the chemical symbol of {}?","The chemical symbol for {} is:"],
         ["{} का रासायनिक प्रतीक क्या है?","{} का प्रतीक है:"],
         [("silver","चाँदी","Ag",["Au","Al","Ar"]),
          ("copper","तांबा","Cu",["Co","Ca","Cr"]),
          ("mercury","पारा","Hg",["Mg","Mn","Mo"]),
          ("tin","टिन","Sn",["Sb","Si","S"]),
          ("tungsten","टंगस्टन","W",["Ti","Ta","Te"])],
         'chemistry.metals_and_compounds.metal_properties_and_compounds')

    # 14 vitamin chemical names
    addf(["{} is the chemical name of which vitamin?","Which vitamin is known as {}?"],
         ["{} किस विटामिन का रासायनिक नाम है?","{} किस विटामिन को कहा जाता है?"],
         [("Riboflavin","राइबोफ्लेविन","Vitamin B2",["Vitamin B1","Vitamin B6","Vitamin C"]),
          ("Niacin","नियासिन","Vitamin B3",["Vitamin B2","Vitamin B12","Vitamin D"]),
          ("Pyridoxine","पाइरिडोक्सिन","Vitamin B6",["Vitamin B3","Vitamin B9","Vitamin K"]),
          ("Biotin","बायोटिन","Vitamin B7",["Vitamin B5","Vitamin B9","Vitamin A"]),
          ("Folic acid","फोलिक एसिड","Vitamin B9",["Vitamin B7","Vitamin B12","Vitamin E"])],
         'bio.molecular_biology.biomolecules')

    # 15 human body superlatives
    addf(["Which of the following is the {} of the human body?","The {} of the human body is:"],
         ["मानव शरीर का {} कौन-सा अंग है?","मानव शरीर का {} है:"],
         [("largest organ","सबसे बड़ा अंग","Skin",["Liver","Brain","Lungs"]),
          ("largest gland","सबसे बड़ी ग्रंथि","Liver",["Pancreas","Thyroid","Pituitary"]),
          ("smallest bone","सबसे छोटी हड्डी","Stapes",["Femur","Malleus","Radius"]),
          ("longest bone","सबसे लंबी हड्डी","Femur",["Tibia","Humerus","Fibula"]),
          ("largest artery","सबसे बड़ी धमनी","Aorta",["Pulmonary artery","Carotid","Femoral"])],
         'bio.human_physiology.circulatory_system')

    # 16 space firsts
    addf(["Who was the {}?","The {} was:"],
         ["{} कौन थे?","{} थे:"],
         [("first human in space","अंतरिक्ष में जाने वाला पहला मानव","Yuri Gagarin",["Neil Armstrong","Alan Shepard","John Glenn"]),
          ("first woman in space","अंतरिक्ष में जाने वाली पहली महिला","Valentina Tereshkova",["Svetlana Savitskaya","Sally Ride","Kalpana Chawla"]),
          ("first Indian in space","अंतरिक्ष में जाने वाला पहला भारतीय","Rakesh Sharma",["Kalpana Chawla","Sunita Williams","Ravish Malhotra"]),
          ("first person on the Moon","चंद्रमा पर उतरने वाला पहला व्यक्ति","Neil Armstrong",["Buzz Aldrin","Michael Collins","Yuri Gagarin"]),
          ("first woman to walk in space","अंतरिक्ष में चहलकदमी करने वाली पहली महिला","Svetlana Savitskaya",["Valentina Tereshkova","Sally Ride","Kalpana Chawla"])],
         'geography.astronomy.earth_and_universe')

    # 17 constitutional articles
    addf(["Article {} of the Constitution deals with which subject?","What is covered under Article {}?"],
         ["संविधान का अनुच्छेद {} किस विषय से संबंधित है?","अनुच्छेद {} किस विषय को कवर करता है?"],
         [("12","12","Definition of State",["Right to equality","Abolition of untouchability","Freedom of religion"]),
          ("15","15","Prohibition of discrimination",["Right to life","Freedom of speech","Right to education"]),
          ("17","17","Abolition of untouchability",["Prohibition of discrimination","Right to property","Fundamental duties"]),
          ("19","19","Six fundamental freedoms",["Right to constitutional remedies","Uniform Civil Code","Right to religion"]),
          ("25","25","Freedom of religion",["Right to equality","Abolition of titles","Cultural and educational rights"])],
         'polity.constitutional_framework.rights_directives_and_amendments')

    # 18 amendments
    addf(["The {} Amendment is related to which subject?","Which subject was changed by the {} Amendment?"],
         ["{} संशोधन किस विषय से संबंधित है?","{} संशोधन से कौन-सा विषय बदला गया?"],
         [("42nd","42वाँ","Mini Constitution",["Right to property","Panchayati Raj","Goods and Services Tax"]),
          ("44th","44वाँ","Removal of the right to property",["Fundamental duties","Anti-defection law","Voting age"]),
          ("73rd","73वाँ","Panchayati Raj",["Municipalities","GST","Right to education"]),
          ("74th","74वाँ","Municipalities",["Panchayati Raj","Cooperative societies","Anti-defection law"]),
          ("101st","101वाँ","Goods and Services Tax",["Right to education","Panchayati Raj","Voting age"])],
         'polity.constitutional_framework.rights_directives_and_amendments')

    # 19 first holders
    addf(["{} was the first holder of which post?","Which post was first held by {}?"],
         ["{} किस पद के प्रथम धारक थे?","{} को कौन-सा प्रथम पद मिला?"],
         [("Indira Gandhi","इंदिरा गांधी","First woman Prime Minister",["First woman President","First woman Speaker","First woman Governor"]),
          ("K.R. Narayanan","के.आर. नारायणन","First Dalit President",["First Dalit Prime Minister","First Dalit Speaker","First Dalit Governor"]),
          ("Droupadi Murmu","द्रौपदी मुर्मू","First tribal President",["First woman President","First tribal Prime Minister","First tribal Governor"]),
          ("S. Radhakrishnan","एस. राधाकृष्णन","First Vice President",["First President","First Speaker","First Chief Justice"]),
          ("Zakir Husain","ज़ाकिर हुसैन","First Muslim President",["First Muslim Vice President","First Muslim Speaker","First Muslim Governor"])],
         'polity.union_executive.president_vice_president_and_prime_minister')

    # 20 event years
    addf(["{} is associated with which year?","Which year is associated with {}?"],
         ["{} किस वर्ष हुआ?","{} किस वर्ष की घटना है?"],
         [("the Revolt of 1857","1857 का विद्रोह","1857",["1848","1861","1885"]),
          ("the Partition of Bengal","बंगाल का विभाजन","1905",["1911","1893","1899"]),
          ("the Simon Commission","साइमन कमीशन","1928",["1919","1935","1920"]),
          ("the Poorna Swaraj resolution","पूर्ण स्वराज प्रस्ताव","1929",["1920","1930","1942"]),
          ("the Cabinet Mission","कैबिनेट मिशन","1946",["1942","1945","1947"])],
         'history.freedom_movement.mass_movements')

    # 21 movement leaders
    addf(["Who led the {}?","{} is associated with which leader?"],
         ["{} का नेतृत्व किसने किया?","{} किस नेता से जुड़ा है?"],
         [("Champaran Satyagraha","चंपारण सत्याग्रह","Mahatma Gandhi",["Sardar Patel","Rajendra Prasad","J.B. Kripalani"]),
          ("Bardoli Satyagraha","बारदोली सत्याग्रह","Sardar Patel",["Mahatma Gandhi","Nehru","C. Rajagopalachari"]),
          ("Khilafat Movement","खिलाफत आंदोलन","Ali brothers",["Nehru","Tilak","Ambedkar"]),
          ("Hindustan Socialist Republican Association","हिंदुस्तान सोशलिस्ट रिपब्लिकन एसोसिएशन","Bhagat Singh",["Subhas Chandra Bose","Chandrashekhar Azad","Lala Lajpat Rai"]),
          ("Indian National Army","आज़ाद हिंद फौज","Subhas Chandra Bose",["Bhagat Singh","Mahatma Gandhi","Rash Behari Bose"])],
         'history.freedom_movement.mass_movements')

    # 22 economic terms
    addf(["What does {} mean?","{} refers to:"],
         ["{} का अर्थ क्या है?","{} किसे कहते हैं?"],
         [("GDP","जीडीपी","Total market value of goods and services produced",["Total money supply in the economy","Total exports of a country","Total savings of households"]),
          ("Repo rate","रेपो दर","Rate at which RBI lends to banks",["Rate at which banks lend to customers","Rate of income tax","Rate of foreign exchange"]),
          ("Inflation","मुद्रास्फीति","Sustained rise in the general price level",["Fall in the value of shares","Rise in unemployment","Fall in exports"]),
          ("Fiscal deficit","राजकोषीय घाटा","Government expenditure exceeding its revenue",["Excess of exports over imports","Excess of savings over investment","Shortfall in tax collection only"]),
          ("GST","जीएसटी","Indirect tax on goods and services",["Direct tax on income","Tax on exports","Tax on agricultural income"])],
         'economy.indian_economy.economic_concepts')

    # 23 banking institutions
    addf(["In which year was {} established?","{} was set up in which year?"],
         ["{} की स्थापना किस वर्ष हुई?","{} किस वर्ष स्थापित हुआ?"],
         [("the Bank of Hindustan","बैंक ऑफ हिंदुस्तान","1770",["1806","1857","1865"]),
          ("Allahabad Bank","इलाहाबाद बैंक","1865",["1770","1894","1905"]),
          ("Punjab National Bank","पंजाब नेशनल बैंक","1894",["1865","1905","1911"]),
          ("NABARD","नाबार्ड","1982",["1969","1975","1992"]),
          ("IRDAI","आईआरडीएआई","1999",["1982","1988","2001"])],
         'economy.financial_system.banking_and_credit')

    # 24 schemes
    addf(["What benefit does {} provide?","The main objective of {} is:"],
         ["{} क्या लाभ प्रदान करता है?","{} का मुख्य उद्देश्य क्या है?"],
         [("PM-KISAN","पीएम-किसान","Income support to farmers",["Crop insurance","Pension to workers","LPG connections"]),
          ("PM Fasal Bima Yojana","पीएम फसल बीमा योजना","Crop insurance",["Income support to farmers","Skill training","Health insurance"]),
          ("Atal Pension Yojana","अटल पेंशन योजना","Pension for the unorganised sector",["Crop insurance","Housing subsidy","Education loan"]),
          ("Skill India Mission","स्किल इंडिया मिशन","Skill training and employability",["Crop insurance","Pension","LPG connections"]),
          ("Digital India","डिजिटल इंडिया","Digital infrastructure and e-governance",["Crop insurance","Pension","Housing subsidy"])],
         'economy.indian_economy.government_schemes')

    # 25 sports host cities
    addf(["{} was hosted by which city?","Which city hosted {}?"],
         ["{} की मेजबानी किस शहर ने की?","{} किस शहर में आयोजित हुआ?"],
         [("2024 Summer Olympics","2024 ग्रीष्मकालीन ओलंपिक","Paris",["Tokyo","Los Angeles","London"]),
          ("2022 FIFA World Cup","2022 फीफा विश्व कप","Doha",["Dubai","Riyadh","Abu Dhabi"]),
          ("2022 Asian Games","2022 एशियाई खेल","Hangzhou",["Jakarta","Bangkok","Seoul"]),
          ("2022 Commonwealth Games","2022 राष्ट्रमंडल खेल","Birmingham",["Manchester","London","Glasgow"]),
          ("2026 Winter Olympics","2026 शीतकालीन ओलंपिक","Milan",["Turin","Oslo","Salt Lake City"])],
         'general_awareness.sports.sports_gk')

    # 26 important days
    addf(["{} is observed on which date?","On which date is {} celebrated?"],
         ["{} किस तिथि को मनाया जाता है?","{} किस तारीख को मनाया जाता है?"],
         [("World Water Day","विश्व जल दिवस","22 March",["22 April","5 June","21 March"]),
          ("Earth Day","पृथ्वी दिवस","22 April",["22 March","5 June","21 June"]),
          ("Teachers' Day","शिक्षक दिवस","5 September",["5 October","15 September","2 October"]),
          ("Republic Day","गणतंत्र दिवस","26 January",["15 August","2 October","26 November"]),
          ("Gandhi Jayanti","गांधी जयंती","2 October",["14 November","26 January","5 September"])],
         'history.culture.arts_and_culture')

    # 27 defence equipment
    addf(["{} is which type of defence equipment?","What is {}?"],
         ["{} किस प्रकार का रक्षा उपकरण है?","{} क्या है?"],
         [("Rafale","राफेल","Fighter aircraft",["Submarine","Main battle tank","Aircraft carrier"]),
          ("S-400","एस-400","Air defence system",["Fighter aircraft","Ballistic missile","Submarine"]),
          ("Agni-V","अग्नि-5","Ballistic missile",["Air defence system","Fighter aircraft","Main battle tank"]),
          ("Akash","आकाश","Surface-to-air missile",["Ballistic missile","Submarine","Aircraft carrier"]),
          ("Pinaka","पिनाका","Multi-barrel rocket launcher",["Fighter aircraft","Main battle tank","Air defence system"])],
         'economy.indian_economy.industry_and_development')

    # 28 organisations headquarters
    addf(["Where is the headquarters of {}?","The headquarters of {} is located in:"],
         ["{} का मुख्यालय कहाँ है?","{} किस शहर में स्थित है?"],
         [("ASEAN","आसियान","Jakarta",["Bangkok","Manila","Singapore"]),
          ("NATO","नाटो","Brussels",["Paris","Geneva","London"]),
          ("OPEC","ओपेक","Vienna",["Geneva","Riyadh","Abu Dhabi"]),
          ("the World Trade Organization","विश्व व्यापार संगठन","Geneva",["New York","Paris","Vienna"]),
          ("the World Bank","विश्व बैंक","Washington DC",["New York","Geneva","London"])],
         'economy.international_economy.international_organizations')

    # 29 straits and canals
    addf(["{} is located in which place?","Where is {} situated?"],
         ["{} किस स्थान पर स्थित है?","{} कहाँ स्थित है?"],
         [("the Suez Canal","स्वेज़ नहर","Egypt",["Panama","Israel","Turkey"]),
          ("the Panama Canal","पनामा नहर","Panama",["Egypt","Nicaragua","Mexico"]),
          ("the Palk Strait","पाक जलडमरूमध्य","Between India and Sri Lanka",["Between India and Bangladesh","Between Sri Lanka and Maldives","Between India and Myanmar"]),
          ("the Bering Strait","बेरिंग जलडमरूमध्य","Between Asia and North America",["Between Africa and Europe","Between Europe and Asia","Between Australia and Asia"]),
          ("the Strait of Hormuz","होर्मुज़ जलडमरूमध्य","Between the Persian Gulf and the Gulf of Oman",["Between the Red Sea and the Gulf of Aden","Between the Mediterranean and the Atlantic","Between the Black Sea and the Aegean"])],
         'geography.physical_geography.earth_structure_and_landforms')

    # 30 human body numbers
    addf(["How many {} are there in the adult human body?","The number of {} in the human body is:"],
         ["वयस्क मानव शरीर में कितनी {} होती हैं?","मानव शरीर में {} की संख्या है:"],
         [("bones","हड्डियाँ","206",["208","201","212"]),
          ("heart chambers","हृदय कोष्ठ","4",["2","3","5"]),
          ("chromosomes","गुणसूत्र","46",["44","48","23"]),
          ("teeth","दांत","32",["28","30","34"]),
          ("pairs of ribs","पसलियों के जोड़े","12",["10","11","14"])],
         'bio.human_physiology.circulatory_system')

    return Q


KEYS=set(json.load(open('revision/topic_tags.json'))['tags'])
os.makedirs(OUT,exist_ok=True)
for s in range(5):
    Q=build_set(s)
    assert len(Q)==30,(s,len(Q))
    off=(s*7)%30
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
        out.append(dict(p_id=f"rrb_ntpcgrad_ga_s{s+1}_{i:02d}",qe=item['qe'],qh=item['qh'],oe=opts,oh=opts,a=idx,e=e,topic_tag=item['tag']))
    p=f"{OUT}/set{s+1}.json"
    json.dump(out,open(p,'w'),ensure_ascii=False,indent=2); open(p,'a').write('\n')
    print(p,len(out))
