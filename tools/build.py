#!/usr/bin/env python3
"""Patharya village site builder: English, Hindi and Hinglish pages from one source.

Run from the project folder:  python3 tools/build.py
Edit the texts in T below, then run the command again. It rebuilds
index.html, hi/index.html, hinglish/index.html and sitemap.xml."""
import html as htmllib
import datetime
import json
import os
import posixpath

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SITE = 'https://itzprakash910.github.io/patharya.info/'
OWNER = 'Omprakash Ahirwar'
IMG = SITE + 'og-image.png'
SOCIAL = {
    'instagram': 'https://www.instagram.com/heyomii_____08/',
    'facebook': 'https://www.facebook.com/share/1ES3QVY7De/',
    'github': 'https://github.com/Itzprakash910',
    'telegram': 'https://t.me/Crezy_op',
    'portfolio': 'https://itzprakash910.github.io/',
    'presethub': 'https://presethub.site',
}
MAP_LAT = 24.9479789
MAP_LON = 79.9655299
MAP_PLUS_CODE = 'WXX8+56R'
MAP_SRC = f'https://www.google.com/maps?q={MAP_LAT},{MAP_LON}&z=16&output=embed'
MAP_LINK = 'https://www.google.com/maps/dir/?api=1&destination=24.9479789,79.9655299'
MAP_SHORT_LINK = 'https://goo.gl/maps/E9FkGrxUEKcmK7nw6'

LANGS = [
    {'code': 'en', 'file': 'index.html', 'lang': 'en', 'hreflang': 'en', 'locale': 'en_IN', 'url': SITE, 'label': 'English', 'short': 'EN'},
    {'code': 'hi', 'file': 'hi/index.html', 'lang': 'hi', 'hreflang': 'hi', 'locale': 'hi_IN', 'url': SITE + 'hi/', 'label': 'हिंदी', 'short': 'हि'},
    {'code': 'hg', 'file': 'hinglish/index.html', 'lang': 'hi-Latn', 'hreflang': 'hi-Latn', 'locale': 'en_IN', 'url': SITE + 'hinglish/', 'label': 'Hinglish', 'short': 'Hg'},
]
IDX = {'en': 0, 'hi': 1, 'hg': 2}

