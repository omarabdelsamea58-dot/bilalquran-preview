import re, os, urllib.request
src = urllib.request.urlopen('https://bilalquran.com/', timeout=30).read().decode('utf-8', 'replace')
open('original-index.html','w',encoding='utf-8').write(src)
h = src
print('assets:', re.findall(r'(?:src|href)="([^"]+)"', src)[:25])
def rep(a,b,c=0):
    global h
    h = h.replace(a,b) if c==0 else h.replace(a,b,c)
rep('src="/', 'src="https://bilalquran.com/')
rep("src='/", "src='https://bilalquran.com/")
rep('href="/', 'href="https://bilalquran.com/')
rep("href='/", "href='https://bilalquran.com/")
rep('src="assets/', 'src="https://bilalquran.com/assets/')
rep('href="assets/', 'href="https://bilalquran.com/assets/')
rep('url(/', 'url(https://bilalquran.com/')
rep('url(assets/', 'url(https://bilalquran.com/assets/')
rep('From the first letter to a full ayah.', "Ijazah in Hafs 'an 'Asim \u00b7 30+ students taught one-to-one across Canada, Australia, the US, Turkey, and the UK", 1)
rep('Quran and Arabic, taught properly.', 'From the first letter to a full ayah.')
rep("Arabic, Quran, Tajweed and Islamic studies teacher. Al-Azhar graduate. Ijazahs in Hafs 'an 'Asim, Tuhfat al-Atfal and Al-Jazariyyah.", "I'm Bilal Mohamed, a student at Al-Azhar University in Cairo. I teach Arabic reading, Qur'an with tajweed, and Islamic studies to non-Arabic speakers \u2014 one-to-one online, in English.")
rep('Request a free 30-minute trial', 'Book your free 30-minute trial')
rep('See packages', 'See prices')
rep('href="#packages"', 'href="#prices"')
rep('Quran &amp; Arabic teacher \u00b7 Al-Azhar graduate', "Bilal Mohamed \u00b7 Qur'an, Tajweed &amp; Arabic Reading Teacher")
rep('Al-Azhar graduate in Arabic and Islamic studies', 'Student at Al-Azhar University in Cairo')
rep("Ijazahs in Hafs 'an 'Asim, Tuhfat al-Atfal and Al-Jazariyyah", "Ijazah in Hafs 'an 'Asim with a connected sanad; ijazahs in Tuhfat al-Atfal and Al-Jazariyyah")
rep('Over a year teaching students from Canada to Australia', '30+ students taught one-to-one across Canada, Australia, the US, Turkey, and the UK. Every lesson plan is built around each student\'s goal')
h = re.sub(r'(THE TEACHER.*?<h[12][^>]*>)\s*Bilal\s*(</h[12]>)', r'\1Meet your teacher\2', h, count=1, flags=re.S|re.I)
rep('Meet on Zoom', 'Start your plan')
rep('Pick a package and a time', 'Book your free trial')
rep('Send the request', 'Meet on Zoom for 30 minutes')
rep('Cairo \u00b7 GMT+2', 'Select your time zone')
rep('Cairo \u00b7 GMT+3', 'Select your time zone')
rep('\u00a9', "Alif to Ayah \u2014 Qur'an, Tajweed &amp; Arabic Reading with Bilal Mohamed<br>\u00a9", 1)
rep('Al-Azhar graduate in Arabic and Islamic studies', 'student at Al-Azhar University in Cairo')
rep('Al-Azhar graduate', 'student at Al-Azhar University in Cairo')
rep('Over a year teaching', 'Teaching')
S = '<section id="%s" style="max-width:1100px;margin:0 auto;padding:56px 20px;color:#f5efe0">'
H = '<p style="color:#d8a94e;letter-spacing:.25em;font-size:13px;font-weight:700">%s</p><h2 style="font-size:34px;line-height:1.15;margin:10px 0 18px;color:#fff">%s</h2>'
C = '<div style="background:#111a30;border:1px solid #26345a;border-radius:18px;padding:22px;margin:14px 0"><h3 style="color:#fff;margin:0 0 8px;font-size:20px">%s</h3><p style="color:#c7cede;line-height:1.6;margin:0">%s</p></div>'
who = (S%'who') + (H % ('WHO IT IS FOR','Who these lessons are for')) + (C % ('Children','Boys and girls learning to read Arabic and the Qur\'an. For children under 6, a parent joins the lesson.')) + (C % ('Adult brothers','Adult brothers who want to read the Qur\'an correctly, memorise, or study Islam in a structured way.')) + (C % ('Ijazah students','Students who already recite and want an ijazah in Hafs \'an \'Asim with a connected sanad.')) + (C % ('New Muslims &amp; non-Arabic speakers','No Arabic is needed to start. Lessons are explained in English, step by step.')) + '</section>'
policy = (S%'policy') + (H % ('LESSON POLICY','Lesson policy')) + (C % ('Simple, fair terms','Your first 30-minute trial is free; after the trial, lessons are prepaid. Reschedule or arrange a makeup lesson with at least 1 hour\'s notice. Cancelling within 1 hour counts as a completed lesson. Your package stays valid for the duration of your course. If you stop, unused lessons are refunded.')) + '</section>'
subjects = (S%'lessons') + (H % ('LESSONS','What I teach')) + (C % ('1. Arabic Reading \u2014 From Zero to Full Reading','My specialty. Using the Noor Al-Bayan curriculum, you learn the Arabic letters and their sounds, then join them step by step until you can read full words and verses of the Qur\'an on your own.')) + (C % ('2. Qur\'an &amp; Tajweed \u2014 All Levels','Reading, recitation and memorisation with correct tajweed, from your first surah to advanced correction.')) + (C % ('3. Ijazah Track \u2014 $12/hour','Recite the Qur\'an with tajweed and work towards an ijazah in Hafs \'an \'Asim with a connected sanad.')) + (C % ('4. Islamic Studies','Usul al-din, fiqh, hadith, tafsir, seerah, and stories of the prophets \u2014 with materials chosen for your level and goal.')) + '</section>'
faq_items = [('Do I need to know Arabic before I start?','No. Starting from zero, we use the Noor Al-Bayan curriculum, from the first letter to full reading.'),('How are lessons held, and in what language?','One-to-one on Zoom, in English. For children under 6, a parent joins the lesson.'),('Can I join from my country and time zone?','Yes \u2014 students in Canada, Australia, the US, Turkey, and the UK. Availability is 5:00 p.m.\u20134:30 a.m. Cairo, every day except Monday; select your time zone when booking.'),('Is the trial really free?','Yes. Your first 30-minute trial is free and no card is required.'),('How do I pay?','Lessons are paid in advance in USD; payment details are shared on WhatsApp.'),('What if I need to move a lesson?','Reschedule or arrange a makeup with at least 1 hour\'s notice; cancelling within 1 hour counts as a completed lesson.'),('What if I stop?','Unused lessons are refunded.'),('Do you teach children?','Yes, boys and girls. For children under 6, a parent joins.'),('What is the ijazah track?','Recite with tajweed towards an ijazah in Hafs \'an \'Asim with a connected sanad \u2014 $12/hour.')]
faq = (S%'faq') + (H % ('QUESTIONS','Before you book')) + ''.join('<details style="background:#111a30;border:1px solid #26345a;border-radius:16px;padding:18px 20px;margin:12px 0"><summary style="color:#fff;font-weight:700;cursor:pointer">'+q+'</summary><p style="color:#c7cede;line-height:1.6">'+a+'</p></details>' for q,a in faq_items) + '</section>'
avail = (S%'availability') + (H % ('AVAILABILITY','When lessons run')) + (C % ('5:00 p.m.\u20134:30 a.m. Cairo time','Every day except Monday. Regular lessons are $8/hour pro-rata ($4 for 30 minutes, $6 for 45 minutes, $12 for 90 minutes); the ijazah track is $12/hour. Prices are in USD and payment details are shared on WhatsApp.')) + '</section>'
def find_ci(marker):
    m = re.search(re.escape(marker), h, re.I)
    print('marker', marker, bool(m))
    return m.start() if m else -1
