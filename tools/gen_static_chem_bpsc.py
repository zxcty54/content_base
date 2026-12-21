# -*- coding: utf-8 -*-
"""BPSC-style layered chemistry questions: 3 AR + 2 statement + 3 application per chapter."""
import json, random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "revision" / "static" / "chemistry"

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
"acidbase.json": ("chemistry.acids_bases.acids_bases_salts", [
 ar("A solution with pH 3 is acidic.", "pH is the negative logarithm of hydrogen-ion concentration.", "pH 3 वाला विलयन अम्लीय होता है।", "pH हाइड्रोजन आयन सांद्रता का ऋणात्मक लघुगणक है।", "EXPLAIN", "pH 7 se kam acidic hota hai; pH = -log[H+]."),
 ar("Baking soda is used as an antacid.", "Sodium bicarbonate is basic and neutralises excess hydrochloric acid.", "बेकिंग सोडा प्रति-अम्ल के रूप में प्रयोग होता है।", "सोडियम बाइकार्बोनेट क्षारीय है और अतिरिक्त हाइड्रोक्लोरिक अम्ल को उदासीन करता है।", "EXPLAIN", "NaHCO3 pet ke excess HCl ko neutralise karke CO2 deta hai."),
 ar("Pure water is neutral.", "At 25°C, the concentrations of H+ and OH- in pure water are equal.", "शुद्ध जल उदासीन होता है।", "25°C पर शुद्ध जल में H+ और OH- की सांद्रता बराबर होती है।", "EXPLAIN", "Neutrality ka matlab [H+] = [OH-]; pure water me dono 10^-7 M hote hain."),
 st("Lemon juice turns blue litmus red.", "Soap solution turns red litmus blue.", "नींबू का रस नीले लिटमस को लाल करता है।", "साबुन का विलयन लाल लिटमस को नीला करता है।", "BOTH", "Lemon acidic aur soap basic hai; litmus test dono ko confirm karta hai."),
 st("All acids contain hydrogen.", "All hydrogen-containing compounds are acids.", "सभी अम्लों में हाइड्रोजन होता है।", "हाइड्रोजन युक्त सभी यौगिक अम्ल होते हैं।", "ONE", "Acids me H hota hai, lekin CH4 ya glucose jaise H-containing compounds acid nahi hain."),
 app("Tooth decay begins when the pH in the mouth falls below about 5.5. Why does this happen?", "जब मुँह का pH लगभग 5.5 से नीचे गिरता है तो दाँत क्षय क्यों शुरू होता है?", "Acid dissolves the calcium phosphate of enamel.", ["Alkali dissolves the enamel", "Bacteria convert enamel into sugar", "pH has no effect on enamel"], "Enamel calcium phosphate se bana hai; low pH par wo demineralise hone lagta hai."),
 app("A bee sting contains formic acid. Which household substance is commonly used to neutralise it?", "मधुमक्खी के डंक में फॉर्मिक अम्ल होता है। इसे उदासीन करने के लिए घरेलू रूप से कौन-सा पदार्थ प्रयोग होता है?", "Baking soda paste", ["Vinegar", "Lemon juice", "Common salt"], "Baking soda basic hai; formic acid ko neutralise karke irritation kam karta hai."),
 app("Lime is added to strongly acidic soil before cultivation. What is the main purpose?", "खेती से पहले अधिक अम्लीय मिट्टी में चूना मिलाया जाता है। इसका मुख्य उद्देश्य क्या है?", "To neutralise soil acidity and improve crop growth.", ["To increase soil acidity", "To kill all soil microorganisms", "To make the soil saline"], "Lime (CaO/Ca(OH)2) acidic soil ko neutralise karta hai, jisse nutrient availability better hoti hai."),
]),
"atoms.json": ("chemistry.atomic_structure.atomic_models_and_electrons", [
 ar("An atom is electrically neutral.", "The number of protons in an atom equals the number of electrons.", "परमाणु विद्युत रूप से उदासीन होता है।", "परमाणु में प्रोटॉनों की संख्या इलेक्ट्रॉनों की संख्या के बराबर होती है।", "EXPLAIN", "Equal positive aur negative charges ki wajah se atom neutral rehta hai."),
 ar("Isotopes of an element have the same chemical properties.", "Isotopes have the same electronic configuration.", "किसी तत्व के समस्थानिकों के रासायनिक गुण समान होते हैं।", "समस्थानिकों का इलेक्ट्रॉनिक विन्यास समान होता है।", "EXPLAIN", "Chemical properties mainly valence electrons par depend karti hain; isotopes me neutron count alag hota hai."),
 ar("The nucleus of an atom is positively charged.", "Alpha particles are deflected away from the nucleus in Rutherford's experiment.", "परमाणु का नाभिक धनात्मक आवेशित होता है।", "रदरफोर्ड के प्रयोग में अल्फा कण नाभिक से दूर विक्षेपित होते हैं।", "EXPLAIN", "Positive nucleus aur positive alpha particles ke beech repulsion hoti hai."),
 st("Atomic number is equal to the number of protons in an atom.", "Mass number is equal to the number of protons plus neutrons.", "परमाणु संख्या परमाणु में प्रोटॉनों की संख्या के बराबर होती है।", "द्रव्यमान संख्या प्रोटॉन और न्यूट्रॉन की संख्या के योग के बराबर होती है।", "BOTH", "Z = protons; A = protons + neutrons."),
 st("Isotopes have the same mass number.", "Isobars have the same mass number.", "समस्थानिकों की द्रव्यमान संख्या समान होती है।", "समभारिकों की द्रव्यमान संख्या समान होती है।", "TWO", "Isotopes same atomic number, different mass; isobars same mass, different atomic number."),
 app("Why was Rutherford's nuclear model unable to explain the stability of the atom?", "रदरफोर्ड का नाभिकीय मॉडल परमाणु की स्थिरता क्यों नहीं समझा सका?", "An accelerating electron would continuously radiate energy and spiral into the nucleus.", ["The nucleus cannot be positive", "Electrons cannot revolve around a nucleus", "Alpha particles are not deflected by nuclei"], "Classical electromagnetism ke hisaab se accelerating electron energy radiate karta hai, isliye orbit collapse ho jani chahiye."),
 app("Why is a chloride ion (Cl-) larger than a chlorine atom?", "क्लोराइड आयन (Cl-) क्लोरीन परमाणु से बड़ा क्यों होता है?", "The added electron increases electron-electron repulsion and reduces the effective nuclear pull per electron.", ["The nucleus gains a proton", "The ion has fewer electrons", "The atomic number decreases"], "Extra electron se repulsion badhti hai aur outer electron cloud phail jata hai."),
 app("In Rutherford's gold-foil experiment, most alpha particles passed almost straight through. What does this indicate?", "रदरफोर्ड के स्वर्ण-पत्र प्रयोग में अधिकांश अल्फा कण लगभग सीधे निकल गए। यह क्या दर्शाता है?", "Most of the atom is empty space.", ["The nucleus occupies most of the atom", "Alpha particles are negatively charged", "Gold has no nucleus"], "Zyadatar alpha particles bina deflection ke nikalne se pata chalta hai ki atom ka bada hissa khali hai."),
]),
"carbon.json": ("chemistry.organic_chemistry.carbon_compounds", [
 ar("Diamond is extremely hard.", "Diamond has a three-dimensional covalent network of carbon atoms.", "हीरा अत्यंत कठोर होता है।", "हीरे में कार्बन परमाणुओं का त्रिविमीय सहसंयोजक जाल होता है।", "EXPLAIN", "Har carbon atom four others se covalent bonded hota hai; strong network hardness deta hai."),
 ar("Graphite conducts electricity.", "Graphite has delocalised electrons between its layers.", "ग्रेफाइट विद्युत का चालन करता है।", "ग्रेफाइट की परतों के बीच विस्थानित इलेक्ट्रॉन होते हैं।", "EXPLAIN", "Graphite me har carbon ka ek electron delocalised hota hai, jo current carry karta hai."),
 ar("Carbon is tetravalent.", "A carbon atom has four electrons in its outermost shell.", "कार्बन चतुर्संयोजक है।", "कार्बन परमाणु के बाहरी कोश में चार इलेक्ट्रॉन होते हैं।", "EXPLAIN", "Four valence electrons ke karan carbon four covalent bonds banata hai."),
 st("Alkanes are saturated hydrocarbons.", "Alkenes contain at least one carbon-carbon double bond.", "ऐल्केन संतृप्त हाइड्रोकार्बन हैं।", "ऐल्कीन में कम से कम एक कार्बन-कार्बन द्विबंध होता है।", "BOTH", "Alkanes me only single bonds; alkenes me C=C bond hota hai."),
 st("Ethanoic acid turns blue litmus red.", "Ethanol also turns blue litmus red.", "एथेनोइक अम्ल नीले लिटमस को लाल करता है।", "एथेनॉल भी नीले लिटमस को लाल करता है।", "ONE", "Ethanoic acid acidic hai; ethanol neutral hai, isliye litmus ko red nahi karta."),
 app("Why is graphite used as a lubricant in machinery?", "मशीनों में ग्रेफाइट को स्नेहक के रूप में क्यों प्रयोग किया जाता है?", "Its layered structure allows the layers to slide over one another.", ["It is a hard covalent network", "It reacts with metal surfaces", "It has no free electrons"], "Graphite ki layers ke beech weak forces hoti hain, isliye layers slide kar sakti hain."),
 app("Why does diamond not conduct electricity, although it is made only of carbon?", "हीरा केवल कार्बन से बना होने पर भी विद्युत का चालन क्यों नहीं करता?", "All four valence electrons of each carbon are locked in covalent bonds.", ["Diamond contains ions", "Diamond has free protons", "Diamond is a metal"], "Diamond me delocalised/free electrons nahi hote, isliye nonconductor hai."),
 app("Why is ethanol considered a cleaner fuel than petrol in some applications?", "कुछ उपयोगों में एथेनॉल को पेट्रोल से अधिक स्वच्छ ईंधन क्यों माना जाता है?", "It burns with less production of harmful particulates and can be blended with petrol.", ["It has no calorific value", "It produces only carbon monoxide", "It cannot burn in air"], "Ethanol oxygenated fuel hai; blending se emissions improve hote hain, lekin calorific value petrol se kam hoti hai."),
]),
"heat.json": ("chemistry.thermochemistry.heat_and_temperature", [
 ar("An exothermic reaction has a negative enthalpy change.", "The products have lower enthalpy than the reactants.", "ऊष्माक्षेपी अभिक्रिया का एन्थैल्पी परिवर्तन ऋणात्मक होता है।", "उत्पादों की एन्थैल्पी अभिकारकों से कम होती है।", "EXPLAIN", "Heat release hone se system ki enthalpy ghatti hai; ΔH negative hota hai."),
 ar("A catalyst does not change the equilibrium position.", "A catalyst increases the rates of both forward and reverse reactions equally.", "उत्प्रेरक साम्य की स्थिति नहीं बदलता।", "उत्प्रेरक अग्र और प्रतिगामी दोनों अभिक्रियाओं की दर समान रूप से बढ़ाता है।", "EXPLAIN", "Dono rates equally badhne se equilibrium constant aur position unchanged rehte hain."),
 ar("A spontaneous reaction can be endothermic.", "An increase in entropy can drive a reaction even when heat is absorbed.", "स्वतः प्रवर्तित अभिक्रिया ऊष्माशोषी हो सकती है।", "एन्ट्रॉपी में वृद्धि ऊष्मा अवशोषित होने पर भी अभिक्रिया को चला सकती है।", "EXPLAIN", "Gibbs free energy change me enthalpy aur entropy dono contribute karte hain; ΔG negative hone se spontaneity milti hai."),
 st("Breaking a chemical bond absorbs energy.", "Forming a chemical bond releases energy.", "रासायनिक बंध तोड़ने में ऊर्जा अवशोषित होती है।", "रासायनिक बंध बनने में ऊर्जा निकलती है।", "BOTH", "Bond breaking endothermic aur bond making exothermic process hai."),
 st("Enthalpy is a state function.", "Entropy is a path function.", "एन्थैल्पी एक अवस्था फलन है।", "एन्ट्रॉपी एक पथ फलन है।", "ONE", "Enthalpy aur entropy dono state functions hain; path function nahi."),
 app("Ice at 0°C melts even though the surroundings are not supplying a large temperature rise. Why?", "0°C पर बर्फ पिघलती है, भले ही परिवेश का तापमान बहुत अधिक न बढ़ा हो। ऐसा क्यों?", "Latent heat is absorbed to change the phase without changing temperature.", ["Ice releases latent heat", "The temperature of ice rises above 0°C immediately", "Melting is an exothermic process"], "Phase change ke waqt absorbed heat latent heat ke roop me use hoti hai; temperature constant rehta hai."),
 app("Adding a catalyst increases the rate of a reaction but not its equilibrium yield. Why?", "उत्प्रेरक अभिक्रिया की दर बढ़ाता है परंतु साम्य उपज नहीं। ऐसा क्यों?", "It lowers the activation energy for both forward and reverse reactions.", ["It increases the enthalpy of products", "It consumes the catalyst", "It changes the stoichiometry"], "Catalyst alternate lower-Ea pathway deta hai; equilibrium thermodynamics nahi badalti."),
 app("A cold pack used for sports injuries becomes cold when its inner pouch is broken. What type of process is occurring?", "खेल चोटों में प्रयुक्त कोल्ड पैक का भीतरी पाउच टूटने पर ठंडा हो जाता है। कौन-सी प्रक्रिया हो रही है?", "An endothermic dissolution reaction.", ["An exothermic neutralisation", "A nuclear fission", "A combustion reaction"], "Cold pack me endothermic dissolution heat absorb karta hai, isliye temperature girta hai."),
]),
"industrial_chem.json": ("chemistry.industrial_chemistry.industrial_chemicals", [
 ar("The Haber process is used to manufacture ammonia.", "Nitrogen and hydrogen are combined at high pressure in the presence of an iron catalyst.", "हैबर प्रक्रिया अमोनिया बनाने के लिए प्रयोग होती है।", "लोहे के उत्प्रेरक की उपस्थिति में नाइट्रोजन और हाइड्रोजन को उच्च दाब पर संयोजित किया जाता है।", "EXPLAIN", "Haber process me N2 + 3H2 ⇌ 2NH3; iron catalyst aur high pressure."),
 ar("The Contact process is used to manufacture sulphuric acid.", "Sulphur dioxide is oxidised to sulphur trioxide using vanadium pentoxide.", "संपर्क प्रक्रिया सल्फ्यूरिक अम्ल बनाने के लिए प्रयोग होती है।", "वैनेडियम पेंटॉक्साइड की सहायता से सल्फर डाइऑक्साइड को सल्फर ट्राइऑक्साइड में ऑक्सीकृत किया जाता है।", "EXPLAIN", "Contact process me SO2 → SO3 oxidation V2O5 catalyst se hoti hai."),
 ar("The Solvay process is used to manufacture sodium carbonate.", "Brine is treated with ammonia and carbon dioxide to precipitate sodium bicarbonate.", "सॉल्वे प्रक्रिया सोडियम कार्बोनेट बनाने के लिए प्रयोग होती है।", "ब्राइन को अमोनिया और कार्बन डाइऑक्साइड से उपचारित कर सोडियम बाइकार्बोनेट अवक्षेपित किया जाता है।", "EXPLAIN", "Solvay process me NaCl + NH3 + CO2 se NaHCO3 banta hai, jise heating par Na2CO3 milta hai."),
 st("The Haber process uses an iron catalyst.", "The Contact process uses vanadium pentoxide as a catalyst.", "हैबर प्रक्रिया में लोहे का उत्प्रेरक प्रयोग होता है।", "संपर्क प्रक्रिया में वैनेडियम पेंटॉक्साइड उत्प्रेरक का प्रयोग होता है।", "BOTH", "Haber: iron; Contact: V2O5."),
 st("Bleaching powder is chemically Ca(OCl)Cl.", "Plaster of Paris is chemically CaSO4·2H2O.", "विरंजक चूर्ण रासायनिक रूप से Ca(OCl)Cl है।", "प्लास्टर ऑफ पेरिस रासायनिक रूप से CaSO4·2H2O है।", "ONE", "Bleaching powder Ca(OCl)Cl hai; Plaster of Paris CaSO4·½H2O (hemihydrate) hai, dihydrate gypsum hai."),
 app("Why is ammonia easily liquefied under moderate pressure?", "अमोनिया को मध्यम दाब पर आसानी से द्रवित क्यों किया जा सकता है?", "It forms strong hydrogen bonds between molecules.", ["It is a noble gas", "It has no dipole moment", "It is chemically inert"], "Ammonia me strong hydrogen bonding hoti hai, isliye molecules paas aakar liquid ban jate hain."),
 app("Why is sulphuric acid used as the electrolyte in lead-acid batteries?", "लेड-एसिड बैटरी में सल्फ्यूरिक अम्ल को इलेक्ट्रोलाइट के रूप में क्यों प्रयोग किया जाता है?", "It is a strong acid that provides mobile ions and participates in the electrode reactions.", ["It is a weak acid", "It is an oxidising gas", "It is a non-electrolyte"], "H2SO4 strong electrolyte hai; ions conductivity dete hain aur battery chemistry me participate karta hai."),
 app("Why is chlorine added to drinking water in small amounts?", "पीने के पानी में थोड़ी मात्रा में क्लोरीन क्यों मिलाया जाता है?", "It disinfects water by killing disease-causing microorganisms.", ["It increases water hardness", "It removes all minerals", "It changes water into an acid"], "Chlorine strong oxidising/disinfecting agent hai; pathogens ko kill karta hai."),
]),
"metals_nonmetals.json": ("chemistry.metals_and_compounds.metal_properties_and_compounds", [
 ar("Metals conduct electricity.", "Metals contain free electrons that can move through the lattice.", "धातुएँ विद्युत का चालन करती हैं।", "धातुओं में मुक्त इलेक्ट्रॉन होते हैं जो जालक में गति कर सकते हैं।", "EXPLAIN", "Delocalised electrons ke karan metals good conductors hote hain."),
 ar("Sodium is stored under kerosene.", "Sodium reacts vigorously with atmospheric oxygen and moisture.", "सोडियम को केरोसिन के नीचे रखा जाता है।", "सोडियम वायुमंडलीय ऑक्सीजन और नमी से तीव्रता से अभिक्रिया करता है।", "EXPLAIN", "Kerosene air/moisture ko contact se rokti hai, isliye sodium safe rehta hai."),
 ar("Aluminium oxide is amphoteric.", "It reacts with both acids and bases.", "एल्युमिनियम ऑक्साइड उभयधर्मी है।", "यह अम्ल और क्षार दोनों से अभिक्रिया करता है।", "EXPLAIN", "Amphoteric oxide acid aur base dono ke saath salt/form water banata hai."),
 st("Mercury is a liquid at room temperature.", "Gallium can melt in the warmth of a human hand.", "पारा कमरे के तापमान पर द्रव होता है।", "गैलियम मानव हाथ की गर्मी से पिघल सकता है।", "BOTH", "Mercury ka melting point -39°C aur gallium ka ~30°C hai."),
 st("Graphite is a non-metal that conducts electricity.", "All non-metals are gases at room temperature.", "ग्रेफाइट एक अधातु है जो विद्युत का चालन करती है।", "सभी अधातुएँ कमरे के तापमान पर गैस होती हैं।", "ONE", "Graphite conducts, lekin sulphur, phosphorus, carbon etc. solid nonmetals hain."),
 app("Why is copper widely used for electrical wiring?", "तांबे का प्रयोग विद्युत तारों में व्यापक रूप से क्यों किया जाता है?", "It has high electrical conductivity and is ductile.", ["It is a poor conductor but cheap", "It is brittle and non-malleable", "It reacts with air to form an insulator"], "Copper conductivity high aur drawing ke liye ductile hai; isliye wiring me ideal hai."),
 app("How does galvanisation protect iron from rusting?", "जस्तीकरण (गैल्वनाइजेशन) लोहे को जंग से कैसे बचाता है?", "A zinc coating acts as a sacrificial layer that corrodes in place of iron.", ["Zinc reacts with iron to form a permanent alloy", "Zinc prevents oxygen from existing", "Zinc makes iron chemically inert"], "Zinc iron se zyada reactive hai; wo pehle corrode hota hai aur iron ko protect karta hai."),
 app("Why is gold preferred for jewellery even though it is expensive?", "सोना महँगा होने पर भी आभूषणों में क्यों पसंद किया जाता है?", "It is highly malleable and resistant to corrosion.", ["It is highly reactive", "It is brittle", "It is a poor conductor of heat"], "Gold soft/malleable aur non-reactive hai, isliye design aur shine long-lasting rehti hai."),
]),
"misc.json": ("chemistry.chemistry_in_everyday_life.consumer_chemicals", [
 ar("Baking powder releases carbon dioxide when moistened.", "It contains baking soda and a mild edible acid that react together.", "बेकिंग पाउडर नम होने पर कार्बन डाइऑक्साइड छोड़ता है।", "इसमें बेकिंग सोडा और एक हल्का खाद्य अम्ल होता है जो परस्पर अभिक्रिया करते हैं।", "EXPLAIN", "Acid-base reaction se CO2 nikalti hai, jo dough ko fluffy banati hai."),
 ar("Plaster of Paris sets into a hard mass when mixed with water.", "It rehydrates to form gypsum crystals.", "प्लास्टर ऑफ पेरिस पानी मिलाने पर कठोर ठोस बन जाता है।", "यह पुनः जलयोजित होकर जिप्सम क्रिस्टल बनाता है।", "EXPLAIN", "CaSO4·½H2O + 1½H2O → CaSO4·2H2O; setting reaction hai."),
 ar("Bleaching powder has a chlorine-like smell.", "It releases chlorine when exposed to air or treated with acid.", "विरंजक चूर्ण से क्लोरीन जैसी गंध आती है।", "हवा के संपर्क में आने या अम्ल से उपचारित करने पर यह क्लोरीन छोड़ता है।", "EXPLAIN", "Bleaching powder Ca(OCl)Cl slowly Cl2 release karta hai, isliye smell aati hai."),
 st("Washing soda is Na2CO3·10H2O.", "Baking soda is NaHCO3.", "धोने का सोडा Na2CO3·10H2O है।", "बेकिंग सोडा NaHCO3 है।", "BOTH", "Washing soda decahydrate aur baking soda sodium bicarbonate hai."),
 st("All salts are neutral.", "Sodium chloride is a neutral salt.", "सभी लवण उदासीन होते हैं।", "सोडियम क्लोराइड एक उदासीन लवण है।", "TWO", "NaCl neutral hai, lekin NH4Cl acidic aur CH3COONa basic salt hai."),
 app("Why is baking soda added to cake batter?", "केक के घोल में बेकिंग सोडा क्यों मिलाया जाता है?", "It reacts with acid to release CO2, making the cake fluffy.", ["It adds colour to the cake", "It prevents all chemical reactions", "It makes the cake hard"], "CO2 bubbles batter ko phailati hain, jisse cake soft/fluffy banta hai."),
 app("Why is plaster of Paris used for setting fractured bones?", "टूटी हड्डियों को जोड़ने के लिए प्लास्टर ऑफ पेरिस का प्रयोग क्यों किया जाता है?", "It sets quickly into a hard, rigid mass when mixed with water.", ["It remains liquid permanently", "It dissolves bones", "It is a strong acid"], "Water ke saath setting par rigid cast banta hai jo bone ko support karta hai."),
 app("Why does vinegar remove hard water deposits from a kettle?", "सिरके से केतली में जमी कठोर जल की परत क्यों हट जाती है?", "Acetic acid reacts with carbonate deposits and dissolves them.", ["Vinegar is basic", "Vinegar freezes the deposits", "Vinegar adds more calcium"], "Vinegar ka acetic acid CaCO3 jaisi deposits ko soluble salt me convert karta hai."),
]),
"nuclear_chem.json": ("chemistry.nuclear_chemistry.radioactivity", [
 ar("Alpha emission decreases the atomic number by two.", "An alpha particle is a helium nucleus with two protons and two neutrons.", "अल्फा उत्सर्जन परमाणु संख्या को दो से घटाता है।", "अल्फा कण दो प्रोटॉन और दो न्यूट्रॉन वाला हीलियम नाभिक है।", "EXPLAIN", "Alpha loss se Z 2 aur A 4 ghat jata hai."),
 ar("Beta emission increases the atomic number by one.", "A neutron in the nucleus converts into a proton and an electron.", "बीटा उत्सर्जन परमाणु संख्या को एक से बढ़ाता है।", "नाभिक में न्यूट्रॉन प्रोटॉन और इलेक्ट्रॉन में बदल जाता है।", "EXPLAIN", "Neutron → proton + electron; extra proton se Z +1."),
 ar("Gamma emission does not change the atomic number or mass number.", "Gamma radiation is electromagnetic radiation of very high energy.", "गामा उत्सर्जन परमाणु संख्या या द्रव्यमान संख्या नहीं बदलता।", "गामा विकिरण अत्यधिक ऊर्जा का विद्युतचुम्बकीय विकिरण है।", "EXPLAIN", "Gamma photon hai, isliye nucleus ki Z/A unchanged rehti hai."),
 st("Carbon-14 is used to estimate the age of organic remains.", "Radioisotopes are used in medical diagnosis and treatment.", "कार्बन-14 का उपयोग जैविक अवशेषों की आयु आँकने में होता है।", "रेडियोसमस्थानिक चिकित्सा निदान और उपचार में प्रयोग होते हैं।", "BOTH", "C-14 dating aur medical radioisotopes dono applications hain."),
 st("All nuclear radiation is harmful to living cells.", "Background radiation is naturally present in the environment.", "सभी परमाणु विकिरण जीवित कोशिकाओं के लिए हानिकारक हैं।", "पर्यावरण में प्राकृतिक पृष्ठभूमि विकिरण मौजूद रहता है।", "TWO", "High doses harmful hain, lekin background radiation natural source se aata hai; statement 1 absolute hai."),
 app("Why is carbon-14 dating not useful for samples older than about 50,000 years?", "कार्बन-14 विधि लगभग 50,000 वर्ष से पुराने नमूनों के लिए क्यों उपयोगी नहीं है?", "Its half-life is about 5,730 years, so very little carbon-14 remains after many half-lives.", ["Carbon-14 has a half-life of millions of years", "Carbon-14 is stable", "Old samples contain no carbon"], "5,730 saal half-life ke kai cycles ke baad C-14 concentration measurable limit se kam ho jati hai."),
 app("Why is lead used for shielding against gamma radiation?", "गामा विकिरण से बचाव के लिए सीसा क्यों प्रयोग होता है?", "Lead has high density and high atomic number, which effectively attenuates gamma rays.", ["Lead is radioactive", "Lead is a gas", "Lead has low density"], "High density/Z gamma photons ko absorb/scatter karke intensity kam karte hain."),
 app("How do control rods regulate a nuclear reactor?", "नियंत्रण छड़ें परमाणु रिएक्टर को कैसे नियंत्रित करती हैं?", "They absorb neutrons and slow down the chain reaction.", ["They emit extra neutrons", "They increase fuel temperature directly", "They convert neutrons into protons"], "Boron/cadmium rods neutrons absorb karti hain; insertion se reaction rate ghatta hai."),
]),
"periodic_table.json": ("chemistry.periodic_table.element_classification", [
 ar("Elements in the same group have similar chemical properties.", "They have the same number of valence electrons.", "एक ही समूह के तत्वों के रासायनिक गुण समान होते हैं।", "उनके संयोजी इलेक्ट्रॉनों की संख्या समान होती है।", "EXPLAIN", "Valence electrons hi chemical behaviour decide karte hain."),
 ar("Atomic radius generally decreases across a period from left to right.", "Nuclear charge increases while electrons are added to the same shell.", "आवर्त में बाएँ से दाएँ परमाणु त्रिज्या सामान्यतः घटती है।", "उसी कोश में इलेक्ट्रॉन जुड़ने पर नाभिकीय आवेश बढ़ता है।", "EXPLAIN", "Higher effective nuclear charge electrons ko nucleus ke paas kheenchta hai."),
 ar("Noble gases are chemically unreactive.", "They have a complete octet in their outermost shell (except helium).", "उत्कृष्ट गैसें रासायनिक रूप से अक्रिय होती हैं।", "उनके बाहरी कोश में पूर्ण अष्टक होता है (हीलियम को छोड़कर)।", "EXPLAIN", "Stable octet ke karan noble gases kam react karti hain."),
 st("Mendeleev arranged elements in order of increasing atomic mass.", "The modern periodic table arranges elements in order of increasing atomic number.", "मेंडलीफ ने तत्वों को बढ़ते परमाणु द्रव्यमान के क्रम में रखा।", "आधुनिक आवर्त सारणी तत्वों को बढ़ती परमाणु संख्या के क्रम में रखती है।", "BOTH", "Mendeleev atomic mass; modern table atomic number par based hai."),
 st("Group 1 elements are called alkali metals.", "Group 17 elements are called halogens.", "समूह 1 के तत्व क्षार धातुएँ कहलाते हैं।", "समूह 17 के तत्व हैलोजन कहलाते हैं।", "BOTH", "Group 1 alkali metals aur Group 17 halogens hain."),
 app("Why is potassium more reactive than sodium?", "पोटैशियम सोडियम से अधिक क्रियाशील क्यों है?", "Potassium has a lower ionisation energy, so it loses its valence electron more easily.", ["Potassium has a smaller atomic radius", "Potassium has more protons than electrons", "Potassium is a noble gas"], "Down the group ionisation energy ghatti hai; K ka outer electron easily nikalta hai."),
 app("Why are noble gases monatomic under ordinary conditions?", "सामान्य परिस्थितियों में उत्कृष्ट गैसें एकपरमाणुक क्यों होती हैं?", "Their complete valence shell makes covalent bonding unnecessary.", ["They have no electrons", "They are metals", "They have unstable nuclei"], "Stable octet ke karan noble gases generally single atoms me rehti hain."),
 app("Why does chlorine readily gain an electron to form chloride?", "क्लोरीन आसानी से इलेक्ट्रॉन ग्रहण कर क्लोराइड क्यों बनाती है?", "It has high electronegativity and needs one electron to complete its octet.", ["It has one extra electron to lose", "It is a metal", "It has a complete octet already"], "Cl ke paas 7 valence electrons hain; ek electron gain karke stable octet banata hai."),
]),
"physical_chem.json": ("chemistry.physical_chemistry.chemistry_applications", [
 ar("The rate of a chemical reaction generally increases with temperature.", "A rise in temperature increases the number of collisions with energy greater than the activation energy.", "तापमान बढ़ने पर रासायनिक अभिक्रिया की दर सामान्यतः बढ़ती है।", "तापमान बढ़ने से सक्रियण ऊर्जा से अधिक ऊर्जा वाले टकरावों की संख्या बढ़ती है।", "EXPLAIN", "Higher temperature se more molecules Ea cross karte hain, isliye rate badhta hai."),
 ar("A catalyst lowers the activation energy of a reaction.", "It provides an alternative reaction pathway.", "उत्प्रेरक अभिक्रिया की सक्रियण ऊर्जा घटाता है।", "यह वैकल्पिक अभिक्रिया पथ प्रदान करता है।", "EXPLAIN", "Alternative pathway ki Ea kam hoti hai, isliye rate badhta hai."),
 ar("At equilibrium, the forward and reverse reactions continue at equal rates.", "The concentrations of reactants and products remain constant at equilibrium.", "साम्य पर अग्र और प्रतिगामी अभिक्रियाएँ समान दर से चलती रहती हैं।", "साम्य पर अभिकारकों और उत्पादों की सांद्रता स्थिर रहती है।", "EXPLAIN", "Dynamic equilibrium me rates equal aur concentrations constant hote hain."),
 st("A solution is a homogeneous mixture.", "Colloidal particles show the Tyndall effect.", "विलयन एक समांगी मिश्रण है।", "कोलॉइडी कण टिंडल प्रभाव दर्शाते हैं।", "BOTH", "Solution homogeneous; colloid particles light scatter karte hain."),
 st("Molarity changes with temperature.", "Molality is independent of temperature.", "मोलरता तापमान के साथ बदलती है।", "मोललता तापमान से स्वतंत्र होती है।", "BOTH", "Molarity volume par depend karti hai; molality mass par, isliye temperature-independent."),
 app("Why does the solubility of a gas in a liquid increase with pressure?", "दाब बढ़ने पर द्रव में गैस की विलेयता क्यों बढ़ती है?", "According to Henry's law, solubility is directly proportional to partial pressure.", ["Gas molecules become heavier", "Pressure decreases the liquid volume only", "The gas becomes non-polar"], "Henry's law: p = KH·x; higher pressure se dissolved gas concentration badhta hai."),
 app("Why does adding salt lower the freezing point of water?", "नमक मिलाने पर पानी का हिमांक क्यों घटता है?", "Dissolved solute particles disrupt ice formation, a colligative property.", ["Salt increases the boiling point only", "Salt reacts with water to form ice", "Salt raises the freezing point"], "Colligative effect se solution ka freezing point pure solvent se kam hota hai."),
 app("Why does soap form micelles in water?", "साबुन पानी में मिसेल क्यों बनाता है?", "Its hydrophobic tails cluster inward while hydrophilic heads face water.", ["Soap molecules are completely hydrophobic", "Soap molecules are completely ionic", "Soap reacts with water to form a gas"], "Micelle formation se hydrophobic tails water se bachti hain aur heads water ki taraf rehte hain."),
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