# Every text on the site: (English, Hindi, Hinglish)
T = {
    'brand': ("Patharya", "पथरया", "Patharya"),
    'title': ("Patharya village guide | Rajnagar, Chhatarpur, Madhya Pradesh", "पथरया गाँव की जानकारी | राजनगर, छतरपुर, मध्य प्रदेश", "Patharya gaon ki jaankari | Rajnagar, Chhatarpur, Madhya Pradesh"),
    'desc': ("Patharya village guide: location, Census 2011 population, nearby villages, Bila Gram Panchayat, transport, bank, post office and health services. Rajnagar tehsil, Chhatarpur district, Madhya Pradesh.", "पथरया गाँव की पूरी जानकारी: स्थान, जनसंख्या (जनगणना 2011), आस-पास के गाँव, बीला ग्राम पंचायत, परिवहन, बैंक, डाकघर और स्वास्थ्य सेवाएँ। राजनगर तहसील, छतरपुर जिला, मध्य प्रदेश।", "Patharya gaon ki poori jaankari: location, jansankhya (Census 2011), aas-paas ke gaon, Bila Gram Panchayat, parivahan, bank, dakghar aur swasthya suvidhayein. Rajnagar tehsil, Chhatarpur jila, Madhya Pradesh."),
    'kw': ("Patharya, Patharia, Pathariya, Patharya village, Patharya Rajnagar, Patharya Chhatarpur, Patharya pin code 471625, Patharya population census 2011, Bila Gram Panchayat, Rajnagar tehsil, Rajnagar Vidhan Sabha, Khajuraho Lok Sabha, Chhatarpur district, Madhya Pradesh village, पथरया, पथरिया", "पथरया, पथरिया, Patharya, Patharia, Pathariya, पथरया गाँव, पथरया राजनगर, पथरया छतरपुर, पथरया पिन कोड 471625, बीला ग्राम पंचायत, राजनगर तहसील, छतरपुर जिला", "Patharya, Patharia, Pathariya, Patharya gaon, Patharya Rajnagar, Patharya Chhatarpur, Patharya pin code 471625, Bila Gram Panchayat, Rajnagar tehsil, Chhatarpur jila, Madhya Pradesh gaon, पथरया, पथरिया"),
    'og_desc': ("Location, population, nearby villages, services and Panchayat details of Patharya village in Rajnagar tehsil, Chhatarpur district.", "पथरया गाँव की स्थान, जनसंख्या, आस-पास के गाँव, सुविधाएँ और पंचायत की जानकारी, राजनगर तहसील, छतरपुर जिला।", "Patharya gaon ki location, jansankhya, aas-paas ke gaon, suvidhayein aur Panchayat ki jaankari, Rajnagar tehsil, Chhatarpur jila."),
    'og_alt': ("Patharya village name in English and Hindi (पथरया), with Rajnagar tehsil and Chhatarpur district on a dark green background.", "पथरया गाँव का नाम अंग्रेज़ी और हिंदी (पथरया) में, गहरे हरे पृष्ठभूमि पर राजनगर तहसील और छतरपुर जिले के साथ।", "Patharya gaon ka naam English aur Hindi (पथरया) mein, gehre hare background par Rajnagar tehsil aur Chhatarpur jile ke saath."),
    'site': ("Patharya Village Guide", "पथरया गाँव गाइड", "Patharya Gaon Guide"),
    'hero_sub': ("पथरया", "Patharya", "पथरया"),
    'lede': ("Patharya is a small village in Bila Gram Panchayat, Rajnagar tehsil, Chhatarpur district. This page covers where it is, who lives here, which villages are nearby, and where to find everyday services.", "पथरया मध्य प्रदेश के छतरपुर जिले की राजनगर तहसील में बीला ग्राम पंचायत का एक छोटा गाँव है। इस पेज पर गाँव कहाँ है, यहाँ कितने लोग रहते हैं, आस-पास कौन से गाँव हैं और रोज़ की सुविधाएँ कहाँ मिलती हैं, यह सब एक जगह दिया गया है।", "Patharya Madhya Pradesh ke Chhatarpur jile ki Rajnagar tehsil mein Bila Gram Panchayat ka ek chhota gaon hai. Is page par gaon kahan hai, kitne log rehte hain, aas-paas kaun se gaon hain aur roz ki suvidhayein kahan milti hain, ye sab ek jagah diya gaya hai."),
    'skip': ("Skip to content", "सीधे सामग्री पर जाएँ", "Seedha content par jaayein"),
    'menu': ("Menu", "मेनू", "Menu"),
    'nav_label': ("Page sections", "पेज के भाग", "Page ke hisse"),
    'n_about': ("About", "परिचय", "Parichay"),
    'n_population': ("Population", "जनसंख्या", "Jansankhya"),
    'n_land': ("Land use", "भूमि उपयोग", "Zameen ka upyog"),
    'n_nearby': ("Nearby villages", "आस-पास के गाँव", "Aas-paas ke gaon"),
    'n_places': ("Nearby places", "आस-पास की जगहें", "Aas-paas ki jagahein"),
    'n_services': ("Services", "सुविधाएँ", "Suvidhayein"),
    'n_reach': ("How to reach", "कैसे पहुँचें", "Kaise pahunchein"),
    'n_panchayat': ("Panchayat", "पंचायत", "Panchayat"),
    'n_faq': ("FAQ", "प्रश्न-उत्तर", "FAQ"),
    'tool_lang': ("Language", "भाषा", "Bhasha"),
    'tool_theme': ("Theme", "थीम", "Theme"),
    'tool_color': ("Colour", "रंग", "Rang"),
    'theme_auto': ("Auto (device)", "अपने-आप (डिवाइस के अनुसार)", "Auto (device ke hisaab se)"),
    'theme_light': ("Light", "हल्का", "Light"),
    'theme_dark': ("Dark", "गहरा", "Dark"),
    'pal_neem': ("Neem green", "नीम हरा", "Neem hara"),
    'pal_sarson': ("Mustard", "सरसों", "Sarson"),
    'pal_nadi': ("River blue", "नदी नीला", "Nadi neela"),
    'f_tehsil': ("Tehsil", "तहसील", "Tehsil"),
    'f_district': ("District", "जिला", "Jila"),
    'f_state': ("State", "राज्य", "Rajya"),
    'f_gp': ("Gram Panchayat", "ग्राम पंचायत", "Gram Panchayat"),
    'f_pin': ("Pincode", "पिन कोड", "Pin code"),
    'f_lgd': ("LGD village code", "LGD गाँव कोड", "LGD gaon code"),
    'v_rajnagar': ("Rajnagar", "राजनगर", "Rajnagar"),
    'v_chhatarpur': ("Chhatarpur", "छतरपुर", "Chhatarpur"),
    'v_mp': ("Madhya Pradesh", "मध्य प्रदेश", "Madhya Pradesh"),
    'v_bila': ("Bila", "बीला", "Bila"),
    'h_about': ("About Patharya village", "पथरया गाँव के बारे में", "Patharya gaon ke bare mein"),
    'about1': ("Patharya is governed through Bila Gram Panchayat, which is led by an elected Sarpanch. The village covers about 1,558 hectares, or 15.58 square kilometres.", "पथरया बीला ग्राम पंचायत के अंतर्गत आता है, जिसका नेतृत्व निर्वाचित सरपंच करते हैं। गाँव का क्षेत्रफल लगभग 1,558 हेक्टेयर, यानी 15.58 वर्ग किलोमीटर है।", "Patharya Bila Gram Panchayat ke andar aata hai, jiska netritva elected Sarpanch karte hain. Gaon ka kshetrafal lagbhag 1,558 hectare, yani 15.58 square km hai."),
    'about2': ("For elections, Patharya falls under the Rajnagar Vidhan Sabha (state assembly) constituency and the Khajuraho Lok Sabha (Parliament) constituency. The village has its own polling station.", "चुनाव के लिए पथरया राजनगर विधानसभा और खजुराहो लोकसभा क्षेत्र में आता है। गाँव का अपना मतदान केंद्र भी है।", "Chunav ke liye Patharya Rajnagar Vidhan Sabha aur Khajuraho Lok Sabha kshetra mein aata hai. Gaon ka apna matdaan kendra bhi hai."),
    'about3': ("Rajnagar is the nearest town, about 15 km away. Chhatarpur, the district headquarters, is about 35 km away.", "सबसे नज़दीकी शहर राजनगर है, लगभग 15 किमी दूर। जिला मुख्यालय छतरपुर लगभग 35 किमी दूर है।", "Sabse nazdeeki shahar Rajnagar hai, lagbhag 15 km door. Jila mukhyalaya Chhatarpur lagbhag 35 km door hai."),
    'h_population': ("Patharya population (Census 2011)", "पथरया की जनसंख्या (जनगणना 2011)", "Patharya ki jansankhya (Census 2011)"),
    'pop_intro': ("Census 2011 counted 543 people in 104 households. There are 919 women for every 1,000 men.", "जनगणना 2011 में 104 परिवारों में 543 लोग दर्ज हुए। हर 1,000 पुरुषों पर 919 महिलाएँ हैं।", "Census 2011 mein 104 parivaron mein 543 log darj hue. Har 1,000 purushon par 919 mahilayein hain."),
    'pop_cap': ("Population by category, Census 2011", "श्रेणी के अनुसार जनसंख्या, जनगणना 2011", "Shreni ke anusaar jansankhya, Census 2011"),
    'th_cat': ("Category", "श्रेणी", "Shreni"),
    'th_total': ("Total", "कुल", "Kul"),
    'th_male': ("Male", "पुरुष", "Purush"),
    'th_female': ("Female", "महिला", "Mahila"),
    'r_pop': ("Population", "जनसंख्या", "Jansankhya"),
    'r_child': ("Children (0–6 years)", "बच्चे (0–6 वर्ष)", "Bachche (0–6 saal)"),
    'r_sc': ("Scheduled Castes (SC)", "अनुसूचित जाति (SC)", "Anusuchit Jaati (SC)"),
    'r_st': ("Scheduled Tribes (ST)", "अनुसूचित जनजाति (ST)", "Anusuchit Janjaati (ST)"),
    'r_lit': ("Literate", "साक्षर", "Saakshar"),
    'r_ilit': ("Illiterate", "निरक्षर", "Niraksar"),
    'h_sex': ("Male and female share", "पुरुष और महिला अनुपात", "Purush aur mahila anupaat"),
    'bar_m': ("Male", "पुरुष", "Purush"),
    'bar_f': ("Female", "महिला", "Mahila"),
    'h_lit': ("Literacy", "साक्षरता", "Saakshartaa"),
    'lit_note': ("Literacy is counted for people aged 7 and above, which is the Census method. That is why these figures are higher than a simple literate-to-total ratio.", "साक्षरता दर 7 वर्ष और उससे अधिक आयु के लोगों पर गिनी जाती है, जो जनगणना की पद्धति है। इसी वजह से ये आँकड़े सामान्य साक्षर-कुल अनुपात से ऊँचे दिखते हैं।", "Saakshartaa dar 7 saal aur usse upar ke logon par ginee jaati hai, jo Census ka tareeka hai. Isliye ye aankde saadharan saakshar-kul anupaat se unche dikhte hain."),
    'lit_all': ("Overall", "कुल", "Kul"),
    'h_land': ("Land use in Patharya village", "पथरया गाँव में भूमि उपयोग", "Patharya gaon mein zameen ka upyog"),
    'land_intro': ("Net sown area is the largest share of the village land. Non-farm use, uncultivated waste land and forest make up most of the rest.", "शुद्ध बोया गया क्षेत्र गाँव की ज़मीन का सबसे बड़ा हिस्सा है। बाकी हिस्से में गैर-कृषि उपयोग, बंजर ज़मीन और जंगल शामिल हैं।", "Shuddh boya gaya kshetra gaon ki zameen ka sabse bada hissa hai. Baaki mein gair-krishi upyog, banjar zameen aur jungle hain."),
    'l_sown': ("Net area sown", "शुद्ध बोया क्षेत्र", "Shuddh boya kshetra"),
    'l_nonag': ("Non-agricultural", "गैर-कृषि उपयोग", "Gair-krishi upyog"),
    'l_waste': ("Culturable waste", "कृषि योग्य बंजर", "Krishi yogya banjar"),
    'l_forest': ("Forest", "वन", "Van"),
    'l_pasture': ("Pastures and grazing", "चरागाह", "Charagah"),
    'l_fallow': ("Other fallow", "अन्य परती", "Anya parti"),
    'l_cfallow': ("Current fallow", "चालू परती", "Chaalu parti"),
    'l_trees': ("Tree crops", "वृक्ष फसलें", "Vriksh faslein"),
    'unit_ha': ("ha", "हे.", "ha"),
    'h_nearby': ("Villages near Patharya", "पथरया के पास के गाँव", "Patharya ke paas ke gaon"),
    'near_intro': ("Ten villages lie within about 6 km of Patharya. Distances are straight-line estimates.", "पथरया से लगभग 6 किमी के भीतर दस गाँव हैं। दूरी सीधी रेखा में अनुमानित है।", "Patharya se lagbhag 6 km ke andar das gaon hain. Doori seedhi rekha mein anumaanit hai."),
    'near_cap': ("Nearby villages. The bar length shows distance, with a full bar at 6 km.", "पास के गाँव। बार की लंबाई दूरी दिखाती है, पूरा बार 6 किमी का है।", "Paas ke gaon. Bar ki lambai doori dikhati hai, poora bar 6 km ka hai."),
    'th_village': ("Village", "गाँव", "Gaon"),
    'th_dir': ("Direction", "दिशा", "Disha"),
    'th_dist': ("Distance", "दूरी", "Doori"),
    'th_scale': ("Scale", "पैमाना", "Paimaana"),
    'km_u': ("km", "किमी", "km"),
    'd_nw': ("North-west", "उत्तर-पश्चिम", "Uttar-paschim"),
    'd_n': ("North", "उत्तर", "Uttar"),
    'd_sw': ("South-west", "दक्षिण-पश्चिम", "Dakshin-paschim"),
    'd_w': ("West", "पश्चिम", "Paschim"),
    'd_e': ("East", "पूर्व", "Poorav"),
    'd_s': ("South", "दक्षिण", "Dakshin"),
    'd_ne': ("North-east", "उत्तर-पूर्व", "Uttar-poorav"),
    'h_places': ("Towns and transport near Patharya", "पथरया के पास शहर और परिवहन", "Patharya ke paas shahar aur parivahan"),
    'places_intro': ("Rajnagar is the nearest town and Chhatarpur is the district headquarters. Khajuraho is well known for its temples and has the nearest airport, and Rajnagar K is the nearest railway station.", "राजनगर सबसे नज़दीकी शहर है और छतरपुर जिला मुख्यालय है। खजुराहो अपने मंदिरों के लिए प्रसिद्ध है और यहाँ सबसे नज़दीकी हवाई अड्डा है। सबसे नज़दीकी रेलवे स्टेशन Rajnagar K (RJAK) है।", "Rajnagar sabse nazdeeki shahar hai aur Chhatarpur jila mukhyalaya. Khajuraho apne mandiron ke liye mashhoor hai aur yahan sabse nazdeeki airport hai. Sabse nazdeeki railway station Rajnagar K (RJAK) hai."),
    'place_cap': ("Larger towns and transport hubs around the village", "गाँव के आस-पास के बड़े शहर और परिवहन केंद्र", "Gaon ke aas-paas ke bade shahar aur parivahan kendra"),
    'th_place': ("Place", "स्थान", "Sthaan"),
    'th_what': ("What it is", "यह क्या है", "Yeh kya hai"),
    'th_pdist': ("Distance from Patharya", "पथरया से दूरी", "Patharya se doori"),
    'p_raj_what': ("Nearest town and tehsil headquarters", "सबसे नज़दीकी शहर और तहसील मुख्यालय", "Sabse nazdeeki shahar aur tehsil mukhyalaya"),
    'p_raj_d': ("About 15 km by road, 30–60 minutes", "सड़क से लगभग 15 किमी, 30–60 मिनट", "Sadak se lagbhag 15 km, 30–60 minute"),
    'p_chh_what': ("District headquarters", "जिला मुख्यालय", "Jila mukhyalaya"),
    'p_chh_d': ("About 35 km by road, 1 to 1.25 hours", "सड़क से लगभग 35 किमी, 1 से 1.25 घंटे", "Sadak se lagbhag 35 km, 1 se 1.25 ghante"),
    'pl_khj': ("Khajuraho", "खजुराहो", "Khajuraho"),
    'p_kju_what': ("Known for UNESCO World Heritage temples, and home to the nearest airport", "UNESCO विश्व धरोहर मंदिरों के लिए प्रसिद्ध, और सबसे नज़दीकी हवाई अड्डा यहीं है", "UNESCO vishwa dharohar mandiron ke liye mashhoor, aur sabse nazdeeki airport yahin hai"),
    'p_kju_d': ("Airport about 15.2 km away by air", "हवाई अड्डा हवाई दूरी से लगभग 15.2 किमी", "Airport hawai doori se lagbhag 15.2 km"),
    'pl_rail': ("Rajnagar K (RJAK)", "Rajnagar K (RJAK)", "Rajnagar K (RJAK)"),
    'p_rail_what': ("Nearest railway station", "सबसे नज़दीकी रेलवे स्टेशन", "Sabse nazdeeki railway station"),
    'p_rail_d': ("More than 10 km", "10 किमी से अधिक", "10 km se zyada"),
    'h_services': ("Services and facilities in Patharya", "पथरया की सुविधाएँ", "Patharya ki suvidhayein"),
    'svc_intro': ("Patharya has an Anganwadi centre and an ASHA worker inside the village. Banks, ATMs, the post office and health centres are generally 5 to 10 km away, while buses and trains are more than 10 km away.", "पथरया में गाँव के भीतर आंगनवाड़ी केंद्र और एक आशा कार्यकर्ता हैं। बैंक, ATM, डाकघर और स्वास्थ्य केंद्र आम तौर पर 5 से 10 किमी दूर हैं, जबकि बस और ट्रेन 10 किमी से ज़्यादा दूर हैं।", "Patharya mein gaon ke andar Anganwadi kendra aur ek ASHA karyakarta hain. Bank, ATM, dakghar aur swasthya kendra aam taur par 5 se 10 km door hain, jabki bus aur train 10 km se zyada door hain."),
    'svc_cap': ("What is inside the village and what is nearby", "गाँव में क्या है और पास में क्या है", "Gaon mein kya hai aur paas mein kya hai"),
    'th_service': ("Service", "सुविधा", "Suvidha"),
    'th_inv': ("In the village", "गाँव में", "Gaon mein"),
    'th_near': ("Nearest option", "सबसे नज़दीकी विकल्प", "Sabse nazdeeki vikalp"),
    'yes': ("Yes", "हाँ", "Haan"),
    'no': ("No", "नहीं", "Nahi"),
    'svc_auto': ("Shared auto-rickshaw", "शेयरिंग ऑटो-रिक्शा", "Sharing auto-rickshaw"),
    'svc_auto_n': ("Main public transport", "मुख्य सार्वजनिक परिवहन", "Mukhya sarvajanik parivahan"),
    'svc_bus': ("Bus service", "बस सेवा", "Bus seva"),
    'n_10': ("Over 10 km away", "10 किमी से अधिक दूर", "10 km se zyada door"),
    'svc_rail': ("Railway station", "रेलवे स्टेशन", "Railway station"),
    'svc_rail_n': ("Rajnagar K (RJAK), over 10 km away", "Rajnagar K (RJAK), 10 किमी से अधिक दूर", "Rajnagar K (RJAK), 10 km se zyada door"),
    'svc_road': ("All-weather road", "पक्की सड़क (हर मौसम)", "Pakki sadak (har mausam)"),
    'svc_road_n': ("District road within 5–10 km", "ज़िला सड़क 5–10 किमी के भीतर", "District sadak 5–10 km ke andar"),
    'svc_bank': ("Bank", "बैंक", "Bank"),
    'svc_atm': ("ATM", "ATM", "ATM"),
    'svc_post': ("Post office", "डाकघर", "Dakghar"),
    'n_5_10': ("Within 5–10 km", "5–10 किमी के भीतर", "5–10 km ke andar"),
    'svc_aw': ("Anganwadi centre (ICDS)", "आंगनवाड़ी केंद्र (ICDS)", "Anganwadi kendra (ICDS)"),
    'n_in': ("Inside the village", "गाँव के भीतर", "Gaon ke andar"),
    'svc_asha': ("ASHA worker", "आशा कार्यकर्ता", "ASHA karyakarta"),
    'svc_hsc': ("Health sub-centre", "उप-स्वास्थ्य केंद्र", "Upa-swasthya kendra"),
    'svc_phc': ("Primary Health Centre", "प्राथमिक स्वास्थ्य केंद्र", "Prathmik swasthya kendra"),
    'svc_chc': ("Community Health Centre", "सामुदायिक स्वास्थ्य केंद्र", "Samudayik swasthya kendra"),
    'h_reach': ("How to reach Patharya village", "पथरया गाँव कैसे पहुँचें", "Patharya gaon kaise pahunchein"),
    'reach1': ("Patharya is not on an all-weather road, so check road conditions before you travel, especially in the monsoon. Shared auto-rickshaws are the most common way to get around.", "पथरया पक्की सड़क (हर मौसम) पर नहीं है, इसलिए यात्रा से पहले सड़क की स्थिति देख लें, खासकर बारिश के मौसम में। गाँव के आस-पास सबसे आम साधन शेयरिंग ऑटो-रिक्शा है।", "Patharya pakki sadak (har mausam) par nahi hai, isliye yatra se pehle sadak ki sthiti check karein, khaaskar barish ke mausam mein. Aas-paas ghoomne ka sabse aam saadhan sharing auto-rickshaw hai."),
    'reach_cap': ("Travel from the main towns", "मुख्य शहरों से यात्रा", "Mukhya shaharon se yatra"),
    'th_from': ("From", "से", "Se"),
    'th_km': ("Distance", "दूरी", "Doori"),
    'th_time': ("Approx. travel time", "अनुमानित यात्रा समय", "Anumaanit yatra samay"),
    'km_15': ("15 km", "15 किमी", "15 km"),
    'km_35': ("35 km", "35 किमी", "35 km"),
    'tm_raj': ("30–60 minutes", "30–60 मिनट", "30–60 minute"),
    'tm_chh': ("1 to 1.25 hours", "1 से 1.25 घंटे", "1 se 1.25 ghante"),
    'reach2': ("Travel time depends on road condition and the type of transport you use.", "यात्रा का समय सड़क की स्थिति और साधन पर निर्भर करता है।", "Yatra ka samay sadak ki sthiti aur saadhan par nirbhar karta hai."),
    'map_title': ("Map of Patharya village", "पथरया गाँव का नक्शा", "Patharya gaon ka naqsha"),
    'open_map': ("Open in Google Maps", "Google Maps में खोलें", "Google Maps mein kholein"),
    'h_panch': ("Patharya Gram Panchayat: Sarpanch and Sachiv", "पथरया ग्राम पंचायत: सरपंच और सचिव", "Patharya Gram Panchayat: Sarpanch aur Sachiv"),
    'panch1': ("Patharya is part of Bila Gram Panchayat. The Sarpanch is elected for a five-year term. The Panchayat Secretary (Sachiv) looks after the office records and paperwork.", "पथरया बीला ग्राम पंचायत का हिस्सा है। सरपंच का चुनाव पाँच साल के कार्यकाल के लिए होता है। पंचायत सचिव कार्यालय के रिकॉर्ड और कागज़ी काम देखते हैं।", "Patharya Bila Gram Panchayat ka hissa hai. Sarpanch ka chunav paanch saal ke kaarykaal ke liye hota hai. Panchayat Sachiv office ke record aur kaagazi kaam dekhte hain."),
    'pcap': ("Sarpanch and Sachiv by term, newest first", "कार्यकाल के अनुसार सरपंच और सचिव, नवीनतम पहले", "Kaarykaal ke anusaar Sarpanch aur Sachiv, naye pehle"),
    'th_term': ("Term", "कार्यकाल", "Kaarykaal"),
    'th_sarp': ("Sarpanch", "सरपंच", "Sarpanch"),
    'th_sachiv': ("Sachiv", "सचिव", "Sachiv"),
    'pending': ("Pending", "बाकी", "Baaki"),
    'panch2': ("Names are added once they are confirmed from the Gram Panchayat office. Personal mobile numbers are not listed on this site. To reach the Sarpanch or Sachiv, please contact the Gram Panchayat office. For older records, a Right to Information (RTI) request can be filed.", "नाम ग्राम पंचायत कार्यालय से पुष्टि होने पर जोड़े जाते हैं। इस साइट पर किसी व्यक्ति का निजी मोबाइल नंबर नहीं दिया गया है। सरपंच या सचिव से संपर्क के लिए ग्राम पंचायत कार्यालय से बात करें। पुराने रिकॉर्ड के लिए सूचना का अधिकार (RTI) आवेदन दिया जा सकता है।", "Naam Gram Panchayat office se pushti hone par jode jaate hain. Is site par kisi vyakti ka personal mobile number nahi diya gaya hai. Sarpanch ya Sachiv se sampark ke liye Gram Panchayat office se baat karein. Purane record ke liye RTI (Soochna ka Adhikar) application di ja sakti hai."),
    'office_name': ("Bila Gram Panchayat office", "बीला ग्राम पंचायत कार्यालय", "Bila Gram Panchayat karyalay"),
    'office_empty': ("Office phone number will be added after confirmation.", "कार्यालय का फ़ोन नंबर पुष्टि के बाद जोड़ा जाएगा।", "Karyalay ka phone number pushti ke baad joda jayega."),
    'h_terms': ("Other spellings and search terms for Patharya", "पथरया के अन्य नाम और खोज शब्द", "Patharya ke anya naam aur search shabd"),
    'terms_p': ("Patharya is also written as Patharia or Pathariya, and in Hindi as पथरया or पथरिया. This page describes the Patharya in Rajnagar tehsil, Chhatarpur district, Madhya Pradesh, PIN 471625, under Bila Gram Panchayat. Several other villages in Madhya Pradesh have similar names, so check the district before relying on any detail.", "पथरया को Patharia या Pathariya भी लिखा जाता है, और हिंदी में पथरया या पथरिया। यह पेज राजनगर तहसील, छतरपुर जिला, मध्य प्रदेश, PIN 471625 और बीला ग्राम पंचायत वाले पथरया के बारे में है। मध्य प्रदेश में कुछ और गाँवों के नाम मिलते-जुलते हैं, इसलिए कोई भी जानकारी लेने से पहले जिला ज़रूर जाँच लें।", "Patharya ko Patharia ya Pathariya bhi likha jata hai, aur Hindi mein पथरया ya पथरिया. Ye page Rajnagar tehsil, Chhatarpur jila, Madhya Pradesh, PIN 471625 aur Bila Gram Panchayat wale Patharya ke baare mein hai. Madhya Pradesh mein kuch aur gaon ke naam milte-julte hain, isliye koi bhi jaankari lene se pehle jila zaroor check karein."),
    'ts1_h': ("Patharya population and census", "पथरया की जनसंख्या और जनगणना", "Patharya ki jansankhya aur Census"),
    'ts1_p': ("According to Census 2011, Patharya has 543 residents in 104 households, including 283 men and 260 women.", "जनगणना 2011 के अनुसार पथरया में 104 परिवारों के 543 निवासी हैं, जिनमें 283 पुरुष और 260 महिलाएँ हैं।", "Census 2011 ke anusaar Patharya mein 104 parivaron ke 543 nivasi hain, jinmein 283 purush aur 260 mahilayein hain."),
    'ts2_h': ("Patharya map, distance and travel", "पथरया का नक्शा, दूरी और यात्रा", "Patharya ka naqsha, doori aur yatra"),
    'ts2_p': ("Rajnagar, the nearest town, is about 15 km from Patharya by road. Chhatarpur, the district headquarters, is about 35 km away, and the journey takes about 1 to 1.25 hours.", "सबसे नज़दीकी शहर राजनगर, सड़क से लगभग 15 किमी दूर है। जिला मुख्यालय छतरपुर लगभग 35 किमी दूर है और वहाँ पहुँचने में लगभग 1 से 1.25 घंटे लगते हैं।", "Sabse nazdeeki shahar Rajnagar sadak se lagbhag 15 km door hai. Jila mukhyalaya Chhatarpur lagbhag 35 km door hai aur wahan pahunchne mein lagbhag 1 se 1.25 ghante lagte hain."),
    'ts3_h': ("Patharya pin code, post office and bank", "पथरया पिन कोड, डाकघर और बैंक", "Patharya pin code, dakghar aur bank"),
    'ts3_p': ("The pin code for Patharya is 471625. The village has no bank, ATM or post office. The nearest of each is within 5 to 10 km.", "पथरया का पिन कोड 471625 है। गाँव में बैंक, ATM या डाकघर नहीं हैं। हर एक की सबसे नज़दीकी सुविधा 5 से 10 किमी के भीतर है।", "Patharya ka pin code 471625 hai. Gaon mein bank, ATM ya dakghar nahi hain. Har ek ki sabse nazdeeki suvidha 5 se 10 km ke andar hai."),
    'ts4_h': ("Patharya near Khajuraho and Rajnagar", "पथरया के पास खजुराहो और राजनगर", "Patharya ke paas Khajuraho aur Rajnagar"),
    'ts4_p': ("Khajuraho, known for its UNESCO World Heritage temples, has the nearest airport, about 15.2 km away by air. Rajnagar tehsil is the local administrative area for Patharya.", "UNESCO विश्व धरोहर मंदिरों के लिए प्रसिद्ध खजुराहो में सबसे नज़दीकी हवाई अड्डा है, जो हवाई दूरी से लगभग 15.2 किमी है। राजनगर तहसील पथरया का स्थानीय प्रशासनिक क्षेत्र है।", "UNESCO vishwa dharohar mandiron ke liye mashhoor Khajuraho mein sabse nazdeeki airport hai, jo hawai doori se lagbhag 15.2 km hai. Rajnagar tehsil Patharya ka sthaniya prashasnik kshetra hai."),
    'ts5_h': ("Rajnagar Vidhan Sabha and Khajuraho Lok Sabha", "राजनगर विधानसभा और खजुराहो लोकसभा", "Rajnagar Vidhan Sabha aur Khajuraho Lok Sabha"),
    'ts5_p': ("For state assembly elections, Patharya falls under the Rajnagar Vidhan Sabha constituency. For Parliament, it falls under the Khajuraho Lok Sabha constituency.", "राज्य विधानसभा चुनाव के लिए पथरया राजनगर विधानसभा क्षेत्र में आता है। लोकसभा के लिए यह खजुराहो लोकसभा क्षेत्र में आता है।", "Rajya vidhan sabha chunav ke liye Patharya Rajnagar Vidhan Sabha kshetra mein aata hai. Lok Sabha ke liye ye Khajuraho Lok Sabha kshetra mein aata hai."),
    'ts6_h': ("Bila Gram Panchayat, Sarpanch and Sachiv", "बीला ग्राम पंचायत, सरपंच और सचिव", "Bila Gram Panchayat, Sarpanch aur Sachiv"),
    'ts6_p': ("Patharya is part of Bila Gram Panchayat. For office-bearers, NREGA work reports, grant lists and other Panchayat records, contact the Gram Panchayat office.", "पथरया बीला ग्राम पंचायत का हिस्सा है। पदाधिकारियों, NREGA कार्य रिपोर्ट, अनुदान सूची या अन्य पंचायत रिकॉर्ड के लिए ग्राम पंचायत कार्यालय से संपर्क करें।", "Patharya Bila Gram Panchayat ka hissa hai. Padadhikariyon, NREGA kaam ki report, grant list ya dusre Panchayat record ke liye Gram Panchayat office se sampark karein."),
    'ts7_h': ("Patharya village in Hindi", "पथरया गाँव की जानकारी", "Patharya gaon ki jaankari"),
    'ts7_p': ("पथरया गाँव मध्य प्रदेश के छतरपुर जिले की राजनगर तहसील में स्थित है। इसका पिन कोड 471625 है और यह बीला ग्राम पंचायत में आता है। 2011 की जनगणना के अनुसार यहाँ 543 लोग रहते हैं।", "पथरया गाँव मध्य प्रदेश के छतरपुर जिले की राजनगर तहसील में स्थित है। इसका पिन कोड 471625 है और यह बीला ग्राम पंचायत में आता है। 2011 की जनगणना के अनुसार यहाँ 543 लोग रहते हैं।", "पथरया गाँव मध्य प्रदेश के छतरपुर जिले की राजनगर तहसील में स्थित है। इसका पिन कोड 471625 है और यह बीला ग्राम पंचायत में आता है। 2011 की जनगणना के अनुसार यहाँ 543 लोग रहते हैं।"),
    'h_faq': ("Patharya village: frequently asked questions", "पथरया गाँव: अक्सर पूछे जाने वाले सवाल", "Patharya gaon: aksar poochhe jaane wale sawal"),
    'faq1_q': ("Where is Patharya?", "पथरया कहाँ है?", "Patharya kahan hai?"),
    'faq1_a': ("Patharya is in Rajnagar tehsil of Chhatarpur district, Madhya Pradesh, India.", "पथरया भारत के मध्य प्रदेश में छतरपुर जिले की राजनगर तहसील में है।", "Patharya Bharat ke Madhya Pradesh mein Chhatarpur jile ki Rajnagar tehsil mein hai."),
    'faq2_q': ("What is the pincode of Patharya?", "पथरया का पिन कोड क्या है?", "Patharya ka pin code kya hai?"),
    'faq2_a': ("The pincode is 471625.", "पिन कोड 471625 है।", "Pin code 471625 hai."),
    'faq3_q': ("Which Gram Panchayat does Patharya belong to?", "पथरया किस ग्राम पंचायत में आता है?", "Patharya kis Gram Panchayat mein aata hai?"),
    'faq3_a': ("It belongs to Bila Gram Panchayat.", "यह बीला ग्राम पंचायत में आता है।", "Ye Bila Gram Panchayat mein aata hai."),
    'faq4_q': ("How many people live in Patharya?", "पथरया में कितने लोग रहते हैं?", "Patharya mein kitne log rehte hain?"),
    'faq4_a': ("Census 2011 recorded 543 people in 104 households, with 283 men and 260 women.", "जनगणना 2011 में 104 परिवारों में 543 लोग दर्ज हुए, जिनमें 283 पुरुष और 260 महिलाएँ हैं।", "Census 2011 mein 104 parivaron mein 543 log darj hue, jinmein 283 purush aur 260 mahilayein hain."),
    'faq5_q': ("Is there a bank or post office in the village?", "क्या गाँव में बैंक या डाकघर है?", "Kya gaon mein bank ya dakghar hai?"),
    'faq5_a': ("No. The nearest bank, ATM and post office are within 5 to 10 km.", "नहीं। सबसे नज़दीकी बैंक, ATM और डाकघर 5 से 10 किमी के भीतर हैं।", "Nahi. Sabse nazdeeki bank, ATM aur dakghar 5 se 10 km ke andar hain."),
    'faq6_q': ("Is there an Anganwadi centre?", "क्या यहाँ आंगनवाड़ी केंद्र है?", "Kya yahan Anganwadi kendra hai?"),
    'faq6_a': ("Yes, there is an Anganwadi centre under the ICDS scheme, and an ASHA worker is also present.", "हाँ, ICDS योजना के तहत आंगनवाड़ी केंद्र है और एक आशा कार्यकर्ता भी हैं।", "Haan, ICDS yojana ke tahat Anganwadi kendra hai aur ek ASHA karyakarta bhi hain."),
    'faq7_q': ("Which constituencies does the village fall under?", "गाँव किन चुनाव क्षेत्रों में आता है?", "Gaon kin chunav kshetron mein aata hai?"),
    'faq7_a': ("Rajnagar Vidhan Sabha for the state assembly and Khajuraho Lok Sabha for Parliament.", "राज्य विधानसभा के लिए राजनगर और संसद के लिए खजुराहो लोकसभा क्षेत्र।", "Rajya vidhan sabha ke liye Rajnagar aur sansad ke liye Khajuraho Lok Sabha kshetra."),
    'faq8_q': ("How recent is this information?", "यह जानकारी कितनी नई है?", "Ye jaankari kitni nayi hai?"),
    'faq8_a': ("Most population and land figures come from Census 2011. Distances and services may have changed, so please confirm with the local office.", "ज़्यादातर जनसंख्या और भूमि के आँकड़े जनगणना 2011 के हैं। दूरी और सुविधाएँ बदल सकती हैं, इसलिए स्थानीय कार्यालय से पुष्टि कर लें।", "Zyadatar jansankhya aur zameen ke aankde Census 2011 ke hain. Doori aur suvidhayein badal sakti hain, isliye sthaniya karyalay se pushti kar lein."),
    'ft_title': ("Patharya village guide", "पथरया गाँव गाइड", "Patharya gaon guide"),
    'ft_disc': ("Information is based on Census 2011 and public village records. Distances are approximate. Please verify details with the local Gram Panchayat or the relevant department before making decisions based on them.", "यह जानकारी जनगणना 2011 और सार्वजनिक गाँव के रिकॉर्ड पर आधारित है। दूरी अनुमानित है। ज़रूरी फ़ैसलों से पहले ग्राम पंचायत या संबंधित विभाग से जानकारी की पुष्टि करें।", "Ye jaankari Census 2011 aur public gaon records par aadharit hai. Doori anumaanit hai. Zaroori faisle lene se pehle Gram Panchayat ya sambandhit vibhag se jaankari ki pushti karein."),
    'created': ("Created by", "निर्माता", "Banaya gaya"),
    'updated': ("Last updated", "अंतिम अपडेट", "Aakhri update"),
    'updated_date': ("24 December 2026", "24 दिसंबर 2026", "24 December 2026"),
    'connect': ("Connect", "जुड़ें", "Judein"),
    'websites': ("Websites", "वेबसाइट", "Websites"),
    'portfolio': ("Portfolio", "पोर्टफ़ोलियो", "Portfolio"),
    'cta_nearby': ("See nearby villages", "आस-पास के गाँव देखें", "Aas-paas ke gaon dekhein"),
    'cta_map': ("Get directions", "रास्ता देखें", "Rasta dekhein"),
    'cta_panch': ("Panchayat contact", "पंचायत संपर्क", "Panchayat sampark"),
    'quick_title': ("Quick guide", "त्वरित जानकारी", "Turant jaankari"),
    'top': ("Back to top", "ऊपर जाएँ", "Upar jaayein"),
}