def section_span(marker):
    i = find_ci(marker)
    if i < 0: return None
    j = h.rfind('<section', 0, i)
    k = h.find('</section>', i)
    if j < 0 or k < 0: return None
    return (j, k + len('</section>'))
def insert_before(marker, block):
    global h
    sp = section_span(marker)
    if sp: h = h[:sp[0]] + block + h[sp[0]:]
def replace_section(marker, block):
    global h
    sp = section_span(marker)
    if sp: h = h[:sp[0]] + block + h[sp[1]:]
replace_section('Three ways to start', subjects)
insert_before('Three simple steps', who)
insert_before('charged by the minute', avail)
replace_section('Before you book', faq)
insert_before('Request a lesson in three steps', policy)
rep('Request a lesson in three steps', 'Book your free 30-minute trial')
idx = h.rfind('>Contact<')
if idx > 0:
    astart = h.rfind('<a', 0, idx)
    if astart > 0:
        link = h[astart:idx].replace('href="#contact"','href="#faq"').replace("href='#contact'","href='#faq'")
        h = h[:astart] + link + '>FAQ</a>' + h[astart:]
        print('FAQ nav added')
extra = '<style>nav[aria-label="App"]{grid-template-columns:repeat(5,1fr)!important}section{scroll-margin-top:90px}</style>'
h = h.replace('</body>', extra + '</body>', 1) if '</body>' in h else h + extra
os.makedirs('v2', exist_ok=True)
open('v2/index.html','w',encoding='utf-8').write(h)
print('written', len(h), 'original', len(src), 'forbidden', h.count('Al-Azhar graduate'), h.count('Over a year teaching'))

