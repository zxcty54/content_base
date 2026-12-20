#!/usr/bin/env python3
"""Append HOTS (thinking/application) MCQs to existing static physics chapters.

Part C: fluids/elasticity, wave optics/EM, modern, semiconductors, applied.
"""
import json
import os

BASE = "revision/static/physics"


def add(filename, rows):
    path = os.path.join(BASE, filename)
    data = json.load(open(path, encoding="utf-8"))
    seen = {q["qe"] for q in data}
    start = len(data)
    added = 0
    for idx, (qe, qh, correct, decoys, exp, tag) in enumerate(rows):
        if qe in seen:
            continue
        assert len(decoys) == 3
        assert len(set([correct] + decoys)) == 4, qe
        key = (start + idx) % 4
        o, di = [], 0
        for pos in range(4):
            if pos == key:
                o.append(correct)
            else:
                o.append(decoys[di])
                di += 1
        data.append({"qe": qe, "qh": qh, "o": o, "a": key, "e": exp, "topic_tag": tag})
        seen.add(qe)
        added += 1
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    print(filename, "added", added, "total", len(data))


FLUIDS = [
    ("Liquid rises in a straw when you suck on it because:",
     "स्ट्रॉ से चूसने पर उसमें तरल ऊपर क्यों चढ़ता है?",
     "the pressure inside the straw falls and atmospheric pressure pushes the liquid up",
     ["the liquid is pulled up by a vacuum with no external force", "your mouth creates gravity inside the straw", "the straw's surface tension pushes the liquid down"],
     "Suck karne par straw ke andar ka pressure kam ho jata hai. Bahar ka atmospheric pressure liquid par zyada lagta hai, isliye liquid upar chala aata hai.",
     "physics.fluids.fluid_mechanics"),
    ("Two boats moving parallel and close together tend to drift towards each other because:",
     "समांतर और पास-पास चल रही दो नावें एक-दूसरे की ओर क्यों खिंचती हैं?",
     "water speed between them is higher, so the pressure there is lower",
     ["their engines attract each other magnetically", "water pressure between them is higher", "gravity between the boats becomes stronger"],
     "Dono boats ke beech paani tez chalta hai. Bernoulli ke principle se jahan speed zyada, wahan pressure kam; isliye bahar ka zyada pressure unhe paas dhakel deta hai.",
     "physics.fluids.fluid_mechanics"),
    ("A helium-filled balloon rises in air because:",
     "हीलियम भरा गुब्बारा हवा में ऊपर क्यों उठता है?",
     "the buoyant force on it is greater than its weight",
     ["helium has no mass", "gravity does not act on helium", "air pushes it downward more than upward"],
     "Helium ki density hawa se kam hoti hai. Displaced air ka weight balloon ke weight se zyada hota hai, isliye net upward buoyant force milta hai.",
     "physics.fluids.fluid_mechanics"),
    ("A dam wall is made thicker at the bottom because:",
     "बाँध की दीवार नीचे से मोटी बनाई जाती है क्योंकि:",
     "liquid pressure increases with depth",
     ["water temperature is lowest at the bottom", "the bottom has no water pressure", "the wall's weight increases with height"],
     "Depth badhne par liquid column ka pressure ρgh badhta hai. Isliye neeche zyada pressure ko rokne ke liye wall moti banai jati hai.",
     "physics.fluids.fluid_mechanics"),
    ("A metal wire stretched beyond its elastic limit:",
     "प्रत्यास्थ सीमा से अधिक खींचा गया धातु का तार:",
     "does not return to its original length when the load is removed",
     ["returns perfectly to its original length", "becomes a perfect conductor", "loses all its mass"],
     "Elastic limit ke baad deformation permanent ho jati hai. Load hatane par bhi wire apni purani length tak wapas nahi aata.",
     "physics.elasticity.elasticity"),
    ("A thick glass tumbler may crack when boiling water is poured into it because:",
     "मोटे काँच के गिलास में उबलता पानी डालने पर वह टूट सकता है क्योंकि:",
     "uneven expansion between its inner and outer surfaces sets up thermal stress",
     ["glass melts at 100°C", "the water's surface tension breaks the glass", "the tumbler absorbs all the heat uniformly"],
     "Andar ki surface pehle garam hokar phailti hai, bahar ki surface thandi rehti hai. Is uneven expansion se stress paida hota hai aur glass crack ho jata hai.",
     "physics.elasticity.elasticity"),
]

