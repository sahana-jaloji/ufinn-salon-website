"""Generates the static pages. Run: python3 tools/build.py  (set SITE_URL first for correct SEO links)"""
import os, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.environ.get("SITE_URL", "https://ufinn-salon.vercel.app").rstrip("/")
PHONE_TEL, WA = "+919972313816", "https://wa.me/919972313816?text=Hi%20U%20Finn%2C%20I%27d%20like%20to%20book%20an%20appointment"
ADDR = "Abhishek Circle, Main Road, Lokanayaka Nagar, Vijay Nagar 2nd Stage, Mahadeshwara Badavane Layout, Mysuru, Karnataka 570017"
IG1, IG2 = "https://www.instagram.com/ufinn.unisexsalon/", "https://www.instagram.com/ufinn_salon/"
MAPS = "https://maps.app.goo.gl/cbpHfT89MfHi4xAP8"
EMBED = "https://www.google.com/maps?q=12.3410164,76.6150299&z=16&output=embed"
NAV = [("index","Home"),("services","Services"),("gallery","Gallery"),("about","About"),("contact","Contact")]

def href(k): return "/" if k=="index" else f"/{k}"

def ld(page_url):
    return json.dumps({"@context":"https://schema.org","@type":"HairSalon","name":"U Finn Unisex Salon",
      "image":f"{SITE}/assets/img/storefront.webp","url":SITE,"telephone":PHONE_TEL,"priceRange":"₹₹",
      "address":{"@type":"PostalAddress","streetAddress":"Abhishek Circle, Main Road, Lokanayaka Nagar, Vijay Nagar 2nd Stage","addressLocality":"Mysuru","addressRegion":"Karnataka","postalCode":"570017","addressCountry":"IN"},
      "geo":{"@type":"GeoCoordinates","latitude":12.3410164,"longitude":76.6150299},
      "closes":"21:30","aggregateRating":{"@type":"AggregateRating","ratingValue":"4.9","reviewCount":"98"},
      "hasMap":MAPS,"sameAs":[IG1,IG2]}, ensure_ascii=False)

def page(key, title, desc, body, hero_preload=None):
    nav = "".join(f'<li><a href="{href(k)}"{" aria-current=page" if k==key else ""}>{n}</a></li>' for k,n in NAV)
    url = SITE + ("/" if key=="index" else f"/{key}")
    pre = f'<link rel="preload" as="image" href="{hero_preload}" type="image/webp">' if hero_preload else ""
    foot = "".join(f'<li><a href="{href(k)}">{n}</a></li>' for k,n in NAV)
    return f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{url}"><meta name="theme-color" content="#f4ddd6">
<meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/assets/img/curls-glow.webp"><meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/img/logo.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Jost:wght@400;500&family=Pinyon+Script&display=swap" rel="stylesheet">
{pre}<link rel="stylesheet" href="/css/style.css"><link rel="stylesheet" href="/css/chatbot.css">
<script type="application/ld+json">{ld(url)}</script>
</head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap nav">
<a class="brand" href="/" aria-label="U Finn Unisex Salon, home"><img src="/assets/img/logo.png" width="46" height="46" alt=""><span><b>U Finn</b><small>Unisex Salon</small></span></a>
<nav aria-label="Main"><ul class="menu" id="menu">{nav}</ul></nav>
<a class="btn sm" href="{WA}" target="_blank" rel="noopener">Book on WhatsApp</a>
<button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="menu"><span></span><span></span><span></span></button>
</div></header>
<main id="main">{body}</main>
<footer class="site-footer"><div class="wrap"><div class="fgrid">
<div><h4>U Finn Unisex Salon</h4><p>Hair, scalp and face care for everyone in Vijayanagar, Mysuru. Rated 4.9 by 98 Google reviewers.</p></div>
<div><h4>Explore</h4><ul>{foot}</ul></div>
<div><h4>Follow</h4><ul><li><a href="{IG1}" target="_blank" rel="noopener">@ufinn.unisexsalon</a></li><li><a href="{IG2}" target="_blank" rel="noopener">@ufinn_salon</a></li><li><a href="{MAPS}" target="_blank" rel="noopener">Google Maps</a></li></ul></div>
<div><h4>Visit</h4><address style="font-style:normal"><p>{ADDR}</p><p style="margin-top:8px"><a href="tel:{PHONE_TEL}">099723 13816</a><br>Open until 9:30 PM</p></address></div>
</div><div class="fbottom"><span>© 2026 U Finn Unisex Salon, Mysuru</span><span>Hair salon · Hair spa · Face massage</span></div></div></footer>
<a class="wa" href="{WA}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">WhatsApp us</a>
<!-- Shared AI chatbot: included by this common template on every generated page -->
<div id="chatbot-container">
  <button id="chatbot-toggle" type="button" aria-label="Open U Finn assistant">Chat with us</button>
  <div id="chatbot-window" role="dialog" aria-label="U Finn Assistant" aria-modal="false">
    <div class="chat-header">
      <h3>U Finn Assistant</h3>
      <button id="chatbot-close" type="button" aria-label="Close chatbot">×</button>
    </div>
    <div id="chat-messages" aria-live="polite">
      <div class="bot-message">Hello! Welcome to U Finn Unisex Salon. How can I help you today?</div>
    </div>
    <div class="chat-input">
      <input type="text" id="user-input" placeholder="Ask about our services..." autocomplete="off" aria-label="Your message">
      <button id="send-button" type="button">Send</button>
    </div>
  </div>
