#!/usr/bin/env python3
"""Builds kipjuniper.com: home, one page per book, free pages, privacy, 404, sitemap, robots, llms.txt."""
import json, os, html, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://kipjuniper.com'
TODAY = datetime.date.today().isoformat()
PIXEL_ID = open(os.path.join(ROOT, 'tools', 'pixel_id.txt')).read().strip() if os.path.exists(os.path.join(ROOT, 'tools', 'pixel_id.txt')) else ''
IG = 'https://www.instagram.com/hazelandjasperbooks/'
FB = 'https://www.facebook.com/profile.php?id=61597499217147'
ETSY = 'https://kipjuniperstudio.etsy.com'
FORM_WISH = open(os.path.join(ROOT,'tools','form_wish.txt')).read().strip() if os.path.exists(os.path.join(ROOT,'tools','form_wish.txt')) else ''
FORM_NEWS = open(os.path.join(ROOT,'tools','form_news.txt')).read().strip() if os.path.exists(os.path.join(ROOT,'tools','form_news.txt')) else ''
e = html.escape

AUTH = {
 'Jasper Fernley': 'Writes the Explorer Club books about real animals and the Dino-Quest Club chapter books.',
 'Hazel Northwood': 'Makes cute, cozy colouring books with bold, thick lines for small hands.',
}

# fmt: 'ebook' or 'print'
BOOKS = [
 dict(k='trex', slug='t-rex-tracking-trail', fmt='ebook', series='dq', n=1, asin='B0HWYXYXSY',
      t='The T-Rex Tracking Trail', a='Jasper Fernley', age='Ages 6 to 9',
      d='Leo and Maya follow a real T. rex trail 66 million years in the past. Short chapters with pictures.',
      long='Leo and Maya find a strange compass in Grandpa\'s attic, and it pulls them 66 million years into the past. To get home, they have to follow the tracks of a real Tyrannosaurus rex through a Cretaceous forest. The chapters are short, the pictures help early readers keep going, and every dinosaur fact in the story is real.',
      pts=['Short chapters, good for reading aloud at bedtime or reading alone','Real dinosaur science woven into the adventure','Book 1 of the Dino-Quest Club series','Ends with a link to the next adventure']),
 dict(k='sea', slug='mystery-of-the-giant-sea-monsters', fmt='ebook', series='dq', n=2, asin='B0HWZMJQL1',
      t='Mystery of the Giant Sea Monsters', a='Jasper Fernley', age='Ages 6 to 9',
      d='A raft trip across a prehistoric ocean full of giant sea reptiles.',
      long='The compass glows again, and this time Leo and Maya land on a beach at the edge of a prehistoric sea. They build a raft and cross waters full of mosasaurs, plesiosaurs and giant sea turtles. Kids learn what really lived in the oceans when dinosaurs walked the land.',
      pts=['Mosasaurs, plesiosaurs and giant sea turtles, all real','Short chapters with pictures','Book 2 of the Dino-Quest Club series','Can be read on its own']),
 dict(k='sky', slug='flight-of-the-sky-giants', fmt='ebook', series='dq', n=3, asin='B0HWZSDJ11',
      t='Flight of the Sky Giants', a='Jasper Fernley', age='Ages 6 to 9',
      d='Helping a baby pterosaur get home, and learning that kindness is a superpower.',
      long='High on a cliff, Leo and Maya find a lost baby pterosaur. Getting it back to its colony means climbing, gliding and dodging a hungry hunter, and finding out that pterosaurs were not dinosaurs at all. A warm story about courage, kindness and real prehistoric flyers.',
      pts=['Pterosaurs like Quetzalcoatlus, with real facts','A gentle story about kindness and courage','Book 3 of the Dino-Quest Club series','Short chapters with pictures']),
 dict(k='b4', slug='the-stegosaurus-secret', fmt='ebook', series='dq', n=4, asin='B0HY1HH747', flag='New',
      t='The Stegosaurus Secret', a='Jasper Fernley', age='Ages 6 to 9',
      d='A lost baby Stegosaurus, a prowling Allosaurus, and a lesson about honesty in the Jurassic jungle.',
      long='Grandpa\'s Fossil Compass glows green, and Leo and Maya land 150 million years ago in the fern jungles of the Late Jurassic. Leo rushes ahead and scares a baby Stegosaurus named Bramble away from its herd. To get Bramble home past giant Brachiosaurus and a stalking Allosaurus, Leo has to own up to his mistake, slow down and listen.',
      pts=['10 short chapters with a picture at the start of each','Real facts about Stegosaurus, its plates and its spiky tail','A gentle story about honesty and listening','Book 4 of the Dino-Quest Club series']),
 dict(k='b5', slug='escape-from-ice-age-island', fmt='ebook', series='dq', n=5, asin='B0HY1HSMT1', flag='New',
      t='Escape from Ice Age Island', a='Jasper Fernley', age='Ages 6 to 9',
      d='The series finale: woolly mammoths, a giant ground sloth and a rising Ice Age river.',
      long='The last symbol on the Fossil Compass glows icy blue and sends Leo and Maya 20,000 years back to the Ice Age. Spring floods are turning their valley into an island, and they team up with a gentle giant ground sloth and a woolly mammoth herd to find a way out, while a saber-toothed cat watches from the cliffs. Everything they learned in Books 1 to 4 comes together in the finale.',
      pts=['The series finale','Real facts about woolly mammoths, ground sloths and saber-toothed cats','A story about teamwork, courage and kindness','Book 5 of the Dino-Quest Club series']),
 dict(k='real', slug='dinosaur-coloring-book', fmt='print', series='ex', asin='B0HSL7NTP3', flag='Best seller',
      t='Dinosaur Coloring Book', a='Jasper Fernley', age='Ages 4 to 8',
      d='50 real dinosaurs to colour, each with its name, size and a fun fact.',
      long='Fifty real dinosaurs, from T. rex and Triceratops to lesser-known favourites, drawn true to life for kids to colour. Every page shows the dinosaur\'s name, how big it was and a fun fact, so colouring time turns into learning time. One picture per page, so markers don\'t ruin the next drawing.',
      pts=['50 real dinosaurs with names, sizes and facts','One picture per page','Large 8.5 x 11 inch paperback','Good for home, car trips and quiet time']),
 dict(k='big', slug='dinosaur-big-activity-book', fmt='print', series='ex', asin='B0HX228XZ3', flag='New',
      t='Dinosaur Big Activity Book', a='Jasper Fernley', age='Ages 4 to 8',
      d='88 pages of mazes, word searches, dot-to-dot, colour by number and spot the difference.',
      long='A big book of dinosaur puzzles and games: mazes, word searches, dot-to-dot, colour by number, spot the difference and plain colouring pages. Answers are in the back. It keeps kids busy on rainy days, long drives and flights.',
      pts=['88 pages of mixed dinosaur activities','Mazes, word searches, dot-to-dot, colour by number','Answer key in the back','Large 8.5 x 11 inch paperback']),
 dict(k='activity', slug='dinosaur-activity-book', fmt='print', series='ex', asin='B0HVZBS6NS',
      t='Dinosaur Activity Book', a='Jasper Fernley', age='Ages 4 to 8',
      d='Mazes, dot-to-dot and colouring pages with fun facts, for home and travel.',
      long='Mazes, dot-to-dot puzzles and colouring pages, all about dinosaurs, with a fun fact to read along the way. A good first activity book for kids who are just starting puzzles.',
      pts=['Mazes, dot-to-dot and colouring pages','Dinosaur facts throughout','Easy enough for beginners','Large 8.5 x 11 inch paperback']),
 dict(k='sharks', slug='sharks-and-ocean-animals-coloring-book', fmt='print', series='ex', asin='B0HSRL18SC',
      t='Sharks & Ocean Animals Coloring Book', a='Jasper Fernley', age='Ages 4 to 8',
      d='50 real sea creatures to colour, with names, sizes and facts.',
      long='Great white sharks, hammerheads, whales, octopuses, sea turtles and more: fifty real ocean animals drawn for kids to colour. Each page has the animal\'s name, size and a fact kids can share at the dinner table.',
      pts=['50 real sharks and sea animals','Names, sizes and fun facts on every page','One picture per page','Large 8.5 x 11 inch paperback']),
 dict(k='bugs', slug='bugs-and-insects-coloring-book', fmt='print', series='ex', asin='B0HV4ZKZ2X',
      t='Bugs & Insects Coloring Book', a='Jasper Fernley', age='Ages 4 to 8',
      d='50 real bugs, butterflies, beetles and spiders to colour.',
      long='A field guide kids can colour: fifty real butterflies, beetles, bees, ants, dragonflies and spiders, each with its name and a fact. Good for nature lovers and for taking outside on a bug hunt.',
      pts=['50 real bugs, butterflies and spiders','A fact on every page','One picture per page','Large 8.5 x 11 inch paperback']),
 dict(k='cozy', slug='cozy-dinosaurs-coloring-book', fmt='print', series='kj', asin='B0HSL7NLD3',
      t='Cozy Dinosaurs Coloring Book', a='Hazel Northwood', age='Ages 4 to 8',
      d='50 cute, bold and easy dinosaurs with a fun fact on every page.',
      long='Fifty chubby, smiling dinosaurs doing cozy things: baking, reading, napping and playing. Thick lines and big shapes make them easy to colour, and every page has a short dinosaur fact plus a tip for grown-ups.',
      pts=['50 cute dinosaur pictures with bold lines','A fun fact and a grown-up tip on every page','Colour test pages so markers don\'t bleed onto the next picture','Large 8.5 x 11 inch paperback']),
 dict(k='bold', slug='bold-and-easy-dinosaur-coloring-book', fmt='print', series='kj', asin='B0HVHPLNZK', flag='Toddlers',
      t='Bold & Easy Dinosaur Coloring Book', a='Hazel Northwood', age='Ages 2 to 4',
      d='Big, simple shapes with thick lines for little hands.',
      long='Made for toddlers and preschoolers: big, simple dinosaurs with extra-thick lines and almost no small details, so little hands can stay inside the picture and feel proud of what they made.',
      pts=['Extra-thick lines and big shapes','One simple dinosaur per page','Made for ages 2 to 4','Large 8.5 x 11 inch paperback']),
 dict(k='mom', slug='i-love-you-mom-coloring-book', fmt='print', series='kj', asin='B0HW9TWYTB',
      t='I Love You, Mom Coloring Book', a='Hazel Northwood', age='Ages 4 to 8',
      d='50 cozy mama and baby animal pictures. A sweet gift for Mom.',
      long='Fifty sweet pictures of mama and baby animals: bears, bunnies, elephants, penguins and more. Kids can colour a page together with Mom, or colour one as a gift for Mother\'s Day or her birthday.',
      pts=['50 mama and baby animal pictures','Good gift for Mother\'s Day and birthdays','Bold, easy lines','Large 8.5 x 11 inch paperback']),
 dict(k='valentine', slug='cozy-valentine-friends-coloring-book', fmt='print', series='kj', asin='B0HSRK9H9F',
      t='Cozy Valentine Friends', a='Hazel Northwood', age='Ages 4 to 8',
      d='Hearts, hugs and friendly animals for Valentine\'s Day.',
      long='Hearts, hugs, cards and cupcakes with friendly animals, ready for Valentine\'s Day colouring at home or in class. A sweet, screen-free gift in place of candy.',
      pts=['Valentine\'s Day pictures with cute animals','Bold, easy lines','Classroom friendly','Large 8.5 x 11 inch paperback']),
 dict(k='spring', slug='cozy-spring-rainbows-st-patricks-day-coloring-book', fmt='print', series='kj', asin='B0HTD5RCY4',
      t='Cozy Spring Rainbows & St. Patrick\'s Day', a='Hazel Northwood', age='Ages 4 to 8',
      d='Rainbows, clovers and spring animals to colour.',
      long='Rainbows, four-leaf clovers, pots of gold, rain boots and spring animals. A bright book for St. Patrick\'s Day and the first warm weeks of spring.',
      pts=['St. Patrick\'s Day and spring pictures','Rainbows that use every crayon in the box','Bold, easy lines','Large 8.5 x 11 inch paperback']),
 dict(k='easter', slug='cozy-easter-bunnies-coloring-book', fmt='print', series='kj', asin='B0HTDCQ38T',
      t='Cozy Easter Bunnies & Friends', a='Hazel Northwood', age='Ages 4 to 8',
      d='Bunnies, chicks and Easter eggs for the spring break basket.',
      long='Bunnies, chicks, lambs and baskets full of Easter eggs to decorate. A screen-free Easter basket filler that lasts longer than chocolate.',
      pts=['Easter bunnies, chicks and eggs','Easter basket filler','Bold, easy lines','Large 8.5 x 11 inch paperback']),
 dict(k='kip', slug='the-night-kip-couldnt-sleep', fmt='ebook', series='st', soon=True,
      t="The Night Kip Couldn't Sleep", a='Hazel Northwood', age='Ages 3 to 6',
      d='A calming bedtime story about listening, breathing and falling asleep.',
      long='The wind goes whoosh, the rain barrel goes plip, plop, and Kip the fox can\'t sleep. Then Juniper the bunny teaches him the quiet game: find a sound, tell it goodnight, and listen for something quieter. A bedtime book that gets softer as you read it, all the way to the last "Shhh."',
      pts=['A calm, gentle story with nothing scary', 'Soft pictures that get darker toward the end', 'A quiet game to play after lights out']),
 dict(k='stomp', slug='stomp-little-dinosaur', fmt='ebook', series='st', soon=True,
      t='Stomp, Little Dinosaur!', a='Jasper Fernley', age='Ages 2 to 4',
      d='A move-along story for toddlers: stomp, swish, stretch, roar and tiptoe.',
      long='Tully the baby Triceratops has a move for every page, and he wants you to join in. There are big wiggles at the start, then slow breaths and a hug at the end. Just right for storytime, rainy days and the last stomp before bed.',
      pts=['Stomp, swish, stretch, jump, shake, roar, tiptoe and turn', 'Starts big and wiggly, ends slow and cuddly', 'One question on every page for your child to answer']),
 dict(k='scarf', slug='where-is-kips-scarf', fmt='ebook', series='st', soon=True,
      t="Where Is Kip's Scarf?", a='Hazel Northwood', age='Ages 2 to 4',
      d='A search and find story for toddlers, with animals and colours to spot.',
      long="Kip the fox woke up with a cold neck. His green scarf is gone! Look under the bed, up in the tree and behind the rock. With Juniper's help, little ones spot animals and colours along the way, and then a surprise that is worth being cold for.",
      pts=['Animals and colours to spot and name', 'A short, repeating line toddlers can say with you', 'A happy surprise and a hug at the end']),
 dict(k='loud', slug='too-loud-for-the-valley', fmt='ebook', series='st', soon=True,
      t='Too Loud for the Valley', a='Jasper Fernley', age='Ages 4 to 7',
      d='A funny dinosaur story about being yourself, with real dinosaur facts.',
      long='Everybody says Honk is too loud for the valley. Too loud at the river. Too loud at nap time. So he tries to be small. Then the fog rolls in, the herd is lost, and only one dinosaur is exactly loud enough.',
      pts=['A funny story about the thing that makes you different', 'Lots of HONKS to read out loud', 'Real Parasaurolophus facts at the back']),
 dict(k='cloud', slug='juniper-and-the-little-grey-cloud', fmt='ebook', series='st', soon=True,
      t='Juniper and the Little Grey Cloud', a='Hazel Northwood', age='Ages 4 to 7',
      d='A gentle story about sad days, good friends and letting it rain.',
      long='One Tuesday, a little grey cloud follows Juniper everywhere. She can\'t shoo it, she can\'t outrun it, and she can\'t hide it under her biggest hat. Then Kip asks one kind question: "Can I sit with you?"',
      pts=['A kind way to talk about sad days', 'No fixing and no "cheer up", just good company', 'Four simple tips for grown-ups at the back']),
 dict(k='bone', slug='the-smallest-bone', fmt='ebook', series='st', soon=True,
      t='The Smallest Bone', a='Jasper Fernley', age='Ages 6 to 8',
      d='A fossil dig story about patience, set in the Alberta badlands.',
      long='Nora has one whole day at a real dinosaur dig, and she plans to find the BIGGEST bone in Alberta. By lunch she has found two rocks. But when she slows right down, she finds something everyone else walked past.',
      pts=['Set on a dinosaur dig in the Alberta badlands', 'A story about slowing down and noticing', 'Real fossil facts at the back']),
]
SERIES = {
 'dq': dict(t='The Dino-Quest Club', who='Chapter books by Jasper Fernley', c='var(--sky)',
            b='Kindle eBooks you read on a Kindle, phone or tablet. Read them in order: each adventure leads into the next. All five books are out now, from the first fossil compass clue to the Ice Age finale. Ages 6 to 9.'),
 'ex': dict(t='Explorer Club', who='Colouring and activity books by Jasper Fernley', c='var(--leaf)',
            b='Printed paperbacks, shipped by Amazon. Real dinosaurs, sharks and bugs, drawn true to life with names, sizes and facts.'),
 'kj': dict(t='Kip & Juniper colouring adventures', who='Colouring books by Hazel Northwood', c='var(--berry)',
            b='Printed paperbacks, shipped by Amazon. Cute characters and bold lines, with a book for every holiday of the year.'),
 'st': dict(t='Picture stories', who='Coming soon, by Hazel Northwood and Jasper Fernley', c='var(--mist)',
            b='Six new picture books to read together: Kip and Juniper stories by Hazel, and little dinosaur stories by Jasper. For ages 2 to 8, on Kindle and in paperback.'),
}
FMT = {'ebook': ('Kindle eBook', 'Kindle eBook: digital, read on a Kindle, phone or tablet', 'Kindle eBook'),
       'print': ('Print book', 'Print book: paperback, shipped to your door', 'Paperback')}
