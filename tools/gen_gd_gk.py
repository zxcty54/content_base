import json, os

OUT='sectional_mock/ssc/gd/general_knowledge'
DATA=[]

DATA += [
# 1 Constitution articles
[("Financial Emergency can be declared under which Article of the Constitution?","संविधान के किस अनुच्छेद के अंतर्गत वित्तीय आपातकाल की घोषणा की जा सकती है?","Article 360","Article 352","Article 356","Article 365","polity.emergency.emergency_provisions","Article 360 financial emergency se juda hai."),
 ("Which Article deals with the procedure for amending the Constitution?","संविधान संशोधन की प्रक्रिया किस अनुच्छेद में दी गई है?","Article 368","Article 356","Article 360","Article 370","polity.constitutional_framework.rights_directives_and_amendments","Article 368 amendment procedure deta hai."),
 ("Which Article guarantees the Right to Life and Personal Liberty?","कौन-सा अनुच्छेद जीवन और व्यक्तिगत स्वतंत्रता के अधिकार की गारंटी देता है?","Article 21","Article 19","Article 20","Article 22","polity.constitutional_framework.rights_directives_and_amendments","Article 21 right to life deta hai."),
 ("Which Article of the Constitution mentions a Uniform Civil Code?","संविधान का कौन-सा अनुच्छेद समान नागरिक संहिता का उल्लेख करता है?","Article 44","Article 40","Article 45","Article 48","polity.constitutional_framework.rights_directives_and_amendments","Article 44 UCC ko directive principle banata hai."),
 ("Fundamental Duties are listed under which Article?","मूल कर्तव्य किस अनुच्छेद में सूचीबद्ध हैं?","Article 51A","Article 32","Article 43A","Article 50","polity.constitutional_framework.rights_directives_and_amendments","Article 51A me 11 fundamental duties hain.")],
# 2 Rights / DPSP
[("Which Fundamental Right did Dr. B.R. Ambedkar call the 'heart and soul' of the Constitution?","डॉ. बी.आर. अंबेडकर ने किस मूल अधिकार को संविधान की 'आत्मा' कहा था?","Right to Constitutional Remedies","Right to Equality","Right to Freedom","Right against Exploitation","polity.constitutional_framework.rights_directives_and_amendments","Article 32 ko Ambedkar ne heart and soul kaha."),
 ("The Directive Principles of State Policy were borrowed from the Constitution of which country?","राज्य के नीति निर्देशक तत्व किस देश के संविधान से लिए गए हैं?","Ireland","United States","Canada","Australia","polity.constitutional_framework.rights_directives_and_amendments","DPSP Ireland se liye gaye."),
 ("Fundamental Duties are contained in which Part of the Constitution?","मूल कर्तव्य संविधान के किस भाग में हैं?","Part IVA","Part III","Part IV","Part V","polity.constitutional_framework.rights_directives_and_amendments","Part IVA me fundamental duties hain."),
 ("The Right to Education was made a Fundamental Right by which Constitutional Amendment?","शिक्षा के अधिकार को किस संविधान संशोधन द्वारा मूल अधिकार बनाया गया?","86th Amendment","42nd Amendment","44th Amendment","73rd Amendment","polity.constitutional_framework.rights_directives_and_amendments","86th amendment ne Article 21A joda."),
 ("Which Fundamental Right is available only to citizens of India?","कौन-सा मूल अधिकार केवल भारत के नागरिकों को उपलब्ध है?","Right to freedom of speech and expression","Right to equality before law","Right to life and personal liberty","Right to freedom of religion","polity.constitutional_framework.rights_directives_and_amendments","Article 19 ke rights sirf citizens ko hain.")],
# 3 Parliament
[("Who administers the oath of office to the President of India?","भारत के राष्ट्रपति को पद की शपथ कौन दिलाता है?","Chief Justice of India","Vice-President","Speaker of the Lok Sabha","Prime Minister","polity.union_executive.president_vice_president_and_prime_minister","CJI President ko oath dilata hai."),
 ("Who presides over the joint sitting of both Houses of Parliament?","संसद के दोनों सदनों की संयुक्त बैठक की अध्यक्षता कौन करता है?","Speaker of the Lok Sabha","Vice-President","President","Chairman of the Rajya Sabha","polity.legislature.parliament_and_lawmaking","Joint sitting me Speaker adhyakshta karte hain."),
 ("A Money Bill can be introduced only in which House?","धन विधेयक केवल किस सदन में पेश किया जा सकता है?","Lok Sabha","Rajya Sabha","Either House","Joint sitting","polity.legislature.parliament_and_lawmaking","Money Bill sirf Lok Sabha me aata hai."),
 ("What is the term of a member of the Rajya Sabha?","राज्यसभा सदस्य का कार्यकाल कितने वर्ष का होता है?","6 years","5 years","4 years","3 years","polity.legislature.parliament_and_lawmaking","Rajya Sabha member 6 saal ke liye chunte hain."),
 ("Who is the ex-officio Chairman of the Rajya Sabha?","राज्यसभा का पदेन सभापति कौन होता है?","Vice-President of India","President of India","Speaker of the Lok Sabha","Prime Minister","polity.legislature.parliament_and_lawmaking","Uparashtrapati Rajya Sabha ke ex-officio chairman hain.")],
# 4 Executive
[("Who appoints the Chief Election Commissioner of India?","भारत के मुख्य चुनाव आयुक्त की नियुक्ति कौन करता है?","President","Prime Minister","Chief Justice of India","Parliament","polity.constitutional_bodies.election_and_audit","CEC ki niyukti President karte hain."),
 ("The Governor of a state is appointed by whom?","राज्य के राज्यपाल की नियुक्ति कौन करता है?","President","Chief Minister","Prime Minister","Chief Justice of the High Court","polity.state_executive.governor_and_chief_minister","Governor President dwara niyukt hote hain."),
 ("Who is the constitutional head of the Indian Union?","भारतीय संघ का संवैधानिक प्रमुख कौन है?","President","Prime Minister","Chief Justice","Speaker","polity.union_executive.president_vice_president_and_prime_minister","President constitution ke anusar Union ka head hai."),
 ("The Council of Ministers is collectively responsible to which House?","मंत्रिपरिषद सामूहिक रूप से किस सदन के प्रति उत्तरदायी है?","Lok Sabha","Rajya Sabha","President","Supreme Court","polity.union_executive.president_vice_president_and_prime_minister","Council of Ministers Lok Sabha ke prati jawabdeh hai."),
 ("What is the minimum age required to become the President of India?","भारत का राष्ट्रपति बनने के लिए न्यूनतम आयु कितनी होनी चाहिए?","35 years","30 years","25 years","40 years","polity.union_executive.president_vice_president_and_prime_minister","President ke liye 35 saal minimum hai.")],
# 5 Panchayati Raj
[("Which Constitutional Amendment gave constitutional status to Panchayati Raj?","किस संविधान संशोधन ने पंचायती राज को संवैधानिक दर्जा दिया?","73rd Amendment","74th Amendment","42nd Amendment","61st Amendment","polity.local_government.panchayati_raj_and_municipalities","73rd amendment Panchayati Raj se juda hai."),
 ("Panchayati Raj is mentioned in which Part of the Constitution?","पंचायती राज संविधान के किस भाग में वर्णित है?","Part IX","Part VIII","Part X","Part XI","polity.local_government.panchayati_raj_and_municipalities","Part IX me Panchayati Raj hai."),
 ("Which state first implemented the Panchayati Raj system?","पंचायती राज व्यवस्था सबसे पहले किस राज्य में लागू हुई?","Rajasthan","Bihar","Gujarat","Maharashtra","polity.local_government.panchayati_raj_and_municipalities","Rajasthan me 1959 me Nagaur se shuru hua."),
 ("What is the fixed term of a Panchayat?","पंचायत का निर्धारित कार्यकाल कितना होता है?","5 years","3 years","4 years","6 years","polity.local_government.panchayati_raj_and_municipalities","Panchayat ka term 5 saal hai."),
 ("Which Schedule of the Constitution deals with Panchayats?","संविधान की कौन-सी अनुसूची पंचायतों से संबंधित है?","Eleventh Schedule","Tenth Schedule","Ninth Schedule","Twelfth Schedule","polity.local_government.panchayati_raj_and_municipalities","Eleventh Schedule me 29 subjects hain.")],
# 6 Judiciary
[("Who is the head of the Indian judiciary?","भारतीय न्यायपालिका का प्रमुख कौन है?","Chief Justice of India","President","Law Minister","Attorney General","polity.judiciary.courts_and_judicial_system","CJI judiciary ka head hai."),
 ("What is the maximum number of judges in the Supreme Court, including the Chief Justice?","मुख्य न्यायाधीश सहित सर्वोच्च न्यायालय में न्यायाधीशों की अधिकतम संख्या कितनी है?","34","30","31","36","polity.judiciary.courts_and_judicial_system","Supreme Court me CJI + 33 judges = 34."),
 ("Under which Article can a citizen move the Supreme Court directly for enforcement of Fundamental Rights?","मूल अधिकारों के प्रवर्तन के लिए नागरिक किस अनुच्छेद के अंतर्गत सीधे सर्वोच्च न्यायालय जा सकता है?","Article 32","Article 226","Article 136","Article 141","polity.judiciary.courts_and_judicial_system","Article 32 writ ke liye direct approach deta hai."),
 ("Where is the headquarters of the Supreme Court of India?","भारत के सर्वोच्च न्यायालय का मुख्यालय कहाँ है?","New Delhi","Mumbai","Kolkata","Chennai","polity.judiciary.courts_and_judicial_system","Supreme Court New Delhi me hai."),
 ("The High Court of a state is established under which Article?","राज्य के उच्च न्यायालय की स्थापना किस अनुच्छेद के अंतर्गत होती है?","Article 214","Article 213","Article 215","Article 216","polity.judiciary.courts_and_judicial_system","Article 214 High Court ke liye hai.")],
# 7 NOT-type polity
[("Which of the following is NOT a Fundamental Right?","निम्नलिखित में से कौन-सा मूल अधिकार नहीं है?","Right to property","Right to equality","Right to freedom","Right to constitutional remedies","polity.constitutional_framework.rights_directives_and_amendments","Right to property 44th amendment se FR nahi raha."),
 ("Which of the following is NOT a Directive Principle of State Policy?","निम्नलिखित में से कौन-सा राज्य के नीति निर्देशक तत्व नहीं है?","Right to property","Uniform civil code","Equal pay for equal work","Protection of monuments","polity.constitutional_framework.rights_directives_and_amendments","Right to property ek legal right hai, DPSP nahi."),
 ("Which of the following is NOT a qualification for membership of the Lok Sabha?","निम्नलिखित में से कौन-सी लोकसभा सदस्यता की योग्यता नहीं है?","Must be a graduate","Citizen of India","Minimum age of 25 years","Registered as a voter","polity.legislature.parliament_and_lawmaking","Lok Sabha ke liye graduate hona zaroori nahi."),
 ("Which of the following is NOT a feature of the Indian Constitution?","निम्नलिखित में से कौन-सी भारतीय संविधान की विशेषता नहीं है?","Dual citizenship","Single citizenship","Independent judiciary","Federal system with unitary bias","polity.constitutional_framework.preamble_and_values","India me single citizenship hai, dual nahi."),
 ("Which of the following is NOT a constitutional body?","निम्नलिखित में से कौन-सा संवैधानिक निकाय नहीं है?","NITI Aayog","Election Commission","Finance Commission","UPSC","polity.commissions_and_authorities.institutions_and_ombudsman","NITI Aayog executive body hai, constitutional nahi.")],
]