</div>
<script src="/js/main.js" defer></script>
<script src="/js/chatbot.js" defer></script></body></html>'''

ICON = {
 "cut":'<svg viewBox="0 0 32 32"><circle cx="9" cy="9" r="3.5"/><circle cx="9" cy="23" r="3.5"/><path d="M12 11l16 13M12 21L28 8"/></svg>',
 "spa":'<svg viewBox="0 0 32 32"><path d="M16 4c4 5 6 8 6 12a6 6 0 0 1-12 0c0-4 2-7 6-12z"/><path d="M8 27h16"/></svg>',
 "smooth":'<svg viewBox="0 0 32 32"><path d="M10 4c-3 8 3 12 0 24M16 4c-3 8 3 12 0 24M22 4c-3 8 3 12 0 24"/></svg>',
 "colour":'<svg viewBox="0 0 32 32"><path d="M16 3l2.5 7.5L26 13l-7.5 2.5L16 23l-2.5-7.5L6 13l7.5-2.5z"/><path d="M25 22l1 3 3 1-3 1-1 3-1-3-3-1 3-1z"/></svg>',
 "massage":'<svg viewBox="0 0 32 32"><path d="M8 18c0-6 3-11 8-11s8 5 8 11"/><path d="M5 20l5 6h12l5-6"/></svg>',
 "face":'<svg viewBox="0 0 32 32"><ellipse cx="16" cy="16" rx="9" ry="12"/><path d="M12 14h.01M20 14h.01M12 21c2.5 2 5.500 2 8 0"/></svg>'}
SERVICES = [
 ("cut","Haircuts &amp; layering","Cuts shaped around your face, hair type and how much time you want to spend styling in the morning. Layers, trims, fringes and volume for women, men and kids.","Haircut · Layers · Blow-dry"),
 ("spa","Hair spa","A deep-conditioning ritual with a scalp and head massage, for dry, dull or tired hair. One of the treatments guests mention most in their reviews.","Hair spa · Head massage"),
 ("smooth","Smoothing &amp; botox treatments","Straightening and botox-style treatments that leave long hair glossy, soft and easier to manage. Ask which one suits your hair's current condition.","Botox · Smoothing"),
 ("colour","Colour &amp; highlights","Burgundy tones, copper streaks, soft highlights and all-over colour, applied by hair artists who check your hair health first.","Highlights · Global colour"),
 ("massage","Head &amp; face massage","Slow, relaxing massage as part of a hair spa or on its own. Guests often say this is the moment they finally switch off.","Head massage · Face massage"),
 ("face","Facials &amp; skin care","Face care to freshen tired skin before an event or as a regular treat. Call us to hear which facial fits your skin this week.","Facial · Cleanup")]

CTA = f'<a class="btn" href="{WA}" target="_blank" rel="noopener">Book on WhatsApp</a>'
REVIEWS = [("One of the best salons I have ever visited. Everybody is friendly and everything is hygienic and well maintained. No second thought, just go.","Preethi R, Google review"),
 ("Very relaxing face massage, and the haircut by Raj was fantastic. Thank you for making me so comfortable.","Chandana Anand, Google review"),
 ("The haircut turned out really nice and the hair spa with massage was so relaxing. Excellent service overall.","Swathi N Shetty, Google review"),
 ("It was my first visit and I loved the service and the environment too.","First-time guest, Google review")]
deck = "".join(f"<article><blockquote>“{q}”</blockquote><cite>{c}</cite></article>" for q,c in REVIEWS)

# ---------- HOME ----------
stack = ""
for i,(img,h,p,tags,link) in enumerate([
 ("curls-glow","Cuts, layers and curls","Soft layers and bouncy curls that hold their shape from morning to the last dance. Bring a photo or let us suggest.",["Haircut","Layers","Curls"],"services"),
 ("smooth-long","Smooth, glossy length","Botox and smoothing treatments for hair that falls straight, shines under any light and stays manageable.",["Botox","Smoothing","Hair spa"],"services"),
 ("curls-burgundy","Colour with character","Burgundy, copper and soft highlights placed to move with your cut, not fight it.",["Highlights","Global colour"],"services")]):
    stack += f'<article class="stack-card" style="--i:{i}"><img src="/assets/img/{img}-sm.webp" srcset="/assets/img/{img}-sm.webp 520w,/assets/img/{img}.webp 1100w" sizes="(max-width:900px) 100vw,45vw" alt="{h} at U Finn Unisex Salon, Mysuru" loading="lazy" width="520" height="700"><div><span class="script">{["Signature","Treatment","Finishing touch"][i]}</span><h3>{h}</h3><p>{p}</p><ul>{"".join(f"<li>{t}</li>" for t in tags)}</ul><a class="tlink" href="/{link}">See all services</a></div></article>'

home = f'''
<section class="hero"><div class="wrap">
<div><p class="script seq" style="--d:0">Vijayanagar, Mysuru</p>
<h1 class="seq" style="--d:1">Come as you are.<br>Leave ready for the photograph.</h1>
<p class="lead seq" style="--d:2">A calm, spotless unisex salon for haircuts, hair spa, botox treatments and face massage. Walk in on a Tuesday or plan the weeks before a wedding.</p>
<div class="actions seq" style="--d:3">{CTA}<a class="btn ghost" href="/services">See services</a></div>
<div class="rating seq" style="--d:4"><strong>4.9</strong><span><span class="stars" aria-hidden="true">★★★★★</span><br>from 98 Google reviews</span></div></div>
<div class="arch-stage"><div class="ring"></div>
<div class="arch main"><img src="/assets/img/curls-glow.webp" width="1100" height="1717" alt="Long layered curls styled at U Finn Unisex Salon" fetchpriority="high"></div>
<div class="arch small"><video data-loop muted loop playsinline preload="none" poster="/assets/video/styling.jpg" aria-label="Stylist working with a client"><source src="/assets/video/styling.mp4" type="video/mp4"></video></div></div>
</div></section>

