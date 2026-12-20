#!/usr/bin/env python3
"""BPSC-level layered questions: wave/EM, modern, semiconductor, applied."""
# Run gen_static_physics_ar_balance.py after this script.
import json
import os

BASE = "revision/static/physics"
AR = [
    "Both A and R are true, and R is the correct explanation of A.",
    "Both A and R are true, but R is not the correct explanation of A.",
    "A is true, but R is false.",
    "A is false, but R is true.",
]
ST = ["1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2"]


def ar(qe, qh, exp, tag, n):
    return (qe, qh, AR[n], [x for i, x in enumerate(AR) if i != n], exp, tag)


def st(qe, qh, exp, tag, n):
    return (qe, qh, ST[n], [x for i, x in enumerate(ST) if i != n], exp, tag)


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


WAVE = [
    ar("Assertion (A): Sound waves cannot be polarized.\nReason (R): Sound waves are longitudinal in nature.",
       "अभिकथन (A): ध्वनि तरंगों का ध्रुवण नहीं किया जा सकता।\nकारण (R): ध्वनि तरंगें अनुदैर्ध्य प्रकृति की होती हैं।",
       "Polarization sirf transverse waves me possible hai. Sound longitudinal hai, isliye polarize nahi hoti; R sahi explanation hai.", "physics.waves.sound_and_wave_motion", 0),
    ar("Assertion (A): In Young's double-slit experiment, the fringe width increases when the slit separation is decreased.\nReason (R): Fringe width is inversely proportional to the slit separation.",
       "अभिकथन (A): यंग के द्वि-झिरी प्रयोग में झिरियों के बीच दूरी घटाने पर फ्रिंज चौड़ाई बढ़ जाती है।\nकारण (R): फ्रिंज चौड़ाई झिरी पृथक्करण के व्युत्क्रमानुपाती होती है।",
       "Slit separation d ghatne par fringe width badhti hai, kyunki dono inverse relation me hain. R, A ki sahi vyakhya hai.", "physics.optics.wave_optics", 0),
    ar("Assertion (A): Gamma rays carry more energy than radio waves.\nReason (R): Gamma rays have a much higher frequency than radio waves.",
       "अभिकथन (A): गामा किरणों की ऊर्जा रेडियो तरंगों से अधिक होती है।\nकारण (R): गामा किरणों की आवृत्ति रेडियो तरंगों से बहुत अधिक होती है।",
       "Photon energy frequency ke proportional hai. Gamma ki frequency sabse zyada, isliye energy bhi zyada; R sahi explanation hai.", "physics.electromagnetism.electromagnetic_waves", 0),
    st("Consider the following statements:\n1. Light is an electromagnetic wave.\n2. Light can travel through a vacuum.",
       "निम्नलिखित कथनों पर विचार करें:\n1. प्रकाश एक विद्युतचुंबकीय तरंग है।\n2. प्रकाश निर्वात से होकर जा सकता है।",
       "Light EM wave hai, isliye usse kisi material medium ki zaroorat nahi; vacuum me bhi travel karti hai.", "physics.electromagnetism.electromagnetic_waves", 2),
    st("Consider the following statements:\n1. In interference, light energy is redistributed into bright and dark regions.\n2. In diffraction, light bends around the edges of an obstacle.",
       "निम्नलिखित कथनों पर विचार करें:\n1. व्यतिकरण में प्रकाश ऊर्जा चमकीले और गहरे क्षेत्रों में पुनर्वितरित हो जाती है।\n2. विवर्तन में प्रकाश किसी रुकावट के किनारों के चारों ओर मुड़ जाता है।",
       "Interference me superposition se energy bright/dark fringes me redistribute hoti hai. Diffraction obstacle ke edge par light ke bend hone ko kehte hain.", "physics.optics.wave_optics", 2),
    st("Consider the following statements:\n1. All electromagnetic waves travel at the same speed in vacuum.\n2. The speed of light in a material medium is independent of its wavelength.",
       "निम्नलिखित कथनों पर विचार करें:\n1. निर्वात में सभी विद्युतचुंबकीय तरंगें एक ही चाल से चलती हैं।\n2. किसी पदार्थ में प्रकाश की चाल उसकी तरंगदैर्ध्य पर निर्भर नहीं करती।",
       "Vacuum me sabhi EM waves ki speed c same hoti hai. Material medium me dispersion ki wajah se speed wavelength par depend karti hai, isliye second statement galat hai.", "physics.electromagnetism.electromagnetic_waves", 0),
    ("A convex lens can burn a piece of paper in sunlight because it:",
     "उत्तल लेंस धूप में कागज को जला सकता है क्योंकि वह:",
     "converges parallel sunlight to a small bright focal spot",
     ["diverges sunlight over a large area", "absorbs all the sunlight itself", "reflects sunlight back to the Sun"],
     "Convex lens parallel rays ko focus par converge karta hai. Wahan energy chhote area me concentrate hoti hai, isliye temperature badhkar paper jal jata hai.",
     "physics.optics.light_and_optics"),
    ("A camera lens forms on the sensor:",
     "कैमरा लेंस सेंसर पर कैसा प्रतिबिंब बनाता है?",
     "a real and inverted image",
     ["a virtual and erect image", "a virtual and inverted image", "no image at all"],
     "Camera me object usually lens ke focal length se door hota hai. Isliye real, inverted aur generally diminished image sensor par banti hai.",
     "physics.optics.light_and_optics"),
    ("Radio waves can bend around hills and buildings more easily than visible light because radio waves have:",
     "रेडियो तरंगें पहाड़ियों और इमारतों के चारों ओर दृश्य प्रकाश की तुलना में अधिक आसानी से मुड़ जाती हैं क्योंकि रेडियो तरंगों की:",
     "much longer wavelength",
     ["much higher frequency", "zero energy", "no electric field"],
     "Diffraction ka effect tab zyada hota hai jab wavelength obstacle ke size ke lagbhag ya usse badi ho. Radio ki wavelength metres me hoti hai, visible light ki nanometres me.",
     "physics.electromagnetism.electromagnetic_waves"),
    ("A TV remote control usually communicates with the TV using:",
     "टीवी रिमोट सामान्यतः टीवी से किसके द्वारा संचार करता है?",
     "infrared radiation",
     ["gamma rays", "X-rays", "ultraviolet radiation"],
     "Remote me IR LED hoti hai. Receiver IR pulses ko electrical signal me badalta hai; ye low power aur safe communication hai.",
     "physics.electromagnetism.electromagnetic_waves"),
]