SPRITE = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">
<symbol id="i-pin" viewBox="0 0 24 24"><path d="M12 21s-6-5.2-6-10a6 6 0 1 1 12 0c0 4.8-6 10-6 10z"/><circle cx="12" cy="11" r="2.2"/></symbol>
<symbol id="i-map" viewBox="0 0 24 24"><path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2-6-2z"/><path d="M9 4v14M15 6v14"/></symbol>
<symbol id="i-phone" viewBox="0 0 24 24"><path d="M5 4h3l2 5-2.5 1.5a11 11 0 0 0 6 6L15 14l5 2v3a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></symbol>
<symbol id="i-users" viewBox="0 0 24 24"><circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><path d="M16 5.2a3 3 0 0 1 0 5.6M21 20c0-2.6-1.6-4.8-4-5.6"/></symbol>
<symbol id="i-user" viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/></symbol>
<symbol id="i-bus" viewBox="0 0 24 24"><rect x="4" y="3" width="16" height="15" rx="2"/><path d="M4 11h16M8 18l-1.5 3M16 18l1.5 3"/><circle cx="8.5" cy="14.5" r=".6"/><circle cx="15.5" cy="14.5" r=".6"/></symbol>
<symbol id="i-landmark" viewBox="0 0 24 24"><path d="M3 9l9-5 9 5"/><path d="M5 10v8M9.5 10v8M14.5 10v8M19 10v8M3 20h18"/></symbol>
<symbol id="i-mail" viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></symbol>
<symbol id="i-heart" viewBox="0 0 24 24"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/><path d="M4 12h3l1.5-2 2 4 1.5-2H20"/></symbol>
<symbol id="i-sprout" viewBox="0 0 24 24"><path d="M12 21v-9"/><path d="M12 12c0-4 2.5-6 6-6 0 4-2.5 6-6 6zM12 14c0-3-2-5-5-5 0 3 2 5 5 5z"/></symbol>
<symbol id="i-building" viewBox="0 0 24 24"><rect x="4" y="3" width="16" height="18" rx="1"/><path d="M9 21v-4h6v4M8 7h2M14 7h2M8 11h2M14 11h2M8 15h2M14 15h2"/></symbol>
<symbol id="i-info" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></symbol>
<symbol id="i-instagram" viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r=".6"/></symbol>
<symbol id="i-facebook" viewBox="0 0 24 24"><path d="M15 3h-2.5A4.5 4.5 0 0 0 8 7.5V10H5.5v4H8v7h4v-7h2.8l.7-4H12V8a1 1 0 0 1 1-1h2V3z"/></symbol>
<symbol id="i-code" viewBox="0 0 24 24"><path d="M8 8l-4 4 4 4M16 8l4 4-4 4M14 5l-4 14"/></symbol>
<symbol id="i-send" viewBox="0 0 24 24"><path d="M21 4 3 11l7 2.5L12.5 21 21 4z"/><path d="M10 13.5 21 4"/></symbol>
<symbol id="i-globe" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.8 5.7 3.8 9S14.5 18.3 12 21c-2.5-2.7-3.8-5.7-3.8-9S9.5 5.7 12 3z"/></symbol>
<symbol id="i-menu" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></symbol>
<symbol id="i-sun" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></symbol>
<symbol id="i-moon" viewBox="0 0 24 24"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></symbol>
<symbol id="i-auto" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 3a9 9 0 0 1 0 18z" fill="currentColor"/></symbol>
</svg>'''

THEME_JS = ('<script>(function(){try{var d=document.documentElement,'
            't=localStorage.getItem("pv-theme"),p=localStorage.getItem("pv-palette");'
            'if(t==="light"||t==="dark")d.setAttribute("data-theme",t);'
            'if(p)d.setAttribute("data-palette",p);}catch(e){}})();</script>')

PANCHAYAT_TERMS = ['2025–2026', '2020–2025', '2015–2020', '2010–2015', '2005–2010', '2000–2005']
NEAR = [('Nad', 'd_nw', 2.36), ('Lalpur', 'd_n', 2.90), ('Maniya', 'd_nw', 3.40), ('Khajwa', 'd_sw', 3.90),
        ('Gomakhurd', 'd_w', 4.00), ('Bila', 'd_e', 4.18), ('Nabada', 'd_w', 4.21), ('Bandargarh', 'd_s', 4.27),
        ('Talgaon', 'd_ne', 5.23), ('Bhulera', 'd_s', 5.67)]
PLACES = [('v_rajnagar', 'p_raj_what', 'p_raj_d'), ('v_chhatarpur', 'p_chh_what', 'p_chh_d'),
          ('pl_khj', 'p_kju_what', 'p_kju_d'), ('pl_rail', 'p_rail_what', 'p_rail_d')]
SERVICES = [('svc_auto', 'yes', 'svc_auto_n'), ('svc_bus', 'no', 'n_10'), ('svc_rail', 'no', 'svc_rail_n'),
            ('svc_road', 'no', 'svc_road_n'), ('svc_bank', 'no', 'n_5_10'), ('svc_atm', 'no', 'n_5_10'),
            ('svc_post', 'no', 'n_5_10'), ('svc_aw', 'yes', 'n_in'), ('svc_asha', 'yes', 'n_in'),
            ('svc_hsc', 'no', 'n_5_10'), ('svc_phc', 'no', 'n_5_10'), ('svc_chc', 'no', 'n_5_10')]
LAND = [('l_sown', 34.5, '537.5'), ('l_nonag', 13.8, '214.3'), ('l_waste', 13.5, '211.2'), ('l_forest', 12.4, '193.8'),
        ('l_pasture', 10.3, '160.4'), ('l_fallow', 9.8, '152.2'), ('l_cfallow', 5.4, '84.2'), ('l_trees', 0.3, '4.8')]
NAV = [('about', 'n_about'), ('population', 'n_population'), ('land', 'n_land'), ('nearby', 'n_nearby'),
       ('places', 'n_places'), ('services', 'n_services'), ('reach', 'n_reach'), ('panchayat', 'n_panchayat'),
       ('faq', 'n_faq')]
THEME_OPTS = [('auto', 'theme_auto'), ('light', 'theme_light'), ('dark', 'theme_dark')]
PAL_OPTS = [('neem', 'pal_neem'), ('sarson', 'pal_sarson'), ('nadi', 'pal_nadi')]


def ic(name):
    return f'<svg class="ic" aria-hidden="true"><use href="#i-{name}"/></svg>'


def barrow(label, pct, val, fem=False):
    cls = 'bar f' if fem else 'bar'
    return (f'<div class="bar-row"><span>{label}</span><span class="{cls}">'
            f'<span style="--w:{pct}%"></span></span><span class="val">{val}</span></div>')


def table(caption, heads, rows, nums=(), tbody=None):
    def cls(i):
        return ' class="num"' if i in nums else ''
    thead = '<thead><tr>' + ''.join(
        f'<th scope="col"{cls(i)}>{h}</th>' for i, h in enumerate(heads)) + '</tr></thead>'
    if tbody is None:
        body = ''
        for r in rows:
            cells = f'<th scope="row">{r[0]}</th>'
            for i, c in enumerate(r):
                if i == 0:
                    continue
                label = htmllib.escape(heads[i], quote=True)
                cells += f'<td data-label="{label}"{cls(i)}>{c}</td>'
            body += f'<tr>{cells}</tr>'
        tbody = f'<tbody>{body}</tbody>'
    return (f'<div class="table-wrap"><table><caption>{caption}</caption>'
            f'{thead}{tbody}</table></div>')


def section(sid, icon, title, content):
    return (f'  <section class="section" id="{sid}" aria-labelledby="{sid}-title">\n'
            f'    <div class="wrap section-grid">\n'
            f'      <h2 id="{sid}-title">{ic(icon)}{title}</h2>\n'
            f'      <div>{content}</div>\n'
            f'    </div>\n'
            f'  </section>\n')


def page(lg):
    code = lg['code']
    idx = IDX[code]
    cur = lg['file']
    pre = '' if code == 'en' else '../'

    def t(k):
        return T[k][idx]

    def rel(target):
        return posixpath.relpath(target, posixpath.dirname(cur) or '.')

    # ----- head -----
    alts = ''.join(f'<link rel="alternate" hreflang="{x["hreflang"]}" href="{x["url"]}">\n  ' for x in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="{SITE}">'
    og_alts = ''.join(f'<meta property="og:locale:alternate" content="{loc}">\n  '
                      for loc in sorted({x["locale"] for x in LANGS} - {lg["locale"]}))
    faq = [(t(f'faq{n}_q'), t(f'faq{n}_a')) for n in range(1, 9)]
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebSite", "@id": SITE + "#website", "url": SITE, "name": t('site'),
             "inLanguage": lg['lang'], "author": {"@id": SITE + "#owner"}, "publisher": {"@id": SITE + "#owner"}},
            {"@type": "WebPage", "@id": lg["url"] + "#webpage", "url": lg["url"],
             "name": t("title"), "description": t("desc"), "inLanguage": lg["lang"],
             "isPartOf": {"@id": SITE + "#website"}, "about": {"@id": SITE + "#place"},
             "author": {"@id": SITE + "#owner"}, "publisher": {"@id": SITE + "#owner"}},
            {"@type": "Place", "@id": SITE + "#place", "name": "Patharya",
             "alternateName": ["Patharia", "Pathariya", "पथरया", "पथरिया"], "url": SITE,
             "geo": {"@type": "GeoCoordinates", "latitude": 24.9479789, "longitude": 79.9655299},
             "address": {"@type": "PostalAddress", "addressLocality": "Patharya", "addressRegion": "Madhya Pradesh",
                         "postalCode": "471625", "addressCountry": "IN"},
             "containedInPlace": {"@type": "AdministrativeArea", "name": "Rajnagar Tehsil, Chhatarpur District"}},
            {"@type": "Person", "@id": SITE + "#owner", "name": OWNER, "url": SOCIAL['portfolio'],
             "sameAs": list(SOCIAL.values())},
            {"@type": "FAQPage", "@id": SITE + "#faq",
             "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                            for q, a in faq]},
        ],
    }
    ld_json = json.dumps(ld, ensure_ascii=False, indent=2)

    head = f'''<head>
  {THEME_JS}
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{t("title")}</title>
  <meta name="description" content="{t("desc")}">
  <meta name="keywords" content="{t("kw")}">
  <meta name="author" content="{OWNER}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta name="geo.region" content="IN-MP">
  <meta name="geo.placename" content="Patharya, Rajnagar, Chhatarpur, Madhya Pradesh">
  <meta name="theme-color" content="#1f3d2e">
  <meta name="color-scheme" content="light dark">
  <link rel="canonical" href="{lg["url"]}">
  {alts}
  <link rel="icon" href="{pre}favicon.svg" type="image/svg+xml">
  <link rel="icon" href="{pre}favicon-32.png" sizes="32x32" type="image/png">
  <link rel="apple-touch-icon" href="{pre}apple-touch-icon.png">
  <link rel="manifest" href="{pre}manifest.webmanifest">
  <meta name="mobile-web-app-capable" content="yes">
  <meta name="apple-mobile-web-app-capable" content="yes">
  <meta name="apple-mobile-web-app-status-bar-style" content="default">
  <meta name="apple-mobile-web-app-title" content="Patharya">
  <meta name="msapplication-TileColor" content="#1f3d2e">
  <meta name="msapplication-TileImage" content="{pre}icon-192.png">
  <link rel="apple-touch-startup-image" href="{pre}splash-1170x2532.png" media="(device-width: 390px) and (device-height: 844px) and (-webkit-device-pixel-ratio: 3)">
  <link rel="apple-touch-startup-image" href="{pre}splash-1284x2778.png" media="(device-width: 428px) and (device-height: 926px) and (-webkit-device-pixel-ratio: 3)">

  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{t("site")}">
  <meta property="og:title" content="{t("title")}">
  <meta property="og:description" content="{t("og_desc")}">
  <meta property="og:url" content="{lg["url"]}">
  <meta property="og:image" content="{IMG}">
  <meta property="og:image:type" content="image/png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{t("og_alt")}">
  <meta property="og:locale" content="{lg["locale"]}">
  {og_alts}
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{t("title")}">
  <meta name="twitter:description" content="{t("og_desc")}">
  <meta name="twitter:image" content="{IMG}">
  <meta name="twitter:image:alt" content="{t("og_alt")}">
  <link rel="me" href="{SOCIAL["instagram"]}">
  <link rel="me" href="{SOCIAL["facebook"]}">
  <link rel="me" href="{SOCIAL["github"]}">
  <link rel="me" href="{SOCIAL["telegram"]}">

  <script type="application/ld+json">
{ld_json}
  </script>

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Hind:wght@400;500;600;700&family=Tiro+Devanagari+Hindi&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{pre}style.css">
  <script src="{pre}script.js" defer></script>
