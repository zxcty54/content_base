# -*- coding: utf-8 -*-
"""BPSC-style layered biology questions, part A: 8 per chapter."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "revision" / "static" / "biology"
AR_OPTS = [
    "Both A and R are true and R is the correct explanation of A.",
    "Both A and R are true but R is not the correct explanation of A.",
    "A is true but R is false.",
    "A is false but R is true.",
]
AR_MAP = {"EXPLAIN": 0, "BOTH_NOT": 1, "A_TRUE_R_FALSE": 2, "A_FALSE_R_TRUE": 3}
ST_OPTS = ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"]
ST_MAP = {"ONE": 0, "TWO": 1, "BOTH": 2, "NEITHER": 3}

def ar(a, r, ah, rh, code, exp):
    return ("AR", f"Assertion (A): {a}\nReason (R): {r}", f"अभिकथन (A): {ah}\nकारण (R): {rh}", code, exp)

def st(s1, s2, s1h, s2h, code, exp):
    qe = f"Consider the following statements:\n1. {s1}\n2. {s2}\nWhich of the statements given above is/are correct?"
    qh = f"निम्नलिखित कथनों पर विचार कीजिए:\n1. {s1h}\n2. {s2h}\nउपर्युक्त कथनों में से कौन-सा/से सही है/हैं?"
    return ("ST", qe, qh, code, exp)

def app(qe, qh, correct, pool, exp):
    return ("APP", qe, qh, correct, pool, exp)

CHAPTERS = {
"animal_kingdom.json": ("bio.taxonomy.animalia", [
 ar("Animals are heterotrophic.", "Animals cannot synthesise their own food by photosynthesis.", "जंतु परपोषी होते हैं।", "जंतु प्रकाश संश्लेषण द्वारा अपना भोजन नहीं बना सकते।", "EXPLAIN", "Animals ready-made organic food par depend karte hain; isliye heterotrophic hain."),
 ar("Sponges are multicellular animals with a canal system.", "Their bodies have pores through which water flows, helping filter food.", "स्पंज एक नालिका तंत्र वाले बहुकोशिकीय जंतु हैं।", "उनके शरीर में छिद्र होते हैं जिनसे जल बहकर भोजन छानने में मदद करता है।", "EXPLAIN", "Sponges me ostia aur osculum se water current banta hai; ye filter feeding karte hain."),
 ar("Insects have three pairs of legs.", "Insects are hexapods.", "कीटों में तीन जोड़ी पैर होते हैं।", "कीट षट्पाद होते हैं।", "EXPLAIN", "Hexapoda ka matlab six legs; isliye insects me three pairs hote hain."),
 st("Coelenterates possess cnidoblasts.", "Flatworms are acoelomate animals.", "सीलेंटरेटा में निडोब्लास्ट होते हैं।", "चपटे कृमि असीलोमेट जंतु हैं।", "BOTH", "Cnidoblasts stinging cells hain; flatworms me true coelom nahi hota."),
 st("All fishes are cold-blooded.", "All aquatic animals are fishes.", "सभी मछलियाँ शीतरक्तीय होती हैं।", "सभी जलीय जंतु मछलियाँ होते हैं।", "ONE", "Fishes cold-blooded hain, lekin whale, dolphin, octopus etc. aquatic animals fish nahi hain."),
 app("Why are sponges classified as animals even though they are sessile?", "स्पंज स्थिर होने पर भी जंतु क्यों वर्गीकृत किए जाते हैं?", "They are multicellular heterotrophs without a cell wall.", ["They perform photosynthesis", "They have a rigid cellulose cell wall", "They lack cells"], "Sponges multicellular, heterotrophic aur no cell wall; isliye animal kingdom me aate hain."),
 app("Why does an earthworm have moist skin?", "केंचुए की त्वचा नम क्यों रहती है?", "Gas exchange occurs through the moist skin by diffusion.", ["It absorbs food through the skin", "It prevents all water loss", "It helps in photosynthesis"], "Earthworm cutaneous respiration karta hai; moist skin se O2/CO2 diffusion hota hai."),
 app("Why are arthropods the most species-rich animal group?", "आर्थ्रोपोडा सबसे अधिक प्रजातियों वाला जंतु समूह क्यों है?", "They have a tough exoskeleton, jointed appendages and diverse body plans.", ["They are all aquatic", "They lack segmentation", "They reproduce only asexually"], "Exoskeleton protection aur jointed legs ne arthropods ko many habitats me successful banaya."),
]),
"animal_kingdom2.json": ("bio.taxonomy.animalia", [
 ar("Mammals have mammary glands.", "Mammary glands nourish the young with milk.", "स्तनधारियों में दुग्ध ग्रंथियाँ होती हैं।", "दुग्ध ग्रंथियाँ शिशुओं को दूध से पोषण देती हैं।", "EXPLAIN", "Mammary glands milk produce karti hain, jo mammalian character hai."),
 ar("Birds have hollow bones.", "Hollow bones reduce body weight and help in flight.", "पक्षियों की हड्डियाँ खोखली होती हैं।", "खोखली हड्डियाँ शरीर का भार घटाकर उड़ान में मदद करती हैं।", "EXPLAIN", "Pneumatic bones lightweight hote hain, isliye flight ke liye adaptive advantage dete hain."),
 ar("Amphibians can exchange gases through their skin.", "Their skin is moist and highly vascular.", "उभयचर अपनी त्वचा से गैसों का आदान-प्रदान कर सकते हैं।", "उनकी त्वचा नम और रक्तवाहिकाओं से भरपूर होती है।", "EXPLAIN", "Moist vascular skin cutaneous respiration ko possible banati hai."),
 st("Reptiles have dry, scaly skin.", "Amphibians have moist skin.", "सरीसृपों की त्वचा शुष्क और शल्कीय होती है।", "उभयचरों की त्वचा नम होती है।", "BOTH", "Reptile skin dry/scaly; amphibian skin moist."),
 st("All mammals give birth to live young ones.", "Platypus is a mammal.", "सभी स्तनधारी जीवित शिशुओं को जन्म देते हैं।", "प्लैटिपस एक स्तनधारी है।", "TWO", "Platypus mammal hai lekin egg-laying monotreme hai; isliye statement 1 false."),
 app("Why are amphibians highly sensitive to water pollution?", "उभयचर जल प्रदूषण के प्रति अत्यधिक संवेदनशील क्यों होते हैं?", "Their permeable skin allows water-soluble pollutants to enter easily.", ["They drink large amounts of water", "They have scales that absorb toxins", "They respire only through lungs"], "Permeable skin se pollutants directly absorb ho sakte hain, isliye amphibians bioindicators hain."),
 app("Why do birds have air sacs in addition to lungs?", "पक्षियों में फेफड़ों के अतिरिक्त वायु कोष क्यों होते हैं?", "Air sacs increase respiratory efficiency and reduce body density for flight.", ["They store food", "They produce milk", "They filter blood"], "Air sacs unidirectional airflow aur lightweight body me help karte hain."),
 app("Why is a whale classified as a mammal and not a fish?", "व्हेल को मछली नहीं बल्कि स्तनधारी क्यों माना जाता है?", "It breathes through lungs, has mammary glands and is warm-blooded.", ["It has gills and scales", "It lays eggs in water", "It is cold-blooded"], "Whale ke paas lungs, mammary glands aur warm-blooded physiology hoti hai."),
]),
"applied_bio.json": ("bio.biotechnology.biotechnology_applications", [
 ar("Vermicompost is an organic manure.", "Earthworms decompose organic waste into nutrient-rich castings.", "वर्मीकम्पोस्ट एक जैविक खाद है।", "केंचुए जैविक कचरे को पोषक तत्वों से भरपूर कास्टिंग में बदलते हैं।", "EXPLAIN", "Earthworms organic matter decompose karke vermicompost banate hain."),
 ar("Hydroponics grows plants without soil.", "A nutrient-rich water solution supplies essential minerals to the roots.", "हाइड्रोपोनिक्स बिना मिट्टी के पौधे उगाता है।", "पोषक तत्वों से भरपूर जल घोल जड़ों को आवश्यक खनिज पहुँचाता है।", "EXPLAIN", "Soil ke bina mineral solution plant growth support karta hai."),
 ar("Tissue culture can produce genetically identical plants.", "Somatic plant cells can be induced to form whole plants under sterile conditions.", "ऊतक संवर्धन आनुवंशिक रूप से समान पौधे बना सकता है।", " sterile परिस्थितियों में somatic plant cells se पूरा पौधा बनाया जा सकता है।", "EXPLAIN", "Totipotency ke karan single cell/tissue se clone plants ban sakte hain."),
 st("Biofertilizers contain living microorganisms.", "Rhizobium fixes atmospheric nitrogen in legume root nodules.", "जैव उर्वरकों में जीवित सूक्ष्मजीव होते हैं।", "राइजोबियम फलीदार पौधों की जड़ गाँठों में वायुमंडलीय नाइट्रोजन स्थिरीकरण करता है।", "BOTH", "Biofertilizers living microbes; Rhizobium symbiotic N-fixer hai."),
 st("All biopesticides are synthetic chemicals.", "Neem extract is used as a biopesticide.", "सभी जैव कीटनाशक संश्लेषित रसायन हैं।", "नीम का अर्क जैव कीटनाशक के रूप में प्रयोग होता है।", "TWO", "Biopesticides natural hote hain; neem ek example hai, isliye statement 1 false."),
 app("Why are biofertilizers preferred over excessive chemical fertilizers?", "अत्यधिक रासायनिक उर्वरकों की तुलना में जैव उर्वरकों को क्यों प्राथमिकता दी जाती है?", "They improve soil health and reduce chemical pollution.", ["They kill all soil microbes", "They increase soil salinity", "They provide no nutrients"], "Biofertilizers nutrients available karte hain aur soil ecology improve karte hain."),
 app("Why is grafting used in horticulture?", "बागवानी में ग्राफ्टिंग का प्रयोग क्यों किया जाता है?", "It combines a disease-resistant rootstock with a desirable scion.", ["It produces new species by hybridization", "It makes plants sterile", "It replaces photosynthesis"], "Rootstock ki hardiness aur scion ke good fruit qualities combine hoti hain."),
 app("Why is apiculture important beyond honey production?", "शहद उत्पादन के अलावा मधुमक्खी पालन क्यों महत्वपूर्ण है?", "Bees pollinate many crops and improve yields.", ["Bees fix nitrogen", "Bees produce antibiotics", "Bees decompose waste"], "Pollination ecosystem service hai; apiculture crop productivity badhata hai."),
]),
"bio_basics.json": ("bio.biology.biology_basics", [
 ar("The cell is the structural and functional unit of life.", "All living organisms are made of one or more cells.", "कोशिका जीवन की संरचनात्मक और कार्यात्मक इकाई है।", "सभी जीव एक या अधिक कोशिकाओं से बने होते हैं।", "EXPLAIN", "Cell theory ke hisaab se cell basic unit hai aur sab organisms cells se bane hain."),
 ar("Viruses are acellular.", "Viruses lack a cellular organisation and independent metabolism.", "वायरस अकोशिकीय हैं।", "वायरस में कोशिकीय संरचना और स्वतंत्र उपापचय नहीं होता।", "EXPLAIN", "Viruses me cell membrane/organelles nahi hote; host cell machinery use karte hain."),
 ar("Homeostasis maintains a stable internal environment.", "Feedback mechanisms correct deviations from the set point.", "समस्थैतिकता स्थिर आंतरिक वातावरण बनाए रखती है।", "प्रतिपुष्टि तंत्र निर्धारित बिंदु से विचलन को ठीक करते हैं।", "EXPLAIN", "Negative feedback se temperature, pH, glucose etc. stable rehte hain."),
 st("Prokaryotes lack a membrane-bound nucleus.", "Eukaryotes contain membrane-bound organelles.", "प्रोकैरियोट में झिल्लीबद्ध केंद्रक नहीं होता।", "यूकैरियोट में झिल्लीबद्ध अंगक होते हैं।", "BOTH", "Prokaryotes me true nucleus nahi; eukaryotes me membrane-bound organelles hain."),
 st("All bacteria are harmful.", "Some bacteria fix atmospheric nitrogen.", "सभी बैक्टीरिया हानिकारक हैं।", "कुछ बैक्टीरिया वायुमंडलीय नाइट्रोजन स्थिरीकरण करते हैं।", "TWO", "Many bacteria useful hain, jaise Rhizobium nitrogen fixation karta hai."),
 app("Why are viruses considered not fully living outside a host?", "मेजबान के बाहर वायरस को पूर्ण रूप से जीवित क्यों नहीं माना जाता?", "They cannot reproduce or carry out metabolism independently.", ["They contain no nucleic acid", "They are always multicellular", "They photosynthesise"], "Viruses host cell ke andar hi replicate karte hain; outside inert particles jaise hote hain."),
 app("Why is binomial nomenclature useful?", "द्विनाम पद्धति क्यों उपयोगी है?", "It gives every species a unique two-part scientific name understood worldwide.", ["It gives every organism the same name", "It replaces classification", "It applies only to animals"], "Genus + species name universal hota hai, isliye confusion kam hoti hai."),
 app("Why is water essential for life?", "जल जीवन के लिए आवश्यक क्यों है?", "It acts as a solvent, transport medium and participant in metabolic reactions.", ["It is a universal solute", "It prevents all chemical reactions", "It is a non-polar gas"], "Water polar solvent hai; transport, temperature regulation aur hydrolysis reactions me role hai."),
]),
"botony.json": ("bio.botany.photosynthesis", [
 ar("Photosynthesis occurs in chloroplasts.", "Chlorophyll in chloroplasts absorbs light energy.", "प्रकाश संश्लेषण क्लोरोप्लास्ट में होता है।", "क्लोरोप्लास्ट में क्लोरोफिल प्रकाश ऊर्जा अवशोषित करता है।", "EXPLAIN", "Chloroplast me chlorophyll light absorb karke photosynthesis drive karta hai."),
 ar("Stomata regulate gas exchange in leaves.", "Guard cells open and close the stomatal pore.", "पत्तियों में रंध्र गैस विनिमय नियंत्रित करते हैं।", "रक्षक कोशिकाएँ रंध्र छिद्र को खोलती और बंद करती हैं।", "EXPLAIN", "Guard cells ki turgor change se stomata open/close hote hain."),
 ar("Xylem transports water upward in plants.", "Transpiration pull creates a negative pressure that draws water up.", "जाइलम पौधों में जल को ऊपर ले जाता है।", "वाष्पोत्सर्जन खिंचाव ऋणात्मक दाब बनाकर जल को ऊपर खींचता है।", "EXPLAIN", "Transpiration pull xylem sap ko upward move karata hai."),
 st("Photosynthesis releases oxygen.", "Cellular respiration releases carbon dioxide.", "प्रकाश संश्लेषण ऑक्सीजन छोड़ता है।", "कोशिकीय श्वसन कार्बन डाइऑक्साइड छोड़ता है।", "BOTH", "Photosynthesis O2 release; respiration CO2 release."),
 st("Chlorophyll is a green pigment.", "Fungi are autotrophic organisms.", "क्लोरोफिल एक हरा वर्णक है।", "कवक स्वपोषी जीव हैं।", "ONE", "Chlorophyll green; fungi heterotrophic hain, autotrophic nahi."),
 app("Why do plants wilt when they lose more water than they absorb?", "जब पौधे जल अवशोषण से अधिक खो देते हैं तो मुरझा क्यों जाते हैं?", "Loss of turgor pressure makes cells flaccid.", ["Chlorophyll is destroyed permanently", "Xylem becomes empty of air", "Roots stop respiring"], "Water loss se turgor pressure ghatta hai; cells flaccid hone se wilting hoti hai."),
 app("Why do most leaves appear green?", "अधिकांश पत्तियाँ हरी क्यों दिखाई देती हैं?", "Chlorophyll absorbs red and blue light and reflects green light.", ["They absorb all wavelengths equally", "They reflect ultraviolet light only", "They contain no pigments"], "Chlorophyll green wavelength reflect karta hai, isliye leaves green dikhti hain."),
 app("Why is transpiration considered useful despite water loss?", "जल हानि के बावजूद वाष्पोत्सर्जन को उपयोगी क्यों माना जाता है?", "It helps pull water and minerals upward and cools the plant.", ["It produces glucose directly", "It prevents photosynthesis", "It stops root absorption"], "Transpiration pull and evaporative cooling plant ke liye beneficial hain."),
]),
"cell.json": ("bio.cell_biology.cell_structure", [
 ar("Mitochondria are called the powerhouse of the cell.", "They produce ATP through cellular respiration.", "माइटोकॉन्ड्रिया को कोशिका का ऊर्जा गृह कहा जाता है।", "वे कोशिकीय श्वसन द्वारा ATP बनाते हैं।", "EXPLAIN", "ATP energy currency hai; mitochondria oxidative phosphorylation se ATP banate hain."),
 ar("Ribosomes are the site of protein synthesis.", "They translate mRNA into polypeptide chains.", "राइबोसोम प्रोटीन संश्लेषण का स्थल हैं।", "वे mRNA को पॉलीपेप्टाइड श्रृंखला में अनुवादित करते हैं।", "EXPLAIN", "Translation ribosomes par hota hai."),
 ar("Plant cells have a large central vacuole.", "The vacuole maintains turgor pressure and stores solutes.", "पादप कोशिकाओं में बड़ी केंद्रीय रिक्तिका होती है।", "रिक्तिका टर्गर दाब बनाए रखती है और विलेय संग्रह करती है।", "EXPLAIN", "Central vacuole water/solutes store karke cell turgidity maintain karti hai."),
 st("Prokaryotic cells lack mitochondria.", "Eukaryotic cells have a membrane-bound nucleus.", "प्रोकैरियोटिक कोशिकाओं में माइटोकॉन्ड्रिया नहीं होते।", "यूकैरियोटिक कोशिकाओं में झिल्लीबद्ध केंद्रक होता है।", "BOTH", "Prokaryotes me membrane-bound organelles nahi; eukaryotes me nucleus hota hai."),
 st("Cell wall is present in animal cells.", "Chloroplasts are present in plant cells.", "जंतु कोशिकाओं में कोशिका भित्ति होती है।", "पादप कोशिकाओं में क्लोरोप्लास्ट होते हैं।", "TWO", "Animal cells me cell wall nahi; plant cells me chloroplast hote hain."),
 app("Why do muscle cells contain many mitochondria?", "मांसपेशी कोशिकाओं में अनेक माइटोकॉन्ड्रिया क्यों होते हैं?", "They require large amounts of ATP for contraction.", ["They store genetic material", "They photosynthesise", "They digest food outside the cell"], "Muscle contraction high energy demand rakhta hai, isliye mitochondria abundant hote hain."),
 app("Why are root hair cells long and narrow?", "मूल रोम कोशिकाएँ लंबी और संकरी क्यों होती हैं?", "They increase surface area for water and mineral absorption.", ["They store chlorophyll", "They reduce transpiration", "They produce hormones only"], "Elongated shape se surface area-to-volume ratio badhta hai, absorption efficient hota hai."),
 app("Why is the plasma membrane called selectively permeable?", "प्लाज्मा झिल्ली को चयनात्मक पारगम्य क्यों कहा जाता है?", "It allows some substances to pass while restricting others.", ["It allows all substances freely", "It is completely impermeable", "It is made only of proteins"], "Membrane transport proteins/lipid bilayer specific molecules ko pass karate hain."),
]),
"circulatory.json": ("bio.human_physiology.circulatory_system", [
 ar("Arteries carry blood away from the heart.", "Arteries have thick, elastic walls to withstand pressure.", "धमनियाँ हृदय से रक्त को दूर ले जाती हैं।", "धमनियों की भित्ति मोटी और लोचदार होती है जो दाब सहन करती है।", "EXPLAIN", "Arteries high-pressure blood carry karti hain, isliye thick elastic walls."),
 ar("Capillaries are the site of exchange of materials.", "Their walls are one cell thick and blood flows slowly through them.", "केशिकाएँ पदार्थों के आदान-प्रदान का स्थल हैं।", "उनकी भित्ति एक कोशिका मोटी होती है और रक्त धीमे बहता है।", "EXPLAIN", "Thin walls aur slow flow diffusion ko efficient banate hain."),
 ar("Platelets help in blood clotting.", "They release factors that initiate the clotting cascade.", "प्लेटलेट्स रक्त के थक्के बनने में मदद करते हैं।", "वे थक्का बनाने की प्रक्रिया शुरू करने वाले कारक छोड़ते हैं।", "EXPLAIN", "Platelets clotting factors release karke fibrin formation initiate karte hain."),
 st("The left ventricle has the thickest muscular wall.", "Veins contain valves to prevent backflow.", "बायाँ निलय सबसे मोटी पेशीय भित्ति वाला होता है।", "शिराओं में रक्त के वापस बहने से रोकने के लिए वाल्व होते हैं।", "BOTH", "Left ventricle systemic circulation pump karta hai; veins me valves hote hain."),
 st("All arteries carry oxygenated blood.", "The pulmonary artery carries deoxygenated blood.", "सभी धमनियाँ ऑक्सीजनयुक्त रक्त ले जाती हैं।", "फुफ्फुसीय धमनी विऑक्सीजनित रक्त ले जाती है।", "TWO", "Pulmonary artery deoxygenated blood lungs tak le jati hai; isliye statement 1 false."),
 app("Why does the left ventricle have a thicker wall than the right ventricle?", "बाएँ निलय की भित्ति दाएँ निलय से मोटी क्यों होती है?", "It pumps blood at high pressure into the systemic circulation.", ["It pumps blood only to the lungs", "It stores blood", "It produces blood cells"], "Systemic circulation ke liye high pressure chahiye, isliye left ventricle muscular hai."),
 app("Why do veins have valves?", "शिराओं में वाल्व क्यों होते हैं?", "They prevent the backflow of blood toward the tissues.", ["They increase blood pressure", "They filter blood", "They produce platelets"], "Low-pressure veins me valves blood ko heart ki taraf one-way flow me rakhte hain."),
 app("Why is double circulation important in mammals?", "स्तनधारियों में दोहरा परिसंचरण क्यों महत्वपूर्ण है?", "It separates oxygenated and deoxygenated blood for efficient oxygen supply.", ["It mixes oxygenated and deoxygenated blood", "It eliminates the need for lungs", "It slows down circulation"], "Two circuits ki wajah se tissues ko fully oxygenated blood milta hai."),
]),
"digestive.json": ("bio.human_physiology.digestive_system", [
 ar("Bile emulsifies fats.", "Bile salts break large fat droplets into smaller droplets.", "पित्त वसाओं का पायसीकरण करता है।", "पित्त लवण बड़ी वसा बूँदों को छोटी बूँदों में तोड़ते हैं।", "EXPLAIN", "Emulsification se lipase ke liye surface area badhta hai."),
 ar("Villi increase the absorptive surface of the small intestine.", "Villi are finger-like projections of the intestinal lining.", "विली छोटी आंत की अवशोषण सतह बढ़ाती हैं।", "विली आंत की परत से निकली उँगली जैसी संरचनाएँ हैं।", "EXPLAIN", "Finger-like villi surface area ko kaafi badha deti hain."),
 ar("Pepsin digests proteins in the stomach.", "Pepsin works best in a strongly acidic environment.", "पेप्सिन पेट में प्रोटीन का पाचन करता है।", "पेप्सिन अत्यधिक अम्लीय वातावरण में सर्वोत्तम काम करता है।", "EXPLAIN", "Stomach HCl low pH deta hai, jo pepsin ki activity ke liye zaroori hai."),
 st("Saliva contains amylase.", "Trypsin digests proteins.", "लार में एमाइलेज होता है।", "ट्रिप्सिन प्रोटीन का पाचन करता है।", "BOTH", "Salivary amylase starch; trypsin pancreatic protease hai."),
 st("Most absorption occurs in the large intestine.", "Villi are present in the small intestine.", "अधिकांश अवशोषण बड़ी आंत में होता है।", "विली छोटी आंत में होती हैं।", "TWO", "Nutrient absorption mainly small intestine me hota hai; large intestine water absorption karta hai."),
 app("Why does the stomach not digest its own lining?", "पेट अपनी ही परत को क्यों नहीं पचाता?", "A thick mucus layer protects the stomach wall from acid and pepsin.", ["The stomach has no proteins", "Pepsin is inactive in the stomach", "The stomach lining is made of cellulose"], "Mucus barrier acid/pepsin se protection deta hai; damage se ulcer ho sakta hai."),
 app("Why is bile stored in the gallbladder?", "पित्त को पित्ताशय में क्यों संग्रहित किया जाता है?", "It concentrates bile and releases it when fatty food enters the duodenum.", ["It produces bile", "It absorbs bile", "It converts bile into glucose"], "Gallbladder bile store/concentrate karta hai aur fat ingestion par release karta hai."),
 app("Why is roughage important in the diet?", "आहार में रुक्षांश क्यों महत्वपूर्ण है?", "It adds bulk, helps peristalsis and prevents constipation.", ["It provides most calories", "It is fully digested in the stomach", "It replaces vitamins"], "Fibre digest nahi hota; gut motility aur water retention me help karta hai."),
]),
"disease.json": ("bio.health_and_disease.infectious_diseases", [
 ar("Malaria is transmitted by the female Anopheles mosquito.", "The mosquito bite introduces Plasmodium parasites into the blood.", "मलेरिया मादा एनोफिलीज मच्छर द्वारा फैलता है।", "मच्छर के काटने से प्लाज्मोडियम परजीवी रक्त में प्रवेश करते हैं।", "EXPLAIN", "Female Anopheles Plasmodium sporozoites transmit karti hai."),
 ar("Tuberculosis is caused by a bacterium.", "Mycobacterium tuberculosis infects the lungs.", "क्षय रोग बैक्टीरिया से होता है।", "माइकोबैक्टीरियम ट्यूबरकुलोसिस फेफड़ों को संक्रमित करता है।", "EXPLAIN", "TB ka causative agent M. tuberculosis hai."),
 ar("Vaccines provide immunity.", "They stimulate the body to produce antibodies and memory cells.", "टीके प्रतिरक्षा प्रदान करते हैं।", "वे शरीर को प्रतिरक्षी और स्मृति कोशिकाएँ बनाने के लिए उत्तेजित करते हैं।", "EXPLAIN", "Vaccine weakened/inactivated antigen se adaptive immune memory banata hai."),
 st("AIDS is caused by a virus.", "Antibiotics are effective against viruses.", "एड्स एक वायरस से होता है।", "एंटीबायोटिक्स वायरस के विरुद्ध प्रभावी होते हैं।", "ONE", "AIDS HIV se hota hai; antibiotics bacteria par kaam karte hain, viruses par nahi."),
 st("Dengue is transmitted by Aedes mosquitoes.", "Cholera is a water-borne disease.", "डेंगू एडीज मच्छरों द्वारा फैलता है।", "हैजा जलजनित रोग है।", "BOTH", "Aedes dengue; cholera contaminated water/food se."),
 app("Why do antibiotics not cure the common cold?", "सामान्य सर्दी-जुकाम एंटीबायोटिक्स से क्यों ठीक नहीं होता?", "The common cold is usually viral, and antibiotics target bacteria.", ["Antibiotics are too weak", "Cold is caused by a fungus", "Antibiotics destroy antibodies"], "Viruses ke paas bacterial cell wall/targets nahi hote, isliye antibiotics ineffective hain."),
 app("Why is ORS given in diarrhoea?", "दस्त में ORS क्यों दिया जाता है?", "It replaces lost water and electrolytes.", ["It stops all digestion", "It provides antibiotics", "It increases fever"], "ORS glucose-salt solution se dehydration aur electrolyte loss correct hota hai."),
 app("Why is BCG vaccine given to infants?", "शिशुओं को BCG टीका क्यों दिया जाता है?", "It provides protection against severe forms of tuberculosis.", ["It prevents malaria", "It cures AIDS", "It provides vitamin D"], "BCG M. tuberculosis ke against partial immunity build karta hai."),
]),
}

def add_questions(path, tag, specs):
    data = json.loads(path.read_text(encoding="utf-8"))
    seen = {q["qe"].strip().lower() for q in data}
    added = 0
    for i, spec in enumerate(specs):
        if spec[0] in ("AR", "ST"):
            _, qe, qh, code, exp = spec
            if spec[0] == "AR":
                correct = AR_OPTS[AR_MAP[code]]
                pool = [x for x in AR_OPTS if x != correct]
            else:
                correct = ST_OPTS[ST_MAP[code]]
                pool = [x for x in ST_OPTS if x != correct]
            key = (len(data) + i) % 4
            opts = pool[:key] + [correct] + pool[key:]
        else:
            _, qe, qh, correct, pool, exp = spec
            pool = list(dict.fromkeys(pool))
            assert correct not in pool, (qe, correct)
            key = (len(data) + i) % 4
            opts = pool[:key] + [correct] + pool[key:]
        assert len(opts) == 4 and len(set(opts)) == 4, (qe, opts)
        if qe.strip().lower() in seen:
            continue
        data.append({"qe": qe, "qh": qh, "o": opts, "a": key, "e": exp, "topic_tag": tag})
        seen.add(qe.strip().lower())
        added += 1
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return len(data), added

if __name__ == "__main__":
    for fn, (tag, specs) in CHAPTERS.items():
        total, added = add_questions(BASE / fn, tag, specs)
        print(fn, total, "+", added)