<section class="bg-cream"><div class="wrap"><div class="sec-head reveal"><span class="script">What we do best</span><h2>Three things guests come back for</h2><p class="lead">Every visit starts with a short conversation about your hair, your schedule and the occasion.</p></div>
<div class="stack">{stack}</div></div></section>

<section><div class="wrap split">
<div class="photo-offset reveal"><div class="dot"></div><img src="/assets/img/storefront.webp" alt="U Finn Unisex Salon shopfront at Abhishek Circle, Vijay Nagar" loading="lazy" width="1100" height="508" style="aspect-ratio:4/5;object-position:30% 50%"></div>
<div class="reveal"><span class="script">Find us</span><h2>Right at Abhishek Circle</h2><p class="lead" style="margin:16px 0 26px">Look for the black U Finn board above the main road in Vijay Nagar 2nd Stage. Guests say the space is clean, relaxing and easy to settle into, and that the team, especially Raj and Nirmala, makes you feel looked after.</p>
<a class="btn ghost" href="/contact">Directions and hours</a></div></div></section>

<section class="bg-blush"><div class="wrap"><div class="sec-head center reveal"><span class="script">Recent work</span><h2>Hair we are proud of</h2></div>
<div class="arch-row reveal">
<figure><img src="/assets/img/smooth-long-sm.webp" alt="Long, sleek straight hair" loading="lazy" width="520" height="693"></figure>
<figure><img src="/assets/img/curls-wave-sm.webp" alt="Soft wavy layers" loading="lazy" width="520" height="693"></figure>
<figure><img src="/assets/img/before-after-sm.webp" alt="Before and after hair transformation" loading="lazy" width="520" height="1126" style="object-position:center"></figure>
<figure><img src="/assets/img/client-smile-sm.webp" alt="Smiling client with fresh curls" loading="lazy" width="520" height="554"></figure></div>
<p class="center" style="margin:46px auto 0"><a class="btn" href="/gallery">Open the gallery</a></p></div></section>