h = open('v2/index.html',encoding='utf-8').read()
h = h.replace('Over a year teaching, students who started from zero now read on their own', '30+ students taught one-to-one across Canada, Australia, the US, Turkey, and the UK. Every lesson plan is built around each student goal')
h = re.sub(r'Ijazahs in Hafs.{0,30}Asim, Tuhfat', "Ijazah in Hafs 'an 'Asim with a connected sanad; ijazahs in Tuhfat", h)
if 'Who these lessons are for' not in h:
    i = h.find('id="how"')
    j = h.rfind('<section', 0, i) if i > 0 else -1
    print('who insert at', i, j)
    if j > 0: h = h[:j] + who + h[j:]
faqfix = '<script>document.querySelectorAll(\'a[href="#faq"]\').forEach(function(a){a.addEventListener(\'click\',function(e){e.preventDefault();var t=document.getElementById(\'faq\');if(t){t.scrollIntoView({behavior:\'smooth\'});}});});</script>'
h = h.replace('</body>', faqfix + '</body>', 1)
open('v2/index.html','w',encoding='utf-8').write(h)
print('patched', 'Who these lessons are for' in h, h.count('Al-Azhar graduate'), h.count('Over a year'))

h = open('v2/index.html',encoding='utf-8').read()
h = h.replace("Ijazah in Hafs 'an 'Asim, and ijazahs in Tuhfat", "Ijazah in Hafs 'an 'Asim with a connected sanad, and ijazahs in Tuhfat")
h = h.replace('Teaching, students who started at zero now reciting with Tajweed', '30+ students in Canada, Australia, the US, Turkey, and the UK; every lesson plan is built around each student goal')
faqfix2 = '<script>document.querySelectorAll(\'a[href="#faq"]\').forEach(function(a){a.removeAttribute(\'data-tab\');a.addEventListener(\'click\',function(e){e.preventDefault();e.stopPropagation();e.stopImmediatePropagation();var t=document.getElementById(\'faq\');if(t){window.scrollTo({top:t.getBoundingClientRect().top+window.scrollY-80,behavior:\'smooth\'});}},true);});</script>'
h = h.replace('</body>', faqfix2 + '</body>', 1)
open('v2/index.html','w',encoding='utf-8').write(h)
print('patched2')

h = open('v2/index.html',encoding='utf-8').read()
faqfix3 = '<script>document.querySelectorAll(\'a[href="#faq"]\').forEach(function(a){a.addEventListener(\'click\',function(e){e.preventDefault();e.stopPropagation();function go(){var t=document.getElementById(\'faq\');if(t){t.scrollIntoView();window.scrollBy(0,-80);}}go();setTimeout(go,500);setTimeout(go,1200);},true);});</script>'
h = h.replace('</body>', faqfix3 + '</body>', 1)
open('v2/index.html','w',encoding='utf-8').write(h)
print('patched3')

