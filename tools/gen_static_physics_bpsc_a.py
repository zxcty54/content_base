#!/usr/bin/env python3
"""BPSC-level layered questions: measurement, heat, work, fluids.

Each chapter gets 3 assertion-reason, 3 statement-based and 4 applied/HOTS items.
Non-numerical; answer stays inside the chapter.
"""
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


MEASUREMENT = [
    ar("Assertion (A): A measurement can be precise without being accurate.\nReason (R): Precision refers to the closeness of repeated readings, while accuracy refers to closeness to the true value.",
       "अभिकथन (A): कोई मापन परिशुद्ध हो सकता है, पर सटीक नहीं।\nकारण (R): परिशुद्धता बार-बार लिए गए पाठों की निकटता है, जबकि सटीकता वास्तविक मान के निकट होने को कहते हैं।",
       "Precision aur accuracy alag cheez hain. Instrument consistent readings de sakta hai (precise) par zero error ki wajah se true value se door (not accurate).", "physics.measurement.units_and_instruments", 0),
    ar("Assertion (A): A dimensionally correct equation may still be physically wrong.\nReason (R): Dimensional analysis cannot determine dimensionless numerical constants.",
       "अभिकथन (A): विमीय रूप से सही समीकरण फिर भी भौतिक रूप से गलत हो सकता है।\nकारण (R): विमीय विश्लेषण विमाहीन संख्यात्मक स्थिरांक नहीं निकाल सकता।",
       "Dimension match hona equation ki validity ki guarantee nahi deta. Dimensionless constants (jaise 2, π) dimensional analysis se nahi milte.", "physics.measurement.units_and_instruments", 0),
    ar("Assertion (A): The SI unit of density is kg/m³.\nReason (R): Density is mass per unit volume.",
       "अभिकथन (A): घनत्व का SI मात्रक kg/m³ है।\nकारण (R): घनत्व प्रति इकाई आयतन द्रव्यमान है।",
       "Density = mass/volume, isliye unit kg/m³ banta hai; R, A ki sahi vyakhya hai.", "physics.measurement.units_and_instruments", 0),
    st("Consider the following statements:\n1. A light year is a unit of time.\n2. An angstrom is a unit of length.",
       "निम्नलिखित कथनों पर विचार करें:\n1. प्रकाश वर्ष समय का मात्रक है।\n2. एंगस्ट्रॉम लंबाई का मात्रक है।",
       "Light year distance ka unit hai (light ek year me kitni door jati hai), time ka nahi. Angstrom length ka unit hai (1 Å = 10⁻¹⁰ m).", "physics.measurement.units_and_instruments", 1),
    st("Consider the following statements:\n1. Random errors can be reduced by taking repeated readings and averaging them.\n2. Zero error is a type of random error.",
       "निम्नलिखित कथनों पर विचार करें:\n1. बार-बार पाठ लेकर औसत निकालने से यादृच्छिक त्रुटियाँ कम की जा सकती हैं।\n2. शून्य त्रुटि एक यादृच्छिक त्रुटि है।",
       "Repeated readings ka average random error kam karta hai. Zero error systematic hota hai, random nahi.", "physics.measurement.units_and_instruments", 0),
    st("Consider the following statements:\n1. The least count of a screw gauge is usually smaller than that of a metre scale.\n2. A smaller least count generally means greater precision.",
       "निम्नलिखित कथनों पर विचार करें:\n1. स्क्रू गेज का अल्पतमांक सामान्यतः मीटर पैमाने से छोटा होता है।\n2. छोटा अल्पतमांक सामान्यतः अधिक परिशुद्धता दर्शाता है।",
       "Screw gauge chhoti measurements precise tareeke se leta hai; chhota least count yani finer resolution.", "physics.measurement.units_and_instruments", 2),
    ("A student takes four readings of a rod: 2.50 cm, 2.51 cm, 2.50 cm and 2.49 cm. The true length is 2.60 cm. The readings are:",
     "एक छात्र छड़ के चार पाठ लेता है: 2.50 cm, 2.51 cm, 2.50 cm और 2.49 cm। वास्तविक लंबाई 2.60 cm है। ये पाठ हैं:",
     "precise but not accurate",
     ["accurate but not precise", "both accurate and precise", "neither accurate nor precise"],
     "Readings apas me bahut close hain (precise), par sab true value 2.60 cm se door hain (not accurate). Ye zero error jaise systematic problem ka case hai.",
     "physics.measurement.units_and_instruments"),
    ("Which of the following is a dimensionless quantity that still has a unit?",
     "निम्नलिखित में से कौन-सी विमाहीन राशि है जिसका फिर भी मात्रक होता है?",
     "plane angle",
     ["density", "force", "pressure"],
     "Plane angle ka dimension nahi hota, par ise radian me measure karte hain. Isliye ye dimensionless hone ke bawajood unit rakhta hai.",
     "physics.measurement.units_and_instruments"),
    ("A metre scale is worn away at its zero end. Measurements taken with it will most likely have:",
     "एक मीटर पैमाना अपने शून्य सिरे पर घिस गया है। इससे लिए गए मापन में सबसे अधिक संभावना किस त्रुटि की होगी?",
     "a systematic error",
     ["only random errors", "a parallax error", "no error at all"],
     "Scale ka zero itself shifted hai, isliye har reading ek hi direction me galat hogi. Aisi repeatable bias systematic error kehlati hai.",
     "physics.measurement.units_and_instruments"),
    ("The volume of an irregularly shaped stone is best measured by:",
     "अनियमित आकार के पत्थर का आयतन सबसे अच्छी तरह कैसे मापा जाता है?",
     "the displacement of water in a measuring cylinder",
     ["multiplying its length, breadth and height", "using a beam balance only", "measuring its mass with a spring balance"],
     "Aniyamit shape ke liye formula lagana possible nahi. Measuring cylinder me stone dubakar water level ka rise note karte hain; ye displaced water ka volume stone ke volume ke barabar hota hai.",
     "physics.measurement.units_and_instruments"),
]