for b in BOOKS: b['url'] = f'/books/{b["slug"]}/'
BY = {b['k']: b for b in BOOKS}
import sys as _s
_s.path.insert(0, os.path.dirname(os.path.abspath(__file__))); _s.dont_write_bytecode = True
from freepages import PRINTABLES, PUZZLES, PZ_KEY, BOOK_FREE
PR = {p['slug']: p for p in PRINTABLES}; PZ = {p['slug']: p for p in PUZZLES}
import hashlib as _h
def V(f):
    try: return _h.md5(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), f),'rb').read()).hexdigest()[:8]
    except Exception: return '1'
import json as _jj, re
STORIES_LIVE = True
STORIES = _jj.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stories.json')))

def head(title, desc, path, img=SITE + '/thumb.jpg', extra_ld=None, typ='website', connect=''):
    if len(title) > 70 and title.endswith(' | Hazel & Jasper'): title = title[:-len(' | Hazel & Jasper')]
    ld = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (extra_ld or []))
    return f'''<!doctype html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' https://connect.facebook.net https://gc.zgo.at; img-src 'self' data: https://www.facebook.com https://kipjuniper.goatcounter.com; connect-src 'self' https://www.facebook.com https://connect.facebook.net https://kipjuniper.goatcounter.com{connect}; style-src 'self' 'unsafe-inline'; font-src 'self'; media-src 'self'; frame-src 'none'; object-src 'none'; base-uri 'self'; form-action 'none'; upgrade-insecure-requests">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="facebook-domain-verification" content="1trw04qd1jboz5yyhee8byetghc2jv">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{path}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:site_name" content="Hazel &amp; Jasper Books">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{img}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:type" content="{typ}">
<meta property="og:locale" content="en_CA">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0E1B33">
<link rel="icon" href="/favicon.png" sizes="64x64">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/fraunces-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/site.css?v={V('site.css')}">
{ld}
<script src="/consent.js?v={V('consent.js')}" defer></script>
<script data-goatcounter="https://kipjuniper.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>
<script src="/track.js?v={V('track.js')}" defer></script>
</head>
'''

def bar():
    return f'''<header class="pagebar">
  <a class="brand" href="/" aria-label="Hazel &amp; Jasper Books, home"><img src="/logo-sm.png" alt="" width="46" height="46"><span>Hazel &amp; Jasper Books</span></a>
  <nav aria-label="Main"><a href="/#books">Books</a>{'<a href="/stories/">Free stories</a>' if STORIES_LIVE else ''}<a href="/vedic-maths-for-kids/">Maths tricks</a><a href="/free-dinosaur-coloring-pages/">Free printables</a><a href="/puzzles/">Puzzles</a><a href="/play/">Dino fun</a></nav>
</header>'''

def footer():
    return f'''<footer>
  <div class="wrap">
    <a href="{IG}" target="_blank" rel="noopener">Instagram</a>
    <a href="{FB}" target="_blank" rel="noopener">Facebook</a>
    <a href="{ETSY}" target="_blank" rel="noopener">Printables on Etsy</a>
    <a href="/free-dinosaur-coloring-pages/">Free coloring pages</a>
    <a href="/puzzles/">Free dinosaur puzzles</a>
    <a href="/about/">About and contact</a>
    <a href="/privacy/">Privacy</a>
    <button class="linkbtn" type="button" data-consent-open>Cookie settings</button>
    <small>© 2026 Hazel &amp; Jasper Books, Winnipeg, Canada. As an Amazon author, we earn royalties when you buy our books.</small>
  </div>
</footer>''' + f'<script src="/motion.js?v={V("motion.js")}" defer></script>' + '''
<div class="consent" id="consent" role="dialog" aria-live="polite" aria-label="Cookie choice">
  <p>May we use a Meta (Facebook) cookie to see which ads bring visitors? It's off unless you allow it. <a href="/privacy/">Privacy</a></p>
  <div class="cta"><button class="btn yes" type="button" data-consent="yes">Allow</button><button class="btn no" type="button" data-consent="no">No thanks</button></div>
</div>'''

from PIL import Image as _Im
def cdim(k, h):
    w0, h0 = _Im.open(os.path.join(ROOT, 'c', k + '.jpg')).size
    return f'width="{round(w0 * h / h0)}" height="{h}"'

def shelf_item(b):
    n = f'<span class="num">{b["n"]}</span>' if b.get('n') else ''
    fl = f'<span class="flag">{e(b["flag"])}</span>' if b.get('flag') else ''
    k = ' k' if b['fmt'] == 'ebook' else ''
    return (f'<a class="book" href="{b["url"]}" data-k="{b["k"]}">{n}{fl}'
            f'<img src="/c/{b["k"]}.jpg" alt="{e(b["t"])} cover, {e(FMT[b["fmt"]][0])} by {e(b["a"])}" loading="lazy" {cdim(b["k"], 250)}>'
            f'<span class="fmt{k}">{"Coming soon" if b.get("soon") else FMT[b["fmt"]][0]}</span></a>')

def book_cards(bs):
    return '<div class="bcards">' + ''.join(
        f'<a class="bcard" href="{b["url"]}"><img src="/c/{b["k"]}.jpg" alt="" loading="lazy" {cdim(b["k"], 258)}>'
        f'<span class="bc-fmt">{FMT[b["fmt"]][0]}</span><b>{e(b["t"])}</b><small>{e(b["age"])} · {e(b["a"])}</small><span class="bc-go">See the book</span></a>' for b in bs) + '</div>'

def free_cards(slugs, kind='p'):
    out = ''
    for s in slugs:
        if kind == 'p': x, u, im = PR[s], f'/printables/{s}/', f'/free/{PR[s]["thumb"]}.jpg'
        else: x, u, im = PZ[s], f'/puzzles/{s}/', None
        go = 'Print it free' if kind == 'p' else 'Play it free'
        out += f'<a class="bcard fcard" href="{u}">' + (f'<img src="{im}" alt="{e(x["alt"])}" loading="lazy" width="200" height="258">' if im else '') + f'<b>{e(x["crumb"])}</b><span class="bc-go">{go}</span></a>'
    return '<div class="bcards fcards">' + out + '</div>'

def secs_html(p):
    return ''.join(f'<h2>{e(h)}</h2><ul>' + ''.join(f'<li>{e(x)}</li>' for x in li) + '</ul>' for h, li in p['secs'])

def org_ld():
    return {"@context": "https://schema.org", "@type": "Organization", "@id": SITE + "/#org",
            "name": "Hazel & Jasper Books", "url": SITE + "/", "logo": SITE + "/logo.png",
            "description": "Independent children's book publisher in Winnipeg, Canada: dinosaur and animal colouring books, activity books and dinosaur chapter books.",
            "address": {"@type": "PostalAddress", "addressLocality": "Winnipeg", "addressRegion": "MB", "addressCountry": "CA"},
            "sameAs": [IG, FB, ETSY]}

def book_ld(b):
    d = {"@context": "https://schema.org", "@type": "Book", "name": b['t'], "url": SITE + b['url'],
         "image": f"{SITE}/c/{b['k']}.jpg", "description": b['long'], "inLanguage": "en",
         "author": {"@type": "Person", "name": b['a']}, "publisher": {"@id": SITE + "/#org"},
         "bookFormat": "https://schema.org/EBook" if b['fmt'] == 'ebook' else "https://schema.org/Paperback",
         "audience": {"@type": "PeopleAudience", "suggestedMinAge": int(b['age'].split()[1]), "suggestedMaxAge": int(b['age'].split()[-1])},
         }
    if b.get('asin'): d["sameAs"] = [f"https://www.amazon.com/dp/{b['asin']}", f"https://www.amazon.ca/dp/{b['asin']}"]
    if b.get('n'):
        d["isPartOf"] = {"@type": "BookSeries", "name": "The Dino-Quest Club"}; d["position"] = b['n']
    if b['fmt'] == 'print':
        d["offers"] = {"@type": "Offer", "price": "9.99", "priceCurrency": "USD", "availability": "https://schema.org/InStock",
                       "url": f"https://www.amazon.com/dp/{b['asin']}", "seller": {"@type": "Organization", "name": "Amazon"}}
    return d