<section><div class="wrap deck-wrap">
<div class="reveal"><span class="script">Kind words</span><h2>What guests wrote about us</h2><p class="lead" style="margin-top:14px">Tap a card or use the arrows to flip through real Google reviews.</p>
<div class="deck-ctl"><button class="circle prev" aria-label="Previous review">←</button><button class="circle next" aria-label="Next review">→</button></div></div>
<div class="deck" role="region" aria-label="Guest reviews" aria-live="off">{deck}</div></div></section>
'''
# ---------- SERVICES ----------
rows = "".join(f'<div class="svc reveal"><div class="ico">{ICON[k]}</div><div><h3>{t}</h3><p style="margin-top:8px;font-size:.9rem;color:var(--mauve)">{tags}</p></div><p>{d}</p></div>' for k,t,d,tags in SERVICES)
services = f'''<section class="page-hero"><div class="wrap"><span class="script">The menu</span><h1>Services</h1><p class="lead" style="margin-top:14px">For women, men and children, under one roof.</p></div></section>
<section style="padding-top:30px"><div class="wrap"><div class="menu-list">{rows}</div>
<div class="note reveal"><h3>Prices and timings</h3><p style="margin-top:8px">Prices depend on hair length, thickness and the products used, so we quote after a quick look at your hair. Message or call for an estimate before you visit.</p><p style="margin-top:18px">{CTA} <a class="btn ghost" href="tel:{PHONE_TEL}" style="margin-left:8px">Call 099723 13816</a></p></div></div></section>'''
# ---------- GALLERY ----------
imgs = [("curls-glow","curls","Voluminous layered curls, back view"),("smooth-long","smooth","Long sleek straight hair"),("before-after","transform","Before and after hair makeover with U Finn"),
 ("curls-burgundy","curls","Dark curls with burgundy highlights"),("smooth-bob","smooth","Sleek straight shoulder-length cut"),("layers-pair","curls","Copper highlights before and after curling"),
 ("client-smile","transform","Happy client with freshly styled curls"),("curls-wave","curls","Soft waves and layers"),("storefront","salon","U Finn Unisex Salon storefront")]
figs = "".join(f'<figure data-cat="{c}"><img src="/assets/img/{n}-sm.webp" data-full="/assets/img/{n}.webp" alt="{a}" loading="lazy"></figure>' for n,c,a in imgs)
vids = "".join(f'<figure class="vcard"><video preload="none" playsinline poster="/assets/video/{n}.jpg"><source src="/assets/video/{n}.mp4" type="video/mp4"></video><button class="play" aria-label="Play video: {t}"><i>▶</i></button><figcaption>{t}</figcaption></figure>' for n,t in [("styling","In the chair"),("reveal","The finish"),("texture","Smooth texture"),("tour","The salon"),("finish","Behind the scenes")])
gallery = f'''<section class="page-hero"><div class="wrap"><span class="script">Our work</span><h1>Gallery</h1><p class="lead" style="margin-top:14px">Real results from real guests in our chairs.</p></div></section>
<section style="padding-top:20px"><div class="wrap"><div class="chips" role="group" aria-label="Filter photos">
<button class="chip" data-f="all" aria-pressed="true">All</button><button class="chip" data-f="curls" aria-pressed="false">Curls and layers</button><button class="chip" data-f="smooth" aria-pressed="false">Smooth and straight</button><button class="chip" data-f="transform" aria-pressed="false">Transformations</button><button class="chip" data-f="salon" aria-pressed="false">The salon</button></div>
<div class="masonry">{figs}</div></div></section>
<section class="bg-blush" id="videos"><div class="wrap"><div class="sec-head"><span class="script">In motion</span><h2>Watch us work</h2><p class="lead">Short clips from the salon floor. Tap to play.</p></div><div class="video-grid">{vids}</div></div></section>
<dialog class="lb" aria-label="Photo viewer"><button aria-label="Close">×</button><img alt=""></dialog>'''
# ---------- ABOUT ----------
about = f'''<section class="page-hero"><div class="wrap"><span class="script">Our story</span><h1>A salon that feels like a good morning</h1></div></section>
<section><div class="wrap split"><div class="photo-offset reveal"><img src="/assets/img/curls-wave.webp" alt="Soft layered waves by U Finn stylists" loading="lazy" width="1100" height="1700"></div>
<div class="reveal"><h2>Calm hands, clear advice</h2><p class="lead" style="margin:16px 0">U Finn is a neighbourhood unisex salon at Abhishek Circle in Vijay Nagar. We built it around a simple idea: you should leave looking like yourself on your best day, not like a trend.</p><p class="lead">Guests tell us three things most often: the space is clean, the team is friendly, and the hair spa and face massage are properly relaxing. We are happy to hear that, and we keep working on it.</p></div></div></section>
<section class="bg-cream"><div class="wrap"><div class="sec-head center"><span class="script">The team</span><h2>People you will meet</h2></div>
<div class="team"><div class="member reveal"><div class="mono">R</div><h3>Raj</h3><p>Hair artist. Named by many guests for haircuts and layering.</p></div>
<div class="member reveal"><div class="mono">N</div><h3>Nirmala</h3><p>Face and head massage. Praised for relaxing, comfortable sessions.</p></div>
<div class="member reveal"><div class="mono">U</div><h3>The U Finn team</h3><p>Stylists and therapists who keep every station spotless and every guest at ease.</p></div></div></div></section>
<section><div class="wrap center"><h2>Come and see for yourself</h2><p class="lead" style="margin:14px auto 26px">Rated 4.9 across 98 Google reviews.</p>{CTA}</div></section>'''
# ---------- CONTACT ----------
opts = "".join(f"<option>{t.replace('&amp;','and')}</option>" for _,t,_,_ in SERVICES)
contact = f'''<section class="page-hero"><div class="wrap"><span class="script">Say hello</span><h1>Book a visit</h1></div></section>
<section style="padding-top:30px"><div class="wrap"><div class="contact-grid">
<form class="form-card" id="book"><h2 style="font-size:2.3rem">Tell us what you need</h2>
<label for="n">Your name</label><input id="n" name="name" required autocomplete="name">
<label for="s">Service</label><select id="s" name="service">{opts}</select>
<label for="w">Preferred day and time</label><input id="w" name="when" placeholder="e.g. Saturday evening">
<label for="m">Anything we should know?</label><textarea id="m" name="note" rows="3"></textarea>
<button class="btn" type="submit">Send on WhatsApp</button></form>
<div class="contact-photo"><img src="/assets/img/before-after.webp" alt="Hair before and after at U Finn" loading="lazy" style="object-position:center 30%"></div></div>
<div class="info-bar"><div><h3>Call</h3><a href="tel:{PHONE_TEL}">099723 13816</a></div><div><h3>Location</h3><p>Abhishek Circle, Main Road, Vijay Nagar 2nd Stage, Mysuru 570017</p></div><div><h3>Hours</h3><p>Open daily, closes 9:30 PM. Call to confirm today’s timings.</p></div></div></div></section>
<section class="bg-cream"><div class="wrap"><div class="sec-head"><h2>Find us on the map</h2><p class="lead">Plus code 8JR8+C2 Mysuru. <a class="tlink" href="{MAPS}" target="_blank" rel="noopener">Open in Google Maps</a></p></div>
<iframe class="map" title="U Finn Unisex Salon on Google Maps" src="{EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></section>'''