HEAT = [
    ar("Assertion (A): Water can be made to boil at room temperature in a vacuum.\nReason (R): A liquid boils when its vapour pressure becomes equal to the external pressure.",
       "अभिकथन (A): निर्वात में पानी को कमरे के तापमान पर उबाला जा सकता है।\nकारण (R): कोई द्रव तब उबलता है जब उसका वाष्प दाब बाहरी दाब के बराबर हो जाता है।",
       "Vacuum me external pressure lagbhag zero hota hai, isliye paani kam temperature par hi boil kar sakta hai. R sahi explanation hai.", "physics.heat.heat_and_temperature", 0),
    ar("Assertion (A): A refrigerator does not create cold; it only moves heat from inside to outside.\nReason (R): The second law of thermodynamics requires external work to transfer heat from a colder body to a hotter body.",
       "अभिकथन (A): रेफ्रिजरेटर ठंडक पैदा नहीं करता; वह केवल अंदर से बाहर ऊष्मा स्थानांतरित करता है।\nकारण (R): ऊष्मागतिकी का दूसरा नियम कहता है कि ठंडी वस्तु से गर्म वस्तु की ओर ऊष्मा भेजने के लिए बाहरी कार्य आवश्यक है।",
       "Refrigerator heat pump hai; compressor work karke andar se heat bahar phenkta hai. Isliye R, A ki sahi vyakhya hai.", "physics.heat.thermodynamics", 0),
    ar("Assertion (A): Thermal radiation can travel through a vacuum.\nReason (R): Thermal radiation is electromagnetic in nature.",
       "अभिकथन (A): तापीय विकिरण निर्वात से होकर जा सकता है।\nकारण (R): तापीय विकिरण विद्युतचुंबकीय प्रकृति का होता है।",
       "Infrared radiation electromagnetic wave hai, isliye medium ki zaroorat nahi. Sun se heat vacuum ke through hi aati hai.", "physics.heat.transfer_of_heat", 0),
    st("Consider the following statements:\n1. During melting, the temperature of a pure substance remains constant.\n2. Latent heat is absorbed during melting.",
       "निम्नलिखित कथनों पर विचार करें:\n1. शुद्ध पदार्थ के पिघलने के दौरान उसका तापमान स्थिर रहता है।\n2. पिघलने के दौरान गुप्त ऊष्मा अवशोषित होती है।",
       "Melting ke waqt di gayi heat phase change me latent heat ke roop me use hoti hai, isliye temperature constant rehta hai.", "physics.heat.heat_and_temperature", 2),
    st("Consider the following statements:\n1. Metals conduct heat well mainly because of free electrons.\n2. Convection cannot occur in solids.",
       "निम्नलिखित कथनों पर विचार करें:\n1. धातुएँ मुख्यतः मुक्त इलेक्ट्रॉनों के कारण ऊष्मा का अच्छा चालन करती हैं।\n2. ठोसों में संवहन नहीं हो सकता।",
       "Metals me free electrons heat carry karte hain. Convection me particles khud move karte hain, jo solid me possible nahi.", "physics.heat.transfer_of_heat", 2),
    st("Consider the following statements:\n1. The entropy of an isolated system can decrease spontaneously.\n2. Heat flows spontaneously from a hotter body to a colder body.",
       "निम्नलिखित कथनों पर विचार करें:\n1. किसी विलगित निकाय की एंट्रॉपी अपने आप कम हो सकती है।\n2. ऊष्मा अपने आप गर्म वस्तु से ठंडी वस्तु की ओर बहती है।",
       "Second law ke according isolated system ki entropy spontaneous process me badhti hai, ghatati nahi. Heat ka spontaneous flow hot se cold hota hai.", "physics.heat.thermodynamics", 1),
    ("In a pressure cooker, the whistle lifts and steam escapes. At that moment, the pressure inside the cooker is:",
     "प्रेशर कुकर में सीटी बजती है और भाप निकलती है। उस क्षण कुकर के अंदर का दाब:",
     "higher than atmospheric pressure",
     ["equal to atmospheric pressure", "lower than atmospheric pressure", "zero"],
     "Cooker ke andar pressure atmospheric se zyada hota hai, isliye boiling point 100°C se upar chala jata hai. Whistle pressure release karke excess steam nikalta hai.",
     "physics.heat.heat_and_temperature"),
    ("Water in a lake freezes at the surface first because:",
     "झील का पानी सबसे पहले सतह पर क्यों जमता है?",
     "ice is less dense than water and floats, insulating the water below",
     ["cold water is denser than ice and sinks", "the bottom of the lake is always warmer", "ice conducts heat very fast"],
     "4°C par paani ki density maximum hoti hai. Surface ka paani 0°C par jamkar halka ho jata hai aur upar tairta hai; ice neeche ke paani ko insulate karti hai.",
     "physics.heat.heat_and_temperature"),
    ("A thermos flask keeps both hot and cold liquids at nearly constant temperature because it reduces heat transfer by:",
     "थर्मोस फ्लास्क गर्म और ठंडे दोनों तरल को लगभग स्थिर तापमान पर रखता है क्योंकि यह ऊष्मा स्थानांतरण कम करता है:",
     "conduction, convection and radiation",
     ["conduction only", "radiation only", "convection only"],
     "Double wall ka vacuum conduction/convection rokti hai, silvered surface radiation reflect karti hai, isliye teeno modes control hote hain.",
     "physics.heat.transfer_of_heat"),
    ("A fan does not lower the temperature of a room, yet we feel cooler because the fan:",
     "पंखा कमरे का तापमान कम नहीं करता, फिर भी हम ठंडा महसूस करते हैं क्योंकि पंखा:",
     "increases evaporation of sweat from the skin",
     ["cools the air by expanding it", "absorbs heat from the room", "reduces the humidity of the room"],
     "Fan air ko move karta hai, jisse sweat jaldi evaporate hota hai. Evaporation skin se latent heat leta hai, isliye cooling feel hoti hai.",
     "physics.heat.transfer_of_heat"),
]