def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]}

_old = os.path.join(ROOT, 'sitemap.xml')
import re as _re
LASTMOD = dict(_re.findall(r'<loc>' + SITE + r'([^<]*)</loc><lastmod>([^<]*)', open(_old).read())) if os.path.exists(_old) else {}
def _core(x): return _re.sub(r'\?v=\w+', '', x)
def write(path, text):
    # lastmod moves only when a page's words or links really changed
    fp = os.path.join(ROOT, path.strip('/'), 'index.html') if path.endswith('/') else None
    if fp and not (path in LASTMOD and os.path.exists(fp) and _core(open(fp).read()) == _core(text)): LASTMOD[path] = TODAY
    p = os.path.join(ROOT, path.strip('/'), 'index.html') if path.endswith('/') else os.path.join(ROOT, path.strip('/'))
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w').write(text)


FLAG_CA = ('<svg class="flagi" viewBox="0 0 48 24" aria-hidden="true"><rect width="48" height="24" fill="#fff"/>'
           '<rect width="12" height="24" fill="#D52B1E"/><rect x="36" width="12" height="24" fill="#D52B1E"/>'
           '<path fill="#D52B1E" d="M24 3l1.6 3.2 2-1-.8 4.4 2.6-2.4.6 1.6 2.6-.4-.8 2.8 1.2.8-4 3.4.4 1.4-4-.6.2 3.6h-1.2l.2-3.6-4 .6.4-1.4-4-3.4 1.2-.8-.8-2.8 2.6.4.6-1.6 2.6 2.4-.8-4.4 2 1z"/></svg>')
FLAG_US = ('<svg class="flagi" viewBox="0 0 48 24" aria-hidden="true"><rect width="48" height="24" fill="#fff"/>'
           + ''.join(f'<rect y="{i*24/13*2:.2f}" width="48" height="{24/13:.2f}" fill="#B22234"/>' for i in range(7))
           + '<rect width="20" height="12.9" fill="#3C3B6E"/>'
           + ''.join(f'<circle cx="{2.5+x*3.75}" cy="{2.2+y*2.9}" r=".7" fill="#fff"/>' for x in range(5) for y in range(4))
           + '</svg>')

def stores_html(b, fmt_word):
    a = b['asin']
    return (f'<p class="storeq">Where do you live? Pick your Amazon store:</p><div class="stores">'
            f'<a class="store" data-buy="ca" data-store="ca" href="https://www.amazon.ca/dp/{a}" target="_blank" rel="noopener">{FLAG_CA}'
            f'<span><b>Canada</b><small>{fmt_word} on Amazon.ca</small></span><i class="rec">Your store</i></a>'
            f'<a class="store" data-buy="com" data-store="us" href="https://www.amazon.com/dp/{a}" target="_blank" rel="noopener">{FLAG_US}'
            f'<span><b>USA</b><small>{fmt_word} on Amazon.com</small></span><i class="rec">Your store</i></a></div>')

def buy_html(b, fmt_word):
    if b.get('soon'):
        return (f'<div class="buy">'
                f'<a class="btn sun" href="{IG}" target="_blank" rel="noopener">Follow for the release day</a></div>'
                f'<p class="note">Not on sale yet. It is coming to Amazon as a Kindle eBook and a paperback. Follow us on Instagram or <a href="{FB}">Facebook</a> and we\'ll post the day it goes live. While you wait, <a href="/stories/">listen to a free story</a>.</p>')
    note = ("Read it with the free Kindle app on any phone or tablet, or on a Kindle. Free to read with Kindle Unlimited. Paperback edition coming soon, watch this space."
            if b['fmt'] == 'ebook' else "Printed, sold and shipped by Amazon. Amazon takes the payment and handles returns; we never see your card.")
    return stores_html(b, fmt_word) + f'<p class="note">{note}</p>'

def real_block(src, h2, lead, cls=''):
    """Real Dinosaurs (best seller) with one big Amazon.ca button. src names the spot in the visitor panel."""
    b = BY['real']; a = b['asin']
    return (f'<section class="topbook {cls}" data-from="real ({src})" aria-label="{e(b["t"])}">'
            f'<a class="tb-cover" href="{b["url"]}"><img src="/c/real.jpg" alt="{e(b["t"])} cover, by {e(b["a"])}" width="387" height="500"{"" if cls else " loading=lazy"}></a>'
            f'<div class="tb-copy"><p class="tb-tag">Our best seller · {e(b["age"])}</p><h2>{h2}</h2><p>{lead}</p>'
            f'<a class="btn sun tb-buy" data-buy="ca" href="https://www.amazon.ca/dp/{a}" target="_blank" rel="noopener">Buy on Amazon.ca</a>'
            f'<p class="tb-alt">In the USA? <a data-buy="com" href="https://www.amazon.com/dp/{a}" target="_blank" rel="noopener">Buy on Amazon.com</a> <span aria-hidden="true">·</span> <a href="{b["url"]}">About the book</a></p>'
            f'<p class="tb-safe">Sold and shipped by Amazon. Amazon handles payment and returns.</p>'
            f'</div></section>')
REAL_END = lambda src: real_block(src, 'Ready to meet 50 real dinosaurs?', 'The Dinosaur Coloring Book has 50 real dinosaurs to color, each with its name, size and a fun fact. Printed paperback by Jasper Fernley.')

# ---------------- home ----------------
shelves = ''.join(f'''
 <div class="series" id="{sk}">
  <div class="series-head"><h3>{e(s["t"])}</h3><span class="who">{e(s["who"])}</span></div>
  <p class="blurb">{e(s["b"])}</p>
  <div class="shelf">{"".join(shelf_item(b) for b in BOOKS if b["series"] == sk)}</div>
  <div class="plank" style="--c:{s["c"]}"></div>
 </div>''' for sk, s in SERIES.items())
home_ld = [org_ld(),
  {"@context": "https://schema.org", "@type": "WebSite", "name": "Hazel & Jasper Books", "url": SITE + "/", "publisher": {"@id": SITE + "/#org"}, "inLanguage": "en-CA"},
  {"@context": "https://schema.org", "@type": "ItemList", "name": "Children's books by Hazel & Jasper Books",
   "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE + b['url'], "name": b['t']} for i, b in enumerate(BOOKS)]},
  {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": "What ages are these books for?", "acceptedAnswer": {"@type": "Answer", "text": "The Bold & Easy book is for ages 2 to 4. The colouring and activity books are for ages 4 to 8. The Dino-Quest Club chapter books are for ages 6 to 9."}},
    {"@type": "Question", "name": "Are the books printed or digital?", "acceptedAnswer": {"@type": "Answer", "text": "The colouring and activity books are printed paperbacks shipped by Amazon. The Dino-Quest Club chapter books are Kindle eBooks you can read on a Kindle, phone or tablet with the free Kindle app."}},
    {"@type": "Question", "name": "Where can I buy them?", "acceptedAnswer": {"@type": "Answer", "text": "All released books are sold on Amazon, including Amazon.ca and Amazon.com. Each book page on this site links straight to it."}},
    {"@type": "Question", "name": "Is there a free colouring page?", "acceptedAnswer": {"@type": "Answer", "text": "Yes. You can download a free printable T. rex colouring page from kipjuniper.com/free-dinosaur-coloring-pages/ with no sign-up."}}]}]