DATA += [
# 8 Ancient history
[("Which Indus Valley site is famous for its dockyard?","सिंधु घाटी सभ्यता का कौन-सा स्थल अपने गोदीबाड़े के लिए प्रसिद्ध है?","Lothal","Harappa","Mohenjo-daro","Kalibangan","history.ancient_india.ancient_civilizations","Lothal Gujarat me dockyard ke liye famous hai."),
 ("The Rigveda is divided into how many Mandalas?","ऋग्वेद कितने मंडलों में विभाजित है?","10","8","12","9","history.ancient_india.religions_and_sites","Rigveda me 10 mandal hain."),
 ("Who founded the Mauryan Empire?","मौर्य साम्राज्य की स्थापना किसने की?","Chandragupta Maurya","Ashoka","Bindusara","Bimbisara","history.ancient_india.magadh_and_bihar","Chandragupta Maurya ne 322 BCE me sthapna ki."),
 ("Which Gupta ruler is known as the 'Napoleon of India'?","किस गुप्त शासक को 'भारत का नेपोलियन' कहा जाता है?","Samudragupta","Chandragupta I","Skandagupta","Kumaragupta","history.ancient_india.religions_and_sites","Samudragupta ko Napoleon of India kaha jata hai."),
 ("Sushruta was associated with which field?","सुश्रुत किस क्षेत्र से संबंधित थे?","Surgery","Astronomy","Grammar","Economics","history.ancient_india.religions_and_sites","Sushruta shalya chikitsa ke pioneer the.")],
# 9 Medieval
[("Who built the first storey of the Qutub Minar?","कुतुबमीनार की पहली मंज़िल किसने बनवाई?","Qutb-ud-din Aibak","Iltutmish","Balban","Alauddin Khilji","history.medieval_india.medieval_states_and_society","Qutb-ud-din Aibak ne pehli manzil banwayi."),
 ("The First Battle of Panipat in 1526 was fought between Babur and whom?","1526 के प्रथम पानीपत युद्ध में बाबर का मुकाबला किससे हुआ?","Ibrahim Lodi","Rana Sanga","Sher Shah Suri","Hemu","history.medieval_india.mughal_empire","Babur ne Ibrahim Lodi ko haraya."),
 ("Which Mughal emperor shifted the capital from Agra to Delhi?","किस मुगल सम्राट ने राजधानी आगरा से दिल्ली स्थानांतरित की?","Shah Jahan","Akbar","Jahangir","Aurangzeb","history.medieval_india.mughal_empire","Shah Jahan ne Shahjahanabad basaya."),
 ("Which Mughal emperor was known as 'Zinda Pir'?","किस मुगल सम्राट को 'ज़िंदा पीर' कहा जाता था?","Aurangzeb","Akbar","Humayun","Bahadur Shah Zafar","history.medieval_india.mughal_empire","Aurangzeb ko Zinda Pir kaha jata tha."),
 ("Which Sultan introduced strict market control measures?","किस सुल्तान ने कड़े बाज़ार नियंत्रण के उपाय लागू किए?","Alauddin Khilji","Iltutmish","Firoz Shah Tughlaq","Sikandar Lodi","history.medieval_india.medieval_states_and_society","Alauddin Khilji ne market reforms kiye.")],
# 10 Modern history
[("Who founded the Indian National Congress in 1885?","1885 में भारतीय राष्ट्रीय कांग्रेस की स्थापना किसने की?","A.O. Hume","W.C. Bannerjee","Dadabhai Naoroji","Surendranath Banerjee","history.freedom_movement.early_nationalism","A.O. Hume ne INC ki sthapna ki."),
 ("The Jallianwala Bagh massacre took place in which year?","जलियाँवाला बाग हत्याकांड किस वर्ष हुआ?","1919","1905","1920","1930","history.freedom_movement.mass_movements","Jallianwala Bagh 13 April 1919 me hua."),
 ("Who gave the slogan 'Do or Die'?","'करो या मरो' का नारा किसने दिया?","Mahatma Gandhi","Subhas Chandra Bose","Bal Gangadhar Tilak","Lala Lajpat Rai","history.freedom_movement.quit_india_movement","Gandhi ji ne 1942 me Do or Die diya."),
 ("Which movement was launched in 1942?","1942 में कौन-सा आंदोलन शुरू हुआ?","Quit India Movement","Non-Cooperation Movement","Civil Disobedience Movement","Swadeshi Movement","history.freedom_movement.quit_india_movement","Quit India Movement 1942 me shuru hua."),
 ("Who was the first Governor-General of independent India?","स्वतंत्र भारत के प्रथम गवर्नर-जनरल कौन थे?","Lord Mountbatten","C. Rajagopalachari","Lord Wavell","Rajendra Prasad","history.freedom_movement.toward_independence","Mountbatten pehle Governor-General the.")],
# 11 Personalities
[("Who wrote the book 'The Discovery of India'?","'द डिस्कवरी ऑफ इंडिया' पुस्तक किसने लिखी?","Jawaharlal Nehru","Mahatma Gandhi","Sardar Patel","Rajendra Prasad","history.culture.arts_and_culture","Nehru ji ne Discovery of India likhi."),
 ("Who is known as the 'Iron Man of India'?","'भारत का लौह पुरुष' किसे कहा जाता है?","Sardar Vallabhbhai Patel","Bhagat Singh","Subhas Chandra Bose","Lala Lajpat Rai","history.freedom_movement.toward_independence","Sardar Patel ko Iron Man kaha jata hai."),
 ("Who founded the Arya Samaj?","आर्य समाज की स्थापना किसने की?","Swami Dayanand Saraswati","Raja Ram Mohan Roy","Swami Vivekananda","Ishwar Chandra Vidyasagar","history.social_reform.reform_movements","Dayanand Saraswati ne 1875 me Arya Samaj banaya."),
 ("Who was the first woman President of India?","भारत की प्रथम महिला राष्ट्रपति कौन थीं?","Pratibha Patil","Indira Gandhi","Sarojini Naidu","Droupadi Murmu","polity.union_executive.president_vice_president_and_prime_minister","Pratibha Patil 2007 me President bani."),
 ("Who is called the 'Father of the Indian Constitution'?","'भारतीय संविधान के जनक' किसे कहा जाता है?","Dr. B.R. Ambedkar","Jawaharlal Nehru","Rajendra Prasad","Sardar Patel","polity.constitutional_history.constitution_making","Ambedkar drafting committee ke chairman the.")],
# 12 Acts and Viceroys
[("Which Act introduced dyarchy in the provinces?","किस अधिनियम ने प्रांतों में द्वैध शासन शुरू किया?","Government of India Act 1919","Government of India Act 1935","Indian Councils Act 1909","Regulating Act 1773","polity.constitutional_history.colonial_acts_and_evolution","1919 Act ne dyarchy di."),
 ("Who was the Viceroy at the time of the partition of Bengal in 1905?","1905 में बंगाल विभाजन के समय वायसराय कौन थे?","Lord Curzon","Lord Minto","Lord Ripon","Lord Hardinge","history.freedom_movement.swadeshi_movement","Curzon ne Bengal ka partition kiya."),
 ("Which Viceroy introduced the Rowlatt Act?","रोलेट एक्ट किस वायसराय ने लागू किया?","Lord Chelmsford","Lord Curzon","Lord Irwin","Lord Wavell","history.freedom_movement.mass_movements","Rowlatt Act 1919 Chelmsford ke time aaya."),
 ("The Indian Independence Act was passed in which year?","भारतीय स्वतंत्रता अधिनियम किस वर्ष पारित हुआ?","1947","1946","1945","1950","history.freedom_movement.toward_independence","Indian Independence Act 1947 me pass hua."),
 ("Who was the last Viceroy of India?","भारत के अंतिम वायसराय कौन थे?","Lord Mountbatten","Lord Wavell","Lord Linlithgow","C. Rajagopalachari","history.freedom_movement.toward_independence","Mountbatten last Viceroy the.")],
# 13 Chronology
[("Arrange the following events in correct chronological order: 1. Quit India Movement 2. Jallianwala Bagh massacre 3. Non-Cooperation Movement 4. Partition of Bengal","निम्नलिखित घटनाओं को सही कालक्रम में व्यवस्थित कीजिए: 1. भारत छोड़ो आंदोलन 2. जलियाँवाला बाग हत्याकांड 3. असहयोग आंदोलन 4. बंगाल विभाजन","4, 2, 3, 1","2, 4, 3, 1","4, 3, 1, 2","4, 2, 1, 3","history.freedom_movement.mass_movements","1905, 1919, 1920, 1942 kram hai."),
 ("Arrange the following events in correct chronological order: 1. Revolt of 1857 2. Foundation of the Indian National Congress 3. Partition of Bengal 4. Jallianwala Bagh massacre","निम्नलिखित घटनाओं को सही कालक्रम में व्यवस्थित कीजिए: 1. 1857 का विद्रोह 2. भारतीय राष्ट्रीय कांग्रेस की स्थापना 3. बंगाल विभाजन 4. जलियाँवाला बाग हत्याकांड","1, 2, 3, 4","1, 3, 2, 4","2, 1, 4, 3","1, 2, 4, 3","history.freedom_movement.early_nationalism","1857, 1885, 1905, 1919 kram hai."),
 ("Arrange the following events in correct chronological order: 1. Dandi March 2. Quit India Movement 3. Simon Commission 4. Declaration of Poorna Swaraj","निम्नलिखित घटनाओं को सही कालक्रम में व्यवस्थित कीजिए: 1. दांडी मार्च 2. भारत छोड़ो आंदोलन 3. साइमन कमीशन 4. पूर्ण स्वराज की घोषणा","3, 4, 1, 2","4, 3, 1, 2","3, 1, 4, 2","1, 3, 4, 2","history.freedom_movement.gandhian_movements","1928, 1929, 1930, 1942 kram hai."),
 ("Arrange the following events in correct chronological order: 1. Battle of Plassey 2. Battle of Buxar 3. Permanent Settlement 4. Regulating Act","निम्नलिखित घटनाओं को सही कालक्रम में व्यवस्थित कीजिए: 1. प्लासी का युद्ध 2. बक्सर का युद्ध 3. स्थायी बंदोबस्त 4. रेगुलेटिंग एक्ट","1, 2, 4, 3","2, 1, 3, 4","1, 2, 3, 4","1, 4, 2, 3","history.colonial_india.european_companies","1757, 1764, 1773, 1793 kram hai."),
 ("Arrange the following events in correct chronological order: 1. Swadeshi Movement 2. Home Rule Movement 3. Champaran Satyagraha 4. Khilafat Movement","निम्नलिखित घटनाओं को सही कालक्रम में व्यवस्थित कीजिए: 1. स्वदेशी आंदोलन 2. होम रूल आंदोलन 3. चंपारण सत्याग्रह 4. खिलाफत आंदोलन","1, 2, 3, 4","2, 1, 3, 4","1, 3, 2, 4","1, 2, 4, 3","history.freedom_movement.gandhian_movements","1905, 1916, 1917, 1919 kram hai.")],
]

