#!/usr/bin/env python3
"""Append HOTS (thinking/application) MCQs to existing static physics chapters.

Part A: electricity, light, magnetism, sound.
Non-numerical only. Answer stays within the chapter.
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


ELECTRICITY = [
    ("In most homes, lights and fans are connected in parallel rather than in series because in a parallel circuit:",
     "अधिकांश घरों में लाइट और पंखे श्रेणी की बजाय समांतर में जोड़े जाते हैं क्योंकि समांतर परिपथ में:",
     "each appliance gets the full supply voltage and can be switched independently",
     ["the same current flows through every appliance", "the total resistance keeps increasing with every appliance", "one failed appliance stops all the others"],
     "Parallel me har appliance ko poora supply voltage milta hai aur har switch apne circuit ko alag control karta hai; isliye ek kharab ho to baaki chalte rehte hain.",
     "physics.electricity.current_electricity"),
    ("A bird standing on a single high-voltage wire is usually not electrocuted because:",
     "एक पक्षी एक ही उच्च-वोल्टेज तार पर खड़ा होने पर सामान्यतः विद्युताघात से क्यों नहीं मरता?",
     "its body is at nearly the same potential as the wire, so no significant current flows through it",
     ["its feathers are perfect insulators", "the wire carries no current at all", "the voltage of the wire becomes zero when a bird touches it"],
     "Bird ke dono pair ek hi wire par hain, isliye body ke across potential difference lagbhag zero hai aur body se current nahi behta. Do wires ya wire aur earth ke beech gap ho to khatra hota hai.",
     "physics.electricity.current_electricity"),
    ("A capacitor blocks steady direct current after it is fully charged but allows alternating current to pass because:",
     "पूरी तरह चार्ज होने के बाद कैपेसिटर स्थिर दिष्ट धारा को रोकता है, पर प्रत्यावर्ती धारा को जाने देता है क्योंकि:",
     "it charges once under DC, but under AC it keeps charging and discharging",
     ["its dielectric becomes a conductor only for AC", "AC always has a higher voltage than DC", "it stores current instead of charge"],
     "DC me capacitor ek baar charge hokar circuit ko tod deta hai. AC me polarity baar-baar badalti hai, isliye capacitor charge-discharge karta rehta hai aur current lagta rehta hai.",
     "physics.electricity.electrostatics"),
    ("A short circuit can start a fire mainly because:",
     "शॉर्ट सर्किट मुख्य रूप से आग लगा सकता है क्योंकि:",
     "very low resistance causes a very large current and rapid heating",
     ["the circuit voltage becomes zero", "the current becomes too small to flow", "the fuse increases the resistance"],
     "Short circuit me resistance bahut kam ho jati hai; isliye current bahut zyada badh jata hai aur wire me I²R heat tezi se paida hoti hai.",
     "physics.electricity.current_electricity"),
    ("The top of a lightning conductor is made pointed because:",
     "तड़ित चालक का ऊपरी सिरा नुकीला बनाया जाता है क्योंकि:",
     "charge concentrates at sharp points and leaks into the air, reducing charge build-up",
     ["pointed metal attracts lightning more strongly", "a pointed tip has infinite resistance", "it stops all electric current from passing"],
     "Nukile sire par electric field zyada hota hai; charge hawa me leak hone lagta hai, isliye building par charge ka jamav kam ho jata hai.",
     "physics.electricity.electrostatics"),
    ("A rubbed balloon attracts tiny pieces of paper because:",
     "रगड़ा हुआ गुब्बारा कागज के छोटे टुकड़ों को आकर्षित करता है क्योंकि:",
     "the charged balloon polarizes the paper and induces an opposite charge on its near side",
     ["the paper is permanently magnetized", "the balloon loses all its charge to the paper", "gravity becomes stronger near the balloon"],
     "Charged balloon ke paas aane par paper ke andar charge redistribute hota hai; near side par opposite charge aa jata hai aur attraction hoti hai.",
     "physics.electricity.electrostatics"),
]

LIGHT = [
    ("A coin at the bottom of an empty bowl is not visible from a certain angle. When water is poured in, the coin becomes visible because:",
     "खाली कटोरे के तल पर रखा सिक्का एक निश्चित कोण से दिखाई नहीं देता। पानी डालने पर सिक्का दिखाई देने लगता है क्योंकि:",
     "light from the coin refracts at the water surface and bends towards the eye",
     ["water reflects the coin's image like a mirror", "water increases the speed of light", "the coin's colour changes in water"],
     "Paani ke surface par light refract hokar eye ki taraf mud jati hai; isliye coin apparent position se dikhta hai.",
     "physics.optics.light_and_optics"),
    ("A mirage on a hot road appears like a pool of water because:",
     "गर्म सड़क पर मृगतृष्णा पानी के तालाब जैसी क्यों दिखाई देती है?",
     "light from the sky undergoes total internal reflection in hot, less dense air near the road",
     ["the road actually becomes wet", "water vapour forms a mirror on the road", "light is absorbed completely by the road"],
     "Road ke paas hawa garam hokar patli hoti hai; uski refractive index kam ho jati hai. Sky se aati light total internal reflection karke eye tak pahunchti hai, isliye paani jaisa bhram hota hai.",
     "physics.optics.light_and_optics"),
    ("A rectangular glass slab does not produce a coloured spectrum on the screen like a prism because:",
     "आयताकार काँच की सिल्ली प्रिज्म की तरह पर्दे पर रंगीन स्पेक्ट्रम क्यों नहीं बनाती?",
     "its parallel faces recombine the dispersed colours into white light",
     ["glass absorbs all colours except white", "refraction does not occur in a slab", "the slab disperses only ultraviolet light"],
     "Slab ki do parallel surfaces par alag-alag colours alag angles se nikalte hain, par parallel faces ki wajah se wo phir mil kar white light ban jate hain; sirf lateral shift dikhta hai.",
     "physics.optics.light_and_optics"),
    ("A convex lens placed in water has a longer focal length than in air because:",
     "पानी में रखे उत्तल लेंस की फोकस दूरी हवा की तुलना में अधिक होती है क्योंकि:",
     "the difference between the refractive indices of the lens and the surrounding medium is smaller",
     ["water increases the curvature of the lens", "the lens becomes concave in water", "light travels faster in water than in air"],
     "Lens ki converging power lens aur medium ke refractive index ke difference par depend karti hai. Paani ka refractive index hawa se zyada hai, isliye difference kam aur focal length zyada ho jati hai.",
     "physics.optics.light_and_optics"),
    ("A concave mirror is used as the reflector behind a headlight bulb because:",
     "हेडलाइट बल्ब के पीछे अवतल दर्पण का उपयोग किया जाता है क्योंकि:",
     "a bulb placed at its focus sends out a nearly parallel beam after reflection",
     ["it absorbs excess heat and makes the bulb last longer", "it always forms a virtual image of the bulb", "it spreads the light in all directions equally"],
     "Bulb ko concave mirror ke focus par rakhne se reflected rays lagbhag parallel ho jati hain, isliye door tak tez beam jata hai.",
     "physics.optics.light_and_optics"),
    ("The objective lens of an astronomical telescope is made large in diameter mainly to:",
     "खगोलीय दूरबीन के अभिदृश्यक लेंस का व्यास बड़ा रखा जाता है मुख्यतः:",
     "collect more light and improve resolving power",
     ["increase the magnification without limit", "make the image upside down", "reduce the focal length to zero"],
     "Bada objective zyada light collect karta hai aur two close stars ko alag-alag dekhne ki resolving power badhata hai; isse faint objects bhi dikhte hain.",
     "physics.optics.light_and_optics"),
]

MAGNETISM = [
    ("A copper ring falls through the poles of a strong magnet more slowly than through empty space because:",
     "तांबे की वलय मजबूत चुंबक के ध्रुवों के बीच से खाली जगह की तुलना में धीमी गति से गिरती है क्योंकि:",
     "eddy currents induced in the ring create a magnetic field that opposes its motion",
     ["copper becomes permanently magnetized and sticks", "the ring's mass increases near the magnet", "gravity becomes weaker between the poles"],
     "Ring ke area se magnetic flux badalta hai, isliye usme eddy currents paida hote hain. Lenz ke law se ye currents motion ka virodh karte hain, isliye ring slow girti hai.",
     "physics.electromagnetism.electromagnetic_induction"),
    ("Two parallel wires carrying current in the same direction attract each other because:",
     "एक ही दिशा में धारा ले जाने वाले दो समांतर तार एक-दूसरे को आकर्षित करते हैं क्योंकि:",
     "the magnetic field of one wire exerts a force on the current in the other",
     ["their static charges attract each other", "the wires lose resistance when placed together", "the current in both wires becomes zero"],
     "Har current-carrying wire ke around magnetic field hota hai. Doosre wire ke moving charges par pehle wire ka field force lagata hai; same direction me ye force attraction deta hai.",
     "physics.magnetism.magnetic_fields"),
    ("A split-ring commutator is used in a simple DC generator to:",
     "सरल दिष्ट धारा जनित्र में स्प्लिट-रिंग कम्युटेटर का उपयोग किस लिए किया जाता है?",
     "reverse the connections every half rotation so the output current stays in one direction",
     ["increase the number of turns in the coil", "reduce the magnetic field of the magnet", "convert AC into a higher voltage directly"],
     "Coil ke har aadhe ghume par emf ki direction badalti hai. Commutator connections ulta karta hai, isliye external circuit me current ek hi direction me milta hai.",
     "physics.electromagnetism.electromagnetic_induction"),
    ("Earth's magnetic field protects life on the surface mainly by:",
     "पृथ्वी का चुंबकीय क्षेत्र धरातल पर जीवन की रक्षा मुख्य रूप से कैसे करता है?",
     "deflecting charged particles of the solar wind",
     ["blocking all ultraviolet radiation", "preventing earthquakes", "increasing the force of gravity"],
     "Solar wind ke charged particles Earth ke magnetic field se deflect hokar zyada tar poles ke paas atmosphere me enter karte hain; isse surface par unka khatra kam hota hai.",
     "physics.magnetism.magnetic_fields"),
    ("A compass needle placed near a current-carrying wire deflects because:",
     "धारा ले जाने वाले तार के पास रखी कंपास सुई विक्षेपित होती है क्योंकि:",
     "the current produces a magnetic field around the wire",
     ["the wire becomes a permanent magnet", "the compass loses its magnetism", "the current stops flowing through the wire"],
     "Oersted ke experiment ke according current-carrying wire ke around magnetic field banta hai; compass ki needle us field ki direction me align hone ke liye mud jati hai.",
     "physics.magnetism.magnetic_fields"),
    ("A magnet attracts an iron nail but not a copper coin because:",
     "चुंबक लोहे की कील को आकर्षित करता है पर तांबे के सिक्के को नहीं, क्योंकि:",
     "iron is ferromagnetic and its domains align with the magnet, while copper is not ferromagnetic",
     ["copper has no electrons", "iron is electrically charged and copper is neutral", "copper repels all magnetic fields perfectly"],
     "Iron ferromagnetic hai; external field me uske domains align ho jate hain aur strong attraction hoti hai. Copper ferromagnetic nahi hai, isliye noticeable attraction nahi dikhti.",
     "physics.magnetism.magnetic_fields"),
]

SOUND = [
    ("A police siren sounds higher-pitched as it approaches you and lower-pitched after it passes because:",
     "पुलिस की सायरन आपके पास आते समय अधिक तीव्र और गुजरने के बाद कम तीव्र सुनाई देती है क्योंकि:",
     "the frequency you hear changes due to relative motion between the source and you",
     ["the siren's actual frequency changes with its speed", "sound travels faster towards you than away", "the siren's amplitude becomes zero after passing"],
     "Ye Doppler effect hai: paas aate source ki waves compress hoti hain, isliye apparent frequency badh jati hai; door jate waqt waves phailti hain aur frequency ghat jati hai.",
     "physics.waves.sound_and_wave_motion"),
    ("A dog whistle is inaudible to most humans because:",
     "कुत्ते की सीटी अधिकांश मनुष्यों को सुनाई नहीं देती क्योंकि:",
     "its frequency is above the human audible range",
     ["its amplitude is always zero", "it produces only a magnetic field", "it travels faster than the speed of sound"],
     "Human ear lagbhag 20 Hz se 20 kHz tak sunta hai. Dog whistle ki frequency isse zyada hoti hai, isliye humans nahi sunte par dogs sun lete hain.",
     "physics.waves.sound_and_wave_motion"),
    ("A vibrating tuning fork sounds much louder when its stem is pressed against a table because:",
     "कंपन करता ट्यूनिंग फोर्क मेज पर डंडी दबाने पर बहुत अधिक तेज सुनाई देता है क्योंकि:",
     "the table is forced to vibrate and acts as a larger sounding board",
     ["the frequency of the fork increases suddenly", "the table absorbs all the sound", "the fork's amplitude becomes zero"],
     "Fork ki vibration table me transfer hoti hai; bada surface zyada air ko vibrate karta hai, isliye sound ki loudness badh jati hai.",
     "physics.waves.sound_and_wave_motion"),
    ("When a bottle is filled with more water, blowing across its mouth produces a higher pitch because:",
     "बोतल में अधिक पानी भरने पर उसके मुँह पर फूँकने से अधिक तीव्र ध्वनि निकलती है क्योंकि:",
     "the air column becomes shorter and its natural frequency rises",
     ["water vibrates faster than air", "the bottle's material changes", "the air pressure inside becomes zero"],
     "Blowing se bottle ke andar ki air column vibrate karti hai. Paani badhne se air column chhota hota hai aur chhoti air column ki natural frequency zyada hoti hai.",
     "physics.waves.sound_and_wave_motion"),
    ("Sound is often heard more clearly at night because:",
     "रात में ध्वनि अक्सर अधिक स्पष्ट सुनाई देती है क्योंकि:",
     "cooler air near the ground refracts sound waves towards the listener",
     ["sound travels faster in darkness", "the source frequency increases at night", "there is no air at night"],
     "Raat me zameen ke paas hawa thandi aur upar garam hoti hai. Sound ki speed temperature ke saath badalti hai, isliye waves bend hokar zameen ki taraf aati hain aur door tak sunai deti hain.",
     "physics.waves.sound_and_wave_motion"),
    ("A cracked bell produces a dull sound instead of a ringing sound because:",
     "दरार वाली घंटी बजने की बजाय भद्दी आवाज क्यों देती है?",
     "the crack changes its vibration modes and damps the resonance",
     ["the crack increases its mass", "the bell's frequency becomes infinite", "air cannot enter the bell"],
     "Poori ghanti me clear standing-wave modes bante hain. Darar se vibration ke pattern badal jate hain aur energy jaldi damp ho jati hai, isliye sound dull lagti hai.",
     "physics.waves.sound_and_wave_motion"),
]


if __name__ == "__main__":
    add("electricity.json", ELECTRICITY)
    add("light.json", LIGHT)
    add("magnetism.json", MAGNETISM)
    add("sound.json", SOUND)