fk_stories = ('<a class="fkc big" href="/stories/" style="--c:var(--berry)"><span class="fki" aria-hidden="true">🎧</span><b>Listen to free stories</b><small>Picture-book stories read aloud, or read them together</small><span class="fkgo">Play a story</span></a>' if STORIES_LIVE else '')
home = head('Dinosaur Coloring & Chapter Books for Kids | Hazel & Jasper',
            'Dinosaur and animal coloring (colouring) books, activity books and dino chapter books for kids 2 to 9. Free T. rex page to print. On Amazon.ca & Amazon.com.',
            '/', extra_ld=home_ld) + f'''<body>
<header class="hero" id="top">
  <img class="poster" src="/v/forest.jpg" alt="" fetchpriority="high">
  ''' + ('<video id="hv" autoplay muted loop playsinline preload="auto" poster="/v/forest.jpg" aria-hidden="true"><source src="/v/forest.mp4" type="video/mp4"></video>' if os.path.exists(os.path.join(ROOT,'v','forest.mp4')) else '') + f'''
  <div class="bar">
    <a class="brand" href="/" aria-label="Hazel &amp; Jasper Books, home"><img src="/logo-sm.png" alt="" width="46" height="46"><span>Hazel &amp; Jasper Books</span></a>
    <nav aria-label="Main"><a href="#books">Books</a><a href="/stories/">Free stories</a><a href="#free-for-kids">Free for kids</a><a href="/vedic-maths-for-kids/">Maths tricks</a><a href="/puzzles/" class="hide-s">Puzzles</a></nav>
  </div>
  <div class="copy">
    <h1>Every book is an adventure.</h1>
    <p>Dinosaur coloring books, activity books and dino chapter books for curious kids 2 to 9. Spooky mysteries for ages 10 to 13 are on the way.</p>
    <div class="cta"><a class="btn sun" href="#books">Shop the books</a><a class="btn line" href="#free-for-kids">Free fun for kids</a></div>
  </div>
  ''' + ('<button class="pause" id="pz" type="button">Pause video</button>' if os.path.exists(os.path.join(ROOT,'v','forest.mp4')) else '') + f'''
  <p class="intro-line" aria-hidden="true">Enter a world of adventure and mystery, little ones…</p>
  <a class="cue" href="#ages">Scroll down to pick an age<i aria-hidden="true">↓</i></a>
  <svg class="wave" viewBox="0 0 1500 110" preserveAspectRatio="none" aria-hidden="true"><path d="M-60 55 C 190 10 430 100 690 55 S 1190 10 1560 55 L1560 110 L-60 110Z" fill="#0B4250" opacity=".5"/><path d="M-60 75 C 210 40 470 115 730 75 S 1210 40 1560 80 L1560 110 L-60 110Z" fill="#0B4250"/></svg>
</header>

<main>
<div class="wrap tb-home">{real_block('home', '50 real dinosaurs to color', 'From T. rex and Triceratops to lesser-known favourites. Every page has a name, a size and a fun fact, with one picture per page. Large printed paperback by Jasper Fernley.', 'first')}</div>
<section class="freekids" id="free-for-kids">
  <div class="wrap">
    <h2>Free for kids, no sign-up</h2>
    <p class="sub">Try our characters before you buy a book. Everything here is free.</p>
    <div class="fk">
      {fk_stories}
      <a class="fkc big" href="/vedic-maths-for-kids/" style="--c:var(--sun)"><span class="fki" aria-hidden="true">✋</span><b>Maths tricks</b><small>Finger trick video and easy shortcuts for mums and dads</small><span class="fkgo">Try a trick</span></a>
      <a class="fkc" href="/free-dinosaur-coloring-pages/" style="--c:var(--sun)"><span class="fki" aria-hidden="true">🖨️</span><b>Free printables</b><small>Colouring, mazes, dot-to-dot and a quiz, sorted by age</small><span class="fkgo">Print now</span></a>
      <a class="fkc" href="/puzzles/" style="--c:var(--leaf)"><span class="fki" aria-hidden="true">🧩</span><b>Dino puzzles</b><small>4 puzzles to play online, from easy to tricky</small><span class="fkgo">Play now</span></a>
      <a class="fkc" href="/play/" style="--c:var(--sky)"><span class="fki" aria-hidden="true">🎨</span><b>Colour online</b><small>Colour a T. rex on screen, plus a dino of the week</small><span class="fkgo">Start colouring</span></a>
      <a class="fkc" href="/free-story/" style="--c:var(--mist)"><span class="fki" aria-hidden="true">📖</span><b>Sneak peek</b><small>Read the opening of The T-Rex Tracking Trail (ages 6 to 9)</small><span class="fkgo">Read it</span></a>
    </div>
  </div>
</section>
<section class="welcome" id="welcome">
  <div class="wrap wgrid">
    <div>
      <h2>Welcome, mums and dads</h2>
      <p>We're a small family in Winnipeg making the books we'd want for our own kids: real dinosaur facts, cute characters, and pages you can enjoy together. Try a free printable first, then pick a book.</p>
      <div class="cta"><a class="btn sun" href="#books">See the bookshelf</a><a class="btn line" href="#free-for-kids">Try something free</a></div>
    </div>
    <ul class="why">
      <li><b>Ready for writing</b>Colouring and tracing build the small hand muscles kids use to hold a pencil.</li>
      <li><b>Screen-free calm</b>Quiet focus for rainy days, car rides and wind-down time before bed.</li>
      <li><b>Together time</b>Colouring side by side makes it easy to chat, laugh and connect.</li>
      <li><b>Real learning</b>A real fact on every page, plus puzzles for counting, spelling and planning.</li>
    </ul>
  </div>
</section>

<section id="books" class="under">
  <video class="bgv" muted loop playsinline preload="none" poster="/v/under.jpg" aria-hidden="true"><source src="/v/under.mp4" type="video/mp4"></video>
  <div class="bubbles" aria-hidden="true"><i style="left:5%;width:14px;height:14px;animation-duration:14s;animation-delay:0s"></i><i style="left:12%;width:22px;height:22px;animation-duration:18s;animation-delay:4s"></i><i style="left:22%;width:10px;height:10px;animation-duration:12s;animation-delay:7s"></i><i style="left:38%;width:16px;height:16px;animation-duration:16s;animation-delay:2s"></i><i style="left:55%;width:12px;height:12px;animation-duration:13s;animation-delay:9s"></i><i style="left:68%;width:24px;height:24px;animation-duration:20s;animation-delay:5s"></i><i style="left:80%;width:14px;height:14px;animation-duration:15s;animation-delay:1s"></i><i style="left:91%;width:18px;height:18px;animation-duration:17s;animation-delay:8s"></i><i style="left:46%;width:9px;height:9px;animation-duration:11s;animation-delay:11s"></i><i style="left:30%;width:20px;height:20px;animation-duration:19s;animation-delay:13s"></i></div>
  <span class="swimmer" style="top:38%;animation-duration:30s" aria-hidden="true"><svg viewBox="0 0 60 30" width="46"><path d="M5 15 C 15 2 38 2 46 15 C 38 28 15 28 5 15Z" fill="#FFC53D"/><path d="M44 15 L58 5 L55 15 L58 25Z" fill="#FFC53D"/><circle cx="14" cy="13" r="2.4" fill="#08303A"/></svg></span>
  <span class="swimmer" style="top:72%;animation-duration:24s;animation-delay:-11s" aria-hidden="true"><svg viewBox="0 0 60 30" width="34"><path d="M5 15 C 15 2 38 2 46 15 C 38 28 15 28 5 15Z" fill="#F2638C"/><path d="M44 15 L58 5 L55 15 L58 25Z" fill="#F2638C"/><circle cx="14" cy="13" r="2.4" fill="#08303A"/></svg></span>
  <div class="wrap">
    <h2>The bookshelf</h2>
    <p class="sub">Dive in: 16 books are out now on Amazon, and <a href="#st">six picture stories are coming soon</a>. Tap a cover to see more.</p>
    {shelves}
  </div>
</section>

<section id="watch" class="watch">
  <div class="wrap">
    <h2>Look inside before you buy</h2>
    <p class="sub">Short videos of real pages. Tap one to play it with sound.</p>
    <div class="phones" id="phones"></div>
    <h3 style="margin-top:56px">Meet the Dino-Quest gang</h3>
    <p class="sub">Characters from our chapter books say hi. Tap one to play it with sound.</p>
    <div class="phones" id="phones2"></div>
  </div>
</section>

{'' if not STORIES_LIVE else ''}<section id="stories"{'' if STORIES_LIVE else ' hidden'}>
  <div class="wrap">
    <div class="storyband">
      <div><h2>Listen to free stories for kids</h2>
        <p class="sub">Short picture-book stories with our characters, read aloud while the pages turn. Or press <b>I'll read it</b> and be the storyteller yourself.</p>
        <div class="cta"><a class="btn sun" href="/stories/{STORIES[0]['slug']}/">▶ Play “{e(STORIES[0]['title'])}”</a><a class="btn line" href="/stories/">All free stories</a></div></div>
      <a href="/stories/{STORIES[0]['slug']}/"><img src="/stories/{STORIES[0]['slug']}/cover.jpg" alt="Cover of {e(STORIES[0]['title'])}" loading="lazy" width="608" height="801"></a>
    </div>
  </div>
</section>

<section style="padding-top:0">
  <div class="wrap">
    <div class="free" style="background:#B8440F">
      <div>
        <h2 style="color:#fff">Printables you can download today</h2>
        <p style="color:#FFF1E8">Colouring packs, activity sheets and holiday printables from our Etsy shop, Kip &amp; Juniper Studio. Buy, download and print at home in minutes.</p>
        <a class="btn" href="{ETSY}" target="_blank" rel="noopener" style="background:#fff;color:#08303A">Visit our Etsy shop</a>
      </div>
    </div>
  </div>
</section>

<section style="padding-top:24px">
  <div class="wrap">
    <h2>Two authors, two kinds of fun</h2>
    <div class="makers">
      <div class="maker" style="--c:var(--berry)">
        <h3>Hazel Northwood</h3>
        <p class="tagline">Cute, cozy and easy to colour</p>
        <p>Chubby dinosaurs, mama-and-baby animals and holiday friends drawn with bold, thick lines, so small hands stay inside the picture.</p>
      </div>
      <div class="maker" style="--c:var(--leaf)">
        <h3>Jasper Fernley</h3>
        <p class="tagline">Real animals and big adventures</p>
        <p>Real dinosaurs, sharks and bugs with names, sizes and facts, plus the Dino-Quest Club chapter books for kids starting to read on their own.</p>
      </div>
    </div>
  </div>
</section>

<section class="faq" style="padding-top:24px">
  <div class="wrap prose" style="padding-bottom:0">
    <h2 style="font-size:clamp(2.1rem,4vw,3.2rem);margin-top:0">Questions parents ask</h2>
    <h3>What ages are these books for?</h3>
    <p>The Bold &amp; Easy book is for ages 2 to 4. The colouring and activity books are for ages 4 to 8. The Dino-Quest Club chapter books are for ages 6 to 9.</p>
    <h3>Are the books printed or digital?</h3>
    <p>The colouring and activity books are printed paperbacks shipped by Amazon. The Dino-Quest Club chapter books are Kindle eBooks you can read on a Kindle, phone or tablet with the free Kindle app.</p>
    <h3>Where can I buy them?</h3>
    <p>All our books are sold on Amazon, including Amazon.ca and Amazon.com. Each book page here links straight to it.</p>
  </div>
</section>

<section class="wish" id="wish">
  <div class="wrap wgrid">
    <div>
      <h2>What should we make next?</h2>
      <p>Tell us the dinosaur, animal, holiday or puzzle your child wants. Only we see your answer; it's not a public review.</p>
      ''' + (f'<a class="btn sun" href="{FORM_WISH}" target="_blank" rel="noopener">Send us an idea</a>' if FORM_WISH else '<a class="btn sun" href="https://www.instagram.com/hazelandjasperbooks/" target="_blank" rel="noopener">Send us an idea on Instagram</a>') + f'''
    </div>
    <div>
      <h2>New free pages by email</h2>
      <p>Get a new free printable about once a month, plus a heads-up when a new book comes out. No spam, and you can unsubscribe any time.</p>
      ''' + (f'<a class="btn line" href="{FORM_NEWS}" target="_blank" rel="noopener">Sign up for free pages</a>' if FORM_NEWS else '') + f'''
    </div>
  </div>
</section>

<section id="share" class="share">
  <div class="wrap">
    <h2>Know a little dino fan?</h2>
    <p class="sub">Send this page to a parent, grandparent or teacher. It works on any phone.</p>
    <div class="cta"><a class="btn sun" id="wa" href="#" target="_blank" rel="noopener">Share on WhatsApp</a><button class="btn line" id="copy" type="button">Copy link</button></div>
    <span class="ok" id="ok" role="status"></span>
  </div>
</section>
</main>
{footer()}
<script src="/app.js?v={V('app.js')}" defer></script>
<script src="/fx.js?v={V('fx.js')}" defer></script>
</body>
</html>
'''
write('/index.html', home)

# ---------------- book pages ----------------
for b in BOOKS:
    s = SERIES[b['series']]
    f = FMT[b['fmt']]
    fmt_word = 'Kindle eBook' if b['fmt'] == 'ebook' else 'Paperback'
    title = f'{b["t"]}{" (Coming soon)" if b.get("soon") else (" (Kindle)" if b["fmt"] == "ebook" else "")}, {b["age"].replace(" to ", "-")}'
    title += ' | Hazel & Jasper' if len(title) < 49 else ''
    desc = f'{b["d"]} {fmt_word} by {b["a"]}, {b["age"].lower()}. ' + ('Coming soon on Kindle and in paperback.' if b.get('soon') else 'On Amazon.ca and Amazon.com.')
    if len(desc) > 158: desc = desc[:155].rsplit(' ', 1)[0] + '…'
    series_line = f' Book {b["n"]} of 5 in {s["t"]}.' if b.get('n') else (' One of our picture stories.' if b.get('soon') else f' Part of {s["t"]}.')
    rel = [x for x in BOOKS if x['series'] == b['series'] and x['k'] != b['k']][:5]
    nextb = BY.get({'trex': 'sea', 'sea': 'sky', 'sky': 'b4', 'b4': 'b5'}.get(b['k'], ''))
    nxt = f'<p class="note">Next adventure: <a href="{nextb["url"]}">{e(nextb["t"])}</a></p>' if nextb else ''
    free_block = (f'<section class="prose tryfree" style="max-width:none;padding:0 0 30px"><h2>Try a free page first</h2>{free_cards(BOOK_FREE[b["k"]])}</section>' if b['k'] in BOOK_FREE else '')
    ld = [org_ld(), book_ld(b), crumbs_ld([('Home', '/'), (s['t'], '/#' + b['series']), (b['t'], b['url'])])]
    page = head(title, desc, b['url'], img=f'{SITE}/c/{b["k"]}.jpg', extra_ld=ld, typ='book') + f'''<body data-book="{b["k"]}">
{bar()}
<main class="wrap">
  <p class="crumbs"><a href="/">Home</a> / <a href="/#{b["series"]}">{e(s["t"])}</a> / {e(b["t"])}</p>
  <article class="bk">
    <img src="/c/{b["k"]}.jpg" alt="{e(b["t"])} cover" width="360">
    <div>
      <span class="pill{"" if b["fmt"] == "ebook" else " print"}">{"Coming soon on Kindle and in paperback" if b.get("soon") else e(f[1])}</span>
      <h1>{e(b["t"])}</h1>
      <p class="meta">By {e(b["a"])}. {e(b["age"])}.{e(series_line)}</p>
      <p class="lead">{e(b["long"])}</p>
      <ul>{"".join(f"<li>{e(p)}</li>" for p in b["pts"])}</ul>
      {buy_html(b, fmt_word)}
      {nxt}
    </div>
  </article>
  {free_block}
  <section class="related" aria-label="More books">
    <h2 style="font-size:2rem">More from {e(s["t"])}</h2>
    <div class="shelf">{"".join(shelf_item(x) for x in rel)}</div>
    <div class="plank" style="--c:{s["c"]}"></div>
  </section>
</main>
{footer()}
<script src="/store.js?v={V('store.js')}" defer></script>
</body>
</html>
'''
    write(b['url'], page)

# ---------------- free pages ----------------
PRINTS = [
 ('t-rex-colouring-page', 't-rex-preview', 'T. rex coloring page', '3-9', 'Ages 3 to 9', 'Coloring', 'Hand control and calm focus', 'A smiling T. rex with ferns and a volcano, from our Explorer Club books.'),
 ('dino-trace-the-lines', 'dino-trace-the-lines', 'Trace the dino tracks', '2-4', 'Ages 2 to 4', 'Tracing', 'Pre-writing lines and pencil grip', 'Four dotted paths (straight, waves, zigzag, hills) from a footprint to an egg.'),
 ('dino-colour-by-number', 'dino-colour-by-number', 'Dinosaur color by number', '4-6', 'Ages 4 to 6', 'Numbers and colors', 'Number and color recognition', 'Match each number to its color to finish a friendly Stegosaurus scene.'),
 ('dino-dot-to-dot', 'dino-dot-to-dot', 'Dino dot-to-dot (1 to 40)', '4-6', 'Ages 4 to 6', 'Counting', 'Counting to 40 in order', 'Join the dots to find the hidden dinosaur, then color it in.'),
 ('dino-maze', 'dino-maze', 'Help the baby dino get home', '4-6', 'Ages 4 to 6', 'Maze', 'Planning and patience', 'Find the path from the baby dinosaur to its nest.'),
 ('dino-word-search', 'dino-word-search', 'Dino word search', '6-9', 'Ages 6 to 9', 'Word puzzle', 'Spelling and word spotting', '12 dinosaur words across, down and diagonal. Answer page included.'),
 ('dino-quiz', 'dino-quiz', 'The big dino quiz', '6-9', 'Ages 6 to 9', 'Quiz', 'Reading and real dinosaur facts', '10 picture-free questions with a score box. Answers on page 2.'),
]
PF = {p['file']: p for p in PRINTABLES}
cards = ''.join(f"""<article class="pcard" data-age="{a}"><img src="/free/{th}.jpg" alt="{e(PF[f]['alt'])}" loading="lazy" width="275" height="356">
<div><span class="page-age">{e(al)}</span><h2 class="ptitle"><a href="/printables/{PF[f]['slug']}/">{e(ti)}</a></h2><p>{e(de)}</p><p class="skill"><b>Builds:</b> {e(sk)}</p>
<a class="btn sun" data-dl="{f}" href="/free/{f}.pdf" download>Download PDF</a> <a class="more" href="/printables/{PF[f]['slug']}/">Tips and facts</a>{' <a class="btn line" href="/free-story/">Read it online</a>' if f.startswith('t-rex-tracking') else ''}</div></article>""" for f, th, ti, a, al, ty, sk, de in PRINTS)
free_ld = [org_ld(), crumbs_ld([('Home', '/'), ('Free printables', '/free-dinosaur-coloring-pages/')]),
  {"@context": "https://schema.org", "@type": "ItemList", "name": "Free dinosaur printables for kids", "itemListElement": [
    {"@type": "ListItem", "position": i+1, "item": {"@type": "CreativeWork", "name": ti, "isAccessibleForFree": True, "url": f"{SITE}/printables/{PF[f]['slug']}/", "image": f"{SITE}/free/{th}.jpg", "educationalLevel": al, "learningResourceType": ty}}
    for i, (f, th, ti, a, al, ty, sk, de) in enumerate(PRINTS)]}]