DATA += [
# 14 Rivers
[("Which is the longest river of India?","भारत की सबसे लंबी नदी कौन-सी है?","Ganga","Godavari","Yamuna","Brahmaputra","geography.physical_geography.rivers_and_drainage","Ganga India ki sabse lambi nadi hai."),
 ("The Godavari river is also known by which name?","गोदावरी नदी को और किस नाम से जाना जाता है?","Dakshin Ganga","Sorrow of Bihar","Sorrow of Bengal","Lifeline of Gujarat","geography.physical_geography.rivers_and_drainage","Godavari ko Dakshin Ganga kehte hain."),
 ("Which river flows through the Thar Desert?","थार मरुस्थल से होकर कौन-सी नदी बहती है?","Luni","Chambal","Betwa","Son","geography.physical_geography.rivers_and_drainage","Luni Thar me bahne wali nadi hai."),
 ("Which river is known as the 'Sorrow of Bihar'?","किस नदी को 'बिहार का शोक' कहा जाता है?","Kosi","Gandak","Son","Ghaghara","geography.physical_geography.rivers_climate_and_disasters","Kosi Bihar me baadh laati hai."),
 ("The Brahmaputra enters India through which state?","ब्रह्मपुत्र नदी भारत में किस राज्य से प्रवेश करती है?","Arunachal Pradesh","Assam","Sikkim","Meghalaya","geography.physical_geography.rivers_and_drainage","Brahmaputra Arunachal me enters karti hai.")],
# 15 Mountains and plateaus
[("Which is the highest mountain peak located in India?","भारत में स्थित सबसे ऊँची पर्वत चोटी कौन-सी है?","Kangchenjunga","Nanda Devi","K2","Anamudi","geography.physical_geography.earth_structure_and_landforms","Kangchenjunga India ki sabse unchi choti hai."),
 ("The Aravalli Range is mainly located in which state?","अरावली पर्वतमाला मुख्य रूप से किस राज्य में है?","Rajasthan","Madhya Pradesh","Gujarat","Haryana","geography.physical_geography.earth_structure_and_landforms","Aravalli Rajasthan me hai."),
 ("Which plateau is known as the 'Roof of the World'?","किस पठार को 'दुनिया की छत' कहा जाता है?","Tibetan Plateau","Deccan Plateau","Chota Nagpur Plateau","Malwa Plateau","geography.physical_geography.earth_structure_and_landforms","Tibetan Plateau roof of the world hai."),
 ("Which pass connects India with China in Sikkim?","सिक्किम में भारत को चीन से जोड़ने वाला दर्रा कौन-सा है?","Nathu La","Zoji La","Rohtang Pass","Shipki La","geography.physical_geography.earth_structure_and_landforms","Nathu La Sikkim me hai."),
 ("The Western Ghats are also known by which name?","पश्चिमी घाट को और किस नाम से जाना जाता है?","Sahyadri","Nilgiri","Vindhya","Satpura","geography.physical_geography.earth_structure_and_landforms","Western Ghats ko Sahyadri kehte hain.")],
# 16 States
[("Which Indian state has the longest coastline?","किस भारतीय राज्य की तटरेखा सबसे लंबी है?","Gujarat","Tamil Nadu","Andhra Pradesh","Maharashtra","geography.indian_geography.states_and_union_territories","Gujarat ki coastline sabse lambi hai."),
 ("Which state shares the longest border with Bangladesh?","बांग्लादेश के साथ सबसे लंबी सीमा किस राज्य की है?","West Bengal","Assam","Tripura","Meghalaya","geography.indian_geography.regions_and_features","West Bengal ki border sabse lambi hai."),
 ("Which is the largest state of India by area?","क्षेत्रफल की दृष्टि से भारत का सबसे बड़ा राज्य कौन-सा है?","Rajasthan","Madhya Pradesh","Maharashtra","Uttar Pradesh","geography.indian_geography.states_and_union_territories","Rajasthan area me sabse bada hai."),
 ("Which state has the highest population density in India?","भारत में किस राज्य का जनसंख्या घनत्व सबसे अधिक है?","Bihar","West Bengal","Kerala","Uttar Pradesh","geography.human_geography.population_and_settlement","2011 census me Bihar ka density sabse zyada tha."),
 ("Which is the southernmost point of India?","भारत का सबसे दक्षिणी बिंदु कौन-सा है?","Indira Point","Kanyakumari","Rameswaram","Port Blair","geography.indian_geography.regions_and_features","Indira Point Nicobar me southernmost hai.")],
# 17 Climate and soil
[("Which soil is best suited for cotton cultivation?","कपास की खेती के लिए कौन-सी मिट्टी सबसे उपयुक्त है?","Black soil","Red soil","Laterite soil","Alluvial soil","geography.environment.soils_forests_and_land_use","Black soil cotton ke liye best hai."),
 ("Which monsoon brings the first rainfall to Kerala?","केरल में सबसे पहले वर्षा कौन-सा मानसून लाता है?","South-West monsoon","North-East monsoon","Western disturbance","Retreating monsoon","geography.physical_geography.climate_and_atmosphere","SW monsoon June me Kerala pahunchta hai."),
 ("Which place in India receives the highest average rainfall?","भारत में किस स्थान पर औसतन सबसे अधिक वर्षा होती है?","Mawsynram","Cherrapunji","Agumbe","Pasighat","geography.physical_geography.climate_and_atmosphere","Mawsynram Meghalaya me sabse zyada barish hoti hai."),
 ("Which soil is rich in iron and aluminium?","कौन-सी मिट्टी लोहे और एल्युमिनियम से समृद्ध है?","Laterite soil","Black soil","Alluvial soil","Sandy soil","geography.environment.soils_forests_and_land_use","Laterite me iron aur aluminium zyada hote hain."),
 ("The Tropic of Cancer passes through how many Indian states?","कर्क रेखा कितने भारतीय राज्यों से होकर गुजरती है?","8","6","7","9","geography.indian_geography.regions_and_features","Tropic of Cancer 8 states ko touch karti hai.")],
# 18 World geography
[("Which is the largest ocean in the world?","विश्व का सबसे बड़ा महासागर कौन-सा है?","Pacific Ocean","Atlantic Ocean","Indian Ocean","Arctic Ocean","geography.astronomy.earth_and_universe","Pacific sabse bada ocean hai."),
 ("Which continent is known as the 'Dark Continent'?","किस महाद्वीप को 'अंध महाद्वीप' कहा जाता है?","Africa","Asia","Australia","South America","geography.astronomy.earth_and_universe","Africa ko Dark Continent kehte the."),
 ("Which is the largest continent in the world by area?","क्षेत्रफल की दृष्टि से विश्व का सबसे बड़ा महाद्वीप कौन-सा है?","Asia","Africa","North America","Europe","geography.astronomy.earth_and_universe","Asia area me sabse bada continent hai."),
 ("The Sahara Desert is located in which continent?","सहारा मरुस्थल किस महाद्वीप में है?","Africa","Asia","Australia","North America","geography.astronomy.earth_and_universe","Sahara Africa me hai."),
 ("Which imaginary line divides the Earth into the Northern and Southern hemispheres?","कौन-सी काल्पनिक रेखा पृथ्वी को उत्तरी और दक्षिणी गोलार्ध में बाँटती है?","Equator","Prime Meridian","Tropic of Cancer","International Date Line","geography.astronomy.earth_and_universe","Equator earth ko do hemispheres me baantta hai.")],
]