WAVE = [
    ("A soap bubble often turns black just before bursting because:",
     "साबुन का बुलबुला फूटने से ठीक पहले काला क्यों दिखाई देता है?",
     "the film becomes extremely thin and reflected waves cancel by destructive interference",
     ["all colours are absorbed by the soap", "the bubble stops reflecting any light", "the soap film becomes a perfect mirror"],
     "Film bahut patli hone par reflected light ke path difference bahut kam ho jata hai. Isliye destructive interference se reflected light lagbhag cancel ho jati hai aur bubble dark dikhta hai.",
     "physics.optics.wave_optics"),
    ("Two polaroid sheets are crossed so that no light passes through. If a third polaroid is inserted at 45° between them, the screen:",
     "दो पोलरॉइड शीटें क्रॉस्ड हैं, इसलिए कोई प्रकाश नहीं जाता। यदि उनके बीच 45° पर तीसरी शीट रख दी जाए, तो पर्दा:",
     "becomes brighter because the middle sheet rotates the plane of polarization",
     ["remains completely dark", "becomes darker than before", "shows only ultraviolet light"],
     "Pehli sheet se polarized light teesri sheet se guzarte waqt 45° ghum jati hai. Ab doosri sheet ke liye light ke paas component hai, isliye kuch light nikal jati hai.",
     "physics.optics.wave_optics"),
    ("The sky appears black to an astronaut on the Moon because:",
     "चंद्रमा पर अंतरिक्ष यात्री को आकाश काला क्यों दिखाई देता है?",
     "there is no atmosphere to scatter sunlight",
     ["the Sun does not shine near the Moon", "the Moon has no gravity", "sunlight cannot travel through space"],
     "Sky ka blue colour air molecules ke scattering se banta hai. Moon par atmosphere nahi hai, isliye scattered light nahi milti aur sky black dikhta hai.",
     "physics.optics.wave_optics"),
    ("Red is used for danger signals because red light:",
     "खतरे के संकेतों के लिए लाल रंग का उपयोग क्यों किया जाता है?",
     "has the longest visible wavelength and is scattered least, so it stays visible over long distances",
     ["has the highest frequency of all colours", "is absorbed most strongly by air", "travels faster than other colours in air"],
     "Red ki wavelength visible colours me sabse lambi hai. Isliye ye air me sabse kam scatter hoti hai aur door tak/fog me zyada clearly dikhti hai.",
     "physics.optics.wave_optics"),
    ("A microwave oven door has a metal mesh that blocks microwaves but lets you see inside because:",
     "माइक्रोवेव ओवन के दरवाज़े की धातु की जाली माइक्रोवेव रोकती है पर अंदर देखने देती है क्योंकि:",
     "the holes are smaller than the microwave wavelength but much larger than visible light wavelength",
     ["the mesh reflects visible light completely", "microwaves cannot travel through metal at all", "visible light has a longer wavelength than microwaves"],
     "Microwave ki wavelength holes se badi hoti hai, isliye wo mesh se bahar nahi nikal pati. Visible light ki wavelength holes se bahut chhoti hai, isliye wo aaram se guzar jati hai.",
     "physics.electromagnetism.electromagnetic_waves"),
    ("Ultraviolet radiation can damage living cells more than visible light because ultraviolet photons:",
     "पराबैंगनी विकिरण दृश्य प्रकाश की तुलना में जीवित कोशिकाओं को अधिक नुकसान क्यों पहुँचाता है?",
     "carry more energy and can break chemical bonds",
     ["have a longer wavelength than visible light", "are neutral and cannot interact with matter", "travel more slowly than visible light"],
     "Photon ki energy frequency ke proportional hoti hai. UV ki frequency visible se zyada hai, isliye uske photons DNA jaise molecules ke bonds tod sakte hain.",
     "physics.electromagnetism.electromagnetic_waves"),
]