</head>'''

    # ----- header controls, hero and quick links -----
    lang_links = ''
    for x in LANGS:
        cur_attr = ' aria-current="page"' if x["code"] == code else ''
        lang_links += (f'<a class="seg-btn" href="{rel(x["file"])}" hreflang="{x["hreflang"]}" '
                       f'lang="{x["lang"]}" data-code="{x["code"]}" aria-label="{x["label"]}" '
                       f'title="{x["label"]}"{cur_attr}>'
                       f'<span class="seg-long">{x["label"]}</span>'
                       f'<span class="seg-short">{x["short"]}</span></a>')

    def theme_seg(cls):
        btns = ''
        for value, key, icon in [('auto', 'theme_auto', 'auto'), ('light', 'theme_light', 'sun'),
                                 ('dark', 'theme_dark', 'moon')]:
            btns += (f'<button class="seg-btn" type="button" data-theme-set="{value}" aria-pressed="false" '
                     f'title="{t(key)}">{ic(icon)}<span class="seg-text">{t(key)}</span></button>')
        return f'<div class="seg {cls}" role="group" aria-label="{t("tool_theme")}">{btns}</div>'

    def pal_seg(cls):
        swatch = {'neem': '#2e5b44', 'sarson': '#e0b12e', 'nadi': '#3d6878'}
        btns = ''
        for value, key in PAL_OPTS:
            btns += (f'<button class="seg-btn" type="button" data-palette-set="{value}" aria-pressed="false" '
                     f'title="{t(key)}"><span class="swatch" style="--sw:{swatch[value]}" aria-hidden="true"></span>'
                     f'<span class="seg-text">{t(key)}</span></button>')
        return f'<div class="seg {cls}" role="group" aria-label="{t("tool_color")}">{btns}</div>'

    cycle = (f'<button class="theme-cycle" type="button" data-theme-cycle data-state="auto" '
             f'aria-label="{t("tool_theme")}" title="{t("tool_theme")}">'
             f'<span class="ti ti-auto">{ic("auto")}</span><span class="ti ti-light">{ic("sun")}</span>'
             f'<span class="ti ti-dark">{ic("moon")}</span></button>')
    desk = f'<div class="desk-tools">{theme_seg("")}{pal_seg("")}</div>'
    drawer = f'<div class="drawer-tools">{theme_seg("seg-full")}{pal_seg("seg-full")}</div>'
    nav_links = ''.join(f'<a href="#{a}">{t(k)}</a>' for a, k in NAV)
    header_html = (
        '<header class="site-header">\n'
        '  <div class="wrap header-inner">\n'
        f'    <a class="brand" href="#top">{t("brand")}</a>\n'
        f'    <div class="lang-seg seg" role="group" aria-label="{t("tool_lang")}">{lang_links}</div>\n'
        f'    {desk}\n'
        f'    {cycle}\n'
        f'    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">'
        f'{ic("menu")}<span class="menu-label">{t("menu")}</span></button>\n'
        '  </div>\n'
        f'  <nav id="site-nav" class="site-nav" aria-label="{t("nav_label")}">\n'
        f'    <div class="wrap nav-links">{nav_links}</div>\n'
        f'    {drawer}\n'
        '  </nav>\n'
        '</header>')

    facts = [('pin', 'f_tehsil', t('v_rajnagar')), ('map', 'f_district', t('v_chhatarpur')),
             ('landmark', 'f_state', t('v_mp')), ('building', 'f_gp', t('v_bila')),
             ('mail', 'f_pin', '471625'), ('info', 'f_lgd', '457973')]
    facts_html = ''.join(f'<div><dt>{ic(i)}{t(k)}</dt><dd>{v}</dd></div>' for i, k, v in facts)
    hero_html = (
        f'  <section class="hero" aria-labelledby="hero-title">\n'
        f'    <div class="wrap">\n'
        f'      <h1 id="hero-title">{t("brand")}</h1>\n'
        f'      <p class="hero-sub" lang="{lg["lang"]}">{t("hero_sub")}</p>\n'
        f'      <p class="lede">{t("lede")}</p>\n'
        f'      <div class="cta-row">\n'
        f'        <a class="btn btn-primary" href="#nearby">{ic("map")}{t("cta_nearby")}</a>\n'
        f'        <a class="btn btn-ghost" href="{MAP_LINK}" target="_blank" rel="noopener noreferrer">'
        f'{ic("pin")}{t("cta_map")}</a>\n'
        f'        <a class="btn btn-ghost" href="#panchayat">{ic("user")}{t("cta_panch")}</a>\n'
        f'      </div>\n'
        f'      <dl class="facts">{facts_html}</dl>\n'
        f'    </div>\n'
        f'  </section>')

    tiles_items = [('population', 'users', 'n_population'), ('land', 'sprout', 'n_land'),
                   ('nearby', 'map', 'n_nearby'), ('places', 'pin', 'n_places'),
                   ('services', 'building', 'n_services'), ('reach', 'bus', 'n_reach'),
                   ('panchayat', 'user', 'n_panchayat'), ('faq', 'info', 'n_faq')]
    tiles = ''.join(f'<a class="tile" href="#{a}">{ic(i)}<span>{t(k)}</span></a>' for a, i, k in tiles_items)
    quick_html = (f'<section class="quick" aria-labelledby="quick-title"><div class="wrap">'
                  f'<h2 id="quick-title" class="quick-title">{t("quick_title")}</h2>'
                  f'<nav class="tiles" aria-label="{t("quick_title")}">{tiles}</nav>'
                  f'</div></section>')

    # ----- about -----
    about = (f'<p class="prose">{t("about1")}</p><p class="prose">{t("about2")}</p>'
             f'<p class="prose">{t("about3")}</p>')

    # ----- population -----
    pop_rows = [[t('r_pop'), '543', '283', '260'], [t('r_child'), '119', '67', '52'],
                [t('r_sc'), '239', '121', '118'], [t('r_st'), '118', '60', '58'],
                [t('r_lit'), '264', '162', '102'], [t('r_ilit'), '279', '121', '158']]
    pop = (f'<p class="prose">{t("pop_intro")}</p>'
           + table(t('pop_cap'), [t('th_cat'), t('th_total'), t('th_male'), t('th_female')], pop_rows, nums=(1, 2, 3))
           + f'<h3 class="sub">{t("h_sex")}</h3>'
           + barrow(t('bar_m'), 52.1, '52.1%') + barrow(t('bar_f'), 47.9, '47.9%', True)
           + f'<h3 class="sub">{t("h_lit")}</h3><p class="prose">{t("lit_note")}</p>'
           + barrow(t('lit_all'), 62.26, '62.26%') + barrow(t('bar_m'), 75, '75.00%')
           + barrow(t('bar_f'), 49.04, '49.04%', True))

    # ----- land -----
    land = f'<p class="prose">{t("land_intro")}</p>' + ''.join(
        barrow(f'{t(k)} ({ha} {t("unit_ha")})', pct, f'{pct}%') for k, pct, ha in LAND)

    # ----- nearby villages -----
    near_rows = []
    for name, d, km in NEAR:
        bar = f'<span class="bar"><span style="--w:{round(km / 6 * 100, 1)}%"></span></span>'
        near_rows.append([name, t(d), f'{km:.2f} {t("km_u")}', bar])
    near = (f'<p class="prose">{t("near_intro")}</p>'
            + table(t('near_cap'), [t('th_village'), t('th_dir'), t('th_dist'), t('th_scale')], near_rows, nums=(2,)))

    # ----- places -----
    place_rows = [[t(n), t(w), t(d)] for n, w, d in PLACES]
    places = (f'<p class="prose">{t("places_intro")}</p>'
              + table(t('place_cap'), [t('th_place'), t('th_what'), t('th_pdist')], place_rows))

    # ----- services -----
    svc_rows = [[t(lbl), t('yes') if inv == 'yes' else t('no'), t(nk)] for lbl, inv, nk in SERVICES]
    services = (f'<p class="prose">{t("svc_intro")}</p>'
                + table(t('svc_cap'), [t('th_service'), t('th_inv'), t('th_near')], svc_rows))

    # ----- reach -----
    reach_rows = [[t('v_rajnagar'), t('km_15'), t('tm_raj')], [t('v_chhatarpur'), t('km_35'), t('tm_chh')]]
    reach = (f'<p class="prose">{t("reach1")}</p>'
             + table(t('reach_cap'), [t('th_from'), t('th_km'), t('th_time')], reach_rows, nums=(1,))
             + f'<p class="prose">{t("reach2")}</p>'
             + f'<iframe class="map" title="{t("map_title")}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" '
               f'src="{MAP_SRC}"></iframe>'
             + f'<p class="map-location"><strong>Plus Code:</strong> {MAP_PLUS_CODE} '
               f'<span aria-label="Coordinates">24.9479789, 79.9655299</span></p>'
             + f'<p class="prose map-actions"><a class="btn btn-primary" href="{MAP_LINK}" target="_blank" rel="noopener noreferrer">{t("open_map")}</a>'
               f'<a class="btn btn-ghost" href="{MAP_SHORT_LINK}" target="_blank" rel="noopener noreferrer">Google Maps pin</a></p>')

    # ----- panchayat -----
    panch = (f'<p class="prose">{t("panch1")}</p>'
             f'<div class="table-wrap"><table><caption>{t("pcap")}</caption>'
             f'<thead><tr><th scope="col">{t("th_term")}</th><th scope="col">{t("th_sarp")}</th>'
             f'<th scope="col">{t("th_sachiv")}</th></tr></thead>'
             f'<tbody id="terms-body" data-pending="{t("pending")}"></tbody></table></div>'
             f'<p class="prose">{t("panch2")}</p>'
             f'<div class="contact-block"><p>{ic("building")}<strong id="office-name">{t("office_name")}</strong></p>'
             f'<p class="muted">{ic("phone")}<span id="office-line" data-empty="{t("office_empty")}">'
             f'{t("office_empty")}</span></p></div>')

    # ----- search terms -----
    terms = f'<p class="prose">{t("terms_p")}</p>'
    for n in range(1, 8):
        lang_attr = ' lang="hi"' if n == 7 else ''
        terms += f'<h3 class="sub">{t(f"ts{n}_h")}</h3><p class="prose"{lang_attr}>{t(f"ts{n}_p")}</p>'

    # ----- faq -----
    faq_html = '<div class="faq">' + ''.join(
        f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq) + '</div>'

    # ----- footer -----
    avatar_path = "creator-avatar.jpg" if code == "en" else "../creator-avatar.jpg"
    if code == "hi":
        creator_kicker, creator_button, creator_desc = "डिज़ाइन और विकास", "निर्माता के बारे में", "स्वतंत्र क्रिएटर · डिजिटल प्रोजेक्ट और वेब अनुभव"
    elif code == "hi-Latn":
        creator_kicker, creator_button, creator_desc = "Design & development", "Creator ke baare mein", "Independent creator · Digital projects aur web experiences"
    else:
        creator_kicker, creator_button, creator_desc = "Designed & developed by", "About the Creator", "Independent creator · Digital projects & web experiences"
    socials = ''.join(f'<a href="{url}" target="_blank" rel="noopener noreferrer">{label}</a>' for url, label in [
        (SOCIAL['instagram'], 'Instagram'), (SOCIAL['facebook'], 'Facebook'),
        (SOCIAL['github'], 'GitHub'), (SOCIAL['telegram'], 'Telegram'),
        (SOCIAL['presethub'], 'PresetHub')])
    footer = f"""<footer class="site-footer">
  <div class="wrap footer-grid">
    <div class="footer-about">
      <p class="footer-title">{t("ft_title")}</p>
      <p class="footer-note">{t("ft_disc")}</p>
      <p class="updated">{t("updated")}: <time datetime="2026-12-24">{t("updated_date")}</time></p>
    </div>
    <section class="creator-card" aria-label="Website creator">
      <img class="creator-avatar" src="{avatar_path}" alt="{OWNER}" width="88" height="88" loading="lazy">
      <div class="creator-copy"><span class="creator-kicker">{creator_kicker}</span><h2>{OWNER}</h2><p>{creator_desc}</p><a class="creator-button" href="{SOCIAL['portfolio']}" target="_blank" rel="noopener noreferrer">{creator_button} <span aria-hidden="true">&#8599;</span></a></div>
    </section>
    <div class="footer-socials" aria-label="Connect with the creator">{socials}</div>
  </div>
  <div class="wrap footnote"><p>&copy; 2026 {OWNER} · {t("ft_title")}</p><a href="#top">{t("top")} &#8593;</a></div>
</footer>"""

    body = f'''<body id="top">
{SPRITE}
<a class="skip-link" href="#main">{t("skip")}</a>