dinos = [b for b in BOOKS if b['k'] in ('real', 'big', 'activity', 'bold')]
free = head('Free Dinosaur Coloring Pages & Printables for Kids (PDF)',
            'Free printable dinosaur activities for kids 2 to 9: coloring page, tracing, color by number, dot-to-dot, maze, word search and quiz. PDFs, no sign-up.',
            '/free-dinosaur-coloring-pages/', img=SITE + '/free/t-rex-preview.jpg', extra_ld=free_ld) + f"""<body>
{bar()}
<main class="wrap">
  <p class="crumbs"><a href="/">Home</a> / Free printables</p>
  <div class="prose" style="max-width:none;padding-bottom:20px">
    <h1>Free dinosaur coloring pages and printables</h1>
    <p style="max-width:64ch">Coloring (or colouring, as we say in Canada), tracing, counting, mazes and word puzzles, sorted by age. Every page prints on standard letter paper and needs no email or sign-up. Each one says what it helps your child practise.</p>
  </div>
  <div class="agefilter" role="group" aria-label="Filter by age">
    <button type="button" aria-pressed="true" data-f="all">All ages</button><button type="button" aria-pressed="false" data-f="2-4">Ages 2 to 4</button><button type="button" aria-pressed="false" data-f="4-6">Ages 4 to 6</button><button type="button" aria-pressed="false" data-f="6-9">Ages 6 to 9</button>
  </div>
  <div class="pgrid" id="pgrid">{cards}</div>
  <div class="prose" style="max-width:68ch">
    <h2>How to print</h2>
    <ol><li>Tap Download PDF.</li><li>Open the PDF and choose Print.</li><li>Pick "Fit to page". Use cardstock for markers or paint.</li></ol>
    <h2>Make it a together moment</h2>
    <p>Sit with them for the first few minutes. Ask what color the dinosaur should be, count the dots out loud, or take turns reading the story. That's where the bonding happens.</p>
    <h2>Get new free pages by email</h2>
    <p>About once a month, a new printable lands in your inbox. No spam; unsubscribe any time.</p>
    <p><a class="btn sun" href="{FORM_NEWS}" target="_blank" rel="noopener">Sign up for free pages</a> <a class="btn line" href="{FORM_WISH}" target="_blank" rel="noopener">Ask us for a printable</a></p>
    <h2>Want 50 more pages like these?</h2>
    <p>Our coloring and activity books have dozens more, with a fun fact on every page.</p>
    {book_cards(dinos)}
  </div>
  {REAL_END('printables')}
</main>
{footer()}
<script src="/printables.js?v={V('printables.js')}" defer></script>
</body>
</html>
"""
write('/free-dinosaur-coloring-pages/', free)

# ---------------- one page per printable ----------------
_sp = json.load(open(os.path.join(ROOT, 'tools', 'story.json')))['paras']
MEET_JS = f'''
<script src="/play.js?v={V('play.js')}" defer></script><script src="/adventure.js?v={V('adventure.js')}" defer></script><script src="/store.js?v={V('store.js')}" defer></script>'''
MEET = {'t-rex-coloring-page': f'''<section class="meet" aria-label="Meet T. rex">
    <video id="meetv" muted loop playsinline preload="none" poster="/v/dq/b1-trex.jpg" width="540" height="960" aria-label="A friendly young T. rex walks up and says hello"><source src="/v/dq/b1-trex.mp4" type="video/mp4"></video>
    <div><h2>Meet T. rex</h2><p>He walked all the way here to say hello. Follow his four footprints, and earn an explorer badge at the end.</p>
      <ol class="trail"><li><a href="#color-it" data-stop="color"><i>1</i>Color him on screen</a></li><li><a href="#measure-it" data-stop="size"><i>2</i>Measure up to him</a></li><li><a href="#read-it" data-stop="story"><i>3</i>Follow his trail in a story</a></li><li><a href="#quiz-it" data-stop="quiz"><i>4</i>Take his quiz</a></li></ol>
      <p id="trailmsg" class="trailmsg" aria-live="polite">0 of 4 footprints found</p></div>
  </section>
  <section class="pbox stop" id="color-it"><h2>1. Color T. rex on screen</h2><p>Pick a color, then tap a part of the picture.</p>
    <div class="cpal" id="cpal" role="group" aria-label="Colors"></div>
    <canvas id="ccv" width="1020" height="1188" aria-label="T. rex picture to color"></canvas>
    <div class="cta" style="margin-top:14px"><button class="btn line" id="cundo" type="button">Undo</button><button class="btn line" id="cclear" type="button">Start again</button><a class="btn sun" id="csave" href="#" download="my-t-rex.png">Save my picture</a></div></section>
  <section class="pbox stop" id="measure-it"><h2>2. How big is T. rex next to you?</h2><p>A big T. rex was about 12 metres (40 feet) long. Slide to your height.</p>
    <label class="kidl" for="kidh">My height: <b id="kidlab">110 cm</b></label><input id="kidh" type="range" min="80" max="190" value="110" step="1">
    <div class="ruler" aria-hidden="true"><div id="kidrow"></div><span>One T. rex, nose to tail</span></div>
    <p id="kidout" class="kidout" aria-live="polite"></p></section>
  <section class="pbox stop" id="read-it"><h2>3. Follow a T. rex trail</h2><p>Leo and Maya are helping in Grandpa's attic when something small and round rolls out from under a trunk&hellip;</p>
    <blockquote class="tale">{''.join(f'<p>{e(x)}</p>' for x in _sp[7:9])}</blockquote>
    <p id="storyend">That compass is about to send them 66 million years back, onto the trail of a real T. rex.</p>
    <div class="cta"><a class="btn sun" href="/free-story/">Read the opening free</a><a class="btn line" href="{BY['trex']['url']}">See the storybook</a></div></section>
  <section class="pbox stop" id="quiz-it"><h2>4. The T. rex quiz</h2><div id="qz-body" data-set="trex"></div></section>
  <section class="pbox stop badge" id="badge"><img id="badgeimg" src="/v/dq/b1-trex.jpg" alt="" width="150" height="267" loading="lazy">
    <div><h2 id="badgehead">Your T. rex explorer badge</h2><p id="badgetext">Find all four footprints to unlock it.</p><a class="btn sun" id="badgesave" href="#" download="t-rex-explorer-badge.png" hidden>Save my badge</a></div></section>
  <section class="nextb"><a href="{BY['real']['url']}"><img src="/c/real.jpg" alt="Dinosaur Coloring Book cover" width="220" height="284" loading="lazy"></a>
    <div><h2>Ready to meet 50 dinosaurs?</h2><p>{e(BY['real']['t'])} has 50 real dinosaurs to color, each with its name, size and a fun fact. Ages 4 to 8, printed paperback.</p>{stores_html(BY['real'], 'Paperback')}</div></section>'''}
META = {f: (al, ty, sk) for f, th, ti, a, al, ty, sk, de in PRINTS}
for p in PRINTABLES:
    al, ty, sk = META[p['file']]; u = f"/printables/{p['slug']}/"; two = p['file'] in ('dino-quiz', 'dino-word-search')
    im = f"{SITE}/free/{p['thumb']}.jpg"
    ld = [org_ld(), crumbs_ld([('Home', '/'), ('Free printables', '/free-dinosaur-coloring-pages/'), (p['crumb'], u)]),
          {"@context": "https://schema.org", "@type": "LearningResource", "name": p['h1'], "description": p['desc'], "url": SITE + u, "image": im,
           "learningResourceType": ty, "typicalAgeRange": al.replace('Ages ', '').replace(' to ', '-'), "isAccessibleForFree": True, "inLanguage": "en",
           "publisher": {"@id": SITE + "/#org"}, "encoding": {"@type": "MediaObject", "contentUrl": f"{SITE}/free/{p['file']}.pdf", "encodingFormat": "application/pdf"}}]
    online = f'<p>Rather play on a screen? Try the <a href="/puzzles/{p["online"]}/">{e(PZ[p["online"]]["h1"][0].lower() + PZ[p["online"]]["h1"][1:])}</a>.</p>' if p.get('online') else ''
    write(u, head(p['title'], p['desc'], u, img=im, extra_ld=ld) + f"""<body data-book="printable {p['slug']}">
{bar()}
<main class="wrap">
  <p class="crumbs"><a href="/">Home</a> / <a href="/free-dinosaur-coloring-pages/">Free printables</a> / {e(p['crumb'])}</p>
  <article class="onep">
    <a class="sheet" data-dl="{p['file']}" href="/free/{p['file']}.pdf"><img src="/free/{p['thumb']}.jpg" alt="{e(p['alt'])}" width="510" height="660" fetchpriority="high"></a>
    <div class="prose">
      <span class="page-age">{e(al)}</span>
      <h1>{e(p['h1'])}</h1>
      <p>{e(p['intro'])}</p>
      <p><b>Builds:</b> {e(sk[0].lower() + sk[1:])}.</p>
      <div class="cta"><a class="btn sun" data-dl="{p['file']}" href="/free/{p['file']}.pdf" download>Download the free PDF</a></div>
      <p class="note">{'2 pages, with answers on page 2' if two else '1 page'}. US letter size; on A4 choose "Fit to page". Free for home and classroom use, with no sign-up.</p>
    </div>
  </article>
  {MEET[p['slug']] if p['slug'] in MEET else ''}
  <div class="prose">{secs_html(p)}{online}</div>
  <section class="prose" style="max-width:none;padding-top:0"><h2>More free dinosaur printables</h2>{free_cards(p['rel'])}
    <p><a href="/free-dinosaur-coloring-pages/">See all free dinosaur coloring pages and printables</a></p>
    <h2>Books with more pages like this</h2>{book_cards([BY[k] for k in p['books']])}</section>
  {REAL_END('printable ' + p['slug'])}
</main>
{footer()}
<script src="/printables.js?v={V('printables.js')}" defer></script>{MEET_JS if p['slug'] in MEET else ''}
</body>
</html>
""")

# ---------------- free story ----------------
import json as _j
_st = _j.load(open('/home/claude/story.json')) if os.path.exists('/home/claude/story.json') else _j.load(open(os.path.join(ROOT, 'tools', 'story.json')))
story_ld = [org_ld(), crumbs_ld([('Home', '/'), ('Free story', '/free-story/')]), {"@context": "https://schema.org", "@type": "Chapter", "name": _st['title'], "isPartOf": {"@type": "Book", "name": "The T-Rex Tracking Trail", "url": SITE + BY['trex']['url']}, "author": {"@type": "Person", "name": "Jasper Fernley"}, "isAccessibleForFree": True}]
story = head('The T-Rex Tracking Trail: Free Dinosaur Story Sample, Ages 6-9',
             'Read the opening of The T-Rex Tracking Trail free: Leo and Maya find a glowing fossil compass in Grandpa\'s attic. A dinosaur chapter book for ages 6 to 9.',
             '/free-story/', img=SITE + '/c/trex.jpg', extra_ld=story_ld) + f"""<body data-book="trex">
{bar()}
<main class="wrap">
  <p class="crumbs"><a href="/">Home</a> / Free story</p>
  <article class="prose story">
    <p class="page-age">Free sneak peek · The Dino-Quest Club, Book 1 · Ages 6 to 9</p>
    <h1>{e(_st['title'])}</h1>
    {''.join(f'<p>{e(x)}</p>' for x in _st['paras'][:7])}
    <p class="tbc">What will Leo and Maya find in Grandpa's trunk? Read the rest of the free sample on Amazon…</p>
    <div class="cta"><a class="btn sun" href="https://www.amazon.ca/dp/{BY['trex']['asin']}" target="_blank" rel="noopener" data-buy="ca">Read more on Amazon.ca</a><a class="btn line" href="https://www.amazon.com/dp/{BY['trex']['asin']}" target="_blank" rel="noopener" data-buy="com">Amazon.com (USA)</a><a class="btn line" href="{BY['trex']['url']}">About the book</a></div>
  </article>
  {REAL_END('free-story')}
</main>
{footer()}
</body>
</html>
"""
write('/free-story/', story)