MODERN = [
    ("Carbon-14 dating cannot be used to find the age of volcanic rocks because:",
     "ज्वालामुखीय चट्टानों की आयु ज्ञात करने के लिए कार्बन-14 डेटिंग का उपयोग क्यों नहीं किया जा सकता?",
     "rocks never contained living carbon and do not exchange carbon-14",
     ["rocks contain too much carbon-14", "carbon-14 decays only in water", "volcanic rocks are too young for any dating method"],
     "Carbon-14 living organisms me banta rehta hai aur marne ke baad decay hota hai. Rocks kabhi living nahi the, isliye unme carbon-14 dating ka basis lagu nahi hota.",
     "physics.modern.nuclear_physics"),
    ("The half-life of a radioactive isotope does not change with temperature because:",
     "किसी रेडियोऐक्टिव समस्थानिक की अर्ध-आयु तापमान के साथ क्यों नहीं बदलती?",
     "radioactive decay is a nuclear process unaffected by chemical or thermal conditions",
     ["temperature affects only the electrons outside the nucleus", "the isotope loses its mass when heated", "heat stops all nuclear reactions"],
     "Decay nucleus ke andar ki instability se hoti hai. Temperature mainly atomic/chemical motion ko affect karta hai, nucleus ke decay probability ko nahi.",
     "physics.modern.nuclear_physics"),
    ("If control rods are pushed deeper into a nuclear reactor core, the fission rate:",
     "यदि नाभिकीय रिएक्टर के कोर में नियंत्रण छड़ें और गहराई तक डाली जाएँ, तो विखंडन दर:",
     "decreases because more neutrons are absorbed",
     ["increases because more neutrons are released", "remains exactly the same", "becomes zero instantly"],
     "Control rods boron/cadmium jaise neutron-absorbing material ki hoti hain. Andar zyada jaane par zyada neutrons absorb hote hain aur chain reaction slow ho jata hai.",
     "physics.modern.nuclear_physics"),
    ("Gamma rays are more dangerous than alpha particles outside the body, but alpha particles are more dangerous when inhaled because:",
     "शरीर के बाहर गामा किरणें अल्फा कणों से अधिक खतरनाक हैं, पर साँस के साथ अंदर जाने पर अल्फा कण अधिक खतरनाक हैं क्योंकि:",
     "gamma rays penetrate deeply, while alpha particles deposit intense ionization in a small volume",
     ["alpha particles have no ionizing power", "gamma rays are absorbed completely by skin", "alpha particles travel faster than gamma rays"],
     "Gamma bahar se skin/tissue me gehre tak jati hai. Alpha bahar se skin rok leti hai, par andar pahunchne par apni poori energy bahut chhote volume me deposit karti hai, isliye zyada biological damage hota hai.",
     "physics.modern.nuclear_physics"),
    ("Achieving controlled nuclear fusion on Earth is difficult mainly because:",
     "पृथ्वी पर नियंत्रित नाभिकीय संलयन प्राप्त करना मुख्यतः कठिन क्यों है?",
     "positively charged nuclei must overcome electrostatic repulsion at very high temperature",
     ["fusion produces no energy", "nuclei repel each other gravitationally", "fusion requires no fuel"],
     "Fusion ke liye nuclei ko bahut paas laana padta hai. Dono positive hain, isliye Coulomb repulsion todne ke liye extremely high temperature/pressure chahiye.",
     "physics.modern.nuclear_physics"),
    ("An ionization-type smoke detector uses an alpha source because alpha particles:",
     "आयनन प्रकार का स्मोक डिटेक्टर अल्फा स्रोत का उपयोग क्यों करता है?",
     "ionize air and create a small current that smoke particles reduce",
     ["penetrate the detector casing easily", "make the alarm radioactive", "produce light visible in smoke"],
     "Alpha particles air ko ionize karke chhota current banate hain. Smoke ke particles ions ko neutralize kar dete hain, current gir jata hai aur alarm bajta hai.",
     "physics.modern.nuclear_physics"),
]

