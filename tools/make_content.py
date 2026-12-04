import json, os
R = '/home/claude/svala-sherzad'
def L(ku, en, ar): return {'ku': ku, 'en': en, 'ar': ar}

projects = [
 ('avana','Avana','b',L('براندینگی چێشتخانە','Restaurant branding','هوية مطعم')),
 ('baklava-inn','Baklava Inn','b',L('براند و کەمپەین','Brand & campaign','هوية وحملة')),
 ('radiant','Radiant','b',L('براندینگی کافێ و نانەواخانە','Café & bakery branding','هوية مقهى ومخبز')),
 ('baghy-shaqlawa','Baghy Shaqlawa','s',L('سۆشیال میدیا · خانووبەرە','Social media · Real estate','سوشيال ميديا · عقارات')),
 ('vast','Vast Agency','b',L('ناسنامەی ئاژانس','Agency identity','هوية وكالة')),
 ('sina','Restaurant Sina','s',L('سۆشیال میدیا · چێشتخانە','Social media · Restaurant','سوشيال ميديا · مطعم')),
 ('marmi','Marmi','b',L('لۆگۆ و ناسنامەی بینراو','Logo & visual identity','شعار وهوية بصرية')),
 ('hadan','Hadan Real Estate','s',L('سۆشیال میدیا · خانووبەرە','Social media · Real estate','سوشيال ميديا · عقارات')),
 ('amazon','Amazon Café','s',L('ناوەڕۆکی سۆشیال میدیا','Social media content','محتوى سوشيال ميديا')),
 ('ibrahim-phone','Ibrahim Phone','b',L('براندینگی فرۆشگا','Retail branding','هوية متجر')),
 ('hella','Hella Agency','s',L('سۆشیال میدیا · ئاژانس','Social media · Agency','سوشيال ميديا · وكالة')),
 ('iqraa','Iqraa','p',L('دیزاینی کتێب','Book design','تصميم كتاب')),
 ('shovash','Shovash','b',L('لۆگۆ و براندینگ','Logo & branding','شعار وهوية')),
 ('rekar','Rekar Real Estate','s',L('سۆشیال میدیا · خانووبەرە','Social media · Real estate','سوشيال ميديا · عقارات')),
 ('khwenari-kara','Khwenari Kara','s',L('سۆشیال میدیا · ٢٠٢١–٢٠٢٢','Social media · 2021–22','سوشيال ميديا · ٢٠٢١–٢٠٢٢')),
 ('al-delal','Al Delal','s',L('سۆشیال میدیا · خزمەتگوزاری ئۆتۆمبێل','Social media · Car services','سوشيال ميديا · خدمات سيارات')),
 ('fm-pzishki','FM Pzishki','s',L('سۆشیال میدیا · تەندروستی','Social media · Health','سوشيال ميديا · صحة')),
 ('behnoosh','Behnoosh Printing','s',L('سۆشیال میدیا · چاپخانە','Social media · Print house','سوشيال ميديا · مطبعة')),
]
P = [{'id': s, 'title': t, 'cat': c, 'desc': d, 'cover': f'assets/work/{s}.webp', 'full': f'assets/full/{s}.webp', 'show': True} for s, t, c, d in projects]