# ---------- v2: images, stats, new contact ----------
def U(pid, w=900): return f"https://images.unsplash.com/photo-{pid}?auto=format&fit=crop&w={w}&q=75"
CUT, FACE, MASSAGE = "1634480258143-ffb5e6df0029", "1761718209835-c8586b7dcac0", "1712725213051-8d7d6a52edaf"
def pic(src, fb, alt, extra=""):
    on = f" onerror=\"this.onerror=null;this.src='{fb}'\"" if fb else ""
    return f'<img src="{src}" alt="{alt}" loading="lazy"{on} {extra}>'
SVC_IMG = {
 "cut":(U(CUT),"/assets/img/curls-glow-sm.webp","Male hairstylist cutting a woman's hair in front of a salon mirror"),
 "spa":("/assets/img/curls-wave.webp",None,"Soft glossy waves after a hair spa at U Finn"),
 "smooth":("/assets/img/smooth-long.webp",None,"Long, sleek, smoothed hair"),
 "colour":("/assets/img/curls-burgundy.webp",None,"Dark curls with burgundy highlights"),
 "massage":(U(MASSAGE),"/assets/img/client-smile-sm.webp","Man relaxing with a towel on his head during a head massage"),
 "face":(U(FACE),"/assets/img/client-smile-sm.webp","Facial treatment with a soft brush and cream")}
rows = ""
for i,(k,t,d,tags) in enumerate(SERVICES):
    s,fb,a = SVC_IMG[k]
    rows += f'<article class="svc2{" flip" if i%2 else ""} reveal"><div class="svc2-img">{pic(s,fb,a,"width=900 height=700")}</div><div class="svc2-txt"><div class="ico">{ICON[k]}</div><h3>{t}</h3><p class="tags">{tags}</p><p>{d}</p><a class="tlink" href="{WA}" target="_blank" rel="noopener">Ask about this service</a></div></article>'
services = f'''<section class="page-hero"><div class="wrap"><span class="script">The menu</span><h1>Services</h1><p class="lead" style="margin-top:14px">For women, men and children, under one roof.</p></div></section>
<section style="padding-top:30px"><div class="wrap"><div class="svc2-list">{rows}</div>
<div class="note reveal"><h3>Prices and timings</h3><p style="margin-top:8px">Prices depend on hair length, thickness and the products used, so we quote after a quick look at your hair. Message or call for an estimate before you visit.</p><p style="margin-top:18px">{CTA} <a class="btn ghost" href="tel:{PHONE_TEL}" style="margin-left:8px">Call 099723 13816</a></p></div></div></section>'''