SEMI = [
    ("Unlike a metal, a semiconductor's resistance usually decreases when it is heated because:",
     "धातु की तुलना में अर्धचालक का प्रतिरोध गर्म करने पर सामान्यतः कम क्यों हो जाता है?",
     "more electron-hole pairs are generated, increasing the number of charge carriers",
     ["its atoms stop vibrating completely", "its electrons become heavier", "doping increases with temperature"],
     "Heat se semiconductor me zyada electron-hole pairs banate hain. Charge carriers badhne se conductivity badhti hai aur resistance ghat jati hai; metals me opposite hota hai.",
     "physics.semiconductor.semiconductor_devices"),
    ("To use an npn transistor as a switch in the ON state, its base-emitter junction must be:",
     "npn ट्रांजिस्टर को ON अवस्था के स्विच की तरह उपयोग करने के लिए उसकी आधार-उत्सर्जक संधि होनी चाहिए:",
     "forward biased",
     ["reverse biased", "at zero bias", "broken down permanently"],
     "ON state me emitter se electrons base me inject hone chahiye. Iske liye base-emitter junction forward biased hona zaroori hai, tabhi collector current behta hai.",
     "physics.semiconductor.semiconductor_devices"),
    ("A Zener diode keeps the voltage across a load nearly constant even when the input voltage varies because it operates:",
     "जेनर डायोड इनपुट वोल्टेज बदलने पर भी लोड के across वोल्टेज लगभग स्थिर क्यों रखता है?",
     "in reverse breakdown",
     ["in forward conduction only", "as a perfect insulator", "without any current"],
     "Reverse breakdown region me Zener diode ka voltage lagbhag constant rehta hai. Input badhne par extra current diode se nikal jata hai aur load voltage stable rehta hai.",
     "physics.semiconductor.semiconductor_devices"),
    ("The output of a solar cell increases on a brighter day because:",
     "अधिक चमकदार दिन में सौर सेल का उत्पादन क्यों बढ़ जाता है?",
     "more light generates more electron-hole pairs",
     ["the cell's band gap increases with light", "the cell becomes a conductor", "the Sun's photons carry no energy"],
     "Zyada light intensity se zyada photons absorb hote hain aur zyada electron-hole pairs bante hain. Isse current aur output power badh jati hai.",
     "physics.semiconductor.semiconductor_devices"),
    ("A MOSFET is preferred over a bipolar transistor in many digital circuits because it is:",
     "कई डिजिटल परिपथों में MOSFET को द्विध्रुवीय ट्रांजिस्टर पर प्राथमिकता क्यों दी जाती है?",
     "voltage-controlled and draws very little gate current",
     ["current-controlled and needs a large base current", "unable to switch rapidly", "made only of insulating material"],
     "MOSFET ka gate insulated hota hai, isliye gate current lagbhag zero hota hai aur ye voltage se control hota hai. Isse digital circuits me power loss kam hota hai.",
     "physics.semiconductor.semiconductor_devices"),
    ("A NAND gate with both its inputs joined together behaves as:",
     "जब NAND गेट के दोनों इनपुट आपस में जोड़ दिए जाएँ, तो वह किसकी तरह व्यवहार करता है?",
     "a NOT gate",
     ["an OR gate", "an AND gate", "a NOR gate"],
     "Dono inputs same honge to NAND ka output us input ka ulta hoga: 0 par 1 aur 1 par 0. Yahi NOT gate ka behaviour hai.",
     "physics.semiconductor.digital_electronics"),
]

APPLIED = [
    ("If a fuse of higher current rating is used than the appliance requires, the appliance may be damaged because:",
     "यदि उपकरण की आवश्यकता से अधिक धारा रेटिंग का फ्यूज लगा दिया जाए, तो उपकरण खराब हो सकता है क्योंकि:",
     "the fuse will not melt before excessive current damages the appliance",
     ["the fuse will melt too early", "the appliance will receive no current", "the fuse will increase the supply voltage"],
     "Fuse ka kaam rated current se zyada hone par pighal kar circuit todna hai. Bada fuse der se pighalta hai, isliye appliance ko overcurrent se pehle hi nuksan ho sakta hai.",
     "physics.applied.everyday_applications"),
    ("Metal bodies of electrical appliances are earthed to:",
     "विद्युत उपकरणों के धातु शरीर को अर्थिंग क्यों की जाती है?",
     "provide a safe path for leakage current to the ground",
     ["increase the current through the appliance", "store extra charge in the appliance", "make the appliance work on DC only"],
     "Insulation fail hone par metal body live ho sakti hai. Earthing se leakage current seedha zameen me chala jata hai aur user ko shock nahi lagta.",
     "physics.applied.everyday_applications"),
    ("An induction cooktop does not heat a glass vessel because:",
     "इंडक्शन कुकटॉप काँच के बर्तन को गर्म क्यों नहीं करता?",
     "the changing magnetic field cannot induce enough eddy current in glass",
     ["glass reflects all magnetic fields perfectly", "glass has a very high melting point", "the cooktop works only with liquids"],
     "Induction cooktop changing magnetic field se metal me eddy currents paida karta hai. Glass electrically conducting/ferromagnetic nahi hai, isliye usme enough eddy current aur heat nahi banti.",
     "physics.applied.everyday_applications"),
    ("Optical fibre is preferred over copper cable for long-distance communication because it:",
     "लंबी दूरी के संचार में तांबे के केबल की तुलना में ऑप्टिकल फाइबर को प्राथमिकता क्यों दी जाती है?",
     "has low signal loss and is immune to electromagnetic interference",
     ["carries electrical current more easily", "needs no transmitter or receiver", "works only for short distances"],
     "Optical fibre me light total internal reflection se chalti hai; signal loss kam hota hai aur external electromagnetic interference ka asar nahi hota. Copper me resistance aur interference ki problem hoti hai.",
     "physics.applied.everyday_applications"),
    ("Ultrasound gel is applied between the probe and the skin during scanning to:",
     "स्कैनिंग के समय प्रोब और त्वचा के बीच अल्ट्रासाउंड जेल क्यों लगाया जाता है?",
     "remove the air gap and improve transmission of sound waves",
     ["cool the probe to zero degrees", "make the skin electrically conductive", "produce X-rays at the skin surface"],
     "Air ke gaps sound waves ko strongly reflect karte hain. Gel air ko hata deta hai, isliye ultrasound waves body me achhe se transmit hoti hain aur clear image milti hai.",
     "physics.applied.medical_applications"),
    ("MRI is generally avoided for a patient with a metal implant because:",
     "धातु का प्रत्यारोपण वाले रोगी के लिए MRI सामान्यतः क्यों नहीं किया जाता?",
     "the strong magnetic field can move or heat the implant",
     ["MRI uses harmful gamma rays", "the implant blocks all sound waves", "the machine cannot work near any solid object"],
     "MRI me bahut strong magnetic field hota hai. Ferromagnetic implants field ki wajah se move ya heat ho sakte hain, isliye patient ko nuksan ka khatra hota hai.",
     "physics.applied.medical_applications"),
]


