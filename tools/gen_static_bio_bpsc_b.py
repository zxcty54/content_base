# -*- coding: utf-8 -*-
"""BPSC-style layered biology questions, part B: 8 per chapter."""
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
"endocrine.json": ("bio.human_physiology.endocrine_system", [
 ar("Insulin lowers blood glucose concentration.", "It promotes glucose uptake and storage in cells.", "इंसुलिन रक्त ग्लूकोज की मात्रा घटाता है।", "यह कोशिकाओं में ग्लूकोज के अवशोषण और संग्रहण को बढ़ावा देता है।", "EXPLAIN", "Insulin cells me glucose uptake aur glycogen storage badhata hai."),
 ar("Thyroxine regulates the basal metabolic rate.", "It is an iodine-containing hormone produced by the thyroid gland.", "थायरॉक्सिन मूल उपापचय दर नियंत्रित करता है।", "यह थायरॉइड ग्रंथि से बनने वाला आयोडीनयुक्त हॉर्मोन है।", "EXPLAIN", "Thyroxine iodine-containing hai aur metabolism stimulate karta hai."),
 ar("Adrenaline prepares the body for a fight-or-flight response.", "It increases heart rate, blood pressure and blood glucose.", "एड्रेनालिन शरीर को संघर्ष-या-पलायन प्रतिक्रिया के लिए तैयार करता है।", "यह हृदय गति, रक्तचाप और रक्त ग्लूकोज बढ़ाता है।", "EXPLAIN", "Emergency me adrenaline cardiac output aur energy availability badhata hai."),
 st("The pituitary gland is called the master gland.", "The pancreas has both endocrine and exocrine functions.", "पीयूष ग्रंथि को मुख्य ग्रंथि कहा जाता है।", "अग्न्याशय में अंत:स्रावी और बहि:स्रावी दोनों कार्य होते हैं।", "BOTH", "Pituitary other glands control karti hai; pancreas insulin aur digestive enzymes dono deta hai."),
 st("Diabetes insipidus is caused by insulin deficiency.", "Diabetes mellitus is caused by insulin deficiency or resistance.", "मधुमेह इन्सीपिडस इंसुलिन की कमी से होता है।", "मधुमेह मेलिटस इंसुलिन की कमी या प्रतिरोध से होता है।", "TWO", "Diabetes insipidus ADH deficiency se hota hai; mellitus insulin se related hai."),
 app("Why does iodine deficiency cause goitre?", "आयोडीन की कमी से घेंघा क्यों होता है?", "Reduced thyroxine synthesis leads to thyroid gland enlargement.", ["It increases insulin secretion", "It destroys the parathyroid", "It reduces adrenaline"], "Iodine thyroxine synthesis ke liye chahiye; deficiency par thyroid enlarge ho jati hai."),
 app("Why is the pituitary called the master gland?", "पीयूष ग्रंथि को मास्टर ग्रंथि क्यों कहा जाता है?", "It secretes hormones that control several other endocrine glands.", ["It is the largest gland", "It produces digestive enzymes", "It stores bile"], "Pituitary tropic hormones thyroid, adrenal, gonads etc. ko regulate karte hain."),
 app("Why does adrenaline increase the heart rate during stress?", "तनाव के समय एड्रेनालिन हृदय गति क्यों बढ़ाता है?", "It prepares the body for rapid action by increasing blood flow and energy supply.", ["It lowers blood pressure", "It promotes sleep", "It reduces breathing rate"], "Fight-or-flight response me oxygen/glucose delivery badhane ke liye heart rate badhta hai."),
]),
"excreatory.json": ("bio.human_physiology.excretory_system", [
 ar("The kidneys filter blood.", "Nephrons remove wastes and reabsorb useful substances.", "गुर्दे रक्त को छानते हैं।", "नेफ्रॉन अपशिष्ट निकालते हैं और उपयोगी पदार्थ पुन:अवशोषित करते हैं।", "EXPLAIN", "Nephron kidney ki functional unit hai; filtration aur reabsorption karta hai."),
 ar("ADH increases water reabsorption.", "It makes the collecting duct more permeable to water.", "ADH जल का पुन:अवशोषण बढ़ाता है।", "यह संग्राहक नलिका को जल के लिए अधिक पारगम्य बनाता है।", "EXPLAIN", "ADH collecting duct me aquaporins badhata hai, isliye water retention hota hai."),
 ar("Dialysis removes metabolic wastes from blood.", "It works as an artificial kidney when renal function fails.", "डायलिसिस रक्त से उपापचयी अपशिष्ट निकालता है।", "गुर्दे की कार्यक्षमता विफल होने पर यह कृत्रिम गुर्दे की तरह काम करता है।", "EXPLAIN", "Dialysis membrane se waste diffusion hota hai."),
 st("Urea is the main nitrogenous waste in humans.", "Ammonia is the main nitrogenous waste in many fishes.", "मनुष्यों में यूरिया मुख्य नाइट्रोजनयुक्त अपशिष्ट है।", "अनेक मछलियों में अमोनिया मुख्य नाइट्रोजनयुक्त अपशिष्ट है।", "BOTH", "Humans ureotelic; many fishes ammonotelic hote hain."),
 st("The liver produces bile.", "The kidneys produce urine.", "यकृत पित्त बनाता है।", "गुर्दे मूत्र बनाते हैं।", "BOTH", "Bile liver se; urine kidneys me banta hai."),
 app("Why does urine become concentrated when water intake is low?", "जल सेवन कम होने पर मूत्र सांद्र क्यों हो जाता है?", "ADH secretion rises and increases water reabsorption in the collecting duct.", ["The kidneys stop filtering blood", "More water is excreted", "Urea synthesis stops"], "Water deficit par ADH badhta hai, isliye concentrated urine banta hai."),
 app("Why are the kidneys important for long-term blood pressure regulation?", "दीर्घकालिक रक्तचाप नियंत्रण के लिए गुर्दे क्यों महत्वपूर्ण हैं?", "They regulate salt and water balance and secrete renin.", ["They produce red blood cells directly", "They store glycogen", "They digest proteins"], "Kidneys Na+/water balance aur renin-angiotensin system se BP regulate karte hain."),
 app("Why is dialysis needed in kidney failure?", "गुर्दे की विफलता में डायलिसिस क्यों आवश्यक है?", "It removes accumulated wastes and excess fluid that the kidneys can no longer excrete.", ["It produces new nephrons", "It synthesises urea", "It replaces the liver"], "Failed kidneys waste/fluid clear nahi kar paate; dialysis external filtration karta hai."),
]),
"genetics.json": ("bio.genetics.mendelian_inheritance", [
 ar("Mendel's law of segregation explains the separation of alleles.", "The two alleles of a gene separate during gamete formation.", "मेंडल का पृथक्करण नियम युग्मविकल्पियों के अलग होने की व्याख्या करता है।", "युग्मक निर्माण के समय जीन की दो युग्मविकल्पियाँ अलग हो जाती हैं।", "EXPLAIN", "Meiosis me homologous alleles separate hote hain, isliye gametes me one allele."),
 ar("DNA is the genetic material in most organisms.", "DNA carries hereditary information from one generation to the next.", "अधिकांश जीवों में DNA आनुवंशिक पदार्थ है।", "DNA एक पीढ़ी से दूसरी पीढ़ी तक आनुवंशिक सूचना ले जाता है।", "EXPLAIN", "DNA sequence genes encode karta hai aur inheritance ka basis hai."),
 ar("A dominant allele is expressed in a heterozygote.", "It masks the expression of the recessive allele.", "विषमयुग्मज में प्रभावी युग्मविकल्पी व्यक्त होती है।", "यह अप्रभावी युग्मविकल्पी की अभिव्यक्ति को दबा देती है।", "EXPLAIN", "Heterozygote me dominant allele ka phenotype dikhta hai."),
 st("Genotype refers to the genetic makeup of an organism.", "Phenotype refers to its observable characteristics.", "जीनोटाइप जीव की आनुवंशिक संरचना को दर्शाता है।", "फीनोटाइप उसके प्रेक्षणीय लक्षणों को दर्शाता है।", "BOTH", "Genotype alleles; phenotype observable traits."),
 st("All mutations are harmful.", "Some mutations provide a selective advantage.", "सभी उत्परिवर्तन हानिकारक होते हैं।", "कुछ उत्परिवर्तन चयनात्मक लाभ देते हैं।", "TWO", "Mutations neutral/beneficial bhi ho sakte hain; isliye statement 1 false."),
 app("Why do siblings from the same parents differ genetically?", "एक ही माता-पिता की संतान आनुवंशिक रूप से भिन्न क्यों होती हैं?", "Independent assortment and crossing over create new allele combinations.", ["They receive identical gametes", "Mutations occur only in siblings", "All alleles are dominant"], "Meiosis me recombination se each gamete genetically unique hota hai."),
 app("Why is sickle-cell anaemia inherited as a recessive disorder?", "सिकल-सेल एनीमिया एक अप्रभावी विकार के रूप में क्यों वंशानुगत होता है?", "The disease phenotype appears mainly when both copies of the mutant allele are present.", ["It is caused by a dominant allele", "It is infectious", "It is caused by vitamin deficiency"], "Recessive trait homozygous condition me express hota hai."),
 app("Why does the father determine the sex of a human child?", "मानव शिशु का लिंग पिता क्यों निर्धारित करता है?", "The father contributes either an X or a Y chromosome.", ["The mother contributes only Y", "Sex is determined by diet", "Both parents contribute Y"], "Mother always X deti hai; father X ya Y deta hai, isliye sex determination father par."),
]),
"misc.json": ("bio.biology.biology_basics", [
 ar("Fungi are heterotrophic.", "Fungi lack chlorophyll and cannot photosynthesise.", "कवक परपोषी हैं।", "कवक में क्लोरोफिल नहीं होता और वे प्रकाश संश्लेषण नहीं कर सकते।", "EXPLAIN", "Fungi organic matter absorb karte hain; chlorophyll absence ke karan heterotrophic hain."),
 ar("Lichens are symbiotic associations.", "A lichen consists of an alga and a fungus living together.", "लाइकेन सहजीवी संबंध हैं।", "लाइकेन शैवाल और कवक के साथ रहने से बनता है।", "EXPLAIN", "Alga food banata hai, fungus shelter/minerals deta hai."),
 ar("Bryophytes require water for sexual reproduction.", "Their male gametes are motile and swim to the egg.", "ब्रायोफाइट्स को लैंगिक प्रजनन के लिए जल चाहिए।", "उनके नर युग्मक गतिशील होते हैं और अंड तक तैरते हैं।", "EXPLAIN", "Motile sperm water medium me egg tak pahunchte hain."),
 st("Algae are autotrophic.", "Fungi are autotrophic.", "शैवाल स्वपोषी हैं।", "कवक स्वपोषी हैं।", "ONE", "Algae photosynthetic; fungi heterotrophic hain."),
 st("Lichens are sensitive indicators of air pollution.", "Mosses are bryophytes.", "लाइकेन वायु प्रदूषण के संवेदनशील सूचक हैं।", "मॉस ब्रायोफाइट्स हैं।", "BOTH", "Lichens SO2 ke liye sensitive; mosses bryophyte group me aate hain."),
 app("Why are fungi not classified as plants?", "कवक को पादपों में क्यों वर्गीकृत नहीं किया जाता?", "They lack chlorophyll and obtain food heterotrophically.", ["They have chlorophyll", "They perform photosynthesis", "They have no cell wall"], "Fungi me chlorophyll nahi; nutrition heterotrophic hai, isliye plants se separate kingdom."),
 app("Why are lichens used as pollution indicators?", "लाइकेन को प्रदूषण सूचक के रूप में क्यों प्रयोग किया जाता है?", "They absorb nutrients directly from air and are highly sensitive to sulphur dioxide.", ["They grow only in polluted water", "They produce sulphur dioxide", "They are unaffected by air quality"], "Air se direct absorption aur SO2 sensitivity ke karan lichens bioindicators hain."),
 app("Why are mosses mostly found in moist shaded places?", "मॉस अधिकतर नम छायादार स्थानों में क्यों पाए जाते हैं?", "They need water for fertilization and to avoid drying out.", ["They need strong sunlight for flowering", "They are aquatic animals", "They reproduce only by seeds"], "Water-dependent sperm movement aur desiccation sensitivity ke karan moist habitats chahiye."),
]),
"misc2.json": ("bio.biology.biology_basics", [
 ar("Bacteria are prokaryotes.", "They lack a true membrane-bound nucleus.", "बैक्टीरिया प्रोकैरियोट हैं।", "उनमें वास्तविक झिल्लीबद्ध केंद्रक नहीं होता।", "EXPLAIN", "Bacterial DNA nucleoid me hota hai, nuclear membrane ke bina."),
 ar("Viruses require a host cell to reproduce.", "They lack the machinery for independent metabolism and replication.", "वायरस को प्रजनन के लिए मेजबान कोशिका चाहिए।", "उनमें स्वतंत्र उपापचय और प्रतिकृति की मशीनरी नहीं होती।", "EXPLAIN", "Viruses host machinery hijack karte hain; outside inert hote hain."),
 ar("Protozoa are unicellular eukaryotes.", "Their cells contain membrane-bound organelles.", "प्रोटोजोआ एककोशिकीय यूकैरियोट हैं।", "उनकी कोशिकाओं में झिल्लीबद्ध अंगक होते हैं।", "EXPLAIN", "Protozoa me true nucleus aur organelles hote hain."),
 st("Yeast is a fungus.", "Mushroom is a fungus.", "यीस्ट एक कवक है।", "मशरूम एक कवक है।", "BOTH", "Yeast unicellular fungus; mushroom fruiting body of fungus."),
 st("All microorganisms cause disease.", "Some bacteria are useful in food production.", "सभी सूक्ष्मजीव रोग उत्पन्न करते हैं।", "कुछ बैक्टीरिया खाद्य उत्पादन में उपयोगी हैं।", "TWO", "Many microbes beneficial hain, jaise Lactobacillus curd banata hai."),
 app("Why is Lactobacillus used in curd formation?", "दही बनाने में लैक्टोबैसिलस का प्रयोग क्यों किया जाता है?", "It ferments lactose into lactic acid, which curdles milk proteins.", ["It produces alcohol only", "It fixes nitrogen", "It photosynthesises"], "Lactic acid fermentation se milk protein coagulate hota hai aur curd banti hai."),
 app("Why do RNA viruses mutate rapidly?", "RNA वायरस तेजी से उत्परिवर्तित क्यों होते हैं?", "RNA-dependent replication lacks efficient proofreading.", ["They have no genetic material", "They reproduce only sexually", "They contain DNA repair enzymes"], "RNA polymerase error rate high hoti hai, isliye mutations jaldi accumulate hote hain."),
 app("Why are protozoans important in aquatic food chains?", "जलीय खाद्य श्रृंखलाओं में प्रोटोजोआ क्यों महत्वपूर्ण हैं?", "Many are plankton that consume bacteria and are eaten by larger organisms.", ["They are primary producers", "They decompose all plastics", "They fix nitrogen in soil"], "Protozoan plankton microbial loop aur higher trophic levels ke beech link hain."),
]),
"nervous.json": ("bio.human_physiology.nervous_system", [
 ar("Neurons transmit electrical impulses.", "They convert stimuli into electrical and chemical signals.", "न्यूरॉन विद्युत आवेग संचारित करते हैं।", "वे उद्दीपन को विद्युत और रासायनिक संकेतों में बदलते हैं।", "EXPLAIN", "Neurons action potential aur neurotransmitters se signals transmit karte hain."),
 ar("The cerebrum controls voluntary actions.", "It is the largest part of the human brain.", "प्रमस्तिष्क स्वैच्छिक क्रियाओं को नियंत्रित करता है।", "यह मानव मस्तिष्क का सबसे बड़ा भाग है।", "EXPLAIN", "Cerebrum largest brain part hai aur voluntary motor/sensory functions control karta hai."),
 ar("Reflex actions are rapid.", "They are mediated by a reflex arc that may not involve the cerebral cortex.", "अनैच्छिक प्रतिवर्त क्रियाएँ तीव्र होती हैं।", "ये प्रतिवर्त चाप द्वारा होती हैं जिसमें प्रमस्तिष्क वल्कुट आवश्यक नहीं होता।", "EXPLAIN", "Reflex arc spinal cord level par quick response deta hai."),
 st("The cerebellum helps maintain balance and coordination.", "The medulla oblongata controls heartbeat and breathing.", "अनुमस्तिष्क संतुलन और समन्वय बनाए रखने में मदद करता है।", "मेडुला ऑब्लांगेटा हृदय गति और श्वसन नियंत्रित करता है।", "BOTH", "Cerebellum balance; medulla involuntary vital centres."),
 st("All nerves are motor nerves.", "Sensory nerves carry impulses toward the central nervous system.", "सभी तंत्रिकाएँ प्रेरक तंत्रिकाएँ हैं।", "संवेदी तंत्रिकाएँ आवेग केंद्रीय तंत्रिका तंत्र की ओर ले जाती हैं।", "TWO", "Sensory, motor aur mixed nerves hote hain; isliye statement 1 false."),
 app("Why is the reflex arc important for survival?", "उत्तरजीविता के लिए प्रतिवर्त चाप क्यों महत्वपूर्ण है?", "It produces a fast protective response before the brain processes the stimulus.", ["It stores memories", "It controls hormone secretion", "It produces antibodies"], "Quick withdrawal/response se injury se bachav hota hai."),
 app("Why is the myelin sheath important for nerve conduction?", "तंत्रिका चालन के लिए मायेलिन आवरण क्यों महत्वपूर्ण है?", "It insulates the axon and speeds up impulse conduction.", ["It produces neurotransmitters", "It stores glucose", "It connects muscles to bones"], "Saltatory conduction myelin nodes par hoti hai, isliye impulse fast travel karta hai."),
 app("Why does alcohol impair balance and coordination?", "शराब संतुलन और समन्वय को क्यों प्रभावित करती है?", "It affects the cerebellum, which coordinates movement and balance.", ["It destroys the spinal cord", "It increases cerebellum size", "It blocks all sensory nerves"], "Cerebellum par alcohol ka effect gait/balance ko disturb karta hai."),
]),
"reproduction.json": ("bio.human_physiology.reproductive_system", [
 ar("Fertilization restores the diploid chromosome number.", "It involves the fusion of two haploid gametes.", "निषेचन द्विगुणित गुणसूत्र संख्या बहाल करता है।", "इसमें दो अगुणित युग्मकों का संलयन होता है।", "EXPLAIN", "n + n = 2n; isliye zygote diploid hota hai."),
 ar("The placenta nourishes the developing fetus.", "It allows exchange of nutrients, oxygen and wastes between mother and fetus.", "अपरा विकासशील भ्रूण का पोषण करता है।", "यह माँ और भ्रूण के बीच पोषक तत्व, ऑक्सीजन और अपशिष्ट का आदान-प्रदान करता है।", "EXPLAIN", "Placenta maternal aur fetal blood ke beech exchange surface hai."),
 ar("Meiosis produces haploid gametes.", "It is a reduction division that halves the chromosome number.", "अर्धसूत्री विभाजन अगुणित युग्मक बनाता है।", "यह एक न्यूनकारी विभाजन है जो गुणसूत्र संख्या आधी कर देता है।", "EXPLAIN", "Meiosis I me homologous chromosomes separate hote hain, isliye ploidy halve hoti hai."),
 st("Testes produce sperm.", "Ovaries produce eggs.", "वृषण शुक्राणु बनाते हैं।", "अंडाशय अंडाणु बनाते हैं।", "BOTH", "Testes male gametes; ovaries female gametes produce karte hain."),
 st("All organisms reproduce sexually.", "Hydra reproduces by budding.", "सभी जीव लैंगिक प्रजनन करते हैं।", "हाइड्रा कलिका द्वारा प्रजनन करता है।", "TWO", "Asexual reproduction bhi common hai; hydra budding asexual example hai."),
 app("Why is meiosis important for sexual reproduction?", "लैंगिक प्रजनन के लिए अर्धसूत्री विभाजन क्यों महत्वपूर्ण है?", "It halves the chromosome number and generates genetic variation.", ["It doubles the chromosome number", "It produces identical clones", "It prevents fertilization"], "Haploid gametes aur recombination se variation aur stable ploidy maintain hoti hai."),
 app("Why is the placenta essential during pregnancy?", "गर्भावस्था में अपरा क्यों आवश्यक है?", "It supplies nutrients and oxygen and removes fetal wastes.", ["It produces sperm", "It stores amniotic fluid only", "It digests food for the mother"], "Placenta maternal-fetal exchange ka main organ hai."),
 app("Why must gametes be haploid?", "युग्मक अगुणित क्यों होने चाहिए?", "Fusion of two haploid gametes restores the diploid number in the zygote.", ["To double the chromosome number", "To prevent fertilization", "To make gametes diploid"], "Haploidy ensure karti hai ki fertilization ke baad normal diploid number bane."),
]),
"respiratory.json": ("bio.human_physiology.respiratory_system", [
 ar("Alveoli are the main site of gas exchange.", "Their walls are thin and richly supplied with capillaries.", "वायुकोष्ठ गैस विनिमय का मुख्य स्थल हैं।", "उनकी भित्ति पतली होती है और केशिकाओं से भरपूर होती है।", "EXPLAIN", "Thin alveolar wall aur dense capillaries diffusion ko efficient banate hain."),
 ar("The diaphragm helps in breathing.", "Its contraction flattens it and increases the thoracic cavity volume.", "डायफ्राम श्वसन में मदद करता है।", "इसका संकुचन इसे सपाट करता है और वक्ष गुहा का आयतन बढ़ाता है।", "EXPLAIN", "Diaphragm contract hone par thoracic volume badhta hai, inspiration hota hai."),
 ar("Haemoglobin transports oxygen.", "It binds oxygen in the lungs and releases it in tissues.", "हीमोग्लोबिन ऑक्सीजन का परिवहन करता है।", "यह फेफड़ों में ऑक्सीजन बाँधता है और ऊतकों में छोड़ता है।", "EXPLAIN", "Oxyhaemoglobin formation aur dissociation se O2 transport hota hai."),
 st("Inhalation brings oxygen into the lungs.", "Exhalation removes carbon dioxide from the body.", "श्वास लेना फेफड़ों में ऑक्सीजन लाता है।", "श्वास छोड़ना शरीर से कार्बन डाइऑक्साइड निकालता है।", "BOTH", "Inhalation O2 in; exhalation CO2 out."),
 st("Respiration and breathing are the same process.", "Cellular respiration occurs in mitochondria.", "श्वसन और साँस लेना एक ही प्रक्रिया है।", "कोशिकीय श्वसन माइटोकॉन्ड्रिया में होता है।", "TWO", "Breathing physical ventilation hai; respiration biochemical ATP production hai."),
 app("Why do alveoli have a large total surface area?", "वायुकोष्ठों का कुल पृष्ठ क्षेत्रफल बड़ा क्यों होता है?", "It allows efficient diffusion of oxygen and carbon dioxide.", ["It stores more blood", "It produces mucus", "It filters dust"], "Millions of alveoli surface area badhate hain, gas exchange fast hota hai."),
 app("Why does breathing rate increase during exercise?", "व्यायाम के दौरान श्वसन दर क्यों बढ़ जाती है?", "Muscles need more oxygen and produce more carbon dioxide.", ["The lungs shrink", "Haemoglobin decreases", "Alveoli stop working"], "Higher O2 demand aur CO2 removal ke liye ventilation badhti hai."),
 app("Why is smoking harmful to the respiratory system?", "धूम्रपान श्वसन तंत्र के लिए हानिकारक क्यों है?", "Tar damages alveoli and cilia, reducing gas exchange and clearance.", ["It increases alveolar surface area", "It improves cilia function", "It increases haemoglobin"], "Tar alveoli damage aur cilia paralysis karta hai, isliye COPD risk badhta hai."),
]),
"scientific_names.json": ("bio.taxonomy.classification", [
 ar("Binomial nomenclature uses a two-part name.", "The first part is the genus and the second is the species.", "द्विनाम पद्धति में दो भागों वाला नाम होता है।", "पहला भाग वंश और दूसरा भाग प्रजाति होता है।", "EXPLAIN", "Binomial name = genus + species epithet."),
 ar("Homo sapiens is the scientific name of humans.", "It follows binomial nomenclature.", "होमो सेपियन्स मनुष्य का वैज्ञानिक नाम है।", "यह द्विनाम पद्धति का पालन करता है।", "EXPLAIN", "Homo genus aur sapiens species epithet hai."),
 ar("Scientific names are universally understood.", "They are Latinised and follow international naming rules.", "वैज्ञानिक नाम सार्वभौमिक रूप से समझे जाते हैं।", "वे लैटिनकृत होते हैं और अंतरराष्ट्रीय नामकरण नियमों का पालन करते हैं।", "EXPLAIN", "ICZN/ICN rules ke karan names language-independent hote hain."),
 st("Mangifera indica is the scientific name of mango.", "Panthera tigris is the scientific name of tiger.", "मैंगीफेरा इंडिका आम का वैज्ञानिक नाम है।", "पैंथेरा टाइग्रिस बाघ का वैज्ञानिक नाम है।", "BOTH", "Mango = Mangifera indica; tiger = Panthera tigris."),
 st("Scientific names are printed in italics.", "The genus name begins with a capital letter.", "वैज्ञानिक नाम तिरछे अक्षरों में छापे जाते हैं।", "वंश का नाम बड़े अक्षर से शुरू होता है।", "BOTH", "Printed text me italics; genus capitalised, species lowercase."),
 app("Why are scientific names preferred over common names?", "सामान्य नामों की तुलना में वैज्ञानिक नाम क्यों पसंद किए जाते हैं?", "They provide a unique, universally accepted name for each species.", ["They are easier to pronounce", "They change with every language", "They apply to groups only"], "Common names region-wise different hote hain; scientific name unique aur stable hai."),
 app("What does 'indica' indicate in Mangifera indica?", "मैंगीफेरा इंडिका में 'इंडिका' क्या दर्शाता है?", "It is the species epithet.", ["It is the genus", "It is the family", "It is the author's name"], "Binomial name me second part species epithet hota hai."),
 app("Who is credited with developing binomial nomenclature?", "द्विनाम पद्धति के विकास का श्रेय किसे दिया जाता है?", "Carolus Linnaeus.", ["Charles Darwin", "Gregor Mendel", "Robert Hooke"], "Linnaeus ne Species Plantarum/Systema Naturae me binomial system systematic kiya."),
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