WORK = [
    ar("Assertion (A): Work done by a force can be zero even when the body moves.\nReason (R): Work depends on the component of force along the displacement.",
       "अभिकथन (A): वस्तु के चलने पर भी बल द्वारा किया गया कार्य शून्य हो सकता है।\nकारण (R): कार्य बल के विस्थापन की दिशा में घटक पर निर्भर करता है।",
       "Agar force displacement ke perpendicular ho, uske along component zero hai, isliye work zero. Isliye R sahi explanation hai.", "physics.mechanics.work_energy_power", 0),
    ar("Assertion (A): A body can have energy even when its momentum is zero.\nReason (R): A body at rest can have potential energy while its momentum is zero.",
       "अभिकथन (A): संवेग शून्य होने पर भी वस्तु में ऊर्जा हो सकती है।\nकारण (R): विराम में रखी वस्तु की गति शून्य होने पर भी उसमें स्थितिज ऊर्जा हो सकती है।",
       "Uchai par rakhi body ki KE zero aur momentum zero ho sakta hai, par gravitational PE hoti hai. Isliye R, A ko sahi samjhata hai.", "physics.mechanics.work_energy_power", 0),
    ar("Assertion (A): In an inelastic collision, momentum is conserved but kinetic energy is not.\nReason (R): Some kinetic energy is converted into heat, sound or deformation.",
       "अभिकथन (A): अप्रत्यास्थ संघट्ट में संवेग संरक्षित रहता है, पर गतिज ऊर्जा नहीं।\nकारण (R): कुछ गतिज ऊर्जा ऊष्मा, ध्वनि या विकृति में बदल जाती है।",
       "External force na hone par momentum conserved rehta hai. Inelastic collision me KE ka kuch hissa other forms me chala jata hai, isliye KE conserved nahi.", "physics.mechanics.work_energy_power", 0),
    st("Consider the following statements:\n1. Work is a scalar quantity.\n2. Power is the rate of doing work.",
       "निम्नलिखित कथनों पर विचार करें:\n1. कार्य एक अदिश राशि है।\n2. शक्ति कार्य करने की दर है।",
       "Work ka direction nahi hota, isliye scalar hai. Power = work/time, isliye ye rate batati hai.", "physics.mechanics.work_energy_power", 2),
    st("Consider the following statements about a body thrown vertically upward:\n1. At the highest point, its kinetic energy is zero.\n2. At the highest point, its total mechanical energy is zero.",
       "ऊर्ध्वाधर रूप से ऊपर फेंकी गई वस्तु के बारे में निम्नलिखित कथनों पर विचार करें:\n1. उच्चतम बिंदु पर उसकी गतिज ऊर्जा शून्य होती है।\n2. उच्चतम बिंदु पर उसकी कुल यांत्रिक ऊर्जा शून्य होती है।",
       "Highest point par speed zero, isliye KE zero. Par wahan PE maximum hoti hai, isliye total mechanical energy zero nahi.", "physics.mechanics.work_energy_power", 0),
    st("Consider the following statements:\n1. One kilowatt-hour is a unit of power.\n2. One watt equals one joule per second.",
       "निम्नलिखित कथनों पर विचार करें:\n1. एक किलोवाट-घंटा शक्ति का मात्रक है।\n2. एक वाट एक जूल प्रति सेकंड के बराबर है।",
       "kWh energy ka commercial unit hai, power ka nahi. Watt = joule/second, ye sahi hai.", "physics.mechanics.work_energy_power", 1),
    ("A pendulum eventually stops oscillating because:",
     "झूला अंततः रुक क्यों जाता है?",
     "friction and air resistance convert its mechanical energy into heat",
     ["its mass gradually disappears", "gravity stops acting on it", "its potential energy becomes infinite"],
     "Har oscillation me air drag aur support friction energy ka kuch hissa heat me badalte hain. Total mechanical energy ghatti rehti hai, isliye motion dheemi hokar ruk jati hai.",
     "physics.mechanics.work_energy_power"),
    ("A machine has an efficiency of 80%. The remaining 20% of input energy is mainly:",
     "किसी मशीन की दक्षता 80% है। इनपुट ऊर्जा का शेष 20% मुख्यतः:",
     "lost as heat due to friction and other resistances",
     ["converted into extra useful work", "destroyed completely", "stored as nuclear energy"],
     "Efficiency 100% se kam hone ka main karan friction aur losses hain; ye energy heat/sound me chali jati hai, destroy nahi hoti.",
     "physics.mechanics.work_energy_power"),
    ("A body is lifted vertically at constant speed. The work done by the lifting force is equal to the:",
     "किसी वस्तु को स्थिर चाल से ऊर्ध्वाधर ऊपर उठाया जाता है। उठाने वाले बल द्वारा किया गया कार्य बराबर है:",
     "increase in the body's gravitational potential energy",
     ["zero, because the speed is constant", "decrease in the body's potential energy", "kinetic energy gained by the body"],
     "Constant speed par KE change nahi hoti. Lifting force gravity ke against work karta hai, isliye di gayi energy gravitational PE me store hoti hai.",
     "physics.mechanics.work_energy_power"),
    ("A solar cell is considered a renewable energy source because it:",
     "सौर सेल नवीकरणीय ऊर्जा स्रोत क्यों माना जाता है?",
     "converts sunlight directly into electricity without depleting a fuel",
     ["burns coal to produce electricity", "stores energy in fossil fuels", "works only at night"],
     "Solar cell photovoltaic effect se sunlight ko electricity me badalta hai. Sunlight continuously available hai aur koi fuel khatam nahi hota.",
     "physics.mechanics.work_energy_power"),
]

