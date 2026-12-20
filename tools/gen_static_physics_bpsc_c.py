#!/usr/bin/env python3
"""BPSC-level layered questions: light, magnetism, motion, electricity, sound, misc."""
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


LIGHT = [
    ar("Assertion (A): A convex mirror always forms a virtual, erect and diminished image of a real object.\nReason (R): Its principal focus lies behind the mirror.",
       "अभिकथन (A): उत्तल दर्पण वास्तविक वस्तु का सदैव आभासी, सीधा और छोटा प्रतिबिंब बनाता है।\nकारण (R): उसका मुख्य फोकस दर्पण के पीछे होता है।",
       "Convex mirror ke liye A true hai aur focus behind mirror bhi true hai, par sirf focus ki position image ke virtual/diminished hone ka poora karan nahi; ray geometry se image hamesha virtual banti hai. Isliye R explanation nahi.", "physics.optics.light_and_optics", 1),
    ar("Assertion (A): Total internal reflection can occur when light travels from glass to air.\nReason (R): Light is moving from a denser medium to a rarer medium.",
       "अभिकथन (A): प्रकाश के काँच से हवा में जाने पर पूर्ण आंतरिक परावर्तन हो सकता है।\nकारण (R): प्रकाश सघन माध्यम से विरल माध्यम की ओर जा रहा है।",
       "TIR ke liye light denser se rarer medium me jani chahiye aur angle of incidence critical angle se bada ho. Glass se air me ye condition possible hai.", "physics.optics.light_and_optics", 0),
    ar("Assertion (A): A stick partly dipped in water appears bent at the surface.\nReason (R): Light from the immersed part refracts at the water-air interface.",
       "अभिकथन (A): पानी में आंशिक रूप से डूबी छड़ सतह पर मुड़ी हुई दिखाई देती है।\nकारण (R): डूबे भाग से आने वाला प्रकाश पानी-हवा अंतरापृष्ठ पर अपवर्तित होता है।",
       "Paani aur hawa ke refractive index alag hain, isliye rays surface par bend hoti hain aur eye ko object displaced dikhta hai.", "physics.optics.light_and_optics", 0),
    st("Consider the following statements:\n1. A real image can be formed on a screen.\n2. A virtual image cannot be formed on a screen.",
       "निम्नलिखित कथनों पर विचार करें:\n1. वास्तविक प्रतिबिंब को पर्दे पर प्राप्त किया जा सकता है।\n2. आभासी प्रतिबिंब को पर्दे पर प्राप्त नहीं किया जा सकता।",
       "Real image me rays actually converge karti hain, isliye screen par banti hai. Virtual image me rays diverge karti hain; unhe screen par focus nahi kiya ja sakta.", "physics.optics.light_and_optics", 2),
    st("Consider the following statements:\n1. By the Cartesian sign convention, the focal length of a convex lens is positive.\n2. A concave lens always forms a real image.",
       "निम्नलिखित कथनों पर विचार करें:\n1. कार्तीय चिह्न परिपाटी के अनुसार उत्तल लेंस की फोकस दूरी धनात्मक होती है।\n2. अवतल लेंस सदैव वास्तविक प्रतिबिंब बनाता है।",
       "Convex lens ki focal length positive hoti hai. Concave lens real object ka hamesha virtual, erect, diminished image banata hai; isliye second statement galat hai.", "physics.optics.light_and_optics", 0),
    st("Consider the following statements:\n1. The power of a lens is measured in dioptre.\n2. A lens with a shorter focal length has greater power.",
       "निम्नलिखित कथनों पर विचार करें:\n1. लेंस की क्षमता डायोप्टर में मापी जाती है।\n2. कम फोकस दूरी वाले लेंस की क्षमता अधिक होती है।",
       "Power = 1/focal length (metres me), isliye unit dioptre hai aur chhoti focal length se power badh jati hai.", "physics.optics.light_and_optics", 2),
    ("A plane mirror forms a virtual image because the reflected rays:",
     "समतल दर्पण आभासी प्रतिबिंब बनाता है क्योंकि परावर्तित किरणें:",
     "appear to diverge from a point behind the mirror",
     ["actually converge in front of the mirror", "pass through the mirror without bending", "are absorbed by the mirror"],
     "Plane mirror se reflect hokar rays eye tak pahunchti hain, par wo aise dikhti hain jaise mirror ke peeche kisi point se aa rahi hon. Isliye image virtual hoti hai.",
     "physics.optics.light_and_optics"),
    ("A convex mirror is useful at a blind corner because it:",
     "उत्तल दर्पण अंधे मोड़ पर उपयोगी क्यों होता है?",
     "gives a wider field of view by forming a diminished image",
     ["magnifies distant objects", "forms a real image on the road", "absorbs excess light"],
     "Convex mirror ka field of view zyada hota hai aur image chhoti hoti hai. Isliye ek hi mirror me road ka bada area dikh jata hai, chahe objects chhote dikhein.",
     "physics.optics.light_and_optics"),
    ("A ray of light passing obliquely through a rectangular glass slab emerges:",
     "आयताकार काँच की सिल्ली से तिरछी गुजरने वाली प्रकाश किरण बाहर निकलती है:",
     "parallel to its original direction but laterally shifted",
     ["bent permanently towards the normal", "at the same point without any shift", "split into a permanent spectrum"],
     "Slab ki dono surfaces parallel hain. Pehli surface par ray normal ki taraf murti hai aur doosri par normal se door; net deviation zero, sirf lateral shift bachta hai.",
     "physics.optics.light_and_optics"),
    ("A simple microscope uses a single convex lens of short focal length because it:",
     "सरल सूक्ष्मदर्शी में कम फोकस दूरी का एक उत्तल लेंस उपयोग किया जाता है क्योंकि वह:",
     "produces a magnified virtual image of a nearby object",
     ["produces a diminished real image of a distant star", "converts white light into a spectrum", "forms an image only at infinity"],
     "Object ko focal length ke andar rakhne par convex lens virtual, erect aur magnified image banata hai. Isi angular magnification se simple microscope kaam karta hai.",
     "physics.optics.light_and_optics"),
]