stats = '''<section class="stats"><div class="wrap"><div class="stat"><b data-count="4.9" data-dec="1">4.9</b><span>Google rating out of 5</span><div class="starfill" aria-hidden="true">★★★★★</div></div>
<div class="stat"><b data-count="98">98</b><span>Google reviews from real guests</span></div>
<div class="stat"><b data-count="6">6</b><span>Core services under one roof</span></div></div></section>
'''
home = home.replace('<strong>4.9</strong>','<strong data-count="4.9" data-dec="1">4.9</strong>')
home = home.replace('<section class="bg-cream"><div class="wrap"><div class="sec-head reveal"><span class="script">What we do best</span>', stats+'<section class="bg-cream"><div class="wrap"><div class="sec-head reveal"><span class="script">What we do best</span>',1)

about = about.replace(about[about.index('<div class="team">'):about.index('</div></div></section>', about.index('<div class="team">'))],
 '<div class="team">'
 + f'<div class="member reveal"><div class="mphoto">{pic(U(CUT,700),"/assets/img/curls-glow-sm.webp","Raj, hair artist at U Finn Unisex Salon, cutting hair","width=700 height=875")}</div><h3>Raj</h3><p>Hair artist. Named by many guests for haircuts and layering.</p></div>'
 + f'<div class="member reveal"><div class="mphoto">{pic(U(FACE,700),"/assets/img/client-smile-sm.webp","Nirmala, face and head massage specialist at U Finn, giving a facial","width=700 height=875")}</div><h3>Nirmala</h3><p>Face and head massage. Praised for relaxing, comfortable sessions.</p></div>'
 + '<div class="member reveal"><div class="mphoto"><img src="/assets/img/storefront.webp" alt="The U Finn Unisex Salon team shopfront" loading="lazy" width="700" height="875" style="object-position:28% 50%"></div><h3>The U Finn team</h3><p>Stylists and therapists who keep every station spotless and every guest at ease.</p></div>'
 )

def qi(p): return f'<svg viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'
quick = "".join(f'<a class="qcard" href="{h}"{t}><span class="qi">{qi(p)}</span><b>{b}</b><small>{s}</small></a>' for h,t,p,b,s in [
 (f"tel:{PHONE_TEL}","",'<path d="M5 4h4l2 5-2.500 1.500a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',"Call us","099723 13816"),
 (WA,' target="_blank" rel="noopener"','<path d="M4 20l1.300-4A8 8 0 1 1 8 18.700z"/>',"WhatsApp","Quickest way to book"),
 (IG1,' target="_blank" rel="noopener"','<rect x="4" y="4" width="16" height="16" rx="5"/><circle cx="12" cy="12" r="3.500"/><path d="M17 7h.01"/>',"Instagram","@ufinn.unisexsalon"),
 (MAPS,' target="_blank" rel="noopener"','<path d="M12 21s7-6 7-11a7 7 0 0 0-14 0c0 5 7 11 7 11z"/><circle cx="12" cy="10" r="2.500"/>',"Directions","Open in Google Maps")])
contact = f'''<section class="page-hero contact-hero"><div class="wrap split"><div><span class="script">Say hello</span><h1>Book a visit</h1><p class="lead" style="margin:14px 0 28px">Message us on WhatsApp, call, or fill in the form. We usually reply the same day.</p><div class="quick">{quick}</div></div>
<div class="portrait-arch"><img src="/assets/img/client-smile.webp" alt="Smiling guest with freshly styled curls at U Finn" width="1031" height="1100" fetchpriority="high"></div></div></section>
<section style="padding-top:20px"><div class="wrap contact-split">
<form class="form-card" id="book"><h2 style="font-size:2.2rem">Tell us what you need</h2><p class="lead" style="font-size:1rem;margin-top:6px">This opens WhatsApp with your details filled in.</p>
<label for="n">Your name</label><input id="n" name="name" required autocomplete="name">
<label for="s">Service</label><select id="s" name="service">{opts}</select>
<label for="w">Preferred day and time</label><input id="w" name="when" placeholder="e.g. Saturday evening">
<label for="m">Anything we should know?</label><textarea id="m" name="note" rows="3"></textarea>
<button class="btn" type="submit">Send on WhatsApp</button></form>
<aside class="visit-card"><h2 style="font-size:2.2rem">Visit the salon</h2>
<dl><dt>Address</dt><dd>Abhishek Circle, Main Road, Lokanayaka Nagar, Vijay Nagar 2nd Stage, Mysuru, Karnataka 570017</dd>
<dt>Hours</dt><dd>Open daily, closes at 9:30 PM. Please call to confirm today’s timings.</dd>
<dt>Phone</dt><dd><a href="tel:{PHONE_TEL}">099723 13816</a></dd>
<dt>Plus code</dt><dd>8JR8+C2 Mysuru</dd></dl>
<a class="btn" href="{MAPS}" target="_blank" rel="noopener">Get directions</a></aside></div></section>
<section class="bg-cream"><div class="wrap"><iframe class="map" title="U Finn Unisex Salon on Google Maps" src="{EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></section>'''