h = open('v2/index.html',encoding='utf-8').read()
print('sections in src:', re.findall(r'<section[^>]*>', src))
print('faq present:', 'Do I need to know Arabic' in h, h.count('id="faq"'))
if 'Do I need to know Arabic' not in h:
    i = h.lower().find('questions before booking')
    j = h.rfind('<section', 0, i) if i > 0 else -1
    print('faq insert at', i, j)
    if j > 0: h = h[:j] + faq + h[j:]
open('v2/index.html','w',encoding='utf-8').write(h)
print('patched4 faq now', 'Do I need to know Arabic' in h)

h = open('v2/index.html',encoding='utf-8').read()
faqfix5 = '<script>document.querySelectorAll(\'a[href="#faq"]\').forEach(function(a){a.addEventListener(\'click\',function(e){e.preventDefault();e.stopPropagation();function go(){var s=[].slice.call(document.querySelectorAll(\'summary\')).filter(function(x){return x.textContent.indexOf(\'Do I need to know Arabic\')>-1;})[0];if(s){s.scrollIntoView();window.scrollBy(0,-160);}}go();setTimeout(go,600);setTimeout(go,1400);},true);});</script>'
h = h.replace('</body>', faqfix5 + '</body>', 1)
open('v2/index.html','w',encoding='utf-8').write(h)
print('patched5')

h = open('v2/index.html',encoding='utf-8').read()
faqfix6 = '<script>document.addEventListener(\'click\',function(e){var a=e.target.closest?e.target.closest(\'a[href="#faq"]\'):null;if(!a)return;e.preventDefault();e.stopPropagation();e.stopImmediatePropagation();function go(){var s=[].slice.call(document.querySelectorAll(\'summary\')).filter(function(x){return x.textContent.indexOf(\'Do I need to know Arabic\')>-1;})[0];if(s){s.scrollIntoView();window.scrollBy(0,-160);}}go();setTimeout(go,600);setTimeout(go,1400);},true);</script>'
h = h.replace('</body>', faqfix6 + '</body>', 1)
open('v2/index.html','w',encoding='utf-8').write(h)
print('patched6')

h = open('v2/index.html',encoding='utf-8').read()
h = re.sub(r'<script>document\.querySelectorAll\(\'a\[href="#faq"\]\'\).*?</script>', '', h, flags=re.S)
h = re.sub(r'<script>document\.addEventListener\(\'click\',function\(e\)\{var a=e\.target\.closest.*?</script>', '', h, flags=re.S)
open('v2/index.html','w',encoding='utf-8').write(h)
print('patched7 faqfix scripts left', h.count('#faq'))

h = open('v2/index.html',encoding='utf-8').read()
h = re.sub(r'<section id="faq".*?</section>', '', h, flags=re.S)
faq2 = faq.replace('id="faq"', 'id="faq-questions"')
h = h.replace('href="#faq"', 'href="#faq-questions"')
anchor = h.rfind('<nav')
if anchor < 0: anchor = h.rfind('</main>')
if anchor < 0: anchor = h.rfind('</body>')
print('faq2 insert anchor', anchor)
h = h[:anchor] + faq2 + h[anchor:]
faqfix8 = '<script>document.addEventListener(\'click\',function(e){var a=e.target.closest?e.target.closest(\'a[href="#faq-questions"]\'):null;if(!a)return;e.preventDefault();e.stopPropagation();e.stopImmediatePropagation();function go(){var t=document.getElementById(\'faq-questions\');if(t){window.scrollTo(0,t.getBoundingClientRect().top+window.scrollY-84);}}go();setTimeout(go,400);setTimeout(go,1000);},true);</script>'
h = h.replace('</body>', faqfix8 + '</body>', 1)
open('v2/index.html','w',encoding='utf-8').write(h)
print('patched8 faq-questions', h.count('faq-questions'))