DATA += [
# 19 Economy basics
[("Which organisation publishes the Human Development Index?","मानव विकास सूचकांक कौन-सी संस्था प्रकाशित करती है?","UNDP","World Bank","IMF","WTO","economy.indian_economy.economic_concepts","HDI UNDP publish karta hai."),
 ("GDP stands for which of the following?","GDP का पूर्ण रूप क्या है?","Gross Domestic Product","General Domestic Price","Gross Development Product","Gross Demand and Price","economy.indian_economy.sectors_and_national_income","GDP = Gross Domestic Product."),
 ("Which sector contributes the largest share to India's GDP?","भारत की GDP में सबसे बड़ा हिस्सा किस क्षेत्र का है?","Services sector","Agriculture sector","Manufacturing sector","Mining sector","economy.indian_economy.sectors_and_national_income","Services ka share sabse zyada hai."),
 ("What does inflation mean in an economy?","अर्थव्यवस्था में मुद्रास्फीति का क्या अर्थ है?","A sustained rise in the general price level","A fall in the general price level","A rise in the value of money","A fall in national income","economy.indian_economy.inflation_and_prices","Inflation me prices lagatar badhte hain."),
 ("Which is the apex bank of India?","भारत का शीर्ष बैंक कौन-सा है?","Reserve Bank of India","State Bank of India","Punjab National Bank","NABARD","economy.financial_system.banking_and_credit","RBI India ka central bank hai.")],
# 20 Banking
[("In which year was the Reserve Bank of India established?","भारतीय रिज़र्व बैंक की स्थापना किस वर्ष हुई?","1935","1947","1949","1921","economy.financial_system.banking_and_credit","RBI 1 April 1935 me bana."),
 ("Bank nationalisation first took place in India in which year?","भारत में बैंकों का पहला राष्ट्रीयकरण किस वर्ष हुआ?","1969","1955","1971","1980","economy.financial_system.banking_and_credit","1969 me 14 banks nationalise hue."),
 ("What does NPA stand for in banking?","बैंकिंग में NPA का पूर्ण रूप क्या है?","Non-Performing Asset","National Payment Account","Net Profit Asset","New Public Account","economy.financial_system.banking_and_credit","NPA = Non-Performing Asset."),
 ("Which body regulates the Indian stock market?","भारतीय शेयर बाज़ार को कौन-सी संस्था नियंत्रित करती है?","SEBI","RBI","IRDAI","NABARD","economy.financial_system.money_market_and_monetary_policy","SEBI capital market ka regulator hai."),
 ("What is the full form of IFSC?","IFSC का पूर्ण रूप क्या है?","Indian Financial System Code","International Fund Service Code","Indian Fund Security Code","Interbank Financial Settlement Code","economy.financial_system.banking_and_credit","IFSC = Indian Financial System Code.")],
# 21 Budget and taxes
[("Who presents the Union Budget in Parliament?","संसद में केंद्रीय बजट कौन प्रस्तुत करता है?","Finance Minister","President","Prime Minister","RBI Governor","economy.public_finance.budget_and_fiscal_policy","Union Budget Finance Minister pesh karte hain."),
 ("Which of the following is a direct tax?","निम्नलिखित में से कौन-सा प्रत्यक्ष कर है?","Income tax","GST","Customs duty","Excise duty","economy.public_finance.taxation","Income tax direct tax hai."),
 ("The Finance Commission is constituted under which Article?","वित्त आयोग का गठन किस अनुच्छेद के अंतर्गत होता है?","Article 280","Article 263","Article 324","Article 315","economy.public_finance.budget_and_fiscal_policy","Article 280 Finance Commission ke liye hai."),
 ("The financial year in India runs from which date to which date?","भारत में वित्तीय वर्ष किस तिथि से किस तिथि तक होता है?","1 April to 31 March","1 January to 31 December","1 July to 30 June","1 October to 30 September","economy.public_finance.budget_and_fiscal_policy","Financial year April se March tak hai."),
 ("Which of the following is an indirect tax?","निम्नलिखित में से कौन-सा अप्रत्यक्ष कर है?","GST","Income tax","Corporate tax","Capital gains tax","economy.public_finance.taxation","GST indirect tax hai.")],
# 22 Schemes
[("Which of the following is NOT a rural development scheme?","निम्नलिखित में से कौन-सी ग्रामीण विकास योजना नहीं है?","Pradhan Mantri Fasal Bima Yojana","Pradhan Mantri Awas Yojana (Gramin)","MGNREGA","Pradhan Mantri Gram Sadak Yojana","economy.indian_economy.government_schemes","Fasal Bima crop insurance scheme hai."),
 ("Which scheme is mainly associated with financial inclusion?","कौन-सी योजना मुख्य रूप से वित्तीय समावेशन से जुड़ी है?","Pradhan Mantri Jan Dhan Yojana","Swachh Bharat Mission","Make in India","Digital India","economy.indian_economy.government_schemes","Jan Dhan Yojana bank accounts kholti hai."),
 ("Which of the following is NOT an urban development scheme?","निम्नलिखित में से कौन-सी शहरी विकास योजना नहीं है?","Pradhan Mantri Gram Sadak Yojana","Smart Cities Mission","AMRUT","HRIDAY","economy.indian_economy.government_schemes","PMGSY gramin sadak yojana hai, shahri nahi."),
 ("Which scheme provides free LPG connections to poor households?","कौन-सी योजना गरीब परिवारों को मुफ्त LPG कनेक्शन देती है?","Pradhan Mantri Ujjwala Yojana","PM Kisan Samman Nidhi","PM Fasal Bima Yojana","Saubhagya Yojana","economy.indian_economy.government_schemes","Ujjwala Yojana LPG connection deti hai."),
 ("Which of the following is NOT a skill development scheme?","निम्नलिखित में से कौन-सी कौशल विकास योजना नहीं है?","PM Kisan Samman Nidhi","Skill India Mission","Pradhan Mantri Kaushal Vikas Yojana","Deen Dayal Upadhyaya Grameen Kaushalya Yojana","economy.indian_economy.government_schemes","PM Kisan farmers ko income support deti hai.")],
]