MAGNETISM = [
    ar("Assertion (A): A transformer cannot work on steady direct current.\nReason (R): It needs a changing magnetic flux to induce an EMF in the secondary coil.",
       "अभिकथन (A): ट्रांसफॉर्मर स्थिर दिष्ट धारा पर काम नहीं कर सकता।\nकारण (R): द्वितीयक कुंडली में EMF प्रेरित करने के लिए बदलता चुंबकीय फ्लक्स आवश्यक है।",
       "DC steady hoti hai, isliye flux change nahi hota aur secondary me EMF nahi banta. AC flux continuously badalti hai, isliye transformer AC par kaam karta hai.", "physics.electromagnetism.electromagnetic_induction", 0),
    ar("Assertion (A): Soft iron is preferred for the core of an electromagnet.\nReason (R): Soft iron has high permeability and low retentivity.",
       "अभिकथन (A): विद्युतचुंबक के कोर के लिए मृदु लोहा पसंद किया जाता है।\nकारण (R): मृदु लोहे की पारगम्यता अधिक और धारणशीलता कम होती है।",
       "High permeability se strong field milta hai aur low retentivity se current band karne par magnetism jaldi khatam ho jati hai; R sahi explanation hai.", "physics.magnetism.magnetic_fields", 0),
    ar("Assertion (A): A current-carrying solenoid behaves like a bar magnet.\nReason (R): Its magnetic field lines form a pattern similar to those of a bar magnet.",
       "अभिकथन (A): धारावाही परिनालिका छड़ चुंबक जैसा व्यवहार करती है।\nकारण (R): उसकी चुंबकीय क्षेत्र रेखाएँ छड़ चुंबक जैसा पैटर्न बनाती हैं।",
       "Solenoid ke bahar field lines north se south jaati hain aur andar south se north; pattern bar magnet jaisa hota hai. Isliye R sahi explanation hai.", "physics.magnetism.magnetic_fields", 0),
    st("Consider the following statements:\n1. Two magnetic field lines never intersect each other.\n2. Outside a magnet, field lines emerge from the north pole and enter the south pole.",
       "निम्नलिखित कथनों पर विचार करें:\n1. दो चुंबकीय क्षेत्र रेखाएँ कभी एक-दूसरे को नहीं काटतीं।\n2. चुंबक के बाहर क्षेत्र रेखाएँ उत्तरी ध्रुव से निकलकर दक्षिणी ध्रुव में प्रवेश करती हैं।",
       "Agar field lines cross karti to intersection par field ki do directions hoti, jo possible nahi. Bahar ki direction N se S hoti hai.", "physics.magnetism.magnetic_fields", 2),
    st("Consider the following statements:\n1. Diamagnetic substances are weakly repelled by a magnet.\n2. Ferromagnetic substances can retain magnetism after the external field is removed.",
       "निम्नलिखित कथनों पर विचार करें:\n1. प्रतिचुंबकीय पदार्थ चुंबक से कमजोर रूप से प्रतिकर्षित होते हैं।\n2. लौहचुंबकीय पदार्थ बाहरी क्षेत्र हटने के बाद भी चुंबकत्व बनाए रख सकते हैं।",
       "Diamagnetic materials weakly repel karte hain. Ferromagnetic materials me domains align reh sakte hain, isliye retentivity hoti hai.", "physics.magnetism.magnetic_fields", 2),
    st("Consider the following statements:\n1. Eddy currents cause energy loss in a transformer core.\n2. Laminating the core reduces eddy currents.",
       "निम्नलिखित कथनों पर विचार करें:\n1. भंवर धाराएँ ट्रांसफॉर्मर कोर में ऊर्जा हानि करती हैं।\n2. कोर को परतदार बनाने से भंवर धाराएँ कम हो जाती हैं।",
       "Changing flux core me eddy currents paida karta hai, jo heat ke roop me loss deta hai. Patli insulated laminations se current ka path toot jata hai.", "physics.electromagnetism.electromagnetic_induction", 2),
    ("In an ideal step-down transformer, the secondary current is larger than the primary current because:",
     "आदर्श अपचायी ट्रांसफॉर्मर में द्वितीयक धारा प्राथमिक धारा से अधिक होती है क्योंकि:",
     "power is conserved while the secondary voltage is lower",
     ["the secondary coil has more turns", "the transformer creates extra energy", "the primary current becomes zero"],
     "Ideal transformer me input power ≈ output power. Voltage step down hota hai to current step up hota hai, taaki V×I lagbhag same rahe.",
     "physics.electromagnetism.electromagnetic_induction"),
    ("A magnetic levitation train is supported above the track mainly by:",
     "चुंबकीय उत्तोलन ट्रेन ट्रैक के ऊपर मुख्यतः किसके कारण टिकी रहती है?",
     "magnetic repulsion or attraction between the train and the track",
     ["air pressure under the train only", "the train's rubber wheels", "gravity becoming zero"],
     "Maglev me electromagnets train aur track ke beech strong repulsion/attraction paida karte hain. Isse train bina contact ke track ke upar tairti hai aur friction kam ho jata hai.",
     "physics.magnetism.magnetic_fields"),
    ("An electric bell works because an electromagnet:",
     "विद्युत घंटी क्यों बजती है?",
     "attracts a soft-iron armature that strikes the gong",
     ["produces light that heats the gong", "creates a permanent magnet that never releases", "uses electrostatic repulsion only"],
     "Current electromagnet ko magnetize karta hai, jo soft-iron hammer ko attract karta hai aur gong par hit karta hai. Circuit tootne par magnetism chali jati hai aur hammer wapas aata hai.",
     "physics.magnetism.magnetic_fields"),
    ("A relay is used in circuits to:",
     "परिपथ में रिले का उपयोग किस लिए किया जाता है?",
     "control a larger current circuit using a small current electromagnet",
     ["convert AC into DC directly", "store electric charge permanently", "measure atmospheric pressure"],
     "Relay me chhoti current electromagnet activate karti hai, jo contacts band karke bade current wale circuit ko on/off karta hai. Isse safe low-power control possible hota hai.",
     "physics.magnetism.magnetic_fields"),
]

