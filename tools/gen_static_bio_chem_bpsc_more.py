# -*- coding: utf-8 -*-
"""Add a third statement and a fourth application question to each chemistry/biology chapter."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ST_OPTS = ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"]
ST_MAP = {"ONE": 0, "TWO": 1, "BOTH": 2, "NEITHER": 3}

def st(s1, s2, s1h, s2h, code, exp):
    qe = f"Consider the following statements:\n1. {s1}\n2. {s2}\nWhich of the statements given above is/are correct?"
    qh = f"निम्नलिखित कथनों पर विचार कीजिए:\n1. {s1h}\n2. {s2h}\nउपर्युक्त कथनों में से कौन-सा/से सही है/हैं?"
    return (qe, qh, code, exp)

def app(qe, qh, correct, pool, exp):
    return (qe, qh, correct, pool, exp)

CHAPTERS = {
("chemistry","acidbase.json"): ("chemistry.acids_bases.acids_bases_salts",
 st("pH less than 7 indicates an acidic solution.", "A pH of 7 indicates a neutral solution at 25°C.", "pH 7 से कम अम्लीय विलयन दर्शाता है।", "25°C पर pH 7 उदासीन विलयन दर्शाता है।", "BOTH", "pH scale par 7 se kam acidic, 7 neutral aur 7 se zyada basic hota hai (25°C par)."),
 app("Why does an acidic solution conduct electricity?", "अम्लीय विलयन विद्युत का चालन क्यों करता है?", "It contains mobile ions such as H3O+ and anions.", ["It contains free electrons", "It is a covalent compound", "It has no charged particles"], "Acid water me dissociate hokar mobile ions deta hai, jo current carry karte hain.")),

("chemistry","atoms.json"): ("chemistry.atomic_structure.atomic_models_and_electrons",
 st("Electrons are negatively charged.", "Neutrons are positively charged.", "इलेक्ट्रॉन ऋणात्मक आवेशित होते हैं।", "न्यूट्रॉन धनात्मक आवेशित होते हैं।", "ONE", "Electrons negative; neutrons neutral hote hain, positive nahi."),
 app("Why do isotopes of the same element have different mass numbers?", "एक ही तत्व के समस्थानिकों की द्रव्यमान संख्या भिन्न क्यों होती है?", "They contain different numbers of neutrons.", ["They contain different numbers of protons", "They contain different numbers of electrons", "They have different charges"], "Mass number = protons + neutrons; isotopes me neutrons ki sankhya alag hoti hai.")),

("chemistry","carbon.json"): ("chemistry.organic_chemistry.carbon_compounds",
 st("Diamond and graphite are allotropes of carbon.", "Fullerenes are also allotropes of carbon.", "हीरा और ग्रेफाइट कार्बन के अपररूप हैं।", "फुलरीन भी कार्बन के अपररूप हैं।", "BOTH", "Diamond, graphite, fullerene sab carbon ke allotropes hain."),
 app("Why can carbon form a very large number of compounds?", "कार्बन बहुत अधिक संख्या में यौगिक क्यों बना सकता है?", "It shows catenation and has a valency of four.", ["It is a metal", "It cannot form covalent bonds", "It has a full outer shell"], "Catenation se long chains/rings banti hain aur tetravalency se multiple bonds possible hote hain.")),

("chemistry","heat.json"): ("chemistry.thermochemistry.heat_and_temperature",
 st("Evaporation is an endothermic process.", "Condensation releases heat.", "वाष्पीकरण एक ऊष्माशोषी प्रक्रिया है।", "संघनन में ऊष्मा निकलती है।", "BOTH", "Evaporation me heat absorb hoti hai; condensation me heat release hoti hai."),
 app("Why does water boil at a lower temperature at high altitude?", "अधिक ऊँचाई पर जल कम तापमान पर क्यों उबलता है?", "Atmospheric pressure is lower, so the boiling point decreases.", ["Water becomes denser", "Oxygen content increases", "Latent heat becomes zero"], "Lower pressure par vapour pressure atmospheric pressure ko kam temperature par equal karta hai.")),

("chemistry","industrial_chem.json"): ("chemistry.industrial_chemistry.industrial_chemicals",
 st("Ammonia is used in the manufacture of fertilizers.", "Sulphuric acid is called the king of chemicals.", "अमोनिया उर्वरक निर्माण में प्रयोग होता है।", "सल्फ्यूरिक अम्ल को रसायनों का राजा कहा जाता है।", "BOTH", "Ammonia fertilizers; H2SO4 ko king of chemicals kaha jata hai."),
 app("Why is the Haber process carried out at high pressure?", "हैबर प्रक्रिया उच्च दाब पर क्यों की जाती है?", "High pressure favours the formation of ammonia, which has fewer gas molecules.", ["It increases the catalyst's mass", "It prevents nitrogen from reacting", "It lowers the temperature"], "N2 + 3H2 ⇌ 2NH3 me forward reaction se gas moles ghatte hain, isliye high pressure yield badhata hai.")),

("chemistry","metals_nonmetals.json"): ("chemistry.metals_and_compounds.metal_properties_and_compounds",
 st("Metals are generally malleable and ductile.", "Non-metals are generally poor conductors of heat.", "धातुएँ सामान्यतः आघातवर्ध्य और तन्य होती हैं।", "अधातुएँ सामान्यतः ऊष्मा की कुचालक होती हैं।", "BOTH", "Metals malleable/ductile; non-metals generally heat ke poor conductors hain."),
 app("Why is sodium more reactive than magnesium?", "सोडियम मैग्नीशियम से अधिक क्रियाशील क्यों है?", "Sodium has a lower ionisation energy and loses its single valence electron more easily.", ["Sodium has a smaller atomic radius", "Magnesium has one valence electron", "Sodium is a non-metal"], "Na ka one valence electron easily lost hota hai; Mg me two electrons aur higher ionisation energy.")),

("chemistry","misc.json"): ("chemistry.chemistry_in_everyday_life.consumer_chemicals",
 st("Bleaching powder is used to disinfect drinking water.", "Baking soda is used in some fire extinguishers.", "विरंजक चूर्ण पीने के जल को कीटाणुरहित करने में प्रयोग होता है।", "बेकिंग सोडा कुछ अग्निशामकों में प्रयोग होता है।", "BOTH", "Bleaching powder disinfectant; baking soda CO2 release karke fire extinguisher me use hota hai."),
 app("Why is washing soda used to soften hard water?", "धुलाई सोडा कठोर जल को मृदु करने के लिए क्यों प्रयोग होता है?", "It precipitates calcium and magnesium ions as insoluble carbonates.", ["It adds calcium ions", "It increases water hardness", "It kills all bacteria"], "Na2CO3 Ca2+/Mg2+ ke saath insoluble carbonates banata hai, isliye hardness ghatti hai.")),

("chemistry","nuclear_chem.json"): ("chemistry.nuclear_chemistry.radioactivity",
 st("Radioactive decay is a random process.", "The half-life of a given radioisotope is constant.", "रेडियोऐक्टिव क्षय एक यादृच्छिक प्रक्रिया है।", "किसी दिए गए रेडियोसमस्थानिक की अर्धायु स्थिर होती है।", "BOTH", "Decay random hai; half-life temperature/pressure se independent constant hoti hai."),
 app("Why is a large amount of energy released in nuclear fission?", "नाभिकीय विखंडन में बहुत अधिक ऊर्जा क्यों निकलती है?", "The mass defect is converted into energy according to E = mc².", ["Chemical bonds are broken", "Electrons are destroyed", "The nucleus gains mass"], "Fission products ki total mass reactant se kam hoti hai; mass defect energy me convert hota hai.")),

("chemistry","periodic_table.json"): ("chemistry.periodic_table.element_classification",
 st("Elements in a period have the same number of shells.", "Elements in a group have the same number of valence electrons.", "एक आवर्त के तत्वों में कोशों की संख्या समान होती है।", "एक समूह के तत्वों में संयोजी इलेक्ट्रॉनों की संख्या समान होती है।", "BOTH", "Period me shells same; group me valence electrons same."),
 app("Why does metallic character increase down a group?", "समूह में नीचे जाने पर धात्विक गुण क्यों बढ़ता है?", "Atomic size increases, so valence electrons are lost more easily.", ["Nuclear charge increases sharply", "Valence electrons become tightly held", "Electronegativity increases"], "Size badhne se valence electron nucleus se door aur loosely bound hota hai.")),

("chemistry","physical_chem.json"): ("chemistry.physical_chemistry.chemistry_applications",
 st("Enzymes are biological catalysts.", "A catalyst is consumed during the reaction.", "एंजाइम जैविक उत्प्रेरक हैं।", "अभिक्रिया में उत्प्रेरक का उपभोग हो जाता है।", "ONE", "Enzymes biocatalysts; catalyst reaction ke end me chemically unchanged rehta hai, consume nahi hota."),
 app("Why does a reaction become faster when solid reactants are powdered?", "ठोस अभिकारकों को चूर्ण करने पर अभिक्रिया तेज क्यों हो जाती है?", "Powdering increases the surface area available for collisions.", ["It lowers the temperature", "It removes the catalyst", "It decreases reactant concentration"], "Surface area badhne se more particles reaction interface par available hote hain.")),

("biology","animal_kingdom.json"): ("bio.taxonomy.animalia",
 st("Annelids have a true coelom.", "Arthropods have a chitinous exoskeleton.", "एनेलिडा में वास्तविक सीलोम होता है।", "आर्थ्रोपोडा में काइटिनी बाह्यकंकाल होता है।", "BOTH", "Annelids coelomate; arthropods ka exoskeleton chitin ka hota hai."),
 app("Why are echinoderms considered close to chordates?", "इकाइनोडर्म को कॉर्डेट के निकट क्यों माना जाता है?", "Both show deuterostome development and a coelom.", ["Both have a notochord throughout life", "Both have jointed legs", "Both are acoelomate"], "Echinoderms aur chordates deuterostomes hain, isliye phylogenetic closeness hai.")),

("biology","animal_kingdom2.json"): ("bio.taxonomy.animalia",
 st("Reptiles lay eggs with leathery shells.", "Birds are warm-blooded.", "सरीसृप चर्मल शेल वाले अंडे देते हैं।", "पक्षी गर्मरक्तीय होते हैं।", "BOTH", "Reptile eggs leathery shell; birds endothermic/warm-blooded."),
 app("Why do reptiles bask in the sun?", "सरीसृप धूप में क्यों बैठते हैं?", "They are ectothermic and use external heat to regulate body temperature.", ["They photosynthesise", "They need sunlight to make milk", "They are endothermic"], "Reptiles ectotherms hain; basking se body temperature badhate hain.")),

("biology","applied_bio.json"): ("bio.biotechnology.biotechnology_applications",
 st("Drip irrigation saves water.", "Compost is rich in humus.", "टपक सिंचाई जल बचाती है।", "कम्पोस्ट ह्यूमस से भरपूर होता है।", "BOTH", "Drip irrigation water-efficient; compost humus-rich organic matter."),
 app("Why is crop rotation practised?", "फसल चक्र क्यों अपनाया जाता है?", "It restores soil nutrients and helps break pest and disease cycles.", ["It increases soil salinity", "It removes all soil organisms", "It prevents photosynthesis"], "Different crops nutrients ki demand badalte hain aur pest cycles disrupt hote hain.")),

("biology","bio_basics.json"): ("bio.biology.biology_basics",
 st("All living organisms respire.", "Viruses show independent metabolism outside a host.", "सभी जीव श्वसन करते हैं।", "वायरस मेजबान के बाहर स्वतंत्र उपापचय दर्शाते हैं।", "ONE", "Living organisms respire; viruses outside host metabolically inert hote hain."),
 app("Why is biological classification important?", "जैविक वर्गीकरण क्यों महत्वपूर्ण है?", "It organises diversity and reveals evolutionary relationships.", ["It makes all organisms identical", "It eliminates the need for names", "It prevents reproduction"], "Classification study ko systematic banata hai aur relationships samajhne me help karta hai.")),

("biology","botony.json"): ("bio.botany.photosynthesis",
 st("Guard cells contain chloroplasts.", "Transpiration occurs mainly through stomata.", "रक्षक कोशिकाओं में क्लोरोप्लास्ट होते हैं।", "वाष्पोत्सर्जन मुख्यतः रंध्रों से होता है।", "BOTH", "Guard cells chloroplast-containing; transpiration mainly stomatal."),
 app("Why do C4 plants photosynthesise efficiently in hot climates?", "C4 पौधे गर्म जलवायु में कुशलता से प्रकाश संश्लेषण क्यों करते हैं?", "They concentrate CO2 around the Calvin cycle and reduce photorespiration.", ["They lack stomata", "They do not use chlorophyll", "They only respire at night"], "C4 pathway CO2 concentrating mechanism deta hai, isliye photorespiratory loss kam hota hai.")),

("biology","cell.json"): ("bio.cell_biology.cell_structure",
 st("The nucleus contains DNA.", "Lysosomes contain hydrolytic enzymes.", "केंद्रक में DNA होता है।", "लाइसोसोम में जलापघटनी एंजाइम होते हैं।", "BOTH", "Nucleus DNA; lysosomes hydrolytic enzymes store karte hain."),
 app("Why are lysosomes called suicidal bags of the cell?", "लाइसोसोम को कोशिका की आत्महत्या की थैली क्यों कहा जाता है?", "They can release digestive enzymes that break down the cell's own contents.", ["They produce ATP", "They store starch", "They synthesise proteins"], "Cell damage par lysosomal enzymes release hokar autolysis kar sakte hain.")),

("biology","circulatory.json"): ("bio.human_physiology.circulatory_system",
 st("Blood plasma transports hormones.", "Red blood cells contain haemoglobin.", "रक्त प्लाज्मा हॉर्मोन का परिवहन करता है।", "लाल रक्त कोशिकाओं में हीमोग्लोबिन होता है।", "BOTH", "Plasma hormones transport; RBCs me haemoglobin."),
 app("Why does the heart have pacemaker cells?", "हृदय में पेसमेकर कोशिकाएँ क्यों होती हैं?", "They generate rhythmic electrical impulses without external stimulation.", ["They pump blood directly", "They produce red blood cells", "They digest fats"], "SA node pacemaker cells spontaneous depolarisation se heartbeat initiate karte hain.")),

("biology","digestive.json"): ("bio.human_physiology.digestive_system",
 st("The pancreas secretes lipase.", "The liver stores glycogen.", "अग्न्याशय लाइपेज स्रावित करता है।", "यकृत ग्लाइकोजन संग्रहित करता है।", "BOTH", "Pancreas lipase; liver glycogen store karta hai."),
 app("Why is the small intestine very long?", "छोटी आंत बहुत लंबी क्यों होती है?", "It provides a large surface and enough time for digestion and absorption.", ["It stores faeces", "It produces bile", "It absorbs water only"], "Length aur villi surface area/time badhate hain, isliye nutrient absorption efficient hota hai.")),

("biology","disease.json"): ("bio.health_and_disease.infectious_diseases",
 st("Malaria is caused by a protozoan.", "Ringworm is caused by a fungus.", "मलेरिया प्रोटोजोआ से होता है।", "दाद कवक से होता है।", "BOTH", "Malaria Plasmodium (protozoan); ringworm fungal infection."),
 app("Why does dengue cause a fall in platelet count?", "डेंगू में प्लेटलेट की संख्या क्यों गिरती है?", "The virus affects bone marrow and can increase platelet destruction.", ["Platelets are converted into RBCs", "The virus produces platelets", "Platelets are stored in the spleen only"], "Dengue virus bone marrow suppression aur platelet destruction badhata hai, isliye thrombocytopenia hoti hai.")),

("biology","endocrine.json"): ("bio.human_physiology.endocrine_system",
 st("The thyroid gland requires iodine.", "The adrenal medulla secretes adrenaline.", "थायरॉइड ग्रंथि को आयोडीन आवश्यक है।", "अधिवृक्क मज्जा एड्रेनालिन स्रावित करती है।", "BOTH", "Thyroid iodine; adrenal medulla adrenaline."),
 app("Why is insulin injected rather than swallowed?", "इंसुलिन को निगला नहीं बल्कि इंजेक्शन से क्यों दिया जाता है?", "Being a protein, it would be digested in the digestive tract.", ["It is not absorbed by cells", "It is a lipid", "It cannot dissolve in blood"], "Insulin protein hormone hai; oral route par proteases digest kar dete hain.")),

("biology","excreatory.json"): ("bio.human_physiology.excretory_system",
 st("The ureters carry urine to the urinary bladder.", "The urethra carries urine out of the body.", "मूत्रवाहिनियाँ मूत्र को मूत्राशय तक ले जाती हैं।", "मूत्रमार्ग मूत्र को शरीर से बाहर ले जाता है।", "BOTH", "Ureters kidney→bladder; urethra bladder→outside."),
 app("Why does a person with kidney failure develop swelling?", "गुर्दे की विफलता वाले व्यक्ति में सूजन क्यों होती है?", "Retention of sodium and water leads to fluid accumulation in tissues.", ["Excess urine is produced", "Plasma proteins increase", "The heart stops beating"], "Failed kidneys Na+/water excrete nahi kar paate, isliye oedema hota hai.")),

("biology","genetics.json"): ("bio.genetics.mendelian_inheritance",
 st("A gene is a segment of DNA.", "Chromosomes carry genes.", "जीन DNA का एक खंड है।", "गुणसूत्र जीन ले जाते हैं।", "BOTH", "Gene DNA segment; chromosomes genes carry karte hain."),
 app("Why are recessive disorders more common in consanguineous marriages?", "निकट संबंधी विवाहों में अप्रभावी विकार अधिक क्यों होते हैं?", "Both parents are more likely to carry the same recessive allele.", ["Dominant alleles increase", "The disorder becomes infectious", "Chromosome number doubles"], "Common ancestry se same recessive allele ki probability badhti hai, isliye homozygous affected offspring ka risk badhta hai.")),

("biology","misc.json"): ("bio.biology.biology_basics",
 st("Mushrooms are saprophytic fungi.", "Bread mould is a fungus.", "मशरूम सैप्रोफाइटिक कवक हैं।", "ब्रेड मोल्ड एक कवक है।", "BOTH", "Mushrooms saprophytes; bread mould Rhizopus fungus."),
 app("Why are decomposers important in ecosystems?", "पारिस्थितिक तंत्र में अपघटक क्यों महत्वपूर्ण हैं?", "They break down dead organic matter and recycle nutrients.", ["They produce all the oxygen", "They fix nitrogen only", "They prevent nutrient cycling"], "Decomposers organic matter ko inorganic nutrients me convert karke nutrient cycle complete karte hain.")),

("biology","misc2.json"): ("bio.biology.biology_basics",
 st("Bacterial cell walls contain peptidoglycan.", "Viruses contain ribosomes.", "बैक्टीरियल कोशिका भित्ति में पेप्टिडोग्लाइकन होता है।", "वायरस में राइबोसोम होते हैं।", "ONE", "Bacteria peptidoglycan; viruses me ribosomes nahi hote."),
 app("Why are viruses called obligate intracellular parasites?", "वायरस को अनिवार्य अंतःकोशिकीय परजीवी क्यों कहा जाता है?", "They can replicate only inside a living host cell.", ["They photosynthesise", "They have their own ribosomes", "They reproduce by binary fission"], "Viruses ke paas replication machinery nahi; host cell machinery hi use karte hain.")),

("biology","nervous.json"): ("bio.human_physiology.nervous_system",
 st("The autonomic nervous system controls involuntary functions.", "The somatic nervous system controls skeletal muscles.", "स्वायत्त तंत्रिका तंत्र अनैच्छिक कार्यों को नियंत्रित करता है।", "कायिक तंत्रिका तंत्र कंकाल पेशियों को नियंत्रित करता है।", "BOTH", "Autonomic involuntary; somatic skeletal voluntary control."),
 app("Why is the brain protected by cerebrospinal fluid?", "मस्तिष्क को सेरेब्रोस्पाइनल द्रव से क्यों सुरक्षित रखा जाता है?", "It cushions the brain against shock and supports exchange of nutrients.", ["It produces nerve impulses", "It stores memories", "It replaces neurons"], "CSF shock absorber hai aur brain/spinal cord ke liye buoyancy/nutrient exchange provide karta hai.")),

("biology","reproduction.json"): ("bio.human_physiology.reproductive_system",
 st("The uterus nourishes the developing embryo.", "Fertilization normally occurs in the fallopian tube.", "गर्भाशय विकासशील भ्रूण का पोषण करता है।", "निषेचन सामान्यतः फैलोपियन नलिका में होता है।", "BOTH", "Uterus implantation/nourishment; fertilization fallopian tube me."),
 app("Why is the menstrual cycle interrupted during pregnancy?", "गर्भावस्था में मासिक चक्र क्यों रुक जाता है?", "Progesterone maintains the endometrium and prevents its breakdown.", ["Oestrogen falls to zero", "The ovaries are removed", "The uterus stops growing"], "High progesterone endometrial lining maintain karta hai, isliye menstruation nahi hoti.")),

("biology","respiratory.json"): ("bio.human_physiology.respiratory_system",
 st("Oxygen is transported mainly as oxyhaemoglobin.", "Carbon dioxide is transported mainly as bicarbonate.", "ऑक्सीजन मुख्यतः ऑक्सीहीमोग्लोबिन के रूप में परिवहन होती है।", "कार्बन डाइऑक्साइड मुख्यतः बाइकार्बोनेट के रूप में परिवहन होती है।", "BOTH", "O2 mainly oxyhaemoglobin; CO2 mainly bicarbonate."),
 app("Why is carbon monoxide dangerous?", "कार्बन मोनोऑक्साइड खतरनाक क्यों है?", "It binds haemoglobin much more strongly than oxygen, reducing oxygen transport.", ["It increases haemoglobin", "It dissolves alveoli", "It prevents breathing entirely"], "CO affinity for haemoglobin high hai, isliye carboxyhaemoglobin banta hai aur tissue hypoxia hoti hai.")),

("biology","scientific_names.json"): ("bio.taxonomy.classification",
 st("The species epithet begins with a lowercase letter.", "Both parts of a binomial name are italicised.", "प्रजाति विशेषण छोटे अक्षर से शुरू होता है।", "द्विनाम के दोनों भाग तिरछे अक्षरों में लिखे जाते हैं।", "BOTH", "Species epithet lowercase; printed binomial name ke dono parts italics."),
 app("Why is Panthera leo placed in the same genus as Panthera tigris?", "पैंथेरा लियो को पैंथेरा टाइग्रिस के समान वंश में क्यों रखा जाता है?", "They share genus-level characteristics such as a retractile claw structure and skull features.", ["They interbreed to produce fertile offspring", "They have identical species epithets", "They belong to different families"], "Dono Panthera genus ke shared characters rakhte hain; species alag hain.")),
}

def add(path, tag, s, a):
    data=json.load(open(path,encoding='utf-8'))
    seen={q['qe'].strip().lower() for q in data}
    added=0
    qe,qh,code,exp=s
    correct=ST_OPTS[ST_MAP[code]]; pool=[x for x in ST_OPTS if x!=correct]
    for qe2,qh2,correct2,pool2,exp2 in [(qe,qh,correct,pool,exp)]+[a]:
        assert correct2 not in pool2, (qe2,correct2)
        opts=list(pool2)+[correct2]
        assert len(opts)==4 and len(set(opts))==4
        if qe2.strip().lower() in seen: continue
        data.append({"qe":qe2,"qh":qh2,"o":opts,"a":3,"e":exp2,"topic_tag":tag})
        seen.add(qe2.strip().lower()); added+=1
    json.dump(data,open(path,'w',encoding='utf-8'),ensure_ascii=False,indent=2); open(path,'a',encoding='utf-8').write('\n')
    return added

if __name__=='__main__':
    for (sub,fn),(tag,s,a) in CHAPTERS.items():
        n=add(ROOT/'revision'/'static'/sub/fn,tag,s,a)
        print(sub,fn,'+',n)