DATA += [
# 23 Physics
[("What is the SI unit of force?","बल का SI मात्रक क्या है?","Newton","Joule","Watt","Pascal","physics.measurement.units_and_instruments","Force ka SI unit newton hai."),
 ("The working of a rocket is based on which law of motion?","रॉकेट की गति किस गति नियम पर आधारित है?","Newton's third law","Newton's first law","Newton's second law","Law of gravitation","physics.mechanics.force_and_motion","Rocket action-reaction par chalta hai."),
 ("What is the approximate speed of light in vacuum?","निर्वात में प्रकाश की लगभग गति कितनी है?","3 x 10^8 m/s","3 x 10^6 m/s","3 x 10^10 m/s","3 x 10^5 m/s","physics.optics.light_and_optics","Light ki speed 3 x 10^8 m/s hai."),
 ("Which device converts electrical energy into mechanical energy?","कौन-सी युक्ति विद्युत ऊर्जा को यांत्रिक ऊर्जा में बदलती है?","Electric motor","Electric generator","Transformer","Battery","physics.electricity.current_electricity","Motor electrical ko mechanical banata hai."),
 ("What is the SI unit of electric power?","विद्युत शक्ति का SI मात्रक क्या है?","Watt","Volt","Ampere","Ohm","physics.electricity.current_electricity","Power ka unit watt hai.")],
# 24 Chemistry
[("What is the chemical formula of common salt?","साधारण नमक का रासायनिक सूत्र क्या है?","NaCl","KCl","CaCO3","NaOH","chemistry.acids_bases.acids_bases_salts","Common salt sodium chloride hai."),
 ("Which gas is absorbed by plants during photosynthesis?","प्रकाश संश्लेषण के दौरान पौधे कौन-सी गैस लेते हैं?","Carbon dioxide","Oxygen","Nitrogen","Hydrogen","bio.botany.plant_transport","Photosynthesis me CO2 use hota hai."),
 ("What is the pH value of pure water?","शुद्ध जल का pH मान क्या है?","7","5","9","0","chemistry.acids_bases.acids_bases_salts","Pure water neutral hai, pH 7."),
 ("Which metal is liquid at room temperature?","कौन-सी धातु कमरे के तापमान पर तरल होती है?","Mercury","Iron","Copper","Zinc","chemistry.metals_and_compounds.metal_properties_and_compounds","Mercury room temperature par liquid hai."),
 ("What is the chemical name of baking soda?","बेकिंग सोडा का रासायनिक नाम क्या है?","Sodium bicarbonate","Sodium carbonate","Calcium carbonate","Sodium hydroxide","chemistry.chemistry_in_everyday_life.food_and_consumer_chemicals","Baking soda = sodium bicarbonate.")],
# 25 Biology
[("Which vitamin is produced by the skin in sunlight?","सूर्य की रोशनी में त्वचा कौन-सा विटामिन बनाती है?","Vitamin D","Vitamin A","Vitamin C","Vitamin B12","bio.biology.biology_basics","Sunlight se vitamin D banta hai."),
 ("Which organ of the human body produces insulin?","मानव शरीर का कौन-सा अंग इंसुलिन बनाता है?","Pancreas","Liver","Kidney","Spleen","bio.biology.biology_basics","Insulin pancreas banata hai."),
 ("What is the largest organ of the human body?","मानव शरीर का सबसे बड़ा अंग कौन-सा है?","Skin","Liver","Brain","Lungs","bio.biology.biology_basics","Skin sabse bada organ hai."),
 ("Which blood group is called the universal donor?","किस रक्त समूह को सार्वभौमिक दाता कहा जाता है?","O negative","AB positive","A positive","B negative","bio.biology.biology_basics","O negative universal donor hai."),
 ("Which part of the plant carries out photosynthesis?","पौधे का कौन-सा भाग प्रकाश संश्लेषण करता है?","Leaf","Root","Stem","Flower","bio.botany.plant_transport","Patti (leaf) me chloroplast hote hain.")],
# 26 Space and technology
[("What was the name of India's first satellite?","भारत के पहले उपग्रह का नाम क्या था?","Aryabhata","Bhaskara","Rohini","INSAT-1A","geography.astronomy.earth_and_universe","Aryabhata 1975 me launch hua."),
 ("Chandrayaan-3 landed near which region of the Moon in 2023?","चंद्रयान-3 ने 2023 में चंद्रमा के किस क्षेत्र के पास लैंडिंग की?","South pole","North pole","Equator","Far side centre","geography.astronomy.earth_and_universe","Chandrayaan-3 south pole ke paas utra."),
 ("Where is the headquarters of ISRO located?","ISRO का मुख्यालय कहाँ स्थित है?","Bengaluru","Hyderabad","Thiruvananthapuram","Ahmedabad","geography.astronomy.earth_and_universe","ISRO HQ Bengaluru me hai."),
 ("Which planet is known as the Red Planet?","कौन-सा ग्रह लाल ग्रह के नाम से जाना जाता है?","Mars","Venus","Jupiter","Mercury","geography.astronomy.earth_and_universe","Mars iron oxide ki wajah se laal dikhta hai."),
 ("India's regional navigation satellite system is known by which name?","भारत की क्षेत्रीय नेविगेशन उपग्रह प्रणाली को किस नाम से जाना जाता है?","NavIC","GAGAN","IRNSS-2","Bhuvan","geography.astronomy.earth_and_universe","IRNSS ko NavIC kehte hain.")],
]