clientNames = {'adala':'Adala Beauty Clinic','antepli':'Antepli Künefe','baklava-inn':'Baklava Inn','best-climate':'Best Climate','devos':'Devos Kitchen','espresso-iraq':'Espresso Iraq','eversol':'EverSol','ido':'IDO','m-power':'M Power Gym','moroco':'Morocco'}
featured = {'baklava-inn-4a','devos-1a','eversol-1-oct-eversol','antepli-4a','moroco-1-oct-moroco','m-power-1'}
vids = []
for f in sorted(os.listdir(f'{R}/media/v')):
    if not f.endswith('.mp4'): continue
    s = f[:-4]
    key = next(k for k in clientNames if s.startswith(k))
    n = sum(1 for v in vids if v['client'] == clientNames[key]) + 1
    vids.append({'id': s, 'client': clientNames[key], 'title': L('ڤیدیۆی '+str(n).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩')), f'Video {n}', 'فيديو '+str(n).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))),
                 'src': f'media/v/{s}.mp4', 'poster': f'media/v/{s}.webp', 'featured': s in featured, 'show': True})
order = ['baklava-inn','eversol','devos','antepli','moroco','m-power','best-climate','adala','ido','espresso-iraq']
vids.sort(key=lambda v: (order.index(next(k for k in clientNames if v['id'].startswith(k))), v['id']))

socialMeta = [
 ('baklava-inn','Baklava Inn',L('پۆستی خواردنەوە و شیرینی','Drinks & sweets posts','منشورات المشروبات والحلويات')),
 ('beauty-bounty','Beauty Bounty',L('کەمپەینی سەنتەری جوانکاری','Beauty center campaign','حملة مركز تجميل')),
 ('lotus','LOTUS Beauty Center',L('ئۆفەر و خزمەتگوزارییەکانی جوانکاری','Beauty offers & services','عروض وخدمات التجميل')),
 ('bibars','Bibars',L('بۆن و ئامێری بۆنکردن','Scents & diffusers','العطور وأجهزة التعطير')),
 ('sarwaran','Sarwaran Beauty Center',L('زنجیرە پۆستی سۆشیال میدیا','Social media series','سلسلة منشورات')),
 ('tabib','Tabib',L('زنجیرە پۆستی سۆشیال میدیا','Social media series','سلسلة منشورات')),
]
social = []
for slug, name, d in socialMeta:
    files = sorted([f for f in os.listdir(f'{R}/media/d/{slug}') if not f.endswith('-s.webp')], key=lambda x: int(x.split('.')[0]))
    social.append({'id': slug, 'brand': name, 'desc': d, 'show': True,
                   'images': [{'src': f'media/d/{slug}/{f}', 'thumb': f'media/d/{slug}/{f[:-5]}-s.webp'} for f in files]})

services = [
 ('M4 5h16v11H4zM8 20h8M12 16v4',L('بەڕێوەبردنی سۆشیال میدیا','Social media management','إدارة السوشيال ميديا'),L('پلانی ناوەڕۆک، بڵاوکردنەوە و گەشەپێدانی هەژمارەکانت بە شێوەیەکی ڕێکخراو.','Content planning, publishing and steady growth for your brand accounts.','تخطيط المحتوى والنشر والنمو المنتظم لحسابات علامتك.')),
 ('M4 4h16v16H4zM4 15l5-5 4 4 3-3 4 4',L('دیزاینی پۆست و ناوەڕۆک','Post & content design','تصميم المنشورات والمحتوى'),L('پۆست، ستۆری و کەمپەینی بینراو کە لەگەڵ ناسنامەی براندەکەت دەگونجێن.','Posts, stories and campaign visuals that stay true to your identity.','منشورات وستوريات وحملات بصرية متناسقة مع هويتك.')),
 ('M12 3l8 4.5v9L12 21l-8-4.5v-9zM12 12l8-4.5M12 12v9M12 12 4 7.5',L('ناسنامەی براند','Brand identity','الهوية التجارية'),L('لۆگۆ، ڕەنگ، فۆنت و ڕێنمایی براند بۆ دەستپێکێکی بەهێز.','Logo, colour, type and guidelines for a strong start.','شعار وألوان وخطوط ودليل هوية لانطلاقة قوية.')),
 ('M3 7h12v10H3zM15 10l6-3v10l-6-3',L('ڤیدیۆی بازرگانی','Commercial videography','تصوير فيديو تجاري'),L('وێنەگرتنی ڤیدیۆی ڕیکلامی و ناساندنی بەرهەم بە شێوازی سینەمایی.','Promotional and product films shot with a cinematic eye.','أفلام ترويجية وإعلانية بلمسة سينمائية.')),
 ('M4 6h16M4 12h16M4 18h16M8 4v4M15 10v4M11 16v4',L('مۆنتاژی ڤیدیۆ','Video editing','مونتاج الفيديو'),L('مۆنتاژ، ڕەنگ و دەنگ بۆ ڕیڵز و ڤیدیۆی کورت و درێژ.','Cutting, colour and sound for reels and long-form video.','مونتاج وتلوين وصوت للريلز والفيديوهات الطويلة.')),
 ('M3 11l15-6v14L3 13zM7 13l1 6h3l-1-5',L('کەمپەینی ڕیکلامی','Promotional campaigns','حملات ترويجية'),L('بیرۆکە و جێبەجێکردنی کەمپەین بۆ کردنەوە، وەرز و ئۆفەرەکان.','Ideas and execution for launches, seasons and offers.','أفكار وتنفيذ حملات للافتتاحات والمواسم والعروض.')),
]
steps = [
 (L('گوێگرتن','Listen','الاستماع'),L('ناسینی براند، ئامانج و بینەرەکانت.','Your brand, goals and audience.','علامتك وأهدافك وجمهورك.')),
 (L('بیرۆکە','Concept','الفكرة'),L('دیدی بینراو و پلانی ناوەڕۆک.','Visual direction and a content plan.','اتجاه بصري وخطة محتوى.')),
 (L('بەرهەمهێنان','Produce','الإنتاج'),L('دیزاین، وێنەگرتن و مۆنتاژ.','Design, shooting and editing.','تصميم وتصوير ومونتاج.')),
 (L('بڵاوکردنەوە','Launch','الإطلاق'),L('بڵاوکردنەوە و پێوانەکردنی ئەنجام.','Publishing and measuring results.','النشر وقياس النتائج.')),
]
clients = sorted({p[1] for p in projects} | set(clientNames.values()) | {m[1] for m in socialMeta}, key=str.lower)

text = {
 'nWork': L('کارەکان','Work','الأعمال'), 'nVideo': L('ڤیدیۆ','Video','فيديو'), 'nSocial': L('سۆشیال میدیا','Social','سوشيال'),
 'nAbout': L('دەربارە','About','نبذة'), 'nServ': L('خزمەتگوزاری','Services','الخدمات'), 'nContact': L('پەیوەندی','Contact','تواصل'),
 'hire': L('واتسئاپ','WhatsApp','واتساب'),
 'seeWork': L('بینینی کارەکان','See the work','شاهد الأعمال'), 'startProj': L('دەستپێکردنی پڕۆژە','Start a project','ابدأ مشروعاً'),
 'scroll': L('بڕۆ خوارەوە','Scroll','مرّر'), 'view': L('بینین','View','عرض'), 'play': L('لێدان','Play','تشغيل'),
 'reelT': L('شۆریڵ','Showreel','شوريل'), 'reelL': L('چەند کلیپێک لەو ڤیدیۆیانەی بۆ براندەکان وێنەم گرتوون و مۆنتاژم کردوون.','A cut of the films I have shot and edited for brands.','مقتطفات من الفيديوهات التي صوّرتها وأعددتها للعلامات التجارية.'),
 'videoT': L('ڤیدیۆگرافی','Videography','تصوير الفيديو'), 'videoL': L('ڕیڵز و ڤیدیۆی ڕیکلامی بۆ چێشتخانە، کافێ، جیم، کڵینیک و کۆمپانیاکان. کلیک لە هەر ڤیدیۆیەک بکە بۆ سەیرکردنی بە دەنگەوە.','Reels and promotional films for restaurants, cafés, gyms, clinics and companies. Tap any video to watch it with sound.','ريلز وفيديوهات ترويجية لمطاعم ومقاهٍ وصالات رياضية وعيادات وشركات. اضغط على أي فيديو لمشاهدته بالصوت.'),
 'workT': L('براندینگ و کەیس ستادی','Branding & case studies','الهوية ودراسات الحالة'), 'workL': L('براندینگ، دیزاینی سۆشیال میدیا و چاپ بۆ چێشتخانە، کۆمپانیای خانووبەرە، ئاژانس و فرۆشگاکان.','Branding, social media design and print for restaurants, real-estate firms, agencies and shops.','هوية بصرية وتصميم سوشيال ميديا وطباعة لمطاعم وشركات عقارات ووكالات ومتاجر.'),
 'socialT': L('دیزاینی سۆشیال میدیا','Social media design','تصميم السوشيال ميديا'), 'socialL': L('پۆست و کەمپەین بۆ براندەکان — ڕابکێشە یان کلیک بکە بۆ بینینی گەورە.','Posts and campaigns for brands — drag to browse, tap to enlarge.','منشورات وحملات للعلامات — اسحب للتصفح واضغط للتكبير.'),
 'posts': L('پۆست','posts','منشور'), 'videos': L('ڤیدیۆ','videos','فيديو'), 'all': L('هەموو','All','الكل'),
 'catb': L('براندینگ','Branding','هوية'), 'cats': L('سۆشیال میدیا','Social media','سوشيال ميديا'), 'catp': L('چاپ','Print','طباعة'),
 'aboutT': L('چیرۆک بە وێنە دەگێڕمەوە','I tell stories in pictures','أروي القصص بالصورة'),
 'servT': L('چی دەکەم','What I do','ماذا أقدّم'), 'procT': L('چۆن کار دەکەین','How we work','كيف نعمل'),
 'clientsT': L('ئەو براندانەی کارم لەگەڵ کردوون','Brands I have worked with','علامات عملت معها'),
 'cT': L('با پێکەوە شتێکی جوان دروست بکەین','Let\'s make something beautiful','لنصنع شيئاً جميلاً معاً'),
 'cL': L('بۆ پڕۆژەی نوێ، بەڕێوەبردنی سۆشیال میدیا یان وێنەگرتنی ڤیدیۆ، ڕاستەوخۆ نامە بنێرە.','For a new project, social media management or a video shoot, message me directly.','لمشروع جديد أو إدارة سوشيال ميديا أو تصوير فيديو، راسلني مباشرة.'),
 'mq1': L('با قسە بکەین','LET\'S TALK','لنتحدث'), 'mq2': L('با دروستی بکەین','LET\'S CREATE','لنبدع'),
 'fT': L('کورتەی پڕۆژە','Project brief','ملخص المشروع'), 'fName': L('ناوت','Your name','اسمك'), 'fServ': L('خزمەتگوزاری','Service','الخدمة'),
 'fMsg': L('دەربارەی پڕۆژەکەت','About your project','عن مشروعك'), 'fSend': L('ناردن لە واتسئاپ','Send on WhatsApp','أرسل عبر واتساب'),
 'fNote': L('نامەکەت لە واتسئاپ ئامادە دەکرێت؛ تەنها کلیک لە ناردن بکە.','Your message opens ready in WhatsApp — just tap send.','ستُفتح رسالتك جاهزة في واتساب — فقط اضغط إرسال.'),
 'waHi': L('سڵاو سڤالا','Hello Svala','مرحباً سڤالا'), 'waName': L('ناو','Name','الاسم'), 'waServ': L('خزمەتگوزاری','Service','الخدمة'), 'waMsg': L('پڕۆژە','Project','المشروع'),
 'rights': L('هەموو مافەکان پارێزراون','All rights reserved','جميع الحقوق محفوظة'), 'powered': L('دروستکراوە لەلایەن','Powered by','بواسطة'),
 'close': L('داخستن','Close','إغلاق'), 'prev': L('پێشوو','Previous','السابق'), 'next': L('دواتر','Next','التالي'),
}

content = {
 'version': 1, 'build': '2026-12-02b',
 'meta': {'title': L('سڤالا شێرزاد — پسپۆڕی سۆشیال میدیا و ڤیدیۆگرافەر','Svala Sherzad — Social Media Specialist & Videographer','سڤالا شيرزاد — أخصائية سوشيال ميديا ومصورة فيديو'),
          'description': L('پۆرتفۆلیۆی سڤالا شێرزاد: براندینگ، دیزاینی سۆشیال میدیا و ڤیدیۆی بازرگانی لە هەولێر.','Svala Sherzad portfolio: branding, social media design and commercial video from Erbil.','أعمال سڤالا شيرزاد: هوية بصرية وتصميم سوشيال ميديا وفيديو تجاري من أربيل.'),
          'ogImage': 'media/og.jpg', 'keywords': 'Svala Sherzad, سڤالا شێرزاد, سفالا شيرزاد, social media specialist Erbil, graphic designer Erbil, videographer Erbil, دیزاینەر هەولێر, ڤیدیۆگرافەر هەولێر'},
 'theme': {'bg': '#0e0409', 'surface': '#1a0911', 'ink': '#f3eef1', 'mute': '#a8939e', 'accent': '#ff3370', 'accent2': '#7a0a3e', 'grain': True, 'cursor': True, 'preloader': True},
 'brand': {'first': L('سڤالا','Svala','سڤالا'), 'last': L('شێرزاد','Sherzad','شيرزاد'), 'logo': 'assets/mark-hd.png',
           'role': L('پسپۆڕی سۆشیال میدیا · دیزاینەر · ڤیدیۆگرافەر','Social Media Specialist · Designer · Videographer','أخصائية سوشيال ميديا · مصممة · مصورة فيديو'),
           'lead': L('لە هەولێرەوە، ناسنامەی براندەکان دەگۆڕم بۆ ناوەڕۆکی بینراو کە خەڵک ڕادەگرێت — لە پۆستی سۆشیال میدیاوە تا ڤیدیۆی بازرگانی و براندینگی تەواو.','From Erbil, I turn brand identities into visual content people stop for — from social posts to commercial video and complete branding.','من أربيل، أحوّل هويات العلامات التجارية إلى محتوى بصري يلفت الانتباه — من منشورات السوشيال ميديا إلى الفيديو التجاري والهوية الكاملة.'),
           'city': L('هەولێر، کوردستان','Erbil, Kurdistan','أربيل، كردستان')},
 'contact': {'whatsapp': '9647502101881', 'phone': '+964 750 210 1881', 'email': '', 'instagram': 'https://www.instagram.com/svala_sherzad/', 'behance': 'https://www.behance.net/svaladesigner18', 'linkedin': 'https://www.linkedin.com/in/svala-sherzad-366663161/', 'telegram': 'https://t.me/svaladesign', 'tiktok': '', 'facebook': '', 'youtube': ''},
 'sections': {'stats': True, 'reel': True, 'video': True, 'work': True, 'social': True, 'about': True, 'services': True, 'clients': True, 'contact': True},
 'hero': {'shots': [P[i]['cover'] for i in [0, 2, 4, 6, 1, 9, 12, 5]]},
 'stats': [{'value': '18', 'label': L('کەیس ستادی','case studies','دراسة حالة')},
           {'value': str(len(vids)), 'label': L('ڤیدیۆی کڵاینت','client videos','فيديو للعملاء')},
           {'value': str(sum(len(s['images']) for s in social)), 'label': L('دیزاینی سۆشیال میدیا','social media designs','تصميم سوشيال ميديا')},
           {'value': '2018', 'label': L('ساڵی دەستپێکردنی کار','started working with brands','سنة بدء العمل')}],
 'videos': vids, 'projects': P, 'social': social,
 'about': {'bio1': L('من ڤیدیۆگرافەر و مۆنتاژکارێکی بەپەرۆشم لە هەولێر، عێراق، بە حەزێکی بەهێزەوە بۆ گێڕانەوەی چیرۆک بە وێنە، داهێنان و بەرهەمهێنانی ناوەڕۆکی سینەمایی.','I am a passionate Videographer and Video Editor based in Erbil, Iraq, with a strong interest in visual storytelling, creativity, and cinematic content production.','أنا مصورة فيديو ومونتيرة شغوفة مقيمة في أربيل، العراق، ولدي اهتمام كبير بالسرد البصري والإبداع وإنتاج المحتوى السينمائي.'),
           'bio2': L('پسپۆڕم لە دروستکردنی ڤیدیۆی بازرگانی، ناوەڕۆکی ڕیکلامی و ئەزموونی بینراو کە یارمەتی براندەکان دەدەن ناسنامەی خۆیان بگەیەنن و پەیوەندی لەگەڵ بینەرەکانیان دروست بکەن. ڕێبازەکەم تێکەڵەیەکە لە دیدی داهێنەرانە، وردبینی و هەستێکی بەهێزی جوانکاری بۆ گەیاندنی ئەنجامی بەرز.','I specialize in creating commercial videos, promotional content, and visual experiences that help brands communicate their identity and connect with their audiences. My approach combines creative vision, attention to detail, and a strong sense of visual aesthetics to deliver high-quality results.','أتخصص في إنتاج الفيديوهات التجارية والمحتوى الترويجي والتجارب البصرية التي تساعد العلامات على إيصال هويتها والتواصل مع جمهورها. يجمع أسلوبي بين الرؤية الإبداعية والاهتمام بالتفاصيل والحس الجمالي لتقديم نتائج عالية الجودة.'),
           'photo': '',
           'languages': [{'name': L('کوردی','Kurdish','الكردية'), 'level': L('زمانی دایک','Native','اللغة الأم'), 'pct': 100},
                         {'name': L('ئینگلیزی','English','الإنجليزية'), 'level': L('باش','Good','جيد'), 'pct': 78},
                         {'name': L('عەرەبی','Arabic','العربية'), 'level': L('باش','Good','جيد'), 'pct': 78}]},
 'services': [{'icon': i, 'title': t, 'text': x} for i, t, x in services],
 'steps': [{'title': t, 'text': x} for t, x in steps],
 'clients': clients,
 'text': text,
}
json.dump(content, open(f'{R}/content.json', 'w'), ensure_ascii=False, indent=1)
print(len(vids), 'videos', sum(len(s['images']) for s in social), 'designs', len(clients), 'clients', os.path.getsize(f'{R}/content.json'))