# ---------------- play ----------------
play = head('Dino Fun for Kids: Quiz, Dino of the Week & Colouring',
            'Free dinosaur fun for kids: a new Dino of the Week fact, a quick dinosaur quiz, and a T. rex picture to colour right on screen.',
            '/play/', img=SITE + '/free/t-rex-preview.jpg', extra_ld=[org_ld(), crumbs_ld([('Home', '/'), ('Dino fun', '/play/')])]) + f"""<body>
{bar()}
<main class="wrap">
  <p class="crumbs"><a href="/">Home</a> / Dino fun</p>
  <div class="prose" style="max-width:none;padding-bottom:10px"><h1>Dino fun</h1><p>A new dinosaur every week, a quick quiz, and a page to colour right here on screen.</p></div>
  <section class="playgrid">
    <div class="pbox" id="dotw"><h2>Dino of the week</h2><div id="dotw-body"></div></div>
    <div class="pbox" id="qz"><h2>Quick dino quiz</h2><div id="qz-body"></div></div>
  </section>
  <section class="pbox" style="margin-top:28px"><h2>Colour the T. rex</h2><p class="sub" style="margin:0 0 14px">Pick a colour, then tap a part of the picture to fill it in.</p>
    <div class="cpal" id="cpal" role="group" aria-label="Colours"></div>
    <canvas id="ccv" width="1020" height="1188" aria-label="T. rex picture to colour"></canvas>
    <div class="cta" style="margin-top:14px"><button class="btn line" id="cundo" type="button">Undo</button><button class="btn line" id="cclear" type="button">Start again</button><a class="btn sun" id="csave" href="#" download="my-t-rex.png">Save my picture</a></div>
  </section>
</main>
{footer()}
<script src="/play.js?v={V('play.js')}" defer></script>
</body>
</html>
"""
write('/play/', play)

# ---------------- privacy ----------------
priv = head('Privacy and cookies | Hazel & Jasper Books', 'How kipjuniper.com handles privacy: no accounts, no card details, one optional cookie that stays off until you allow it, and a cookie-free visit counter.', '/privacy/') + f'''<body>
{bar()}
<main class="wrap"><div class="prose">
<h1>Privacy and cookies</h1>
<p>Last updated 2026-12-27.</p>
<h2>What this site collects</h2>
<p>The pages on this website have no accounts and never ask for payment details. When you buy a book you buy it on Amazon, and when you buy a printable you buy it on Etsy, so their own privacy notices apply there.</p>
<p>Two buttons open a Google Form, and both are optional: "Sign up for free pages" collects your email address so we can send you new printables, and "Send us an idea" collects whatever you choose to write. The optional note under each maths trick goes to the same Google Form: your first name or nickname and what you wrote. Google stores the answers and only we read them. A comment is shown to other parents only if you tick the box allowing it. We don't sell or share them. To be taken off the email list, message us any time.</p>
<h2>Cookies</h2>
<p>We only use one optional tool: the Meta Pixel from Meta (Facebook and Instagram). It tells us which of our ads bring visitors to this site, and it lets us show our ads to people who visited. It sets cookies and sends Meta details such as the pages you view and your browser type.</p>
<p>The Meta Pixel stays off unless you choose "Allow" in the cookie box. You can change your choice any time with "Cookie settings" at the bottom of every page. If you choose "No thanks", nothing is sent to Meta.</p>
<p>We also remember your cookie choice in your browser's local storage, so we don't ask again on every page.</p>
<h2>Visit counter (no cookies)</h2>
<p>We use GoatCounter, a privacy-friendly counter, to see how many people visit, which pages they read, and which buttons (Amazon, Etsy, downloads) they tap. It sets no cookies, doesn't track you across other sites, and stores no personal information, so it doesn't need your permission.</p>
<h2>Hosting</h2>
<p>The site is hosted by GitHub Pages, which may keep basic server logs (such as IP address and time of visit) for security. Fonts and images are served from this site, not from other companies.</p>
<h2>Children</h2>
<p>This site is written for parents and other adults who buy books for children. We don't knowingly collect information from children, so please fill in the forms yourself instead of asking your child to.</p>
<h2>Your rights</h2>
<p>Under Canadian privacy law (PIPEDA) and, where it applies, the EU GDPR, you can ask what information we hold and ask us to delete it. The only details we hold are the ones you typed into our forms. Meta also collects its own data if you allowed the cookie. You can manage Meta's data in your Facebook or Instagram settings under "Off-Facebook activity".</p>
<h2>Contact</h2>
<p>See <a href="/about/">About and contact</a>, or message us on <a href="{IG}">Instagram</a> or <a href="{FB}">Facebook</a>.</p>
</div></main>
{footer()}
</body>
</html>
'''
write('/privacy/', priv)

# ---------------- about ----------------
about = head('About Hazel & Jasper Books, Winnipeg: Who We Are & Contact',
             "We're a small family in Winnipeg, Canada, making dinosaur coloring books, activity books and stories for kids 2 to 9. How to buy and reach us.",
             '/about/', extra_ld=[org_ld(), {"@context": "https://schema.org", "@type": "AboutPage", "url": SITE + "/about/", "name": "About Hazel & Jasper Books", "about": {"@id": SITE + "/#org"}},
                                  crumbs_ld([('Home', '/'), ('About and contact', '/about/')])]) + f'''<body>
{bar()}
<main class="wrap">
  <p class="crumbs"><a href="/">Home</a> / About and contact</p>
  <div class="prose">
<h1>About Hazel &amp; Jasper Books</h1>
<p>We're a small family in Winnipeg, Canada. We make the books we'd want for our own kids: real dinosaur facts, friendly characters and pages you can enjoy together.</p>
<h2>Who are Hazel and Jasper?</h2>
<p>They're our pen names, one for each style of book.</p>
<ul><li><b>Hazel Northwood</b> is our cozy side: cute characters and bold, easy lines for younger kids.</li><li><b>Jasper Fernley</b> is our explorer side: real animals with names, sizes and facts, plus the Dino-Quest Club chapter books.</li></ul>
<p>Kip the fox and Juniper the bunny are our mascots. They appear in our free stories and give this website its name.</p>
<h2>Is it safe to buy?</h2>
<p>You never pay on this website. Every Buy button opens the book's own page on Amazon, or our Etsy shop for printables. Amazon prints, sells and ships the paperbacks, and it handles payment, delivery and returns. Etsy printables are digital: Etsy takes the payment and you download the files right away.</p>
<h2>What's free?</h2>
<p>The <a href="/stories/">read-aloud stories</a>, <a href="/free-dinosaur-coloring-pages/">printables</a> and <a href="/puzzles/">puzzles</a> are free, with no sign-up.</p>
<h2 id="contact">Contact us</h2>
<p>Question about a book, a mistake to report, or a school or library enquiry? We'd love to hear from you.</p>
<p>Story narration on this site is a computer (AI) voice.</p>
<div class="cta"><a class="btn sun" href="{FORM_WISH}" target="_blank" rel="noopener">Send us a message</a><a class="btn line" href="{IG}" target="_blank" rel="noopener">Instagram</a><a class="btn line" href="{FB}" target="_blank" rel="noopener">Facebook</a></div>
<p class="note">Hazel &amp; Jasper Books, Winnipeg, Manitoba, Canada. If you'd like a reply to the form, include your email address in your message. For an order, payment or return, contact Amazon or Etsy directly: they can see your order and we can't.</p>
  </div>
</main>
{footer()}
</body>
</html>
'''
write('/about/', about)

# ---------------- 404 ----------------
nf = head('Page not found | Hazel & Jasper Books', 'This page has moved.', '/404.html').replace('index,follow', 'noindex') + f'''<body>
{bar()}
<main class="wrap"><div class="prose"><h1>This page has gone extinct.</h1><p>It may have moved. Try the <a href="/">bookshelf</a> or the <a href="/free-dinosaur-coloring-pages/">free colouring pages</a>.</p></div></main>
{footer()}
</body>
</html>
'''
write('/404.html', nf)


# ---------------- free read-aloud stories ----------------
BAND = {'tiny': 'Tiny readers', 'little': 'Little listeners', 'big': 'Big kids'}
def story_card(s):
    return (f'<a class="scard" href="/stories/{s["slug"]}/"><img src="/stories/{s["slug"]}/cover.jpg" alt="" loading="lazy" width="320" height="427">'
            f'<span class="sc-age">Ages {s["age"]} · {s["mins"]} min</span><b>{e(s["title"])}</b><small>{e(s["seriesname"])} · {e(s["author"])}</small>'
            f'<span class="sc-play" aria-hidden="true">▶ Listen</span></a>')
def stories_grid():
    out=''
    for band in ('tiny','little','big'):
        ss=[s for s in STORIES if s['band']==band and s.get('live')]
        if ss: out+=f'<h2 class="sband">{BAND[band]}</h2><div class="sgrid">'+''.join(story_card(s) for s in ss)+'</div>'
    return out
idx = head('Free Dinosaur Stories for Kids, With Audio | Hazel & Jasper',
           'Free dinosaur and animal stories for kids aged 2 to 9, with audio. Press play to hear the story read aloud, or turn the sound off and read it to your child yourself.',
           '/stories/', img=SITE + '/stories/' + STORIES[0]['slug'] + '/cover.jpg',
           extra_ld=[org_ld(), crumbs_ld([('Home', '/'), ('Free stories', '/stories/')])]) + f"""<body>
{bar()}
<main class="wrap">
  <p class="crumbs"><a href="/">Home</a> / Free stories</p>
  <div class="prose" style="max-width:none;padding-bottom:6px"><h1>Free dinosaur and animal stories for kids</h1>
  <p>Short picture-book stories with our characters. Press play and the story is read aloud as the pages turn, or switch to <b>I'll read it</b> and read it to your child yourself. Free, no sign-up.</p></div>
  {stories_grid()}
  {REAL_END('stories')}
</main>
{footer()}
</body>
</html>
"""
write('/stories/', idx)
for s in STORIES:
    eb = BY[s['endbook']]
    u = '/stories/' + s['slug'] + '/'
    pages = ''.join(f'<figure class="spage" data-a="{(u + p['audio']) if p.get('audio') else ''}" aria-hidden="true"><img src="{u}{p["img"]}" alt="" {"loading=lazy " if i>1 else ""}width="{s.get('w',608)}" height="{s.get('h',1000)}"><figcaption>{e(p["text"])}{('<span class="fact"><b>Dino fact</b>' + e(p['fact']) + '</span>') if p.get('fact') else ''}</figcaption><span class="pno">{i}</span></figure>' for i, p in enumerate(s['pages'], 1))
    ld = [org_ld(), crumbs_ld([('Home', '/'), ('Free stories', '/stories/'), (s['title'], u)]),
          {"@context": "https://schema.org", "@type": "Book", "name": s['title'], "author": {"@type": "Person", "name": s['author']},
           "bookFormat": "https://schema.org/EBook", "isAccessibleForFree": True, "typicalAgeRange": s['age'].replace(' to ', '-'),
           "inLanguage": "en", "image": SITE + u + 'cover.jpg', "url": SITE + u, "abstract": s['blurb']}]
    pg = head(s.get('seo') or f"{s['title']}: Free Story, Ages {s['age'].replace(' to ', '-')}",
              s.get('meta') or s['blurb'], u, img=SITE + u + 'cover.jpg', extra_ld=ld) + f"""<body data-book="{s['slug']}" class="{s['series']}">
{bar()}
<main class="wrap">
  <p class="crumbs"><a href="/">Home</a> / <a href="/stories/">Free stories</a> / {e(s['title'])}</p>
  <section class="reader th-{s['series']}" id="reader" data-intro="{(u + s['intro']) if s.get('intro') else ''}" data-outro="{(u + s['outro']) if s.get('outro') else ''}">
    <div class="rhead"><p class="page-age">{e(s['seriesname'])} · Ages {s['age']} · by {e(s['author'])}</p><h1>{e(s['title'])}</h1></div>
    <div class="rmode" role="group" aria-label="How do you want to enjoy the story?">
      <button type="button" class="on" data-mode="listen" aria-pressed="true">🔊 Read it to me</button>
      <button type="button" data-mode="self" aria-pressed="false">📖 I'll read it</button>
    </div>
    <div class="rbook">
      <figure class="spage cover on"><img src="{u}cover.jpg" alt="Cover of {e(s['title'])}" width="{s.get('w',608)}" height="{s.get('ch',801)}"><figcaption>{'<span class="stamp">DINO-QUEST CLUB · CASE FILE</span>' if s['series']=='dq' else ''}<b>{e(s['title'])}</b><br>{e(s['seriesname'])} by {e(s['author'])}</figcaption></figure>
      {pages}
      <figure class="spage endp" aria-hidden="true"><div class="endin"><p class="tend">The end</p><p class="lesson">{e(s['lesson'])}</p>
        <div class="talk"><b>Talk about it together</b><ul>{''.join(f'<li>{e(q)}</li>' for q in s['talk'])}</ul></div>
        <a class="endbook" href="{eb['url']}"><img src="/c/{eb['k']}.jpg" alt="" width="120" height="155"><span>{e(s.get('hook') or ('What happens next? Read the chapter books' if eb['fmt']=='ebook' else 'More of these friends to colour in'))}<b>{e(eb['t'])}</b><small>by {e(eb['a'])} · on Amazon</small><span class="btn sun">Get the book ▶</span></span></a>
        <div class="cta"><button class="btn line" type="button" data-again>Read it again</button><a class="btn sun" href="/stories/">More free stories</a></div></div></figure>
    </div>
    <div class="rctl">
      <button type="button" class="rbtn" data-prev>◀ Back</button>
      <button type="button" class="rplay" data-play aria-label="Play">▶</button>
      <button type="button" class="rbtn rnext" data-next>Next page ▶</button>
      </div>
    <p class="rcount" aria-live="polite"></p>
    <div class="rdots" aria-hidden="true"></div>
    <p class="rtip">Tip: tap the picture or use the arrow keys to turn pages. In "I'll read it" mode there's no sound, so you can be the storyteller.</p>
  </section>
  {('<div class="prose"><h2>' + e(s['about'][0]) + '</h2><p>' + e(s['about'][1]) + '</p></div>') if s.get('about') else ''}
  {REAL_END('story ' + s['slug'])}
</main>
{footer()}
<script src="/reader.js?v={V('reader.js')}" defer></script>
</body>
</html>
"""
    if not s.get('live'): pg = pg.replace('index,follow', 'noindex')
    write(u, pg)