MOTION = [
    ar("Assertion (A): A body can have zero velocity and non-zero acceleration.\nReason (R): At the highest point of a vertical throw, velocity is zero but acceleration is g downward.",
       "अभिकथन (A): किसी वस्तु का वेग शून्य और त्वरण अशून्य हो सकता है।\nकारण (R): ऊर्ध्वाधर फेंक में उच्चतम बिंदु पर वेग शून्य होता है, पर त्वरण नीचे की ओर g होता है।",
       "Highest point par speed zero hoti hai, par gravity continuously lag rahi hai, isliye acceleration g hai. R, A ka sahi example/explanation hai.", "physics.motion.kinematics", 0),
    ar("Assertion (A): Mass is a scalar but weight is a vector.\nReason (R): Weight is the gravitational force acting on a body.",
       "अभिकथन (A): द्रव्यमान अदिश है पर भार सदिश है।\nकारण (R): भार वस्तु पर लगने वाला गुरुत्वीय बल है।",
       "Mass me sirf magnitude hoti hai; weight force hai, isliye direction hoti hai. R sahi explanation hai.", "physics.mechanics.gravitation", 0),
    ar("Assertion (A): A satellite in a circular orbit is in continuous free fall.\nReason (R): Gravity provides the centripetal force needed for its circular motion.",
       "अभिकथन (A): वृत्तीय कक्षा में उपग्रह लगातार मुक्त गिरावट में रहता है।\nकारण (R): गुरुत्व उसकी वृत्तीय गति के लिए आवश्यक अभिकेंद्रीय बल देता है।",
       "Satellite continuously Earth ki taraf girta hai, par tangential velocity ki wajah se Earth ko miss karta rehta hai. Gravity hi centripetal force hai, isliye R explanation hai.", "physics.mechanics.gravitation", 0),
    st("Consider the following statements:\n1. Action and reaction forces act on different bodies.\n2. Action and reaction forces can cancel each other and keep a body in equilibrium.",
       "निम्नलिखित कथनों पर विचार करें:\n1. क्रिया और प्रतिक्रिया बल अलग-अलग वस्तुओं पर लगते हैं।\n2. क्रिया और प्रतिक्रिया बल एक-दूसरे को काटकर वस्तु को संतुलन में रख सकते हैं।",
       "Action-reaction different bodies par hote hain, isliye same body par net force ke roop me cancel nahi hote. Isliye second statement galat hai.", "physics.mechanics.force_and_motion", 0),
    st("Consider the following statements:\n1. Friction can act in the direction of motion of a body.\n2. Static friction is self-adjusting up to a limiting value.",
       "निम्नलिखित कथनों पर विचार करें:\n1. घर्षण वस्तु की गति की दिशा में भी लग सकता है।\n2. स्थैतिक घर्षण सीमांत मान तक स्वतः समायोजित होता है।",
       "Walking me ground ka friction forward direction me hota hai. Static friction applied force ke hisaab se adjust karta hai, maximum limit tak.", "physics.mechanics.force_and_motion", 2),
    st("Consider the following statements:\n1. The value of g at the equator is slightly less than at the poles.\n2. Earth's rotation contributes to this difference.",
       "निम्नलिखित कथनों पर विचार करें:\n1. भूमध्य रेखा पर g का मान ध्रुवों की तुलना में थोड़ा कम होता है।\n2. पृथ्वी का घूर्णन इस अंतर में योगदान देता है।",
       "Earth ke rotation se equator par outward centrifugal effect milta hai aur Earth oblate bhi hai; isliye g equator par poles se thoda kam hota hai.", "physics.mechanics.gravitation", 2),
    ("A geostationary satellite appears fixed in the sky because:",
     "भू-स्थैतिक उपग्रह आकाश में स्थिर क्यों दिखाई देता है?",
     "its orbital period equals Earth's rotation period",
     ["it does not move at all", "it is outside Earth's gravity", "it moves faster than Earth's rotation"],
     "Geostationary orbit Earth ke rotation ke same direction me aur same 24-hour period par hota hai. Isliye Earth se dekhne par satellite ek hi jagah fixed dikhta hai.",
     "physics.mechanics.gravitation"),
    ("A rocket launched eastward gets a small speed advantage because:",
     "पूर्व दिशा में छोड़े गए रॉकेट को थोड़ा गति लाभ क्यों मिलता है?",
     "Earth's rotation already gives it an eastward velocity",
     ["gravity is weaker in the east", "the atmosphere rotates westward", "the rocket becomes lighter in the east"],
     "Earth west se east ghumti hai, isliye equator par surface ka eastward velocity already high hota hai. Eastward launch me ye velocity rocket ki speed me add ho jati hai.",
     "physics.mechanics.gravitation"),
    ("A ball tied to a string is whirled in a circle. If the string breaks, the ball moves:",
     "धागे से बांधकर घुमाई जा रही गेंद का धागा टूट जाए, तो गेंद:",
     "along the tangent to the circle at that point",
     ["radially outward from the centre", "radially inward towards the centre", "along the circle forever"],
     "Jab string tootti hai to centripetal force nahi rehta. Ball us waqt ki velocity ki direction me, yani tangent ke along, seedhi line me chalti hai.",
     "physics.mechanics.force_and_motion"),
    ("A person jumps forward from a small boat. The boat moves backward because:",
     "एक व्यक्ति छोटी नाव से आगे कूदता है। नाव पीछे क्यों चली जाती है?",
     "the total momentum of the person-boat system is conserved",
     ["gravity pushes the boat backward", "the person's mass disappears", "water exerts no force on the boat"],
     "Jump se pehle total momentum zero tha. Person aage momentum leta hai, isliye boat ko peeche momentum milta hai; total momentum zero hi rehta hai.",
     "physics.mechanics.force_and_motion"),
]