DATA += [
# 27 Books and authors
[("Who wrote the novel 'The Palace of Illusions'?","'द पैलेस ऑफ इल्यूज़न्स' उपन्यास किसने लिखा?","Chitra Banerjee Divakaruni","Arundhati Roy","Kiran Desai","Anita Desai","general_awareness.static_gk.books_authors_and_awards","Palace of Illusions Chitra Banerjee ki rachna hai."),
 ("Who is the author of 'The Serpent and the Rope'?","'द सर्पेंट एंड द रोप' के लेखक कौन हैं?","Raja Rao","R.K. Narayan","Mulk Raj Anand","Vikram Seth","general_awareness.static_gk.books_authors_and_awards","Raja Rao ne ye novel likha."),
 ("Who wrote the autobiography 'Wings of Fire'?","आत्मकथा 'विंग्स ऑफ फायर' किसने लिखी?","A.P.J. Abdul Kalam","Vikram Sarabhai","Homi Bhabha","C.V. Raman","general_awareness.static_gk.books_authors_and_awards","Wings of Fire Kalam ki autobiography hai."),
 ("Who wrote 'Gitanjali'?","'गीतांजलि' किसने लिखी?","Rabindranath Tagore","Bankim Chandra Chatterjee","Sarojini Naidu","Subramania Bharati","general_awareness.static_gk.books_authors_and_awards","Gitanjali Tagore ki rachna hai."),
 ("Who wrote the novel 'Anandmath'?","उपन्यास 'आनंदमठ' किसने लिखा?","Bankim Chandra Chatterjee","Rabindranath Tagore","Premchand","Sharatchandra Chattopadhyay","general_awareness.static_gk.books_authors_and_awards","Anandmath Bankim Chandra ne likha.")],
# 28 Awards
[("Which is the highest civilian award of India?","भारत का सर्वोच्च नागरिक सम्मान कौन-सा है?","Bharat Ratna","Padma Vibhushan","Padma Bhushan","Param Vir Chakra","general_awareness.static_gk.books_authors_and_awards","Bharat Ratna sabse bada civilian award hai."),
 ("The Nobel Prize is awarded in how many categories?","नोबेल पुरस्कार कितने श्रेणियों में दिया जाता है?","6","5","7","4","general_awareness.static_gk.books_authors_and_awards","Nobel 6 categories me milta hai."),
 ("Which is the highest gallantry award of India?","भारत का सर्वोच्च वीरता पुरस्कार कौन-सा है?","Param Vir Chakra","Maha Vir Chakra","Vir Chakra","Ashoka Chakra","general_awareness.static_gk.books_authors_and_awards","Param Vir Chakra highest gallantry award hai."),
 ("The Oscar awards are associated with which field?","ऑस्कर पुरस्कार किस क्षेत्र से संबंधित हैं?","Cinema","Literature","Science","Music","general_awareness.static_gk.books_authors_and_awards","Oscar films ke liye diya jata hai."),
 ("Which award is given for outstanding contribution to Indian literature?","भारतीय साहित्य में उत्कृष्ट योगदान के लिए कौन-सा पुरस्कार दिया जाता है?","Jnanpith Award","Kalidas Samman","Sangeet Natak Akademi Award","Dronacharya Award","general_awareness.static_gk.books_authors_and_awards","Jnanpith sahitya ke liye hai.")],
# 29 Sports
[("How many players from each team are on the field in a hockey match?","हॉकी मैच में प्रत्येक टीम के कितने खिलाड़ी मैदान पर होते हैं?","11","10","12","9","general_awareness.sports.sports_gk","Hockey me 11 players hote hain."),
 ("The Ranji Trophy is associated with which sport?","रणजी ट्रॉफी किस खेल से संबंधित है?","Cricket","Hockey","Football","Tennis","general_awareness.sports.sports_gk","Ranji Trophy cricket ki trophy hai."),
 ("In which sport is the term 'love' used for a score?","किस खेल में स्कोर के लिए 'लव' शब्द का प्रयोग होता है?","Tennis","Badminton","Squash","Table tennis","general_awareness.sports.sports_gk","Tennis me zero ko love kehte hain."),
 ("Which country won the 2011 Cricket World Cup?","2011 क्रिकेट विश्व कप किस देश ने जीता?","India","Sri Lanka","Australia","Pakistan","general_awareness.sports.sports_gk","India ne 2011 final jeeta."),
 ("The Olympic Games are held once in how many years?","ओलंपिक खेल कितने वर्षों में एक बार होते हैं?","4 years","2 years","3 years","5 years","general_awareness.sports.sports_gk","Olympics har 4 saal me hote hain.")],
]

