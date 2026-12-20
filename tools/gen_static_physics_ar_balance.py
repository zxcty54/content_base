#!/usr/bin/env python3
"""Balance assertion-reason answers across the BPSC-level physics layer.

Only rewrites selected A-R items; key position is preserved.
"""
import json
import os

BASE = "revision/static/physics"
AR = [
    "Both A and R are true, and R is the correct explanation of A.",
    "Both A and R are true, but R is not the correct explanation of A.",
    "A is true, but R is false.",
    "A is false, but R is true.",
]

# old first line -> (new qe, new qh, new explanation, AR index)
FIX = {
    "Assertion (A): A measurement can be precise without being accurate.": (
        "Assertion (A): Precision and accuracy always mean the same thing.\nReason (R): Accuracy refers to how close a measurement is to the true value.",
        "अभिकथन (A): परिशुद्धता और सटीकता का अर्थ सदैव एक ही होता है।\nकारण (R): सटीकता इस बात को दर्शाती है कि मापन वास्तविक मान के कितना निकट है।",
        "Precision repeated readings ki consistency hai, accuracy true value ke closeness. Dono alag hain, isliye A false aur R true hai.",
        3),
    "Assertion (A): Water can be made to boil at room temperature in a vacuum.": (
        "Assertion (A): Water boils at a lower temperature at high altitude.\nReason (R): Atmospheric pressure increases with increasing altitude.",
        "अभिकथन (A): अधिक ऊँचाई पर पानी कम तापमान पर उबलता है।\nकारण (R): ऊँचाई बढ़ने पर वायुमंडलीय दाब बढ़ता है।",
        "High altitude par atmospheric pressure ghatta hai, isliye boiling point gir jata hai. A true hai par R galat hai.",
        2),
    "Assertion (A): Work done by a force can be zero even when the body moves.": (
        "Assertion (A): Work done by a force can be zero even when the body moves.\nReason (R): Work is always force multiplied by the total distance travelled.",
        "अभिकथन (A): वस्तु के चलने पर भी बल द्वारा किया गया कार्य शून्य हो सकता है।\nकारण (R): कार्य सदैव बल को तय की गई कुल दूरी से गुणा करने पर मिलता है।",
        "Work force × displacement ke along component hota hai, total distance se nahi. Perpendicular force ka work zero ho sakta hai; isliye R galat hai.",
        2),
    "Assertion (A): A body floats in a liquid if its average density is less than that of the liquid.": (
        "Assertion (A): A body floats in a liquid if its average density is less than that of the liquid.\nReason (R): The buoyant force is always equal to the weight of the body.",
        "अभिकथन (A): कोई वस्तु द्रव में तैरती है यदि उसका औसत घनत्व द्रव से कम हो।\nकारण (R): उत्प्लावन बल सदैव वस्तु के भार के बराबर होता है।",
        "Buoyant force displaced fluid ke weight ke barabar hota hai, body ke weight ke nahi. Isliye A true hai par R false.",
        2),
    "Assertion (A): Sound waves cannot be polarized.": (
        "Assertion (A): Sound waves can be polarized in air.\nReason (R): Sound waves are longitudinal in nature.",
        "अभिकथन (A): हवा में ध्वनि तरंगों का ध्रुवण किया जा सकता है।\nकारण (R): ध्वनि तरंगें अनुदैर्ध्य प्रकृति की होती हैं।",
        "Polarization sirf transverse waves me hoti hai. Sound longitudinal hai, isliye A false aur R true hai.",
        3),
    "Assertion (A): Photoelectric emission depends on the frequency of light, not on its intensity.": (
        "Assertion (A): Photoelectric emission depends only on the intensity of light.\nReason (R): A photon can eject an electron only if its energy exceeds the work function.",
        "अभिकथन (A): प्रकाश-विद्युत उत्सर्जन केवल प्रकाश की तीव्रता पर निर्भर करता है।\nकारण (R): एक फोटॉन इलेक्ट्रॉन को तभी बाहर निकाल सकता है जब उसकी ऊर्जा कार्य-फलन से अधिक हो।",
        "Emission threshold frequency par depend karta hai, sirf intensity par nahi. Photon energy ki condition sahi hai, isliye A false aur R true.",
        3),
    "Assertion (A): The conductivity of a semiconductor increases when it is heated.": (
        "Assertion (A): The conductivity of a semiconductor increases when it is heated.\nReason (R): Heating reduces the number of charge carriers.",
        "अभिकथन (A): अर्धचालक को गर्म करने पर उसकी चालकता बढ़ जाती है।\nकारण (R): गर्म करने से आवेश वाहकों की संख्या घट जाती है।",
        "Heating se electron-hole pairs badhte hain, isliye conductivity badhti hai. R ulta keh raha hai, isliye false hai.",
        2),
    "Assertion (A): A fuse protects an electrical appliance from excessive current.": (
        "Assertion (A): A fuse is connected in parallel with the appliance it protects.\nReason (R): The fuse wire melts when the current exceeds its rating.",
        "अभिकथन (A): फ्यूज उस उपकरण के समांतर जोड़ा जाता है जिसकी वह रक्षा करता है।\nकारण (R): धारा रेटिंग से अधिक होने पर फ्यूज का तार पिघल जाता है।",
        "Fuse series me lagta hai taaki overcurrent par poora circuit tod sake. Isliye A false hai par R true.",
        3),
    "Assertion (A): Total internal reflection can occur when light travels from glass to air.": (
        "Assertion (A): Total internal reflection can occur when light travels from glass to air.\nReason (R): Light is moving from a rarer medium to a denser medium.",
        "अभिकथन (A): प्रकाश के काँच से हवा में जाने पर पूर्ण आंतरिक परावर्तन हो सकता है।\nकारण (R): प्रकाश विरल माध्यम से सघन माध्यम की ओर जा रहा है।",
        "TIR denser se rarer medium me hota hai, rarer se denser me nahi. Isliye A true hai par R false.",
        2),
    "Assertion (A): A transformer cannot work on steady direct current.": (
        "Assertion (A): A transformer can step up a steady direct voltage.\nReason (R): A transformer needs a changing magnetic flux to induce an EMF.",
        "अभिकथन (A): ट्रांसफॉर्मर स्थिर दिष्ट वोल्टेज को बढ़ा सकता है।\nकारण (R): ट्रांसफॉर्मर को EMF प्रेरित करने के लिए बदलता चुंबकीय फ्लक्स चाहिए।",
        "DC steady hoti hai, flux change nahi hota, isliye transformer DC par kaam nahi karta. A false hai par R true.",
        3),
    "Assertion (A): A body can have zero velocity and non-zero acceleration.": (
        "Assertion (A): A body can have zero velocity and non-zero acceleration.\nReason (R): At the highest point of a vertical throw, both velocity and acceleration are zero.",
        "अभिकथन (A): किसी वस्तु का वेग शून्य और त्वरण अशून्य हो सकता है।\nकारण (R): ऊर्ध्वाधर फेंक के उच्चतम बिंदु पर वेग और त्वरण दोनों शून्य होते हैं।",
        "Highest point par velocity zero hoti hai, par gravity ki wajah se acceleration g hi rehta hai. R galat hai.",
        2),
    "Assertion (A): Household appliances are connected in parallel.": (
        "Assertion (A): Household appliances are connected in series.\nReason (R): In a parallel connection, each appliance receives the same supply voltage.",
        "अभिकथन (A): घरेलू उपकरण श्रेणी में जोड़े जाते हैं।\nकारण (R): समांतर संयोजन में प्रत्येक उपकरण को समान आपूर्ति वोल्टेज मिलता है।",
        "Household appliances parallel me hote hain taaki har ek ko full voltage mile aur alag switch ho sake. A false hai par R true.",
        3),
    "Assertion (A): Sound cannot travel through a vacuum.": (
        "Assertion (A): Sound can travel through a vacuum.\nReason (R): Sound is a mechanical wave.",
        "अभिकथन (A): ध्वनि निर्वात से होकर जा सकती है।\nकारण (R): ध्वनि यांत्रिक तरंग है।",
        "Mechanical wave ko medium chahiye; vacuum me particles nahi, isliye sound nahi jati. A false hai par R true.",
        3),
    "Assertion (A): Mach number is a dimensionless quantity.": (
        "Assertion (A): Mach number is a dimensionless quantity.\nReason (R): It is the ratio of an object's speed to the speed of light.",
        "अभिकथन (A): मैक संख्या एक विमाहीन राशि है।\nकारण (R): यह वस्तु की चाल और प्रकाश की चाल का अनुपात है।",
        "Mach number speed of sound ka ratio hai, speed of light ka nahi. A true hai par R false.",
        2),
}


def main():
    for filename in os.listdir(BASE):
        if not filename.endswith(".json"):
            continue
        path = os.path.join(BASE, filename)
        data = json.load(open(path, encoding="utf-8"))
        changed = 0
        for q in list(data):
            if not q["qe"].startswith("Assertion (A):"):
                continue
            first = q["qe"].split("\n", 1)[0]
            if first not in FIX:
                continue
            new_qe, new_qh, new_e, n = FIX[first]
            if q["qe"] == new_qe:
                continue
            if any(x["qe"] == new_qe for x in data):
                data.remove(q)
                changed += 1
                continue
            old_a = q["a"]
            correct = AR[n]
            decoys = [x for i, x in enumerate(AR) if i != n]
            o, di = [], 0
            for pos in range(4):
                if pos == old_a:
                    o.append(correct)
                else:
                    o.append(decoys[di])
                    di += 1
            q["qe"], q["qh"], q["e"], q["o"], q["a"] = new_qe, new_qh, new_e, o, old_a
            changed += 1
        if changed:
            with open(path, "w", encoding="utf-8") as fh:
                json.dump(data, fh, ensure_ascii=False, indent=2)
                fh.write("\n")
            print(filename, "rewritten", changed)


if __name__ == "__main__":
    main()