ELECTRICITY = [
    ar("Assertion (A): The electric field inside a conductor in electrostatic equilibrium is zero.\nReason (R): Free electrons redistribute themselves until the internal field is cancelled.",
       "अभिकथन (A): स्थिर विद्युत संतुलन में चालक के अंदर विद्युत क्षेत्र शून्य होता है।\nकारण (R): मुक्त इलेक्ट्रॉन तब तक पुनर्वितरित होते हैं जब तक आंतरिक क्षेत्र निरस्त न हो जाए।",
       "Conductor ke free electrons field ke against move karke surface par arrange ho jate hain; andar net field zero ho jata hai. R sahi explanation hai.", "physics.electricity.electrostatics", 0),
    ar("Assertion (A): A capacitor stores energy in its electric field.\nReason (R): Work is done in separating positive and negative charges on its plates.",
       "अभिकथन (A): कैपेसिटर अपनी विद्युत क्षेत्र में ऊर्जा संचित करता है।\nकारण (R): उसकी प्लेटों पर धन और ऋण आवेशों को अलग करने में कार्य किया जाता है।",
       "Charging me battery charges ko plates par separate karti hai; ye energy electric field me store hoti hai. R sahi explanation hai.", "physics.electricity.electrostatics", 0),
    ar("Assertion (A): Household appliances are connected in parallel.\nReason (R): Each appliance then receives the same supply voltage.",
       "अभिकथन (A): घरेलू उपकरण समांतर में जोड़े जाते हैं।\nकारण (R): तब प्रत्येक उपकरण को समान आपूर्ति वोल्टेज मिलता है।",
       "Parallel branches ke across voltage same hota hai, isliye har appliance apne rated voltage par kaam karta hai aur alag switch ho sakta hai.", "physics.electricity.current_electricity", 0),
    st("Consider the following statements:\n1. Coulomb's law follows an inverse-square relation with distance.\n2. Electric potential is a scalar quantity.",
       "निम्नलिखित कथनों पर विचार करें:\n1. कूलॉम का नियम दूरी के साथ व्युत्क्रम-वर्ग संबंध दर्शाता है।\n2. विद्युत विभव एक अदिश राशि है।",
       "Coulomb force 1/r² ke proportional hota hai. Electric potential energy per charge hai, isliye scalar hai.", "physics.electricity.electrostatics", 2),
    st("Consider the following statements:\n1. Inserting a dielectric between capacitor plates increases its capacitance.\n2. Capacitors connected in parallel have the same voltage across them.",
       "निम्नलिखित कथनों पर विचार करें:\n1. कैपेसिटर प्लेटों के बीच परावैद्युत डालने से धारिता बढ़ जाती है।\n2. समांतर में जुड़े कैपेसिटरों के across वोल्टेज समान होता है।",
       "Dielectric electric field kam karta hai, isliye same charge par voltage ghatta hai aur C = Q/V badh jata hai. Parallel capacitors ke nodes same hote hain, isliye voltage same.", "physics.electricity.electrostatics", 2),
    st("Consider the following statements:\n1. Alternating current changes its direction periodically.\n2. The standard AC frequency in India is 50 Hz.",
       "निम्नलिखित कथनों पर विचार करें:\n1. प्रत्यावर्ती धारा समय-समय पर अपनी दिशा बदलती है।\n2. भारत में मानक AC आवृत्ति 50 Hz है।",
       "AC ka direction periodically badalta hai. India me domestic supply 50 Hz par hoti hai, yani ek second me 50 cycles.", "physics.electricity.current_electricity", 2),
    ("A capacitor in a camera flash is useful because it:",
     "कैमरा फ्लैश में कैपेसिटर उपयोगी क्यों है?",
     "stores energy slowly and releases it very quickly",
     ["increases the battery voltage permanently", "converts light into electricity", "blocks all current forever"],
     "Flash ke liye short time me high power chahiye. Capacitor charge hone me time leta hai, par discharge se ek hi flash me stored energy turant de deta hai.",
     "physics.electricity.electrostatics"),
    ("When a metal sphere is given an electric charge, the charge resides:",
     "धातु के गोले को विद्युत आवेश देने पर आवेश रहता है:",
     "on its outer surface",
     ["uniformly throughout its volume", "only at its centre", "outside the sphere in the air"],
     "Conductor ke andar field zero hota hai. Charges ek dusre ko repel karke surface par chale jate hain, isliye excess charge outer surface par rehta hai.",
     "physics.electricity.electrostatics"),
    ("The heating coil of an electric heater glows, but the connecting copper wire does not, because the coil:",
     "इलेक्ट्रिक हीटर का हीटिंग कॉइल चमकता है, पर जोड़ने वाला तांबे का तार नहीं, क्योंकि कॉइल:",
     "has much higher resistance than the connecting wire",
     ["carries no current", "has a lower melting point only", "is connected in parallel with the wire"],
     "Series me current same hota hai. Heat I²R se produce hoti hai; coil ki resistance wire se bahut zyada hai, isliye coil zyada garam hokar glow karta hai.",
     "physics.electricity.current_electricity"),
    ("A voltmeter is designed with very high resistance so that it:",
     "वोल्टमीटर का प्रतिरोध बहुत अधिक रखा जाता है ताकि वह:",
     "draws very little current from the circuit being measured",
     ["allows maximum current to pass", "changes the circuit voltage completely", "works only on alternating current"],
     "Voltmeter ko circuit ke across parallel me lagate hain. High resistance se usme negligible current jata hai, isliye measured voltage par asar nahi padta.",
     "physics.electricity.current_electricity"),
]

