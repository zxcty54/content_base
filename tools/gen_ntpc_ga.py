import json, os, re
OUT='sectional_mock/rrb/ntpc/general_awareness'
def build_set(s):
    Q=[]
    def add(qe,qh,ans,dist,tag,steps):
        Q.append(dict(qe=qe,qh=qh,ans=str(ans),dist=[str(x) for x in dist],tag=tag,steps=steps))
    def addf(frames_en,frames_hi,rows,tag):
        subj,subjh,ans,dists=rows[s]
        add(frames_en[s%3].format(subj),frames_hi[s%3].format(subjh),ans,dists,tag,
            [f"{subj} ke bare me sahi tathya yaad rakhein.",f"Sahi uttar {ans} hai."])

    # 1 state capitals
    addf(["What is the capital of {}?","Which city serves as the capital of {}?","The capital city of {} is:"],
         ["{} की राजधानी क्या है?","{} की राजधानी कौन-सा शहर है?","{} की राजधानी है:"],
         [("Odisha","ओडिशा","Bhubaneswar",["Cuttack","Puri","Rourkela"]),
          ("Assam","असम","Dispur",["Guwahati","Silchar","Dibrugarh"]),
          ("Kerala","केरल","Thiruvananthapuram",["Kochi","Kozhikode","Thrissur"]),
          ("Goa","गोवा","Panaji",["Margao","Vasco da Gama","Mapusa"]),
          ("Himachal Pradesh","हिमाचल प्रदेश","Shimla",["Dharamshala","Manali","Solan"])],
         'geography.indian_geography.states_and_union_territories')

    # 2 national parks
    addf(["In which state is {} located?","{} is situated in which state?","The state in which {} lies is:"],
         ["{} किस राज्य में स्थित है?","{} किस राज्य का हिस्सा है?","{} निम्नलिखित में से किस राज्य में है?"],
         [("Kaziranga National Park","काजीरंगा राष्ट्रीय उद्यान","Assam",["Arunachal Pradesh","West Bengal","Meghalaya"]),
          ("Gir National Park","गिर राष्ट्रीय उद्यान","Gujarat",["Rajasthan","Maharashtra","Madhya Pradesh"]),
          ("Sundarbans National Park","सुंदरबन राष्ट्रीय उद्यान","West Bengal",["Odisha","Assam","Jharkhand"]),
          ("Periyar National Park","पेरियार राष्ट्रीय उद्यान","Kerala",["Karnataka","Tamil Nadu","Telangana"]),
          ("Ranthambore National Park","रणथंभौर राष्ट्रीय उद्यान","Rajasthan",["Gujarat","Madhya Pradesh","Haryana"])],
         'geography.environment.soils_forests_and_land_use')

    # 3 river epithets
    addf(["Which river is known as {}?","{} is another name for which river?","The river referred to as {} is:"],
         ["किस नदी को {} कहा जाता है?","{} किस नदी का नाम है?","{} नाम किस नदी के लिए प्रयोग होता है?"],
         [("the Sorrow of Bihar","बिहार का शोक","Kosi",["Gandak","Son","Damodar"]),
          ("the Dakshin Ganga","दक्षिण गंगा","Godavari",["Krishna","Kaveri","Narmada"]),
          ("the Sorrow of Bengal","बंगाल का शोक","Damodar",["Hooghly","Teesta","Mahanadi"]),
          ("the Lifeline of India","भारत की जीवनरेखा","Ganga",["Yamuna","Brahmaputra","Narmada"]),
          ("the Sorrow of Odisha","ओडिशा का शोक","Mahanadi",["Subarnarekha","Baitarani","Brahmani"])],
         'geography.physical_geography.rivers_and_drainage')

    # 4 classical dances
    addf(["{} is a classical dance form of which state?","{} dance belongs to which state?","The state associated with the dance form {} is:"],
         ["{} किस राज्य का शास्त्रीय नृत्य है?","{} नृत्य किस राज्य से संबंधित है?","{} किस राज्य की नृत्य शैली है?"],
         [("Kathakali","कथकली","Kerala",["Tamil Nadu","Karnataka","Andhra Pradesh"]),
          ("Bharatanatyam","भरतनाट्यम","Tamil Nadu",["Kerala","Odisha","Telangana"]),
          ("Odissi","ओडिसी","Odisha",["West Bengal","Jharkhand","Assam"]),
          ("Garba","गरबा","Gujarat",["Rajasthan","Maharashtra","Punjab"]),
          ("Bihu","बिहू","Assam",["Manipur","Tripura","Nagaland"])],
         'history.culture.arts_and_culture')

    # 5 festivals
    addf(["{} is mainly celebrated in which state?","In which state is {} a major festival?","The main state for the festival {} is:"],
         ["{} मुख्य रूप से किस राज्य में मनाया जाता है?","{} किस राज्य का प्रमुख त्योहार है?","{} त्योहार का मुख्य राज्य है:"],
         [("Hornbill Festival","हॉर्नबिल महोत्सव","Nagaland",["Assam","Manipur","Mizoram"]),
          ("Onam","ओणम","Kerala",["Tamil Nadu","Karnataka","Andhra Pradesh"]),
          ("Pongal","पोंगल","Tamil Nadu",["Kerala","Telangana","Odisha"]),
          ("Baisakhi","बैसाखी","Punjab",["Haryana","Uttar Pradesh","Rajasthan"]),
          ("Chhath Puja","छठ पूजा","Bihar",["Jharkhand","Uttar Pradesh","West Bengal"])],
         'history.culture.arts_and_culture')

    # 6 books and authors
    addf(["Who is the author of {}?","{} was written by which author?","The creator of the work {} is:"],
         ["{} के लेखक कौन हैं?","{} किसने लिखी है?","{} का रचयिता कौन है?"],
         [("Gitanjali","गीतांजलि","Rabindranath Tagore",["Bankim Chandra Chatterjee","Sarojini Naidu","Munshi Premchand"]),
          ("The Discovery of India","भारत की खोज","Jawaharlal Nehru",["Mahatma Gandhi","Rajendra Prasad","S. Radhakrishnan"]),
          ("Wings of Fire","विंग्स ऑफ फायर","A.P.J. Abdul Kalam",["Vikram Sarabhai","Homi Bhabha","C.V. Raman"]),
          ("Godan","गोदान","Munshi Premchand",["Rabindranath Tagore","Phanishwar Nath Renu","Yashpal"]),
          ("Raag Darbari","राग दरबारी","Shrilal Shukla",["Harivansh Rai Bachchan","Dharamvir Bharati","Nirmal Verma"])],
         'general_awareness.static_gk.books_authors_and_awards')

    # 7 awards and fields
    addf(["{} is given in which field?","The award {} is associated with which field?","The field of the award {} is:"],
         ["{} किस क्षेत्र में दिया जाता है?","{} किस क्षेत्र का पुरस्कार है?","{} पुरस्कार का क्षेत्र है:"],
         [("Bharat Ratna","भारत रत्न","Any field of human endeavour",["Sports only","Cinema only","Military bravery only"]),
          ("Param Vir Chakra","परमवीर चक्र","Military bravery",["Literature","Science","Sports"]),
          ("Dadasaheb Phalke Award","दादासाहेब फाल्के पुरस्कार","Cinema",["Music","Literature","Sports"]),
          ("Arjuna Award","अर्जुन पुरस्कार","Sports",["Cinema","Science","Literature"]),
          ("Jnanpith Award","ज्ञानपीठ पुरस्कार","Literature",["Sports","Cinema","Military bravery"])],
         'general_awareness.static_gk.books_authors_and_awards')

    # 8 currencies
    addf(["What is the currency of {}?","Which currency is used in {}?","The currency of {} is:"],
         ["{} की मुद्रा क्या है?","{} में कौन-सी मुद्रा प्रयोग होती है?","{} की मुद्रा है:"],
         [("Japan","जापान","Yen",["Won","Yuan","Ringgit"]),
          ("South Korea","दक्षिण कोरिया","Won",["Yen","Baht","Dong"]),
          ("Russia","रूस","Ruble",["Hryvnia","Zloty","Tenge"]),
          ("Brazil","ब्राज़ील","Real",["Peso","Bolivar","Sol"]),
          ("Saudi Arabia","सऊदी अरब","Riyal",["Dinar","Dirham","Pound"])],
         'economy.international_economy.international_organizations')

    # 9 inventions
    addf(["Who invented the {}?","The {} is credited to which inventor?","The inventor of the {} is:"],
         ["{} का आविष्कार किसने किया?","{} का श्रेय किस आविष्कारक को जाता है?","{} के आविष्कारक कौन हैं?"],
         [("telephone","टेलीफोन","Alexander Graham Bell",["Thomas Edison","Nikola Tesla","James Watt"]),
          ("electric bulb","बिजली का बल्ब","Thomas Edison",["Alexander Graham Bell","Michael Faraday","James Watt"]),
          ("radio","रेडियो","Guglielmo Marconi",["Thomas Edison","Nikola Tesla","Heinrich Hertz"]),
          ("aeroplane","हवाई जहाज","Wright brothers",["Otto Lilienthal","Henry Ford","Karl Benz"]),
          ("X-ray","एक्स-रे","Wilhelm Roentgen",["Marie Curie","Niels Bohr","Ernest Rutherford"])],
         'physics.miscellaneous.general_physics')

    # 10 SI units
    addf(["What is the SI unit of {}?","Which SI unit is used to measure {}?","The SI unit of {} is:"],
         ["{} का SI मात्रक क्या है?","{} को किस SI मात्रक में मापा जाता है?","{} का SI मात्रक है:"],
         [("force","बल","newton",["pascal","joule","watt"]),
          ("pressure","दाब","pascal",["newton","joule","watt"]),
          ("power","शक्ति","watt",["newton","pascal","joule"]),
          ("frequency","आवृत्ति","hertz",["watt","newton","pascal"]),
          ("electric current","विद्युत धारा","ampere",["volt","watt","ohm"])],
         'physics.measurement.units_and_instruments')

    # 11 chemical symbols
    addf(["What is the chemical symbol of {}?","Which symbol represents {}?","The chemical symbol for {} is:"],
         ["{} का रासायनिक प्रतीक क्या है?","{} को किस प्रतीक से दर्शाया जाता है?","{} का प्रतीक है:"],
         [("sodium","सोडियम","Na",["K","Fe","Au"]),
          ("potassium","पोटैशियम","K",["Na","Ca","Pb"]),
          ("iron","लोहा","Fe",["Au","Ag","Pb"]),
          ("gold","सोना","Au",["Ag","Fe","Cu"]),
          ("lead","सीसा","Pb",["Sn","Zn","Hg"])],
         'chemistry.metals_and_compounds.metal_properties_and_compounds')

    # 12 vitamin deficiency to disease
    addf(["Deficiency of {} causes which disease?","{} deficiency leads to which disease?","The disease caused by a lack of {} is:"],
         ["{} की कमी से कौन-सा रोग होता है?","{} की कमी किस रोग का कारण बनती है?","{} की कमी से रोग है:"],
         [("Vitamin A","विटामिन A","Night blindness",["Scurvy","Rickets","Beriberi"]),
          ("Vitamin B1","विटामिन B1","Beriberi",["Scurvy","Rickets","Night blindness"]),
          ("Vitamin C","विटामिन C","Scurvy",["Rickets","Beriberi","Night blindness"]),
          ("Vitamin D","विटामिन D","Rickets",["Scurvy","Beriberi","Night blindness"]),
          ("Vitamin K","विटामिन K","Excessive bleeding",["Scurvy","Rickets","Beriberi"])],
         'bio.health_and_disease.noncommunicable_diseases')

    # 13 disease to vitamin
    addf(["{} is caused by the deficiency of which vitamin?","Which vitamin deficiency results in {}?","The vitamin whose deficiency causes {} is:"],
         ["{} किस विटामिन की कमी से होता है?","{} रोग किस विटामिन की कमी से होता है?","{} के लिए जिम्मेदार विटामिन है:"],
         [("Night blindness","रतौंधी","Vitamin A",["Vitamin B1","Vitamin C","Vitamin D"]),
          ("Scurvy","स्कर्वी","Vitamin C",["Vitamin A","Vitamin B12","Vitamin D"]),
          ("Rickets","रिकेट्स","Vitamin D",["Vitamin A","Vitamin B1","Vitamin K"]),
          ("Beriberi","बेरीबेरी","Vitamin B1",["Vitamin C","Vitamin D","Vitamin K"]),
          ("Pernicious anaemia","घातक रक्ताल्पता","Vitamin B12",["Vitamin A","Vitamin C","Vitamin K"])],
         'bio.molecular_biology.biomolecules')

    # 14 planets
    addf(["Which planet is known as {}?","{} is the name given to which planet?","The planet called {} is:"],
         ["किस ग्रह को {} कहा जाता है?","{} किस ग्रह का नाम है?","{} किस ग्रह के लिए प्रयोग होता है?"],
         [("the Red Planet","लाल ग्रह","Mars",["Venus","Jupiter","Mercury"]),
          ("the largest planet","सबसे बड़ा ग्रह","Jupiter",["Saturn","Neptune","Earth"]),
          ("the Morning Star","भोर का तारा","Venus",["Mercury","Mars","Saturn"]),
          ("the Ringed Planet","वलय वाला ग्रह","Saturn",["Jupiter","Uranus","Neptune"]),
          ("the planet closest to the Sun","सूर्य के सबसे निकट ग्रह","Mercury",["Venus","Earth","Mars"])],
         'geography.astronomy.earth_and_universe')

    # 15 space missions
    addf(["{} is associated with which achievement?","Which achievement is linked with {}?","The main achievement of {} was:"],
         ["{} किस उपलब्धि से जुड़ा है?","{} किस उपलब्धि के लिए जाना जाता है?","{} की मुख्य उपलब्धि थी:"],
         [("Chandrayaan-3","चंद्रयान-3","Lunar landing",["Mars orbiter mission","Solar observation","Human spaceflight"]),
          ("Mangalyaan","मंगलयान","Mars orbiter mission",["Lunar landing","Solar observation","Human spaceflight"]),
          ("Aryabhata","आर्यभट्ट","First Indian satellite",["First Indian space station","First Indian astronaut","First Indian rocket"]),
          ("Gaganyaan","गगनयान","Human spaceflight",["Lunar landing","Mars orbiter mission","Solar observation"]),
          ("Aditya-L1","आदित्य-एल1","Solar observation",["Lunar landing","Mars orbiter mission","Human spaceflight"])],
         'geography.astronomy.earth_and_universe')

    # 16 constitutional articles
    addf(["Article {} of the Constitution deals with which subject?","Which right or provision is covered by Article {}?","The subject of Article {} is:"],
         ["संविधान का अनुच्छेद {} किस विषय से संबंधित है?","अनुच्छेद {} किस अधिकार या प्रावधान को प्रदान करता है?","अनुच्छेद {} का विषय है:"],
         [("14","14","Right to equality",["Right to freedom","Right against exploitation","Right to education"]),
          ("21","21","Right to life and personal liberty",["Right to equality","Right to constitutional remedies","Right to freedom of religion"]),
          ("32","32","Right to constitutional remedies",["Right to property","Right to education","Right to equality"]),
          ("44","44","Uniform Civil Code",["Fundamental duties","Right to life","Abolition of untouchability"]),
          ("51A","51A","Fundamental duties",["Fundamental rights","Directive principles","Emergency provisions"])],
         'polity.constitutional_framework.rights_directives_and_amendments')

    # 17 constitutional bodies and articles
    addf(["Under which Article is the {} established?","The {} is constituted under which Article?","The constitutional Article for the {} is:"],
         ["{} का गठन किस अनुच्छेद के अंतर्गत होता है?","{} किस अनुच्छेद से स्थापित है?","{} के लिए अनुच्छेद है:"],
         [("Election Commission","निर्वाचन आयोग","324",["148","315","280"]),
          ("Comptroller and Auditor General","नियंत्रक एवं महालेखापरीक्षक","148",["324","315","280"]),
          ("Union Public Service Commission","संघ लोक सेवा आयोग","315",["324","148","280"]),
          ("Finance Commission","वित्त आयोग","280",["324","148","315"]),
          ("Attorney General of India","भारत के महान्यायवादी","76",["324","148","280"])],
         'polity.constitutional_bodies.election_and_audit')

    # 18 first holders
    addf(["{} was the first holder of which post?","Which post was first held by {}?","The first position associated with {} is:"],
         ["{} किस पद के प्रथम धारक थे?","{} को कौन-सा प्रथम पद प्राप्त था?","{} का प्रथम पद है:"],
         [("Rajendra Prasad","राजेंद्र प्रसाद","First President of India",["First Prime Minister","First Law Minister","First Vice President"]),
          ("Pratibha Patil","प्रतिभा पाटिल","First woman President of India",["First woman Prime Minister","First woman Governor","First woman Speaker"]),
          ("Jawaharlal Nehru","जवाहरलाल नेहरू","First Prime Minister of India",["First President","First Home Minister","First Defence Minister"]),
          ("B.R. Ambedkar","बी.आर. आंबेडकर","First Law Minister of India",["First President","First Prime Minister","First Speaker"]),
          ("C. Rajagopalachari","सी. राजगोपालाचारी","First Indian Governor-General",["First President","First Vice President","First Chief Justice"])],
         'polity.union_executive.president_vice_president_and_prime_minister')

    # 19 event years
    addf(["In which year did the following event take place: {}?","Identify the year of the event: {}.","Which year is associated with the event {}?"],
         ["निम्नलिखित घटना किस वर्ष हुई: {}?","घटना का वर्ष पहचानिए: {}।","{} घटना किस वर्ष की है?"],
         [("the Jallianwala Bagh massacre","जलियाँवाला बाग हत्याकांड","1919",["1920","1857","1930"]),
          ("the Quit India Movement","भारत छोड़ो आंदोलन","1942",["1930","1939","1945"]),
          ("the Dandi March","दांडी मार्च","1930",["1919","1922","1942"]),
          ("the founding of the Indian National Congress","भारतीय राष्ट्रीय कांग्रेस की स्थापना","1885",["1857","1905","1919"]),
          ("the Battle of Plassey","प्लासी का युद्ध","1757",["1764","1857","1707"])],
         'history.freedom_movement.mass_movements')

    # 20 slogans
    addf(["Which leader gave the slogan '{}'?","The slogan '{}' is associated with which leader?","The author of the slogan '{}' is:"],
         ["'{}' का नारा किस नेता ने दिया?","'{}' नारा किस स्वतंत्रता सेनानी से जुड़ा है?","'{}' नारे के प्रणेता कौन हैं?"],
         [("Do or Die","करो या मरो","Mahatma Gandhi",["Subhas Chandra Bose","Bhagat Singh","Bal Gangadhar Tilak"]),
          ("Give me blood, and I will give you freedom","मुझे खून दो, मैं तुम्हें आज़ादी दूँगा","Subhas Chandra Bose",["Mahatma Gandhi","Lala Lajpat Rai","Jawaharlal Nehru"]),
          ("Inquilab Zindabad","इंकलाब जिंदाबाद","Bhagat Singh",["Mahatma Gandhi","Subhas Chandra Bose","Chandrashekhar Azad"]),
          ("Swaraj is my birthright","स्वराज्य मेरा जन्मसिद्ध अधिकार है","Bal Gangadhar Tilak",["Gopal Krishna Gokhale","Lala Lajpat Rai","Dadabhai Naoroji"]),
          ("Jai Jawan Jai Kisan","जय जवान जय किसान","Lal Bahadur Shastri",["Jawaharlal Nehru","Mahatma Gandhi","Sardar Patel"])],
         'history.freedom_movement.early_nationalism')

    # 21 places and states
    addf(["{} is located in which state?","In which state is {} situated?","The state where {} is found is:"],
         ["{} किस राज्य में स्थित है?","{} किस राज्य का प्रसिद्ध स्थल है?","{} का राज्य है:"],
         [("Wular Lake","वुलर झील","Jammu and Kashmir",["Himachal Pradesh","Uttarakhand","Sikkim"]),
          ("Kanchenjunga","कंचनजंगा","Sikkim",["Nepal","Uttarakhand","Arunachal Pradesh"]),
          ("Chilika Lake","चिल्का झील","Odisha",["Andhra Pradesh","West Bengal","Tamil Nadu"]),
          ("Rann of Kutch","कच्छ का रण","Gujarat",["Rajasthan","Maharashtra","Goa"]),
          ("Meenakshi Temple","मीनाक्षी मंदिर","Tamil Nadu",["Kerala","Karnataka","Andhra Pradesh"])],
         'geography.indian_geography.regions_and_features')

    # 22 minerals and places
    addf(["{} is famous for which mineral?","Which mineral is associated with {}?","The mineral for which {} is known is:"],
         ["{} किस खनिज के लिए प्रसिद्ध है?","{} में कौन-सा खनिज पाया जाता है?","{} का प्रमुख खनिज है:"],
         [("Dhanbad","धनबाद","Coal",["Gold","Mica","Petroleum"]),
          ("Kolar","कोलार","Gold",["Coal","Iron ore","Mica"]),
          ("Koderma","कोडरमा","Mica",["Gold","Petroleum","Coal"]),
          ("Digboi","डिगबोई","Petroleum",["Iron ore","Mica","Gold"]),
          ("Bailadila","बैलाडीला","Iron ore",["Coal","Gold","Petroleum"])],
         'geography.economic_geography.minerals_and_resources')

    # 23 leading crop producers
    addf(["Which state is the largest producer of {}?","{} production is highest in which state?","The leading producer of {} is:"],
         ["{} का सबसे बड़ा उत्पादक राज्य कौन-सा है?","{} उत्पादन में कौन-सा राज्य अग्रणी है?","{} का अग्रणी उत्पादक राज्य है:"],
         [("rice","चावल","West Bengal",["Punjab","Uttar Pradesh","Tamil Nadu"]),
          ("wheat","गेहूँ","Uttar Pradesh",["Punjab","Haryana","Madhya Pradesh"]),
          ("tea","चाय","Assam",["West Bengal","Tamil Nadu","Kerala"]),
          ("coffee","कॉफी","Karnataka",["Kerala","Tamil Nadu","Andhra Pradesh"]),
          ("cotton","कपास","Gujarat",["Maharashtra","Punjab","Rajasthan"])],
         'economy.indian_economy.agriculture_and_land_reforms')


    # 24 sports trophies
    addf(["{} is associated with which sport?","The trophy {} belongs to which game?","The game linked with {} is:"],
         ["{} किस खेल से संबंधित है?","{} किस खेल की ट्रॉफी है?","{} का खेल है:"],
         [("Ranji Trophy","रणजी ट्रॉफी","Cricket",["Hockey","Football","Tennis"]),
          ("Santosh Trophy","संतोष ट्रॉफी","Football",["Cricket","Hockey","Badminton"]),
          ("Thomas Cup","थॉमस कप","Badminton",["Tennis","Table Tennis","Squash"]),
          ("Davis Cup","डेविस कप","Tennis",["Badminton","Hockey","Cricket"]),
          ("Dronacharya Award","द्रोणाचार्य पुरस्कार","Coaching",["Cricket","Literature","Cinema"])],
         'general_awareness.sports.sports_gk')

    # 25 sportspersons
    addf(["{} is a famous player of which sport?","Which game does {} play?","The sport of {} is:"],
         ["{} किस खेल के प्रसिद्ध खिलाड़ी हैं?","{} कौन-सा खेल खेलते हैं?","{} का खेल है:"],
         [("Sachin Tendulkar","सचिन तेंदुलकर","Cricket",["Hockey","Football","Tennis"]),
          ("P.T. Usha","पी.टी. उषा","Athletics",["Swimming","Boxing","Badminton"]),
          ("Mary Kom","मैरी कॉम","Boxing",["Wrestling","Athletics","Shooting"]),
          ("Saina Nehwal","साइना नेहवाल","Badminton",["Tennis","Squash","Table Tennis"]),
          ("Viswanathan Anand","विश्वनाथन आनंद","Chess",["Cricket","Bridge","Carrom"])],
         'general_awareness.sports.sports_gk')

    # 26 headquarters
    addf(["Where is the headquarters of {}?","The headquarters of {} is located in which city?","The city hosting the headquarters of {} is:"],
         ["{} का मुख्यालय कहाँ है?","{} किस शहर में स्थित है?","{} का मुख्यालय है:"],
         [("the United Nations","संयुक्त राष्ट्र","New York",["Geneva","Paris","Vienna"]),
          ("the World Health Organization","विश्व स्वास्थ्य संगठन","Geneva",["New York","Paris","Rome"]),
          ("UNESCO","यूनेस्को","Paris",["Geneva","London","New York"]),
          ("SAARC","सार्क","Kathmandu",["New Delhi","Dhaka","Colombo"]),
          ("the International Monetary Fund","अंतर्राष्ट्रीय मुद्रा कोष","Washington DC",["New York","Geneva","London"])],
         'economy.international_economy.international_organizations')

    # 27 government schemes
    addf(["What benefit does the {} scheme provide?","The main objective of {} is:","{} was launched mainly for:"],
         ["{} योजना क्या प्रदान करती है?","{} का मुख्य उद्देश्य क्या है?","{} योजना मुख्य रूप से किस लिए शुरू की गई?"],
         [("MGNREGA","मनरेगा","100 days of guaranteed wage employment",["Health insurance cover","LPG connections","Financial inclusion"]),
          ("Ayushman Bharat","आयुष्मान भारत","Health insurance cover",["100 days of wage employment","LPG connections","Sanitation"]),
          ("Ujjwala Yojana","उज्ज्वला योजना","LPG connections",["Health insurance cover","Financial inclusion","Wage employment"]),
          ("Jan Dhan Yojana","जन धन योजना","Financial inclusion",["LPG connections","Health insurance cover","Sanitation"]),
          ("Swachh Bharat Mission","स्वच्छ भारत मिशन","Sanitation and cleanliness",["Financial inclusion","Health insurance cover","Wage employment"])],
         'economy.indian_economy.government_schemes')

    # 28 important days
    addf(["{} is observed on which date?","On which date is {} celebrated?","The date of {} is:"],
         ["{} किस तिथि को मनाया जाता है?","{} किस तारीख को मनाया जाता है?","{} की तारीख है:"],
         [("National Sports Day","राष्ट्रीय खेल दिवस","29 August",["29 July","29 September","5 August"]),
          ("World Environment Day","विश्व पर्यावरण दिवस","5 June",["5 July","15 June","22 April"]),
          ("National Science Day","राष्ट्रीय विज्ञान दिवस","28 February",["28 January","28 March","12 February"]),
          ("International Yoga Day","अंतर्राष्ट्रीय योग दिवस","21 June",["21 May","21 July","5 June"]),
          ("Independence Day","स्वतंत्रता दिवस","15 August",["26 January","2 October","14 August"])],
         'history.culture.arts_and_culture')

    # 29 defence equipment
    addf(["{} is which type of defence equipment?","What is {}?","The category of {} is:"],
         ["{} किस प्रकार का रक्षा उपकरण है?","{} क्या है?","{} की श्रेणी है:"],
         [("INS Vikrant","आईएनएस विक्रांत","Aircraft carrier",["Submarine","Fighter aircraft","Main battle tank"]),
          ("BRAHMOS","ब्रह्मोस","Supersonic cruise missile",["Aircraft carrier","Fighter aircraft","Main battle tank"]),
          ("Tejas","तेजस","Fighter aircraft",["Submarine","Cruise missile","Main battle tank"]),
          ("Arjun","अर्जुन","Main battle tank",["Aircraft carrier","Fighter aircraft","Submarine"]),
          ("Arihant","अरिहंत","Nuclear submarine",["Aircraft carrier","Fighter aircraft","Main battle tank"])],
         'economy.indian_economy.industry_and_development')

    # 30 institution years
    addf(["In which year was {} established?","{} was set up in which year?","The establishment year of {} is:"],
         ["{} की स्थापना किस वर्ष हुई?","{} किस वर्ष स्थापित हुआ?","{} का स्थापना वर्ष है:"],
         [("the Reserve Bank of India","भारतीय रिज़र्व बैंक","1935",["1949","1921","1955"]),
          ("the State Bank of India","भारतीय स्टेट बैंक","1955",["1956","1969","1949"]),
          ("NITI Aayog","नीति आयोग","2015",["2014","2016","2012"]),
          ("the Life Insurance Corporation of India","भारतीय जीवन बीमा निगम","1956",["1955","1961","1949"]),
          ("the Securities and Exchange Board of India","भारतीय प्रतिभूति और विनिमय बोर्ड","1988",["1992","1985","1990"])],
         'economy.financial_system.banking_and_credit')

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
        out.append(dict(p_id=f"rrb_ntpc_ga_s{s+1}_{i:02d}",qe=item['qe'],qh=item['qh'],oe=opts,oh=opts,a=idx,e=e,topic_tag=item['tag']))
    p=f"{OUT}/set{s+1}.json"
    json.dump(out,open(p,'w'),ensure_ascii=False,indent=2); open(p,'a').write('\n')
    print(p,len(out))