FLUIDS = [
    ar("Assertion (A): A body floats in a liquid if its average density is less than that of the liquid.\nReason (R): The buoyant force is equal to the weight of the fluid displaced by the body.",
       "अभिकथन (A): कोई वस्तु द्रव में तैरती है यदि उसका औसत घनत्व द्रव से कम हो।\nकारण (R): उत्प्लावन बल वस्तु द्वारा हटाए गए द्रव के भार के बराबर होता है।",
       "Kam density wali body apne weight ke barabar fluid displace kar leti hai aur float karti hai; Archimedes principle yahi batata hai.", "physics.fluids.fluid_mechanics", 0),
    ar("Assertion (A): Pressure at a point in a fluid at rest acts equally in all directions.\nReason (R): A fluid at rest cannot sustain shear stress.",
       "अभिकथन (A): विरामावस्था में द्रव के किसी बिंदु पर दाब सभी दिशाओं में समान रूप से लगता है।\nकारण (R): विरामावस्था में द्रव अपरूपण प्रतिबल सहन नहीं कर सकता।",
       "Fluid rest me shear nahi le sakta, isliye pressure har direction me normal hota hai aur same magnitude ka hota hai.", "physics.fluids.fluid_mechanics", 0),
    ar("Assertion (A): A soap bubble has two liquid surfaces.\nReason (R): The pressure inside a soap bubble is greater than the pressure outside.",
       "अभिकथन (A): साबुन के बुलबुले की दो द्रव सतहें होती हैं।\nकारण (R): साबुन के बुलबुले के अंदर का दाब बाहर से अधिक होता है।",
       "Dono statements true hain, par bubble ke do surfaces hone ki wajah pressure difference nahi hai; surfaces film ke andar aur bahar hone se banti hain. Isliye R, A ki explanation nahi.", "physics.fluids.fluid_mechanics", 1),
    st("Consider the following statements:\n1. The viscosity of most liquids decreases as temperature rises.\n2. The viscosity of gases increases as temperature rises.",
       "निम्नलिखित कथनों पर विचार करें:\n1. अधिकांश द्रवों की श्यानता तापमान बढ़ने पर घटती है।\n2. गैसों की श्यानता तापमान बढ़ने पर बढ़ती है।",
       "Liquids me temperature se molecules ki cohesion kam hoti hai, isliye viscosity ghatti hai. Gases me molecular momentum transfer badhne se viscosity badhti hai.", "physics.fluids.fluid_mechanics", 2),
    st("Consider the following statements:\n1. Surface tension tends to make free liquid drops spherical.\n2. Surface tension of a liquid generally decreases with increasing temperature.",
       "निम्नलिखित कथनों पर विचार करें:\n1. पृष्ठ तनाव मुक्त द्रव बूंदों को गोलाकार बनाता है।\n2. तापमान बढ़ने पर द्रव का पृष्ठ तनाव सामान्यतः घटता है।",
       "Surface tension surface area kam karne ki koshish karta hai; sphere ka surface area minimum hota hai. Temperature badhne par cohesive force kam hote hain, isliye surface tension ghatta hai.", "physics.fluids.fluid_mechanics", 2),
    st("Consider the following statements:\n1. Bulk modulus measures a material's resistance to a change in volume.\n2. Compressibility is the reciprocal of bulk modulus.",
       "निम्नलिखित कथनों पर विचार करें:\n1. आयतन गुणांक किसी पदार्थ के आयतन परिवर्तन का विरोध करने की क्षमता दर्शाता है।\n2. संपीड्यता आयतन गुणांक का व्युत्क्रम है।",
       "Bulk modulus volume stress/strain ka ratio hai; zyada modulus yani volume change mushkil. Compressibility = 1/bulk modulus.", "physics.elasticity.elasticity", 2),
    ("A ship moving from a river into the sea rides slightly higher. This happens because sea water:",
     "नदी से समुद्र में जाते ही जहाज थोड़ा ऊपर उठ जाता है। इसका कारण समुद्र का पानी:",
     "is denser, so less of it needs to be displaced for the same buoyant force",
     ["is warmer and therefore lighter", "has no surface tension", "exerts no pressure on the ship"],
     "Sea water me salt hone se density zyada hoti hai. Same weight ke liye kam volume displace karna padta hai, isliye ship upar aata hai.",
     "physics.fluids.fluid_mechanics"),
    ("A weather balloon expands as it rises because:",
     "मौसम का गुब्बारा ऊपर जाते-जाते फैलता है क्योंकि:",
     "atmospheric pressure decreases with altitude",
     ["the temperature always increases with altitude", "gravity disappears at high altitude", "the gas inside the balloon is compressed"],
     "Upar jane par bahar ka atmospheric pressure ghatta hai. Balloon ke andar ka gas apne pressure se bahar push karta hai, isliye balloon expand hota hai.",
     "physics.fluids.fluid_mechanics"),
    ("A spinning cricket ball curves in the air mainly because of:",
     "घूमती हुई क्रिकेट गेंद हवा में मुड़ती है, मुख्यतः किसके कारण?",
     "the Magnus effect, caused by a pressure difference around the spinning ball",
     ["gravity changing direction", "the ball losing its mass", "total internal reflection"],
     "Spin ki wajah se ball ke ek taraf hawa tez aur doosri taraf dheemi chalti hai. Bernoulli se pressure difference banta hai aur ball curve karti hai; ise Magnus effect kehte hain.",
     "physics.fluids.fluid_mechanics"),
    ("A siphon can move liquid from a higher container to a lower one over an obstacle because:",
     "साइफन ऊँचे बर्तन से नीचे के बर्तन में तरल को रुकावट के ऊपर से कैसे ले जाता है?",
     "atmospheric pressure pushes the liquid up the shorter limb",
     ["the liquid has no weight", "gravity pulls the liquid upward", "surface tension lifts the whole liquid"],
     "Siphon ke shorter limb me pressure kam hota hai, isliye atmospheric pressure liquid ko upar dhakelta hai. Phir gravity se liquid doosri taraf girta hai.",
     "physics.fluids.fluid_mechanics"),
]


if __name__ == "__main__":
    add("measurement_units.json", MEASUREMENT)
    add("heat_thermodynamics.json", HEAT)
    add("work_energy_power.json", WORK)
    add("fluids_elasticity.json", FLUIDS)