# ---------- v3: GLOSS-style contact hero, about photo, illustrated team ----------
about = about.replace('<img src="/assets/img/curls-wave.webp" alt="Soft layered waves by U Finn stylists" loading="lazy" width="1100" height="1700">',
  pic(U(CUT,1000),"/assets/img/storefront.webp","Hairstylist carefully cutting a client's hair at a salon mirror",'width="1000" height="1250"'),1)
about = about.replace(pic(U(CUT,700),"/assets/img/curls-glow-sm.webp","Raj, hair artist at U Finn Unisex Salon, cutting hair","width=700 height=875"),
  '<img src="/assets/img/raj.svg" alt="Illustrated portrait of Raj, hair artist at U Finn" width="400" height="480" loading="lazy">',1)
about = about.replace(pic(U(FACE,700),"/assets/img/client-smile-sm.webp","Nirmala, face and head massage specialist at U Finn, giving a facial","width=700 height=875"),
  '<img src="/assets/img/nirmala.svg" alt="Illustrated portrait of Nirmala, face and head massage specialist at U Finn" width="400" height="480" loading="lazy">',1)
contact = f'''<section class="cover-hero"><img src="/assets/img/smooth-long.webp" alt="" width="1100" height="1467" fetchpriority="high">
<div class="cover-text"><h1>Book your next visit at U Finn Unisex Salon</h1><p>Tell us what you need and we will confirm a time that suits you.</p></div>
<div class="cover-links"><a href="{WA}" target="_blank" rel="noopener">Book now</a><a href="{MAPS}" target="_blank" rel="noopener">Directions</a></div></section>
<section style="padding:clamp(40px,5vw,64px) 0 0"><div class="wrap"><div class="quick quick4">{quick}</div></div></section>
<section><div class="wrap contact-split">
<form class="form-card" id="book"><h2 style="font-size:2.2rem">Tell us what you need</h2><p class="lead" style="font-size:1rem;margin-top:6px">This opens WhatsApp with your details filled in.</p>
<label for="n">Your name</label><input id="n" name="name" required autocomplete="name">
<label for="s">Service</label><select id="s" name="service">{opts}</select>
<label for="w">Preferred day and time</label><input id="w" name="when" placeholder="e.g. Saturday evening">
<label for="m">Anything we should know?</label><textarea id="m" name="note" rows="3"></textarea>
<button class="btn" type="submit">Send on WhatsApp</button></form>
<aside class="visit-card"><h2 style="font-size:2.2rem">Visit the salon</h2>
<dl><dt>Address</dt><dd>Abhishek Circle, Main Road, Lokanayaka Nagar, Vijay Nagar 2nd Stage, Mysuru, Karnataka 570017</dd>
<dt>Hours</dt><dd>Open daily, closes at 9:30 PM. Please call to confirm today’s timings.</dd>
<dt>Phone</dt><dd><a href="tel:{PHONE_TEL}">099723 13816</a></dd>
<dt>Plus code</dt><dd>8JR8+C2 Mysuru</dd></dl>
<a class="btn" href="{MAPS}" target="_blank" rel="noopener">Get directions</a></aside></div></section>
<section class="bg-cream"><div class="wrap"><iframe class="map" title="U Finn Unisex Salon on Google Maps" src="{EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></section>'''

# ---------- v4: contact "Contact Us" layout, uploaded stylist photo ----------
about = about.replace('class="photo-offset reveal"','class="photo-offset narrow reveal"',1)
about = about.replace(pic(U(CUT,1000),"/assets/img/storefront.webp","Hairstylist carefully cutting a client's hair at a salon mirror",'width="1000" height="1250"'),
  '<img src="/assets/img/stylist-salon.webp" alt="Smiling hairstylist cutting a client\'s hair in a warmly lit salon" width="434" height="784" loading="lazy">',1)