MATCH=[
("Match the dance form with the state where it is traditionally performed: A. Kathakali B. Garba C. Bihu D. Bhangra | 1. Gujarat 2. Assam 3. Kerala 4. Punjab","नृत्य रूपों का उनके पारंपरिक राज्यों से मिलान कीजिए: A. कथकली B. गरबा C. बिहू D. भांगड़ा | 1. गुजरात 2. असम 3. केरल 4. पंजाब","A-3, B-1, C-2, D-4","history.culture.arts_and_culture","Kathakali Kerala, Garba Gujarat, Bihu Assam, Bhangra Punjab."),
("Match the festival with the state where it is mainly celebrated: A. Onam B. Pongal C. Baisakhi D. Hornbill Festival | 1. Kerala 2. Tamil Nadu 3. Punjab 4. Nagaland","उत्सवों का उनके मुख्य रूप से मनाए जाने वाले राज्यों से मिलान कीजिए: A. ओणम B. पोंगल C. बैसाखी D. हॉर्नबिल उत्सव | 1. केरल 2. तमिलनाडु 3. पंजाब 4. नागालैंड","A-1, B-2, C-3, D-4","history.culture.arts_and_culture","Onam Kerala, Pongal Tamil Nadu, Baisakhi Punjab, Hornbill Nagaland."),
("Match the book with its author: A. Gitanjali B. Wings of Fire C. Godan D. Raag Darbari | 1. A.P.J. Abdul Kalam 2. Rabindranath Tagore 3. Shrilal Shukla 4. Premchand","पुस्तकों का उनके लेखकों से मिलान कीजिए: A. गीतांजलि B. विंग्स ऑफ फायर C. गोदान D. राग दरबारी | 1. ए.पी.जे. अब्दुल कलाम 2. रवींद्रनाथ टैगोर 3. श्रीलाल शुक्ल 4. प्रेमचंद","A-2, B-1, C-4, D-3","general_awareness.static_gk.books_authors_and_awards","Gitanjali-Tagore, Wings of Fire-Kalam, Godan-Premchand, Raag Darbari-Shrilal Shukla."),
("Match the organisation with its headquarters: A. United Nations B. World Health Organization C. UNESCO D. International Monetary Fund | 1. Geneva 2. Washington DC 3. New York 4. Paris","संस्थाओं का उनके मुख्यालयों से मिलान कीजिए: A. संयुक्त राष्ट्र B. विश्व स्वास्थ्य संगठन C. यूनेस्को D. अंतर्राष्ट्रीय मुद्रा कोष | 1. जिनेवा 2. वाशिंगटन डीसी 3. न्यूयॉर्क 4. पेरिस","A-3, B-1, C-4, D-2","economy.international_economy.international_organizations","UNO New York, WHO Geneva, UNESCO Paris, IMF Washington DC."),
("Match the invention with its inventor: A. Telephone B. Electric bulb C. Radio D. Aeroplane | 1. Marconi 2. Wright brothers 3. Graham Bell 4. Thomas Edison","आविष्कारों का उनके आविष्कारकों से मिलान कीजिए: A. टेलीफोन B. विद्युत बल्ब C. रेडियो D. हवाई जहाज़ | 1. मार्कोनी 2. राइट बंधु 3. ग्राहम बेल 4. थॉमस एडिसन","A-3, B-4, C-1, D-2","history.science.scientists_and_discoveries","Telephone-Graham Bell, bulb-Edison, radio-Marconi, aeroplane-Wright brothers."),
]