SOUND = [
    ar("Assertion (A): Sound cannot travel through a vacuum.\nReason (R): Sound is a mechanical wave.",
       "अभिकथन (A): ध्वनि निर्वात से नहीं जा सकती।\nकारण (R): ध्वनि यांत्रिक तरंग है।",
       "Mechanical wave ko propagate hone ke liye medium ke particles chahiye. Vacuum me particles nahi, isliye sound nahi jati; R sahi explanation hai.", "physics.waves.sound_and_wave_motion", 0),
    ar("Assertion (A): Sound travels faster in solids than in gases.\nReason (R): Solids have greater elasticity than gases.",
       "अभिकथन (A): ध्वनि ठोसों में गैसों की तुलना में तेज चलती है।\nकारण (R): ठोसों की प्रत्यास्थता गैसों से अधिक होती है।",
       "Sound ki speed medium ki elasticity aur density par depend karti hai. Solids ki elasticity bahut zyada hai, isliye speed zyada hoti hai.", "physics.waves.sound_and_wave_motion", 0),
    ar("Assertion (A): The pitch of a sound depends on its frequency.\nReason (R): Loudness depends on the amplitude of the sound wave.",
       "अभिकथन (A): ध्वनि का तारत्व उसकी आवृत्ति पर निर्भर करता है।\nकारण (R): प्रबलता ध्वनि तरंग के आयाम पर निर्भर करती है।",
       "Dono statements true hain, par R pitch ke bajay loudness explain karta hai. Isliye R, A ki sahi explanation nahi.", "physics.waves.sound_and_wave_motion", 1),
    st("Consider the following statements:\n1. Ultrasonic waves have frequencies above 20 kHz.\n2. Infrasonic waves have frequencies below 20 Hz.",
       "निम्नलिखित कथनों पर विचार करें:\n1. पराश्रव्य तरंगों की आवृत्ति 20 kHz से अधिक होती है।\n2. अवश्रव्य तरंगों की आवृत्ति 20 Hz से कम होती है।",
       "Human audible range lagbhag 20 Hz se 20 kHz hai. Isse upar ultrasonic aur neeche infrasonic kehte hain.", "physics.waves.sound_and_wave_motion", 2),
    st("Consider the following statements:\n1. An echo is produced by the reflection of sound.\n2. Reverberation is caused by multiple reflections of sound.",
       "निम्नलिखित कथनों पर विचार करें:\n1. प्रतिध्वनि ध्वनि के परावर्तन से बनती है।\n2. गूंज कई बार परावर्तन से होती है।",
       "Echo ek clear reflected sound hai. Reverberation tab hoti hai jab sound kai surfaces se reflect hokar der tak sunai deti hai.", "physics.waves.sound_and_wave_motion", 2),
    st("Consider the following statements:\n1. Sound waves can be polarized.\n2. Sound waves are longitudinal in air.",
       "निम्नलिखित कथनों पर विचार करें:\n1. ध्वनि तरंगों का ध्रुवण किया जा सकता है।\n2. हवा में ध्वनि तरंगें अनुदैर्ध्य होती हैं।",
       "Air me sound longitudinal hai. Polarization sirf transverse waves me hoti hai, isliye first statement galat hai.", "physics.waves.sound_and_wave_motion", 1),
    ("Bats navigate and hunt in the dark mainly by:",
     "चमगादड़ अंधेरे में मुख्यतः किसके द्वारा रास्ता और शिकार खोजते हैं?",
     "emitting ultrasound and listening to its echoes",
     ["detecting visible light with their eyes", "using Earth's magnetic field", "producing infrasound that humans hear"],
     "Bats high-frequency ultrasound bhejte hain; obstacle ya prey se echo wapas aata hai. Echo ke time aur direction se wo object ki position judge karte hain; ise echolocation kehte hain.",
     "physics.waves.sound_and_wave_motion"),
    ("SONAR measures the depth of the sea by:",
     "सोनार समुद्र की गहराई कैसे मापता है?",
     "sending sound pulses and timing their echo from the seabed",
     ["sending radio waves and measuring their colour", "using a magnetic compass", "measuring the temperature of the water"],
     "Sonar sound pulse bhejkar seabed se aane wale echo ka time measure karta hai. Sound ki known speed se distance nikalta hai.",
     "physics.waves.sound_and_wave_motion"),
    ("An empty auditorium often has more reverberation than a crowded one because:",
     "खाली सभागार में अक्सर भीड़ वाले सभागार से अधिक गूंज क्यों होती है?",
     "the audience absorbs sound and reduces multiple reflections",
     ["the audience increases the speed of sound", "empty air cannot carry sound", "the stage reflects no sound"],
     "Log kapde aur body se sound absorb karte hain. Bhare hall me reflections kam hoti hain, isliye reverberation ghat jati hai; khali hall me sound der tak reflect hoti rehti hai.",
     "physics.waves.sound_and_wave_motion"),
    ("A megaphone makes the voice travel farther in one direction because it:",
     "मेगाफोन आवाज को एक दिशा में अधिक दूर तक क्यों पहुँचाता है?",
     "confines and directs sound energy instead of letting it spread in all directions",
     ["increases the frequency of the voice", "creates new sound energy from electricity", "stops all reflections"],
     "Bina megaphone ke sound har direction me failti hai. Horn sound ko ek cone me confine karta hai, isliye us direction me intensity zyada door tak bani rehti hai.",
     "physics.waves.sound_and_wave_motion"),
]