MODERN = [
    ar("Assertion (A): Photoelectric emission depends on the frequency of light, not on its intensity.\nReason (R): A single photon can eject an electron only if its energy exceeds the work function.",
       "अभिकथन (A): प्रकाश-विद्युत उत्सर्जन प्रकाश की आवृत्ति पर निर्भर करता है, तीव्रता पर नहीं।\nकारण (R): एक फोटॉन इलेक्ट्रॉन को तभी बाहर निकाल सकता है जब उसकी ऊर्जा कार्य-फलन से अधिक हो।",
       "Emission ke liye photon energy hf work function se badi honi chahiye. Intensity sirf photons ki sankhya badhati hai, isliye R sahi explanation hai.", "physics.modern.photoelectric_effect", 0),
    ar("Assertion (A): Isotopes of an element have nearly identical chemical properties.\nReason (R): They have the same number of protons and electrons.",
       "अभिकथन (A): किसी तत्व के समस्थानिकों के रासायनिक गुण लगभग समान होते हैं।\nकारण (R): उनमें प्रोटॉन और इलेक्ट्रॉनों की संख्या समान होती है।",
       "Chemical properties electrons ki arrangement par depend karti hain. Isotopes me proton/electron same, neutron different hote hain, isliye R sahi explanation hai.", "physics.modern.atomic_structure", 0),
    ar("Assertion (A): Nuclear fusion releases energy for light nuclei.\nReason (R): The binding energy per nucleon increases as light nuclei fuse into a heavier nucleus.",
       "अभिकथन (A): हल्के नाभिकों के संलयन से ऊर्जा निकलती है।\nकारण (R): हल्के नाभिकों के मिलकर भारी नाभिक बनने पर प्रति न्यूक्लियॉन बंधन ऊर्जा बढ़ती है।",
       "Fusion me product ki binding energy per nucleon zyada hoti hai; ye extra binding energy released energy ke roop me milti hai.", "physics.modern.nuclear_physics", 0),
    st("Consider the following statements:\n1. Alpha particles are helium nuclei.\n2. Beta particles are electrons or positrons.",
       "निम्नलिखित कथनों पर विचार करें:\n1. अल्फा कण हीलियम नाभिक होते हैं।\n2. बीटा कण इलेक्ट्रॉन या पॉजिट्रॉन होते हैं।",
       "Alpha = 2 protons + 2 neutrons (He nucleus). Beta = fast electron ya positron, jo nucleus ke decay se nikalta hai.", "physics.modern.nuclear_physics", 2),
    st("Consider the following statements:\n1. Gamma rays are deflected by an electric field.\n2. Alpha particles are deflected by a magnetic field.",
       "निम्नलिखित कथनों पर विचार करें:\n1. गामा किरणें विद्युत क्षेत्र से विक्षेपित होती हैं।\n2. अल्फा कण चुंबकीय क्षेत्र से विक्षेपित होते हैं।",
       "Gamma charge-less photon hai, isliye electric/magnetic field se deflect nahi hoti. Alpha charged hai, isliye magnetic field me deflect hota hai.", "physics.modern.nuclear_physics", 1),
    st("Consider the following statements:\n1. In nuclear fission, a heavy nucleus splits into lighter nuclei.\n2. In nuclear fusion, light nuclei combine to form a heavier nucleus.",
       "निम्नलिखित कथनों पर विचार करें:\n1. नाभिकीय विखंडन में भारी नाभिक हल्के नाभिकों में टूटता है।\n2. नाभिकीय संलयन में हल्के नाभिक मिलकर भारी नाभिक बनाते हैं।",
       "Fission = heavy nucleus ka splitting (jaise uranium). Fusion = light nuclei ka joining (jaise Sun me hydrogen se helium).", "physics.modern.nuclear_physics", 2),
    ("A Geiger counter detects ionizing radiation by:",
     "गीगर काउंटर आयनकारी विकिरण का पता कैसे लगाता है?",
     "producing electrical pulses when radiation ionizes gas inside a tube",
     ["measuring the temperature of the source", "using a magnetic compass needle", "reflecting radiation with a mirror"],
     "Geiger tube ke gas me radiation ion pairs banata hai. High voltage inhe accelerate karke avalanche banata hai, jisse countable electrical pulse milta hai.",
     "physics.modern.nuclear_physics"),
    ("Carbon-14 dating is not suitable for a steel tool because:",
     "कार्बन-14 डेटिंग स्टील के औजार के लिए उपयुक्त क्यों नहीं है?",
     "steel never exchanged carbon with the living environment",
     ["steel contains too much carbon-14", "carbon-14 decays only in water", "steel is always older than Earth"],
     "Carbon-14 dating organic (living) material ke liye hai. Steel jaise manufactured inorganic objects ne carbon exchange nahi kiya, isliye method lagu nahi hota.",
     "physics.modern.nuclear_physics"),
    ("A nuclear reactor is surrounded by thick concrete and lead shielding mainly to absorb:",
     "नाभिकीय रिएक्टर को मोटी कंक्रीट और सीसा परत से घेरा जाता है, मुख्यतः किसे अवशोषित करने के लिए?",
     "gamma radiation and neutrons",
     ["only visible light", "sound waves", "radio waves used for communication"],
     "Fission se gamma rays aur neutrons nikalte hain. Concrete/lead gamma ko rokte hain aur hydrogen-rich/borated materials neutrons ko slow/absorb karte hain.",
     "physics.modern.nuclear_physics"),
    ("X-rays and gamma rays differ mainly in that X-rays usually originate from:",
     "एक्स-किरणें और गामा किरणें मुख्य रूप से इस बात में भिन्न हैं कि एक्स-किरणें सामान्यतः कहाँ से उत्पन्न होती हैं?",
     "electron transitions or deceleration, while gamma rays come from the nucleus",
     ["nuclear fission only, while gamma rays come from electron shells", "sound waves, while gamma rays are light", "chemical reactions, while gamma rays are heat"],
     "X-rays electronic shell transitions ya fast electron ke braking se banti hain. Gamma rays excited nucleus ke de-excitation se nikalti hain; isliye origin alag hai.",
     "physics.modern.nuclear_physics"),
]

