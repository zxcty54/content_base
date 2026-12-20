#!/usr/bin/env python3
"""Append HOTS (thinking/application) MCQs to existing static physics chapters.

Part B: motion, measurement, heat, work-energy-power.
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


MOTION = [
    ("A person standing on a weighing scale inside a lift feels heavier when the lift accelerates upward because:",
     "लिफ्ट में तुला पर खड़ा व्यक्ति लिफ्ट के ऊपर की ओर त्वरित होने पर अधिक भारी महसूस करता है क्योंकि:",
     "the floor must exert a larger normal force to provide the upward acceleration",
     ["gravity increases inside a moving lift", "the person's mass increases", "the scale measures the lift's speed"],
     "Upward acceleration ke liye net force upar chahiye. Isliye floor ka normal reaction weight se bada hota hai, aur scale zyada reading dikhata hai.",
     "physics.mechanics.force_and_motion"),
    ("An astronaut inside an orbiting space station feels weightless because:",
     "कक्षा में घूमते अंतरिक्ष स्टेशन के अंदर अंतरिक्ष यात्री भारहीनता क्यों महसूस करता है?",
     "both the astronaut and the station are in free fall with the same acceleration",
     ["there is no gravity in space", "the astronaut has lost all mass", "the station is outside Earth's gravitational field"],
     "Station aur astronaut dono Earth ki gravity me lagbhag same acceleration se girte hain. Dono ke beech normal force zero ho jata hai, isliye weightlessness ka ehsaas hota hai.",
     "physics.mechanics.gravitation"),
    ("A cyclist leans inward while taking a turn because:",
     "साइकिल सवार मोड़ लेते समय अंदर की ओर क्यों झुकता है?",
     "leaning lets the resultant of gravity and ground reaction pass through the centre of mass, preventing toppling",
     ["leaning increases the weight of the cycle", "leaning removes the need for friction", "leaning makes the cycle move in a straight line"],
     "Turn me friction centripetal force deta hai. Lean karne se gravity aur ground reaction ka resultant centre of mass se guzarta hai, isliye torque balance rehta hai aur cycle palatti nahi.",
     "physics.mechanics.force_and_motion"),
    ("A rocket can accelerate in outer space even though there is no air to push against because:",
     "रॉकेट बाहरी अंतरिक्ष में हवा न होने पर भी त्वरित हो सकता है क्योंकि:",
     "it expels hot gas backwards and the reaction force pushes it forward",
     ["it pushes against the vacuum", "its weight becomes zero in space", "it uses Earth's magnetic field for thrust"],
     "Rocket gas ko peeche phenkta hai; Newton ke third law se gas rocket par opposite force lagata hai. Is reaction force ke liye kisi medium ki zaroorat nahi hoti.",
     "physics.mechanics.force_and_motion"),
    ("A gun recoils backward when a bullet is fired because:",
     "गोली चलाने पर बंदूक पीछे क्यों धक्का महसूस करती है?",
     "total momentum is conserved, so the forward momentum of the bullet is balanced by backward momentum of the gun",
     ["the gun becomes hotter than the bullet", "gravity pulls the gun backward", "the bullet has no momentum"],
     "Firing se pehle system ka momentum zero tha. Bullet aage jata hai aur gun peeche; total momentum zero hi rehta hai, isliye gun recoil karti hai.",
     "physics.mechanics.force_and_motion"),
    ("A passenger in a car feels pushed outward when the car turns sharply because:",
     "तेज मोड़ पर कार के अंदर यात्री बाहर की ओर धक्का क्यों महसूस करता है?",
     "the passenger tends to continue in a straight line due to inertia while the car turns",
     ["a real outward centrifugal force acts on the passenger", "gravity pulls the passenger sideways", "the car's friction pushes the passenger outward"],
     "Koi asli bahar ki force nahi lagti. Car mudti hai par passenger ki body inertia se seedhi line me chalna chahti hai; isliye car ke andar se bahar ki taraf shift feel hota hai.",
     "physics.mechanics.force_and_motion"),
]

MEASUREMENT = [
    ("A vernier calliper closes completely but its zero mark does not coincide with the main-scale zero. This indicates:",
     "वर्नियर कैलिपर पूरी तरह बंद होने पर भी उसका शून्य मुख्य पैमाने के शून्य से नहीं मिलता। यह क्या दर्शाता है?",
     "a zero error of the instrument",
     ["a random error in that reading only", "a parallax error by the observer", "that the object has zero length"],
     "Jaws band hone par bhi zero match na ho to instrument me zero error hai. Ye systematic error hai aur har reading ko correct karna padta hai.",
     "physics.measurement.units_and_instruments"),
    ("A measuring tape is stretched while measuring a table. The measured length will be:",
     "मेज मापते समय मापन टेप को खींच दिया जाता है। मापी गई लंबाई होगी:",
     "less than the actual length",
     ["greater than the actual length", "exactly equal to the actual length", "independent of the stretching"],
     "Stretched tape ke marks actual distance se zyada door ho jate hain. Isliye table ka end tape ke kam mark par pahunchta hai aur reading actual se chhoti aati hai.",
     "physics.measurement.units_and_instruments"),
    ("The unit kg·m²/s² is equivalent to the:",
     "मात्रक kg·m²/s² किसके बराबर है?",
     "joule", ["newton", "watt", "pascal"],
     "kg·m²/s² energy/work ka unit hai, jise joule kehte hain; 1 J = 1 kg·m²/s².",
     "physics.measurement.units_and_instruments"),
    ("The dimensional formula of pressure is:",
     "दाब का विमीय सूत्र है:",
     "ML⁻¹T⁻²", ["MLT⁻²", "ML²T⁻²", "ML⁻²T⁻²"],
     "Pressure = force/area. Force ka dimension MLT⁻² aur area ka L² hai, isliye pressure ka dimension ML⁻¹T⁻² banta hai.",
     "physics.measurement.units_and_instruments"),
    ("Although work and torque have the same dimensions, they are different because:",
     "कार्य और बलाघूर्ण के विमाएँ समान होने पर भी वे भिन्न हैं क्योंकि:",
     "work is a scalar while torque is a vector",
     ["work is a vector while torque is a scalar", "torque is measured in joules", "work has no unit"],
     "Dono ka dimension ML²T⁻² hai, par work scalar hai aur torque vector. Isliye dimension same hone se physical nature same nahi hoti.",
     "physics.measurement.units_and_instruments"),
    ("A physical quantity has the dimensional formula ML²T⁻³. It represents:",
     "किसी भौतिक राशि का विमीय सूत्र ML²T⁻³ है। वह क्या है?",
     "power", ["force", "pressure", "energy"],
     "Power = work/time. Work ka dimension ML²T⁻² aur time ka T hai, isliye power ka dimension ML²T⁻³ hota hai.",
     "physics.measurement.units_and_instruments"),
]

HEAT = [
    ("A metal door handle feels colder than a wooden door at the same room temperature because:",
     "कमरे के समान तापमान पर धातु का दरवाज़ा हैंडल लकड़ी के दरवाज़े से ठंडा क्यों महसूस होता है?",
     "metal conducts heat away from the hand faster",
     ["metal is always at a lower temperature", "wood produces heat on touching", "metal has a higher specific heat than wood"],
     "Dono ka temperature same hai, par metal ki thermal conductivity zyada hai. Ye haath se heat jaldi le leta hai, isliye thanda lagta hai.",
     "physics.heat.transfer_of_heat"),
    ("A cloudy night is usually warmer than a clear night because clouds:",
     "बादल वाली रात साफ रात की तुलना में अधिक गर्म होती है क्योंकि बादल:",
     "absorb and re-radiate infrared radiation, reducing heat loss from the ground",
     ["produce heat by chemical reactions", "stop all convection in the atmosphere", "reflect all sunlight back to the Sun"],
     "Zameen raat me infrared radiation ke roop me heat chhodti hai. Clouds us radiation ko absorb karke kuch hissa wapas bhejte hain; isliye zameen jaldi nahi thandi hoti.",
     "physics.heat.transfer_of_heat"),
    ("Deserts have large day-night temperature differences mainly because:",
     "रेगिस्तान में दिन और रात के तापमान में बड़ा अंतर मुख्यतः क्यों होता है?",
     "dry air and sand have low specific heat and little water vapour to retain heat",
     ["sand has a very high specific heat", "deserts receive no sunlight at night", "the air pressure becomes zero at night"],
     "Sand ki specific heat kam hoti hai, isliye din me jaldi garam aur raat me jaldi thandi hoti hai. Dry air me water vapour bhi kam hota hai, isliye heat retain nahi hoti.",
     "physics.heat.transfer_of_heat"),
    ("Steam at 100°C causes more severe burns than boiling water at 100°C because steam:",
     "100°C की भाप 100°C के उबलते पानी से अधिक गंभीर जलन क्यों करती है?",
     "releases latent heat of vaporization when it condenses on the skin",
     ["is at a much higher temperature than boiling water", "has a higher specific heat than water", "conducts heat more slowly than water"],
     "Steam skin par condense hote waqt latent heat chhodti hai. Isliye same temperature hone par bhi steam zyada heat de deti hai aur jalan zyada gehri hoti hai.",
     "physics.heat.heat_and_temperature"),
    ("A clinical thermometer is shaken before use because:",
     "क्लिनिकल थर्मामीटर का उपयोग से पहले झटका क्यों दिया जाता है?",
     "a constriction prevents the mercury thread from returning on its own",
     ["mercury expands only when shaken", "the glass tube becomes wider after shaking", "shaking lowers the body temperature"],
     "Thermometer ke bulb ke paas constriction hoti hai. Ye mercury ko apne aap wapas aane se rokti hai; isliye purani reading hatane ke liye shake karna padta hai.",
     "physics.heat.heat_and_temperature"),
    ("Dark clothes are preferred in winter because they:",
     "सर्दियों में गहरे रंग के कपड़े पसंद किए जाते हैं क्योंकि वे:",
     "absorb more solar radiation",
     ["reflect more solar radiation", "produce heat by themselves", "prevent all body heat from escaping"],
     "Dark surface visible aur infrared radiation zyada absorb karti hai. Isliye dhoop me dark kapde body ko zyada warmth dete hain.",
     "physics.heat.transfer_of_heat"),
]

WORK = [
    ("A heavily loaded truck takes a longer distance to stop than a car moving at the same speed because the truck has:",
     "समान गति से चल रही कार की तुलना में भारी ट्रक को रुकने में अधिक दूरी क्यों लगती है?",
     "greater kinetic energy, so more work must be done by the brakes",
     ["greater acceleration than the car", "no momentum at all", "less friction between its tyres and the road"],
     "Kinetic energy mass ke proportional hoti hai. Truck ki KE zyada hai, isliye brakes ko utni hi energy heat me badalne ke liye zyada distance chahiye.",
     "physics.mechanics.work_energy_power"),
    ("Two bodies have the same kinetic energy but different masses. The heavier body has:",
     "दो वस्तुओं की गतिज ऊर्जा समान है पर द्रव्यमान अलग है। भारी वस्तु की:",
     "smaller speed", ["larger speed", "zero momentum", "greater acceleration"],
     "KE = ½mv². Same KE ke liye zyada mass wali body ki speed kam honi chahiye; isliye heavy body dheere chalti hai.",
     "physics.mechanics.work_energy_power"),
    ("A coolie carrying a load upstairs does work against gravity because:",
     "सीढ़ियों से ऊपर बोझ ले जाने वाला कुली गुरुत्व के विरुद्ध कार्य करता है क्योंकि:",
     "the load is displaced vertically upward",
     ["the load moves horizontally", "gravity does all the work", "the load has zero weight"],
     "Work ke liye force ke direction me displacement chahiye. Load upar uthta hai aur gravity neeche lagti hai, isliye coolie gravity ke against positive work karta hai.",
     "physics.mechanics.work_energy_power"),
    ("A toy car driven by a compressed spring moves forward because:",
     "दबे हुए स्प्रिंग से चलने वाली खिलौना कार आगे बढ़ती है क्योंकि:",
     "elastic potential energy of the spring is converted into kinetic energy",
     ["the spring creates new energy", "the car's mass disappears", "gravity pushes the car forward"],
     "Compressed spring me elastic potential energy stored hoti hai. Chhodne par ye energy car ki kinetic energy me badal jati hai.",
     "physics.mechanics.work_energy_power"),
    ("In a hydroelectric power plant, the correct sequence of energy conversion is:",
     "पनबिजली संयंत्र में ऊर्जा परिवर्तन का सही क्रम है:",
     "gravitational potential energy → kinetic energy → electrical energy",
     ["electrical energy → kinetic energy → potential energy", "chemical energy → heat energy → electrical energy", "nuclear energy → kinetic energy → electrical energy"],
     "Uchai par stored paani me gravitational potential energy hoti hai. Neeche girne par KE banti hai, turbine/ generator usse electrical energy me badalte hain.",
     "physics.mechanics.work_energy_power"),
    ("A car moving at constant speed on a level road still burns fuel because:",
     "समतल सड़क पर स्थिर चाल से चलती कार फिर भी ईंधन क्यों जलाती है?",
     "engine work is used to overcome friction and air resistance, producing heat",
     ["its kinetic energy keeps increasing", "gravity does positive work on it", "the engine stores all the fuel energy as mass"],
     "Constant speed ka matlab acceleration zero hai, par friction aur air drag motion ke opposite hain. Engine unke against work karta hai aur wo energy heat me chali jati hai.",
     "physics.mechanics.work_energy_power"),
]


if __name__ == "__main__":
    add("motion.json", MOTION)
    add("measurement_units.json", MEASUREMENT)
    add("heat_thermodynamics.json", HEAT)
    add("work_energy_power.json", WORK)