MISC = [
    ar("Assertion (A): Mach number is a dimensionless quantity.\nReason (R): It is the ratio of an object's speed to the speed of sound in the surrounding medium.",
       "अभिकथन (A): मैक संख्या एक विमाहीन राशि है।\nकारण (R): यह वस्तु की चाल और आसपास के माध्यम में ध्वनि की चाल का अनुपात है।",
       "Speed/speed ka ratio hone se units cancel ho jate hain, isliye Mach number dimensionless hai; R sahi explanation hai.", "physics.miscellaneous.general_physics", 0),
    ar("Assertion (A): A knot is a unit of speed.\nReason (R): One knot equals one nautical mile per hour.",
       "अभिकथन (A): नॉट चाल का मात्रक है।\nकारण (R): एक नॉट एक समुद्री मील प्रति घंटे के बराबर है।",
       "Knot navigation/ocean me speed ka unit hai, aur 1 knot = 1 nautical mile/hour. R sahi explanation hai.", "physics.miscellaneous.general_physics", 0),
    ar("Assertion (A): The angstrom is a convenient unit for atomic dimensions.\nReason (R): One angstrom equals 10⁻¹⁰ metre.",
       "अभिकथन (A): एंगस्ट्रॉम परमाणु आयामों के लिए सुविधाजनक मात्रक है।\nकारण (R): एक एंगस्ट्रॉम 10⁻¹⁰ मीटर के बराबर है।",
       "Atom ka size lagbhag angstrom scale ka hota hai. 1 Å = 10⁻¹⁰ m, isliye R sahi explanation hai.", "physics.measurement.units_and_instruments", 0),
    st("Consider the following statements:\n1. The decibel is a logarithmic unit.\n2. Horsepower is a unit of power.",
       "निम्नलिखित कथनों पर विचार करें:\n1. डेसिबल एक लघुगणकीय मात्रक है।\n2. हॉर्सपावर शक्ति का मात्रक है।",
       "Decibel sound intensity ratio ko log scale par express karta hai. Horsepower engine/motor ki power ka unit hai.", "physics.miscellaneous.general_physics", 2),
    st("Consider the following statements:\n1. Fermi is a unit of length.\n2. Barn is a unit of area.",
       "निम्नलिखित कथनों पर विचार करें:\n1. फर्मी लंबाई का मात्रक है।\n2. बार्न क्षेत्रफल का मात्रक है।",
       "Fermi nuclear dimensions ka length unit hai (1 fm = 10⁻¹⁵ m). Barn nuclear cross-section/area ka unit hai.", "physics.measurement.units_and_instruments", 2),
    st("Consider the following statements:\n1. One astronomical unit is the average Earth-Moon distance.\n2. A parsec is a unit of distance.",
       "निम्नलिखित कथनों पर विचार करें:\n1. एक खगोलीय इकाई पृथ्वी-चंद्रमा की औसत दूरी है।\n2. पारसेक दूरी का मात्रक है।",
       "Astronomical unit (AU) Earth-Sun distance hai, Earth-Moon nahi. Parsec distance ka unit hai, isliye second statement sahi hai.", "physics.measurement.units_and_instruments", 1),
    ("The Richter scale is used to measure:",
     "रिक्टर पैमाना किसे मापने के लिए उपयोग होता है?",
     "the magnitude of an earthquake",
     ["the speed of wind", "the depth of the ocean", "the intensity of sound"],
     "Richter scale earthquake ke seismic waves ki energy/magnitude batata hai. Ye logarithmic scale hai, isliye har step par energy kai guna badhti hai.",
     "physics.miscellaneous.general_physics"),
    ("A nautical mile is defined with the help of:",
     "समुद्री मील किसकी सहायता से परिभाषित किया जाता है?",
     "one minute of latitude on Earth's surface",
     ["one minute of time at the equator", "the length of a ship", "the depth of the sea"],
     "Earth ki surface par 1 minute of arc latitude ki distance ko nautical mile kehte hain. Navigation me ye distance unit convenient hota hai.",
     "physics.measurement.units_and_instruments"),
    ("A marine chronometer is used to:",
     "समुद्री क्रोनोमीटर का उपयोग किस लिए किया जाता है?",
     "measure time very accurately at sea for navigation",
     ["measure the depth of the sea", "detect magnetic fields", "measure wind speed"],
     "Longitude nikalne ke liye precise time chahiye. Marine chronometer ship par accurate time maintain karta hai, jisse Greenwich time se comparison karke longitude pata chalta hai.",
     "physics.miscellaneous.general_physics"),
    ("A seismograph records:",
     "सीस्मोग्राफ किसे रिकॉर्ड करता है?",
     "earth tremors and seismic waves",
     ["atmospheric pressure only", "sound intensity in water", "magnetic storms"],
     "Seismograph ground ki vibrations ko detect karke seismogram banata hai. Isse earthquake ki magnitude, duration aur direction ka andaza hota hai.",
     "physics.miscellaneous.general_physics"),
]


if __name__ == "__main__":
    add("light.json", LIGHT)
    add("magnetism.json", MAGNETISM)
    add("motion.json", MOTION)
    add("electricity.json", ELECTRICITY)
    add("sound.json", SOUND)
    add("misc.json", MISC)