# ---------------- puzzles ----------------
def pz(i, idn, title, age, what, body, extra=''):
    return (f'<section class="pzbox" id="{idn}" {extra}><div class="pzhead"><span class="lvl">Level {i}</span><h2>{title}</h2><span class="pzage">Ages {age}</span></div>'
            f'<p class="pwhat">{what}</p>{body}<p class="pinfo" aria-live="polite"></p><div class="pwin" hidden aria-live="polite"></div></section>')
PZBOX = [
  pz(1, 'pz-memory', 'Memory match', '3+', 'Turn over two cards at a time and find the matching books. Builds memory and focus.',
      '<div class="mgrid"></div><button type="button" class="btn line small" data-size>Make it harder (6 pairs)</button>', 'data-pairs="3"'),
  pz(2, 'pz-maze', 'Dino maze', '4+', 'Help the baby dinosaur find its egg. Builds planning and pencil-control skills.',
      '<canvas width="540" height="540" tabindex="0" aria-label="Maze: move the dinosaur to the egg"></canvas><div class="dpad"><button type="button" data-dir="0,-1" aria-label="Up">▲</button><button type="button" data-dir="-1,0" aria-label="Left">◀</button><button type="button" data-dir="1,0" aria-label="Right">▶</button><button type="button" data-dir="0,1" aria-label="Down">▼</button></div><button type="button" class="btn line small" data-new>New maze</button>'),
  pz(3, 'pz-words', 'Fossil word search', '6+', 'Find the hidden dinosaur words. They go across, down and diagonally. Builds spelling and reading.',
      '<div class="wsgrid"></div><ul class="wlist"></ul><button type="button" class="btn line small" data-new>New puzzle</button>'),
  pz(4, 'pz-slide', 'Sliding picture puzzle', '7+', 'The picture is jumbled! Slide the pieces into the gap to fix it. Builds problem solving and patience.',
      '<div class="sboard"></div><button type="button" class="btn line small" data-new>Shuffle again</button>', 'data-img="/free/slide-real.jpg"')]
PZBOX_HUB = [b.replace('</section>', f'<a class="more" href="/puzzles/{p["slug"]}/">{e(p["crumb"])}: tips and full page</a></section>') for b, p in zip(PZBOX, PUZZLES)]
pzl = head('Dinosaur Puzzles for Kids: Free Online Games | Hazel & Jasper',
           'Four free dinosaur puzzles to play online, from easy to tricky: a memory match, a maze, a word search and a sliding picture puzzle. No sign-up.',
           '/puzzles/', img=SITE + '/free/slide-real.jpg', extra_ld=[org_ld(), crumbs_ld([('Home', '/'), ('Puzzles', '/puzzles/')])]) + f"""<body>
{bar()}
<main class="wrap">
  <p class="crumbs"><a href="/">Home</a> / Puzzles</p>
  <div class="prose" style="max-width:none;padding-bottom:6px"><h1>Free dinosaur puzzles for kids</h1>
  <p>Four free puzzles, from easy to tricky, like the ones in our activity books. Start at Level 1 and work your way up.</p></div>
  <div class="pzgrid">
  {''.join(PZBOX_HUB)}
  </div>
  <section class="pzmore"><h2>Want more puzzles on paper?</h2><p>Our activity books have mazes, dot-to-dots, word searches and color-by-number pages.</p>
    <div class="cta"><a class="btn sun" href="{BY['big']['url']}">{e(BY['big']['t'])}</a><a class="btn line" href="{BY['activity']['url']}">{e(BY['activity']['t'])}</a><a class="btn line" href="/free-dinosaur-coloring-pages/">Free printables</a></div></section>
</main>
{footer()}
<script src="/puzzles.js?v={V('puzzles.js')}" defer></script>
</body>
</html>
"""
write('/puzzles/', pzl)

for i, p in enumerate(PUZZLES):
    u = f"/puzzles/{p['slug']}/"; im = SITE + ('/free/slide-real.jpg' if i == 3 else '/thumb.jpg')
    ld = [org_ld(), crumbs_ld([('Home', '/'), ('Puzzles', '/puzzles/'), (p['crumb'], u)]),
          {"@context": "https://schema.org", "@type": ["WebPage", "Game"], "name": p['h1'], "description": p['desc'], "url": SITE + u, "isAccessibleForFree": True, "inLanguage": "en", "publisher": {"@id": SITE + "/#org"}}]
    write(u, head(p['title'], p['desc'], u, img=im, extra_ld=ld) + f"""<body data-book="puzzle {p['slug']}">
{bar()}
<main class="wrap">
  <p class="crumbs"><a href="/">Home</a> / <a href="/puzzles/">Puzzles</a> / {e(p['crumb'])}</p>
  <div class="prose" style="padding-bottom:10px"><h1>{e(p['h1'])}</h1><p>{e(p['intro'])}</p></div>
  <div class="pzgrid onepz">{PZBOX[i]}</div>
  <div class="prose" style="padding-bottom:0">{secs_html(p)}</div>
  <section class="prose" style="max-width:none;padding-top:0"><h2>More dinosaur puzzles to play</h2>{free_cards([PZ_KEY[k] for k in p['rel']], 'z')}
    <h2>Print a puzzle or coloring page</h2>{free_cards(p['prints'])}
    <h2>Books full of dinosaurs</h2>{book_cards([BY[k] for k in p['books']])}</section>
</main>
{footer()}
<script src="/puzzles.js?v={V('puzzles.js')}" defer></script>
</body>
</html>
""")

# ---------------- age library: three doors, one page per age ----------------
AGES = [
 dict(slug='2-4', label='Ages 2 to 4', name='Tiny readers', door='bold', band='tiny', books=['bold','stomp','scarf'], games=['memory']),
 dict(slug='4-6', label='Ages 4 to 6', name='Little explorers', door='cozy', band='little', books=['cozy','real','activity','big','sharks','bugs','mom','easter','spring','valentine','kip','loud','cloud'], games=['memory','maze']),
 dict(slug='6-9', label='Ages 6 to 9', name='Big adventurers', door='trex', band='big', books=['trex','sea','sky','b4','b5','bone'], games=['maze','word-search','picture']),
]
def door_art(a):
    f = f'ages/door-{a["slug"]}.jpg'
    return '/' + f if os.path.exists(os.path.join(ROOT, f)) else f'/c/{a["door"]}.jpg'
def doors_html():
    # one painted library tree; each door is a link. x = where that door's signboard sits, in % of the picture
    x = {'2-4': 22.6, '4-6': 50, '6-9': 77.2}
    doors = ''.join(
        f'<a class="tdoor t{a["slug"]}" href="/ages/{a["slug"]}/" style="--x:{x[a["slug"]]}%" aria-label="{a["label"]}: {a["name"]}. See books, story and games">'
        f'<span class="tsign">{a["label"].replace("Ages ", "Ages ").replace(" to ", "–")}</span><span class="tgo">{a["name"]} ▶</span></a>' for a in AGES)
    flies = ''.join(f'<i style="left:{l}%;top:{t}%;animation-delay:-{d}s"></i>' for l, t, d in ((8,40,0),(18,22,3),(31,58,6),(44,18,2),(57,66,5),(66,30,1),(81,48,4),(92,26,7),(12,74,8),(73,72,9)))
    size = 'width="1600" height="893"'
    return (f'<div class="tree"><img src="/ages/tree.jpg?v={V("ages/tree.jpg")}" alt="A giant library tree with three glowing doors, one for each age" {size} loading="lazy">'
            f'<span class="flies" aria-hidden="true">{flies}</span>{doors}</div>')

def age_tabs(on):
    tabs = [(x['slug'], x['label']) for x in AGES] + [('10-13', 'Ages 10 to 13')]
    return '<nav class="agetabs" aria-label="Choose an age">' + ''.join(f'<a href="/ages/{k}/"{" aria-current=page" if k == on else ""}>{t}</a>' for k, t in tabs) + '</nav>'

def age_page(a):
    u = f'/ages/{a["slug"]}/'
    stories = [s for s in STORIES if s['band'] == a['band'] and s.get('live')]
    read = ('<div class="sgrid">' + ''.join(story_card(s) for s in stories) + '</div>') if stories else '<p>A story for this age is on its way.</p>'
    bs = [BY[k] for k in a['books']]
    ready = [x for x in bs if not x.get('soon')]; soon = [x for x in bs if x.get('soon')]
    later = ('<h2>Coming soon</h2>' + book_cards(soon)) if soon else ''
    title = f'Books and Free Stories for {a["label"].replace("Ages", "Ages")}'
    write(u, head(f'{title} | Hazel & Jasper', f'{a["label"]}: a free story, books to take home and games for {a["name"].lower()}.', u,
                  extra_ld=[org_ld(), crumbs_ld([('Home', '/'), (a['label'], u)])]) + f"""<body>
{bar()}
<main class="wrap agepage">
  <p class="crumbs"><a href="/">Home</a> / {a['label']}</p>
  {age_tabs(a['slug'])}
  <h1>{a['name']}: {a['label'].lower()}</h1>
  <h2>1. Read a free story</h2>
  {read}
  <h2>2. Take the adventure home</h2><p class="dhint">👇 Tap any book to see it and buy it on Amazon.</p>
  {book_cards(ready)}
  {later}
  <h2>3. Play</h2>
  {free_cards([PZ_KEY[g] for g in a['games']], 'z')}
  {age_extras(a)}
</main>
{footer()}
</body>
</html>
""")
# ---------------- tap games and parents' maths page ----------------
import vedic
TAP = {'count': ('count-the-dinosaurs', 'Count the dinosaurs', 'Count them together, then tap the number.'),
       'ten': ('friends-of-10', 'Friends of 10', 'Which number makes 10? Tap it.')}
def extra_page(path, title, desc, crumb, body, script=''):
    write(path, head(f'{title} | Hazel & Jasper', desc, path, connect=' https://docs.google.com' if 'feedback.js' in script else '', extra_ld=[org_ld(), crumbs_ld([('Home', '/'), (crumb, path)])]) + f"""<body>
{bar()}
<main class="wrap">
  <p class="crumbs"><a href="/">Home</a> / {crumb}</p>
  {body}
</main>
{footer()}
{script}
</body>
</html>
""")
TEN_HELP = ('<div class="prose"><h2>How to play Friends of 10</h2><p>Two numbers are friends of 10 when they add up to 10: 1 and 9, 2 and 8, 3 and 7, 4 and 6, 5 and 5. The game shows one number; tap its friend. Each right answer earns a star.</p>'
            '<p><a class="btn sun" href="/free/friends-of-10.pdf">Print the Friends of 10 worksheet</a></p>'
            '<h2>Questions parents ask</h2><h3>What age is it for?</h3><p>Around 5 and up, once your child can count to 10. Use fingers or toys to help.</p>'
            '<h3>Why learn pairs that make 10?</h3><p>They make adding quicker: 8 + 7 + 2 is easy once you see that 8 and 2 make 10.</p></div>')