h = open('v2/index.html',encoding='utf-8').read()
if 'Alif to Ayah \u2014' not in h:
    foot = '<footer style="text-align:center;padding:36px 20px 110px;color:#c7cede"><p><strong style="color:#fff">Alif to Ayah \u2014 Qur\'an, Tajweed &amp; Arabic Reading with Bilal Mohamed</strong></p><p><a style="color:#d8a94e" href="https://instagram.com/alif_to_ayah">Instagram @alif_to_ayah</a></p></footer>'
    anchor = h.rfind('<nav')
    h = h[:anchor] + foot + h[anchor:] if anchor > 0 else h + foot
open('v2/index.html','w',encoding='utf-8').write(h)
print('patched9 footer')

# patched10: Bilal approved a 6:00 p.m. Cairo start; booking config stays at 18:00.
# teacher.jpg (1200x1500) contains his full head; anchor the mobile crop to the top so it is never cut off.
h = open('v2/index.html',encoding='utf-8').read()
h = h.replace('5:00 p.m.', '6:00 p.m.')
photo_css = '<style id="teacher-photo-fix">.teacher-photo img{object-position:50% 0%}@media (max-width:820px){.teacher-photo{aspect-ratio:4/5 !important;overflow:hidden}.teacher-photo img{display:block;width:100% !important;height:100% !important;object-fit:cover !important;object-position:50% 0% !important}}</style>'
h = h if 'teacher-photo-fix' in h else h.replace('</head>', photo_css + '</head>', 1)
open('v2/index.html','w',encoding='utf-8').write(h)
print('patched10 6pm', h.count('6:00 p.m.'), '5pm left', h.count('5:00 p.m.'), 'photo fix', 'teacher-photo-fix' in h)

# patched11: fix typo "an student" -> "a student".
h = open('v2/index.html', encoding='utf-8').read()
h = h.replace('an student', 'a student')
open('v2/index.html', 'w', encoding='utf-8').write(h)
print('patched11 a student', h.count('a student'), 'an student left', h.count('an student'))

# patched12: Contact links must land on #contact in one tap (same approach as faqfix8).
# The native anchor stops short at the booking widget on the first tap because
# layout above #contact shifts during the smooth scroll; recalculating the
# target after short delays lands on the contact section directly.
h = open('v2/index.html', encoding='utf-8').read()
contactfix = '<script id="contactfix">document.addEventListener(\'click\',function(e){var a=e.target.closest?e.target.closest(\'a[href="#contact"]\'):null;if(!a)return;var t=document.getElementById(\'contact\');if(!t)return;e.preventDefault();e.stopPropagation();function go(){window.scrollTo({top:t.getBoundingClientRect().top+window.scrollY-84,behavior:\'smooth\'})}go();setTimeout(go,400);setTimeout(go,1000);},true);</script>'
h = h if 'id="contactfix"' in h else h.replace('</body>', contactfix + '</body>', 1)
open('v2/index.html', 'w', encoding='utf-8').write(h)
print('patched12 contactfix', h.count('contactfix'))
# patched13: logical section order (Bilal approved): what I teach -> who it is
# for -> teacher photo/about -> packages, instead of packages first. Section
# blocks are sliced between their opening tags, so ids/anchors move with them
# and all original markup, texts and styles are preserved exactly.
h = open('v2/index.html', encoding='utf-8').read()
order_ids = ['packages', 'teacher', 'lessons', 'who', 'availability']
matches = {sid: re.search(r'<section[^>]*\bid="' + sid + '"', h) for sid in order_ids}
if all(matches.values()) and [matches[s].start() for s in order_ids] == sorted(m.start() for m in matches.values()):
    starts = {sid: matches[sid].start() for sid in order_ids}
    blocks = {
        'packages': h[starts['packages']:starts['teacher']],
        'teacher': h[starts['teacher']:starts['lessons']],
        'lessons': h[starts['lessons']:starts['who']],
        'who': h[starts['who']:starts['availability']],
    }
    h = h[:starts['packages']] + blocks['lessons'] + blocks['who'] + blocks['teacher'] + blocks['packages'] + h[starts['availability']:]
open('v2/index.html', 'w', encoding='utf-8').write(h)
print('patched13 section order', re.findall(r'<section[^>]*\bid="([^"]+)"', h))