ci = lambda p: f'<svg viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'
contact = f'''<section class="cover-hero"><img src="/assets/img/curls-glow.webp" alt="" width="1100" height="1717" fetchpriority="high">
<div class="cover-text"><h1>Book your next visit at U Finn Unisex Salon</h1><p>Tell us what you need and we will confirm a time that suits you.</p></div>
<div class="cover-links"><a href="{WA}" target="_blank" rel="noopener">Book now</a><a href="{MAPS}" target="_blank" rel="noopener">Directions</a></div></section>
<section class="cs-section"><div class="wrap"><div class="cs">
<form class="cs-form" id="book"><h2>Contact us</h2>
<label for="n">Your name</label><input id="n" name="name" required autocomplete="name" placeholder="Enter your name">
<label for="s">Service</label><select id="s" name="service">{opts}</select>
<label for="w">Preferred day and time</label><input id="w" name="when" placeholder="e.g. Saturday evening">
<label for="m">Your message</label><textarea id="m" name="note" rows="3" placeholder="Anything we should know?"></textarea>
<button class="pill" type="submit">Send on WhatsApp</button></form>
<div class="cs-photo"><img src="/assets/img/storefront.webp" alt="U Finn Unisex Salon shopfront at Abhishek Circle" width="1100" height="508" loading="lazy"></div>
<div class="cs-hatch" aria-hidden="true"></div>
<div class="cs-bar">
<div>{ci('<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>')}<h3>Call us</h3><a href="tel:{PHONE_TEL}">099723 13816</a></div>
<div>{ci('<path d="M12 21s7-6 7-11a7 7 0 0 0-14 0c0 5 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/>')}<h3>Location</h3><p>Abhishek Circle, Main Road, Vijay Nagar 2nd Stage, Mysuru 570017</p></div>
<div>{ci('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>')}<h3>Hours</h3><p>Open daily, closes 9:30 PM. Call to confirm today’s timings.</p></div></div>
</div></div></section>
<section class="bg-cream"><div class="wrap"><iframe class="map" title="U Finn Unisex Salon on Google Maps" src="{EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></section>'''

# ---------- v5: hero image swap, heading fix, pink salon photo ----------
contact = contact.replace('<img src="/assets/img/curls-glow.webp" alt="" width="1100" height="1717" fetchpriority="high">',
  '<img src="/assets/img/hero-flow.webp" alt="" width="800" height="522" fetchpriority="high">',1)
contact = contact.replace('Book your next visit at U Finn Unisex Salon','Book your next visit at<br>U&nbsp;Finn&nbsp;Unisex&nbsp;Salon',1)
contact = contact.replace('<img src="/assets/img/storefront.webp" alt="U Finn Unisex Salon shopfront at Abhishek Circle" width="1100" height="508" loading="lazy">',
  '<img src="/assets/img/salon-pink.webp" alt="Pink salon interior with gold framed mirrors and blush styling chairs" width="678" height="900" loading="lazy">',1)

pages = {
 "index":("U Finn Unisex Salon, Vijayanagar Mysuru | Haircut, Hair Spa, Botox","Unisex salon in Vijay Nagar, Mysuru. Haircuts, hair spa, botox, colour and face massage. Rated 4.9 by 98 Google reviewers. Call 099723 13816.",home,"/assets/img/curls-glow.webp"),
 "services":("Salon Services in Mysuru | Hair Spa, Botox, Colour | U Finn","Haircuts, hair spa, botox and smoothing, colour, head and face massage at U Finn Unisex Salon, Vijay Nagar, Mysuru.",services,None),
 "gallery":("Hair Gallery and Videos | U Finn Unisex Salon Mysuru","Photos and videos of curls, layers, smoothing and hair makeovers from U Finn Unisex Salon in Vijayanagar, Mysuru.",gallery,None),
 "about":("About U Finn Unisex Salon | Mysuru","Meet the team at U Finn Unisex Salon, a friendly, hygienic neighbourhood salon at Abhishek Circle, Vijay Nagar.",about,None),
 "contact":("Contact and Directions | U Finn Unisex Salon Mysuru","Book at U Finn Unisex Salon, Abhishek Circle, Vijay Nagar 2nd Stage, Mysuru 570017. Call 099723 13816 or message on WhatsApp.",contact,None)}
for k,(t,d,b,pre) in pages.items():
    open(os.path.join(ROOT,f"{k}.html"),"w",encoding="utf-8").write(page(k,t,d,b,pre))
open(os.path.join(ROOT,"404.html"),"w",encoding="utf-8").write(page("404","Page not found | U Finn Unisex Salon","This page does not exist.",f'<section class="center"><div class="wrap"><span class="script">Oops</span><h1>This page has moved on</h1><p class="lead" style="margin:16px auto 28px">Try the home page or our services.</p><a class="btn" href="/">Back home</a></div></section>'))
open(os.path.join(ROOT,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f'<url><loc>{SITE}{"/" if k=="index" else "/"+k}</loc></url>\n' for k in pages)+'</urlset>')
open(os.path.join(ROOT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
print("built",list(pages))