TAGS=set()
os.makedirs(OUT,exist_ok=True)
for s in range(5):
    Q=[]
    for slot in range(29):
        row=DATA[slot][s]
        qe,qh,ans,d1,d2,d3,tag,note=row
        Q.append((qe,qh,ans,[d1,d2,d3],tag,note))
    m=MATCH[s]
    qe,qh,ans,tag,note=m
    import itertools
    def fmt(p): return ", ".join(f"{'ABCD'[i]}-{p[i]}" for i in range(4))
    import random
    pool=[fmt(p) for p in itertools.permutations([1,2,3,4]) if fmt(p)!=ans]
    Q.append((qe,qh,ans,random.Random(30+s).sample(pool,3),tag,note))
    assert len(Q)==30
    seq=[(i+s)%4 for i in range(30)]
    out=[]
    for i,((qe,qh,ans,dist,tag,note),idx) in enumerate(zip(Q,seq),1):
        dist=[x for x in dist if x!=ans]
        assert len(dist)>=3,(s,i,ans,dist)
        opts=[]; it=iter(dist)
        for j in range(4):
            opts.append(ans if j==idx else next(it))
        assert len(set(opts))==4,(s,i,opts)
        TAGS.add(tag)
        e="\n".join([f"Step 1: {note}",f"Step 2: Diye gaye vikalpon me {ans} sahi uttar hai.",f"Atah, sahi vikalp '{ans}' hai."])
        out.append(dict(p_id=f"ssc_gd_gk_s{s+1}_{i:02d}",qe=qe,qh=qh,oe=opts,oh=opts,a=idx,e=e,topic_tag=tag))
    p=f"{OUT}/set{s+1}.json"
    json.dump(out,open(p,'w'),ensure_ascii=False,indent=2); open(p,'a').write('\n')
    print(p,len(out))
print(sorted(TAGS))