MISC = [
    ("The escape velocity from a planet does not depend on the mass of the escaping body because:",
     "किसी ग्रह से पलायन वेग बाहर जाने वाली वस्तु के द्रव्यमान पर निर्भर नहीं करता क्योंकि:",
     "escape speed is fixed by the planet's mass and radius, not by the body's mass",
     ["heavier bodies always need a greater escape speed", "escape speed depends only on the body's volume", "gravity disappears for very light bodies"],
     "Escape velocity planet ki mass aur radius se tay hoti hai. Body ki mass cancel ho jati hai, isliye feather aur rocket ke liye same escape speed chahiye (air resistance alag baat hai).",
     "physics.mechanics.gravitation"),
    ("We always see the same side of the Moon because:",
     "हमें चंद्रमा का हमेशा एक ही भाग क्यों दिखाई देता है?",
     "the Moon's rotation period equals its orbital period around Earth",
     ["the Moon does not rotate at all", "the Moon's far side is always in darkness", "Earth's gravity stops the Moon from rotating"],
     "Moon apni axis par utne hi samay me ghoomta hai jitne me Earth ka chakkar lagata hai. Is tidal locking ki wajah se humesha same face Earth ki taraf rehta hai.",
     "physics.mechanics.gravitation"),
    ("A solar eclipse does not occur every month because:",
     "हर महीने सूर्यग्रहण क्यों नहीं होता?",
     "the Moon's orbit is tilted relative to Earth's orbital plane",
     ["the Moon becomes invisible every month", "Earth's shadow covers the Sun every month", "the Moon stops moving after each orbit"],
     "Moon ka orbit Earth ke orbit ke plane se lagbhag 5° tilted hai. Isliye new moon par hamesha Sun-Moon-Earth ek seedhi line me nahi aate, isliye eclipse har mahine nahi hota.",
     "physics.mechanics.gravitation"),
    ("A light year is a unit of:",
     "प्रकाश वर्ष किसका मात्रक है?",
     "distance", ["time", "brightness", "speed"],
     "Light year me 'year' shabd hai, par ye light dwara ek year me tay ki gayi distance hai. Isliye ye length/distance ka unit hai, time ka nahi.",
     "physics.measurement.units_and_instruments"),
    ("A diamond sparkles brightly because:",
     "हीरा तेज चमक क्यों दिखाता है?",
     "light entering it undergoes total internal reflection many times before emerging",
     ["it absorbs all colours and re-emits white light", "it has a very low refractive index", "it converts heat into light"],
     "Diamond ka refractive index bahut high (~2.42) hai, isliye critical angle chhota hota hai. Andar ki light baar-baar total internal reflection karti hai aur alag directions me nikalti hai, isliye sparkle milti hai.",
     "physics.optics.light_and_optics"),
    ("A periscope allows a submariner to see above the water surface because it uses:",
     "पेरिस्कोप पनडुब्बी में बैठे व्यक्ति को पानी के ऊपर देखने देता है क्योंकि इसमें होते हैं:",
     "two mirrors that reflect light along a bent path",
     ["a strong lens that produces X-rays", "total internal reflection in air", "a prism that absorbs water"],
     "Periscope me do plane mirrors 45° par lagte hain. Pehla mirror upar ki light ko neeche bhejta hai aur doosra use eye tak pahunchata hai; isliye bina upar aaye view mil jata hai.",
     "physics.optics.light_and_optics"),
]


if __name__ == "__main__":
    add("fluids_elasticity.json", FLUIDS)
    add("wave_optics_em.json", WAVE)
    add("modern_physics.json", MODERN)
    add("semiconductor_electronics.json", SEMI)
    add("applied_physics.json", APPLIED)
    add("misc.json", MISC)