SEMI = [
    ar("Assertion (A): The conductivity of a semiconductor increases when it is heated.\nReason (R): Heating generates more electron-hole pairs.",
       "अभिकथन (A): अर्धचालक को गर्म करने पर उसकी चालकता बढ़ जाती है।\nकारण (R): गर्म करने से अधिक इलेक्ट्रॉन-होल युग्म बनते हैं।",
       "Heat se valence electrons conduction band me jaate hain, isliye charge carriers badhte hain aur conductivity badhti hai. Metals me opposite hota hai.", "physics.semiconductor.semiconductor_devices", 0),
    ar("Assertion (A): A p-n junction diode conducts easily in forward bias but not in reverse bias.\nReason (R): The depletion region widens in reverse bias.",
       "अभिकथन (A): p-n संधि डायोड अग्र अभिनत में आसानी से चालन करता है, पश्च अभिनत में नहीं।\nकारण (R): पश्च अभिनत में अवक्षय क्षेत्र चौड़ा हो जाता है।",
       "Reverse bias me barrier badh jata hai aur depletion region widen hoti hai, isliye current bahut kam. Forward bias me barrier kam hota hai. R sahi explanation hai.", "physics.semiconductor.semiconductor_devices", 0),
    ar("Assertion (A): A transistor can amplify a signal.\nReason (R): A small base current controls a much larger collector current.",
       "अभिकथन (A): ट्रांजिस्टर किसी संकेत को प्रवर्धित कर सकता है।\nकारण (R): छोटी आधार धारा बहुत बड़ी संग्राहक धारा को नियंत्रित करती है।",
       "Transistor me base current ka chhota change collector current me bada change laata hai; isi current gain se amplification hota hai.", "physics.semiconductor.semiconductor_devices", 0),
    st("Consider the following statements:\n1. In an n-type semiconductor, electrons are the majority carriers.\n2. In a p-type semiconductor, holes are the majority carriers.",
       "निम्नलिखित कथनों पर विचार करें:\n1. n-प्रकार अर्धचालक में इलेक्ट्रॉन बहुसंख्यक वाहक होते हैं।\n2. p-प्रकार अर्धचालक में होल बहुसंख्यक वाहक होते हैं।",
       "Pentavalent doping se n-type me electrons badhte hain; trivalent doping se p-type me holes badhte hain.", "physics.semiconductor.semiconductor_devices", 2),
    st("Consider the following statements:\n1. An LED emits light when forward biased.\n2. A solar cell works on the photovoltaic effect.",
       "निम्नलिखित कथनों पर विचार करें:\n1. एलईडी अग्र अभिनत होने पर प्रकाश उत्सर्जित करती है।\n2. सौर सेल फोटोवोल्टिक प्रभाव पर काम करता है।",
       "LED forward bias me electron-hole recombination se light deti hai. Solar cell light absorb karke electron-hole pairs se voltage/current banata hai.", "physics.semiconductor.semiconductor_devices", 2),
    st("Consider the following statements:\n1. NAND is called a universal logic gate.\n2. An XOR gate gives output 1 when both inputs are equal.",
       "निम्नलिखित कथनों पर विचार करें:\n1. NAND को सार्वभौमिक लॉजिक गेट कहा जाता है।\n2. XOR गेट दोनों इनपुट समान होने पर निर्गम 1 देता है।",
       "NAND se saare basic gates ban sakte hain, isliye universal hai. XOR inputs alag hone par 1 deta hai; same inputs par 0.", "physics.semiconductor.digital_electronics", 0),
    ("The colour of light emitted by an LED depends mainly on:",
     "एलईडी से निकलने वाले प्रकाश का रंग मुख्यतः किस पर निर्भर करता है?",
     "the band gap of the semiconductor material",
     ["the thickness of its connecting wires", "the direction of the current only", "the size of the plastic casing"],
     "Recombination me electron ki energy band gap ke barabar photon banati hai. Different band gaps different wavelengths/colours dete hain, isliye material se colour decide hota hai.",
     "physics.semiconductor.semiconductor_devices"),
    ("A capacitor filter is used after a rectifier to:",
     "दिष्टकारी के बाद कैपेसिटर फिल्टर का उपयोग किस लिए किया जाता है?",
     "smooth the pulsating DC output",
     ["increase the AC ripple", "convert DC back into AC", "amplify the signal"],
     "Rectifier pulsating DC deta hai. Capacitor charge-discharge karke voltage ke fluctuations ko smooth karta hai, isliye output zyada steady DC jaisa ho jata hai.",
     "physics.semiconductor.semiconductor_devices"),
    ("In a common-emitter amplifier, the output voltage is:",
     "कॉमन-एमिटर प्रवर्धक में निर्गम वोल्टेज:",
     "180° out of phase with the input voltage",
     ["in phase with the input voltage", "always zero", "independent of the input"],
     "Input badhne par base current badhta hai, collector current badhta hai aur collector voltage ghatta hai. Isliye output input ke opposite phase me hota hai.",
     "physics.semiconductor.semiconductor_devices"),
    ("A transistor operating in the cutoff region behaves like:",
     "कटऑफ क्षेत्र में काम करने वाला ट्रांजिस्टर किसकी तरह व्यवहार करता है?",
     "an open switch",
     ["a closed switch", "a perfect conductor", "an amplifier with maximum gain"],
     "Cutoff me base-emitter junction forward biased nahi hota, isliye collector current lagbhag zero. Tab transistor open switch jaisa kaam karta hai.",
     "physics.semiconductor.semiconductor_devices"),
]