{header_html}

<main id="main">
{hero_html}

{quick_html}
{section("about", "info", t("h_about"), about)}
{section("population", "users", t("h_population"), pop)}
{section("land", "sprout", t("h_land"), land)}
{section("nearby", "map", t("h_nearby"), near)}
{section("places", "pin", t("h_places"), places)}
{section("services", "building", t("h_services"), services)}
{section("reach", "bus", t("h_reach"), reach)}
{section("search-terms", "info", t("h_terms"), terms)}
{section("panchayat", "user", t("h_panch"), panch)}
{section("faq", "info", t("h_faq"), faq_html)}
</main>

{footer}
</body>
</html>
'''
    return ('<!DOCTYPE html>\n'
            f'<html lang="{lg["lang"]}" data-page-lang="{code}">\n'
            + head + '\n' + body)


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as fh:
        fh.write(text)


def main():
    for lg in LANGS:
        write(lg['file'], page(lg))
        print('built', lg['file'])
    lastmod = datetime.date.today().isoformat()
    urls = ''.join(
        '  <url>\n'
        + ''.join(f'    <xhtml:link rel="alternate" hreflang="{x["hreflang"]}" href="{x["url"]}"/>\n' for x in LANGS)
        + f'    <loc>{lg["url"]}</loc>\n    <lastmod>{lastmod}</lastmod>\n  </url>\n'
        for lg in LANGS)
    write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
          'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + urls + '</urlset>\n')
    print('built sitemap.xml')


if __name__ == '__main__':
    main()