for _g, (_slug, _t, _lead) in TAP.items():
    extra_page(f'/games/{_slug}/', 'Friends of 10 Game Online: Free for Kids' if _g == 'ten' else _t, f'{_t}: a free tap game for young children. No sign-up.', _t,
        f'<div class="prose"><h1>{_t}</h1><p>👇 {_lead}</p></div><div id="tapgame" data-game="{_g}"><p class="tg-q"></p><div class="tg-a"></div><p class="tg-msg" aria-live="polite"></p></div>' + (TEN_HELP if _g == 'ten' else ''),
        f'<script src="/games.js?v={V("games.js")}"></script>')
extra_page('/vedic-maths-for-kids/', 'Vedic Maths Tricks for Parents and Kids', 'Easy mental maths tricks from Vedic maths to try with your child, with worked examples and answers.', 'Maths tricks', vedic.page_body(e, _j.load(open(os.path.join(ROOT, 'tools', 'reviews.json'), encoding='utf8'))), f'<script src="/ticket.js?v={V("ticket.js")}"></script><script src="/feedback.js?v={V("feedback.js")}"></script>')
extra_page('/9-times-table-finger-trick/', '9 Times Table Finger Trick: Video & Worksheet', 'Learn the 9 times table with your fingers: a short video, simple steps and a free printable worksheet.', '9 times finger trick',
    '<div class="prose"><h1>9 times table finger trick</h1><p>Watch, copy with your own hands, then try the worksheet.</p></div>'
    '<section class="trick"><video controls playsinline preload="none" poster="/videos/nines.jpg" width="720" height="720" aria-label="Video: the 9 times finger trick"><source src="/videos/nines.mp4" type="video/mp4"></video>'
    '<h2>How it works</h2><ol><li>Hold up all ten fingers and count them from the left.</li><li>For 4 x 9, bend finger number 4.</li><li>Fingers before the bent one are tens: 3.</li><li>Fingers after it are ones: 6. The answer is 36.</li></ol>'
    '<p><a class="btn sun" href="/free/nine-times-finger-trick.pdf">Print the finger trick worksheet</a></p>'
    '<h2>The 9 times table</h2><p>' + ' · '.join(f'{n} x 9 = {n*9}' for n in range(1, 11)) + '</p><p><a href="/vedic-maths-for-kids/">More mental maths tricks</a></p></section>')
_dq = [BY[k] for k in ('trex', 'sea', 'sky', 'b4', 'b5')]
extra_page('/dinosaur-chapter-books-for-2nd-and-3rd-graders/', 'Dinosaur Chapter Books for 2nd and 3rd Graders', 'Five short dinosaur chapter books for ages 6 to 9, with real dinosaur facts. The Dino-Quest Club by Jasper Fernley, in order.', 'Dinosaur chapter books',
    '<div class="prose"><h1>Dinosaur chapter books for 2nd and 3rd graders</h1><p>The Dino-Quest Club is our own series, written for readers of about 6 to 9. Leo and Maya travel back in time with a fossil compass. The chapters are short and the books are Kindle eBooks, read on a Kindle, phone or tablet.</p>'
    '<h2>Read them in order</h2></div>' + book_cards(_dq) +
    '<div class="prose"><h2>Is your reader ready?</h2><p>Open the first chapter together. If they can read a page with only a little help, they are ready; if not, read it aloud to them.</p><p><a class="btn sun" href="/free-story/">Read the opening free</a></p></div>')
def age_extras(a):
    out = ''
    for g in {'2-4': ['count'], '4-6': ['count', 'ten'], '6-9': ['ten']}[a['slug']]:
        out += f'<a class="bcard fcard" href="/games/{TAP[g][0]}/"><b>{TAP[g][1]}</b><span class="bc-go">Tap to play</span></a>'
    if a['slug'] != '2-4':
        out += '<a class="bcard fcard" href="/9-times-table-finger-trick/"><b>9 times finger trick</b><span class="bc-go">Watch and print</span></a>'
    if a['slug'] == '6-9':
        out += '<a class="bcard fcard" href="/dinosaur-chapter-books-for-2nd-and-3rd-graders/"><b>Chapter book guide</b><span class="bc-go">For 2nd and 3rd grade</span></a>'
    out = '<div class="bcards fcards">' + out + '</div>'
    if a['slug'] != '2-4':
        out += '<h2>For mums and dads</h2><p><a class="btn sun" href="/vedic-maths-for-kids/">Quick maths tricks to teach at home ▶</a></p>'
    return out
for _a in AGES: age_page(_a)

# ---------------- ages 10 to 13: The Fossil Compass Files (coming soon) ----------------
TEEN_URL, CH1_URL = '/ages/10-13/', '/ages/10-13/the-second-needle-chapter-1/'
TEEN_BOOKS = [
 ('The Second Needle', 'The compass has a needle everyone says is broken. Tonight it moved, and it is pointing to a sea that dried up 80 million years ago.'),
 ('The Torn Pages', 'A boy went missing in 1922. So why can Maya and Leo hear him calling, in a voice that sounds a bit too much like someone they love?'),
 ('The Other Compass', 'Ice Age snow, a second compass and two Leos. Only one of them is real.'),
 ('True North', 'One last jump, and everyone has to be counted home.')]
def md_line(t):
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', e(t))
    return re.sub(r'\*(.+?)\*', r'<em>\1</em>', t)
def ch1_html():
    art = {'kitchen': ('Grandpa at the kitchen table while Maya holds the compass and Leo hugs a cereal box', 618, 462),
           'page': ('An old notebook page with pencil drawings of a mosasaur skull and teeth', 618, 462)}
    out = []
    for block in open(os.path.join(ROOT, 'tools', 'second-needle-ch1.md'), encoding='utf8').read().split('\n\n'):
        b = block.strip()
        if not b or b.startswith('#'): continue
        m = re.match(r'\[PICTURE: (\w+)\]', b)
        if m:
            alt, w, h = art[m[1]]
            out.append(f'<img class="chpic" src="/ages/10-13/{m[1]}.jpg" alt="{alt}" width="{w}" height="{h}" loading="lazy">')
        else:
            out.append(f'<p{" class=msg" if b.startswith("**") else ""}>{md_line(b)}</p>')
    return ''.join(out)
extra_page(TEEN_URL, 'Spooky Mystery Books for Ages 10 to 13', 'The Fossil Compass Files: a funny, spooky time-travel mystery series for ages 10 to 13. Read chapter 1 free. Books coming soon.', 'Ages 10 to 13',
    age_tabs('10-13') +
    '<div class="prose teenhead"><p class="page-age">Ages 10 to 13 · coming soon</p><h1>The Fossil Compass Files</h1>'
    '<p>Funny, spooky time-travel mysteries with real science inside. Some suspense and a few shivers, but no gore.</p>'
    f'<div class="cta"><a class="btn sun" href="{CH1_URL}">👉 Read chapter 1 free</a></div></div>'
    f'<a class="teencomic" href="{CH1_URL}"><img src="/ages/10-13/comic.jpg" alt="Comic page: Grandpa asks which needle moved, while a faint figure watches from the window" width="410" height="523"><span>Look at the window. Then read chapter 1.</span></a>'
    '<h2>Four books, one mystery</h2><ol class="teenlist">' +
    ''.join(f'<li><b>Book {i}: {t}</b><span>{d}</span></li>' for i, (t, d) in enumerate(TEEN_BOOKS, 1)) + '</ol>'
    '<div class="prose"><h2>For mums and dads</h2><p>Each book ends with field notes: the real science behind the story, a few words worth keeping and questions to talk about together.</p>'
    + (f'<p><a class="btn line" href="{FORM_NEWS}" target="_blank" rel="noopener">Sign up to hear when Book 1 is out</a></p>' if FORM_NEWS else '') + '</div>')
extra_page(CH1_URL, 'The Second Needle: Free Chapter 1, Ages 10 to 13', 'Read chapter 1 of The Second Needle free: a compass needle that was supposed to be broken starts to move. A spooky, funny mystery for ages 10 to 13.', 'Free chapter',
    '<article class="prose story teen"><p class="page-age">Free chapter · Ages 10 to 13</p><h1>Chapter 1: It Moved</h1>' + ch1_html() +
    f'<p class="tbc">To be continued… Book 1 is coming soon.</p><div class="cta"><a class="btn sun" href="{TEEN_URL}">See the series</a>'
    + (f'<a class="btn line" href="{FORM_NEWS}" target="_blank" rel="noopener">Tell me when it is out</a>' if FORM_NEWS else '') + '</div></article>')
write('/index.html', home.replace('<section class="freekids"', '<section id="ages" class="wrap"><h2>Choose your reader\'s age</h2>' + '<p class="dhint">👇 Tap a door to open the books, free story and games for that age.</p>' + doors_html() + f'<a class="nightdoor" href="{TEEN_URL}"><img src="/ages/10-13/door.jpg" alt="" width="367" height="130" loading="lazy"><span><b>Ages 10–13: The Fossil Compass Files</b><small>The needle everyone said was broken just moved. Read chapter 1 free.</small><em>Open if you dare ▶</em></span></a></section>\n<section class="freekids"', 1))

# ---------------- sitemap, robots, llms ----------------
urls = ['/', '/ages/10-13/', '/ages/10-13/the-second-needle-chapter-1/'] + ['/9-times-table-finger-trick/', '/dinosaur-chapter-books-for-2nd-and-3rd-graders/'] + ['/vedic-maths-for-kids/'] + ['/games/' + t[0] + '/' for t in TAP.values()] + ['/ages/' + x['slug'] + '/' for x in AGES] + ((['/stories/'] + ['/stories/' + s['slug'] + '/' for s in STORIES if s.get('live')]) if STORIES_LIVE else []) + ['/free-dinosaur-coloring-pages/', *[f'/printables/{p["slug"]}/' for p in PRINTABLES], '/puzzles/', *[f'/puzzles/{p["slug"]}/' for p in PUZZLES], '/free-story/', '/play/'] + [b['url'] for b in BOOKS] + ['/about/', '/privacy/']
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
for u in urls:
    img = ''
    for b in BOOKS:
        if b['url'] == u: img = f'<image:image><image:loc>{SITE}/c/{b["k"]}.jpg</image:loc></image:image>'
    for p in PRINTABLES:
        if u == f'/printables/{p["slug"]}/': img = f'<image:image><image:loc>{SITE}/free/{p["thumb"]}.jpg</image:loc></image:image>'
    if u.startswith('/free-dino'): img = f'<image:image><image:loc>{SITE}/free/t-rex-preview.jpg</image:loc></image:image>'
    sm += f'  <url><loc>{SITE}{u}</loc><lastmod>{LASTMOD.get(u, TODAY)}</lastmod>{img}</url>\n'
sm += '</urlset>\n'
open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(sm)
open(os.path.join(ROOT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nDisallow: /tools/\n\nUser-agent: Google-Extended\nAllow: /\nDisallow: /tools/\n\nSitemap: {SITE}/sitemap.xml\n')
llms = '# Hazel & Jasper Books\n\n> Independent children\'s book publisher in Winnipeg, Canada. Dinosaur and animal colouring books, activity books (ages 2 to 8, printed paperbacks) and the Dino-Quest Club dinosaur chapter books (ages 6 to 9, Kindle eBooks). All sold on Amazon.\n\n## Books\n'
for b in BOOKS:
    llms += f'- [{b["t"]}]({SITE}{b["url"]}): {"Coming soon (not on sale yet)" if b.get("soon") else FMT[b["fmt"]][0]} by {b["a"]}, {b["age"].lower()}. {b["d"]}\n'
llms += f'\n## Free printables and puzzles\n- [All free dinosaur coloring pages and printables]({SITE}/free-dinosaur-coloring-pages/)\n' + ''.join(f'- [{p["crumb"]}]({SITE}/printables/{p["slug"]}/): {p["desc"]}\n' for p in PRINTABLES) + ''.join(f'- [{p["crumb"]}]({SITE}/puzzles/{p["slug"]}/): {p["desc"]}\n' for p in PUZZLES)
open(os.path.join(ROOT, 'llms.txt'), 'w').write(llms)
print('built', len(urls), 'pages; pixel', PIXEL_ID or '(none yet)')

# consent.js with pixel id
tpl = open(os.path.join(ROOT, 'tools', 'consent.tpl.js')).read()
open(os.path.join(ROOT, 'consent.js'), 'w').write(tpl.replace('__PIXEL__', PIXEL_ID))