APPLIED = [
    ar("Assertion (A): A fuse protects an electrical appliance from excessive current.\nReason (R): The fuse wire melts and breaks the circuit when current exceeds its rating.",
       "अभिकथन (A): फ्यूज विद्युत उपकरण को अत्यधिक धारा से बचाता है।\nकारण (R): धारा रेटिंग से अधिक होने पर फ्यूज का तार पिघलकर परिपथ तोड़ देता है।",
       "Fuse series me lagta hai aur overcurrent par pighal kar circuit isolate karta hai; R sahi explanation hai.", "physics.applied.everyday_applications", 0),
    ar("Assertion (A): A metal detector can detect a buried metal object.\nReason (R): The detector uses eddy currents induced in the metal.",
       "अभिकथन (A): मेटल डिटेक्टर जमीन में दबी धातु की वस्तु का पता लगा सकता है।\nकारण (R): डिटेक्टर धातु में प्रेरित भंवर धाराओं का उपयोग करता है।",
       "Search coil ka changing magnetic field metal me eddy currents paida karta hai; ye coil ke field ko badalte hain aur detector signal deta hai.", "physics.applied.everyday_applications", 0),
    ar("Assertion (A): An altimeter in an aircraft measures altitude using atmospheric pressure.\nReason (R): Atmospheric pressure decreases with increasing height.",
       "अभिकथन (A): वायुयान का अल्टीमीटर वायुमंडलीय दाब से ऊँचाई मापता है।\nकारण (R): ऊँचाई बढ़ने पर वायुमंडलीय दाब घटता है।",
       "Altimeter pressure ko calibrated altitude scale me convert karta hai; upar jane par pressure ghatta hai, isliye R sahi explanation hai.", "physics.applied.everyday_applications", 0),
    st("Consider the following statements:\n1. A barometer measures atmospheric pressure.\n2. A lactometer is used to check the purity of milk.",
       "निम्नलिखित कथनों पर विचार करें:\n1. बैरोमीटर वायुमंडलीय दाब मापता है।\n2. लैक्टोमीटर दूध की शुद्धता जाँचने के लिए उपयोग होता है।",
       "Barometer atmospheric pressure ka instrument hai. Lactometer milk ki density/relative density se paani ki milawat ka andaza deta hai.", "physics.applied.everyday_applications", 2),
    st("Consider the following statements:\n1. Ultrasound is used for medical imaging.\n2. X-rays are non-ionizing radiation.",
       "निम्नलिखित कथनों पर विचार करें:\n1. अल्ट्रासाउंड का उपयोग चिकित्सा इमेजिंग में होता है।\n2. एक्स-किरणें अनायनकारी विकिरण हैं।",
       "Ultrasound imaging use hota hai. X-rays ionizing hain, isliye tissue damage ka risk hota hai; second statement galat hai.", "physics.applied.medical_applications", 0),
    st("Consider the following statements:\n1. MRI uses strong magnetic fields and radio waves.\n2. A CT scan uses X-rays.",
       "निम्नलिखित कथनों पर विचार करें:\n1. MRI मजबूत चुंबकीय क्षेत्र और रेडियो तरंगों का उपयोग करता है।\n2. CT स्कैन एक्स-किरणों का उपयोग करता है।",
       "MRI magnetic field + radio-frequency pulses se image banata hai. CT scan X-ray absorption se cross-sectional images banata hai.", "physics.applied.medical_applications", 2),
    ("A pitot tube in an aircraft is used to measure:",
     "वायुयान में पिटोट ट्यूब किसे मापने के लिए उपयोग होती है?",
     "airspeed from the pressure difference between moving and static air",
     ["the magnetic heading of the aircraft", "the altitude from radio waves", "the temperature of the engine"],
     "Pitot tube ke opening par moving air ka stagnation pressure zyada hota hai. Static port se difference, airspeed me convert hota hai.",
     "physics.applied.everyday_applications"),
    ("A cardiac pacemaker helps a patient by:",
     "हृदय का पेसमेकर रोगी की सहायता कैसे करता है?",
     "delivering controlled electrical pulses to regulate the heartbeat",
     ["increasing the oxygen content of blood directly", "replacing a damaged heart valve", "measuring blood pressure continuously"],
     "Pacemaker heart ke natural electrical conduction ko support karta hai. Jab heart slow ya irregular ho, chhote electrical pulses se rhythm maintain hota hai.",
     "physics.applied.medical_applications"),
    ("A gyroscope in an aircraft is mainly used to determine:",
     "वायुयान में जायरोस्कोप मुख्यतः किसे निर्धारित करने के लिए उपयोग होता है?",
     "the aircraft's orientation and attitude",
     ["the fuel level in the wings", "the outside temperature", "the magnetic strength of Earth"],
     "Gyroscope ka spin axis space me direction maintain karta hai. Isse aircraft ka pitch, roll aur yaw/orientation pata chalta hai.",
     "physics.applied.everyday_applications"),
    ("A CT scan is often preferred over a simple X-ray when doctors need:",
     "डॉक्टरों को कब साधारण एक्स-रे की तुलना में CT स्कैन अधिक पसंद किया जाता है?",
     "detailed cross-sectional images of soft tissue and internal structures",
     ["only a picture of the skin surface", "a measurement of blood pressure", "a recording of heart sounds"],
     "CT me X-ray source aur detector ghumkar many angles se data lete hain; computer cross-sectional images banata hai. Isliye soft tissue aur internal structures zyada detail me dikhte hain.",
     "physics.applied.medical_applications"),
]


if __name__ == "__main__":
    add("wave_optics_em.json", WAVE)
    add("modern_physics.json", MODERN)
    add("semiconductor_electronics.json", SEMI)
    add("applied_physics.json", APPLIED)