# patched14: hero headline = "From Alif to Ayah" in the original hero font
# (Poppins, as in styles.css h1), with the smaller subline directly under it:
# "Qur'an and Arabic, taught properly." in the same font family/weight.
# The old eyebrow repeated the new headline, so it is dropped; the rest of
# the hero copy, CTAs and design are untouched.
h = open('v2/index.html', encoding='utf-8').read()
if 'hero-subline' not in h:
    h = re.sub(r'<p class="eyebrow[^"]*">\s*From Alif to Ayah\s*</p>\s*', '', h, count=1, flags=re.I)
    h = re.sub(r'(<h1[^>]*>).*?(</h1>)', r'\1From Alif to Ayah\2<p class="hero-subline">Qur\'an and Arabic, taught properly.</p>', h, count=1, flags=re.S)
    hero_css = '<style id="hero-headline-fix">.hero h1{font-family:Poppins,system-ui,sans-serif}.hero-subline{font-family:Poppins,system-ui,sans-serif;font-weight:600;font-size:clamp(1.25rem,5vw,1.75rem);line-height:1.3;letter-spacing:-.01em;color:var(--gold-light,#e8c877);margin:-.35rem 0 1.1rem}</style>'
    h = h.replace('</head>', hero_css + '</head>', 1)
open('v2/index.html', 'w', encoding='utf-8').write(h)
print('patched14 hero headline', h.count('From Alif to Ayah'), 'subline', h.count('hero-subline'))

# patched15: hero eyebrow markup wraps the text in a span, so patched14 did
# not drop the duplicated "FROM ALIF TO AYAH" eyebrow, and its regex
# replacement left a literal backslash in "Qur\'an". Fix both, and remove a
# duplicated FAQ tab (the live tab bar already has one) so the mobile tab
# bar keeps five items and Contact stays fully visible/tappable.
h = open('v2/index.html', encoding='utf-8').read()
h = re.sub(r'<p class="eyebrow[^"]*">.*?FROM ALIF TO AYAH.*?</p>\s*', '', h, count=1, flags=re.I | re.S)
h = h.replace("Qur\\'an", "Qur'an")
tabbar_at = h.find('<nav class="tabbar"')
if tabbar_at != -1:
    head, tail = h[:tabbar_at], h[tabbar_at:]
    faq_tabs = list(re.finditer(r'<a[^>]*href="#faq"[^>]*>.*?</a>', tail, flags=re.S))
    for dup in reversed(faq_tabs[1:]):
        tail = tail[:dup.start()] + tail[dup.end():]
    h = head + tail
open('v2/index.html', 'w', encoding='utf-8').write(h)
print('patched15 eyebrow left', h.count('FROM ALIF TO AYAH'), 'backslash left', h.count("Qur\\'an"), 'faq tabs', len(re.findall(r'href="#faq"', h)))
# patched16: the live page now already contains the Availability section
# and an FAQ tab, so the older insertions duplicated both. Remove the
# second Availability section block and any extra FAQ tab in the tab bar.
h = open('v2/index.html', encoding='utf-8').read()
section_tags = list(re.finditer(r'<section[^>]*\bid="([^"]+)"', h))
avail = [m for m in section_tags if m.group(1) == 'availability']
for dup in reversed(avail[1:]):
    following = [m.start() for m in section_tags if m.start() > dup.start()]
    end = following[0] if following else h.find('</main>', dup.start())
    h = h[:dup.start()] + h[end:]
tabbar_at = h.find('<nav class="tabbar"')
if tabbar_at != -1:
    head, tail = h[:tabbar_at], h[tabbar_at:]
    faq_tabs = list(re.finditer(r'<a[^>]*href="#faq(?:-questions)?"[^>]*>.*?</a>', tail, flags=re.S))
    for dup in reversed(faq_tabs[1:]):
        tail = tail[:dup.start()] + tail[dup.end():]
    h = head + tail
open('v2/index.html', 'w', encoding='utf-8').write(h)
print('patched16 availability count', h.count('id="availability"'), 'section order', re.findall(r'<section[^>]*\bid="([^"]+)"', h))
