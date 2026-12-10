import json,html,os,sheet_loader
e=html.escape
S=json.load(open('content/site.json'))
TABS=json.load(open('content/menu_all.json'))['tabs']
# If sheet.json has a sheet_id, menu/hours/phone/address come from the Google Sheet (see docs/).
S,TABS=sheet_loader.apply(S,TABS,'')
# Netlify sets URL to the site's address at build time; link previews need an absolute image address.
BASE=(os.environ.get('URL') or '').rstrip('/')+'/' if os.environ.get('URL') else ''
FB=S.get('facebook') or 'https://www.facebook.com/olivecafein/'
NAV=[('index.html','Home'),('menu.html','Menu'),('visit.html','Visit'),('about.html','About')]
FBICON='<svg class="fb" viewBox="0 0 24 24" aria-hidden="true"><rect width="24" height="24" rx="4" fill="#1877f2"/><path fill="#fff" d="M16.6 24v-8.8h2.9l.5-3.5h-3.4V9.5c0-1 .3-1.7 1.7-1.7H20V4.7c-.3 0-1.4-.1-2.6-.1-2.6 0-4.3 1.6-4.3 4.4v2.7H10v3.5h3.1V24z"/></svg>'
OLIVE='<svg class="olive" viewBox="0 0 64 40" aria-hidden="true"><path d="M3 30 C20 28 38 20 60 8" fill="none" stroke="#5d6b27" stroke-width="2"/><g fill="#7d8c3a"><ellipse cx="14" cy="24" rx="7" ry="3" transform="rotate(-25 14 24)"/><ellipse cx="26" cy="19" rx="7" ry="3" transform="rotate(-30 26 19)"/><ellipse cx="38" cy="14" rx="7" ry="3" transform="rotate(-30 38 14)"/><ellipse cx="50" cy="9" rx="6" ry="2.6" transform="rotate(-30 50 9)"/></g><g fill="#4a5420"><ellipse cx="20" cy="32" rx="4" ry="5"/><ellipse cx="33" cy="27" rx="4" ry="5"/></g></svg>'
SCRIPT="""var b=document.querySelector('.burger'),n=document.querySelector('header nav'),h=document.querySelector('.sitehead'),y=0,r=document.documentElement;
function hh(){r.style.setProperty('--hh',h.offsetHeight+'px')}hh();addEventListener('resize',hh);
b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o);hh()});
addEventListener('scroll',function(){var c=window.pageYOffset;
if(c>y&&c>120&&!n.classList.contains('open')){h.classList.add('hide');document.body.classList.add('hdr-hidden')}
else if(c<y||c<=120){h.classList.remove('hide');document.body.classList.remove('hdr-hidden')}
y=c},{passive:true});
var sl=document.querySelectorAll('.slide');if(sl.length){var si=0,ct=document.querySelector('.rcount');
function show(k){si=(k+sl.length)%sl.length;sl.forEach(function(s,n){s.classList.toggle('on',n===si)});ct.textContent=(si+1)+' of '+sl.length}
document.querySelector('.rprev').addEventListener('click',function(){show(si-1)});document.querySelector('.rnext').addEventListener('click',function(){show(si+1)});
document.documentElement.classList.add('js')}"""
def page(fn,title,desc,body):
    ann=f'<div class="ann"><div class="wrap">{e(S["announcement"])}</div></div>' if S.get('announcement') else ''
    nav=''.join(f'<a href="{h}"{" class=on" if h==fn else ""}>{t}</a>' for h,t in NAV)
    open(fn,'w').write(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta name="robots" content="noindex">
<link rel="icon" type="image/svg+xml" href="favicon.svg"><link rel="icon" type="image/png" sizes="48x48" href="favicon.png"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta property="og:type" content="website"><meta property="og:site_name" content="The Olive Cafe"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{BASE}og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:url" content="{BASE}{'' if fn=='index.html' else fn}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{BASE}og.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css"></head><body>
<div class="sitehead"><header class="top"><a class="logo" href="index.html">{OLIVE}<span>The Olive Cafe</span></a>
<button class="burger" aria-expanded="false">Menu</button><nav>{nav}</nav><div class="rt"><a class="orderbtn" href="order.html">Order Online</a><a class="call" href="tel:{S['tel']}">{S['phone']}</a></div></header>
<div class="check"></div></div>
{ann}{body}
<footer><div class="wrap fgrid"><div><b>The Olive Cafe</b><br>{S['addr1']}<br>{S['city']}<br><a href="tel:{S['tel']}">{S['phone']}</a></div>
<div>Breakfast &amp; lunch<br>{hsum()}</div>
<div><a class="fbfoot" href="{FB}" target="_blank" rel="noopener">{FBICON}<span>Follow us on Facebook</span></a><p class="fine">Prices can change. Call us if you want to check something before you come in.</p></div></div></footer><script>{SCRIPT}</script></body></html>''')
def span(a,b):
    return f'{a} – {b}' if a and b else 'Closed'
def hours():
    return '<table class="hrs">'+''.join(f'<tr><td>{e(d)}</td><td>{e(span(a,b))}</td></tr>' for d,a,b in S['hours'])+'</table>'
def short(t):
    return t.replace(':00','') if t else t
def hsum():
    runs=[]
    for d,a,b in S['hours']:
        if runs and runs[-1][1]==(a,b): runs[-1][0].append(d[:3])
        else: runs.append([[d[:3]],(a,b)])
    out=[]
    for ds,(a,b) in runs:
        days=ds[0] if len(ds)==1 else ds[0]+'–'+ds[-1]
        out.append(f'{days} '+(f'{short(a)}–{short(b)}' if a and b else 'closed'))
    return e('; '.join(out))
def item(x):
    n,d,p=x['name'],x['desc'],x['price'];dd=f'<span class="d">{e(d)}</span>' if d else ''
    pr=f'<i></i><span class="p">{e(p)}</span>' if p else ''
    return f'<li><span class="n">{e(n)}</span>{pr}{dd}</li>'
def prev(items):
    return ''.join(item(x) for x in items)
CARDS=[('breakfast','Breakfast','frenchtoast','French toast with blueberries'),('lunch','Lunch','sandwich','Grilled sandwich with fruit'),('dinners','Dinner','dining2','The dining room')]
ids={t['id'] for t in TABS}
CARD_HTML=''.join(f'<a class="card" href="menu.html#{i2}"><img src="photos/{ph}.jpg" alt="{e(alt)}"><div class="cap"><h3>{n}</h3><span>See full {n.lower()} menu &rarr;</span></div></a>' for i2,n,ph,alt in CARDS if i2 in ids)
REEL=[('pancakes','Pancakes with banana and chocolate','p1'),('avocadotoast','Avocado toast with fruit','p2'),('skillet','Breakfast skillet','p4'),('frenchsandwich','Ham and cheese on French toast','p5'),('frenchtoast','French toast with berries','p8')]
COLLAGE=''.join(f'<img class="ph {c}" src="photos/{n}.jpg" alt="{e(a)}" loading="lazy">' for n,a,c in REEL)
RV=json.load(open('content/reviews.json'))
NREV=len(RV['reviews'])
REVIEWS=''.join(f'<figure class="slide{" on" if n==0 else ""}"><blockquote>{"<br>".join(e(x) for x in r["text"].split(chr(10)))}</blockquote><figcaption>&mdash; <a href="{e(r["url"])}" target="_blank" rel="noopener">{e(r["name"])}</a> <span>on Google</span></figcaption></figure>' for n,r in enumerate(RV['reviews']))
DIV='<div class="wrap"><div class="divider"><span></span>'+OLIVE.replace('class="olive"','class="dv"')+'<span></span></div></div>'
home=f'''<section class="hero"><div class="wrap herogrid"><div><h1>The Olive Cafe</h1>
<p class="lead">A family-owned cafe for breakfast and lunch. Pancakes, waffles, skillets, sandwiches, and a few big dinner plates.</p>
<p><a class="btn" href="menu.html">See the menu</a> <a class="btn alt" href="visit.html">Hours &amp; directions</a></p></div>
<img class="heroimg" src="photos/pancakes.jpg" alt="Pancakes with banana and chocolate"></div></section>
<section class="wrap aboutus"><div class="au-text"><h2>About us</h2><p>{e(S.get('about_home',''))}</p><a class="more" href="about.html">Read our story &rarr;</a></div>
<img class="au-img" src="photos/booths.jpg" alt="Dining room with booths"></section>
{DIV}
<div class="wrap mh"><h2>Our Menu</h2><p>Breakfast, lunch and dinner. Pick one to see everything.</p></div>
<section class="wrap cards">{CARD_HTML}</section>
<section class="quoteband"><div class="wrap"><div class="collage">{COLLAGE}
<div class="qcard"><div class="qmark">&ldquo;</div><p class="q">{e(S.get('quote',''))}</p><p class="qby">&mdash; {e(S.get('quote_by',''))}</p></div></div></div></section>
<section class="wrap revw"><div class="revgrid"><img class="revimg" src="photos/breakfastplate.jpg" alt="Eggs, bacon, sausage and hash browns" loading="lazy">
<div class="revtext"><h2>Reviews</h2><div class="slides">{REVIEWS}</div>
<div class="revnav"><button type="button" class="rprev" aria-label="Previous review">&#8249;</button><span class="rcount" aria-live="polite">1 of {NREV}</span><button type="button" class="rnext" aria-label="Next review">&#8250;</button></div></div></div></section>
<section class="band"><div class="wrap"><div><h2>Come by</h2><p>{S['addr1']}, {S['city']}<br><a href="tel:{S['tel']}">{S['phone']}</a></p><p><a class="fbbtn" href="{FB}" target="_blank" rel="noopener">{FBICON}<span>Check us out on Facebook</span></a></p></div><div>{hours()}</div></div></section>'''
page('index.html','The Olive Cafe | Breakfast & Lunch in St. John, IN','The Olive Cafe, 8412 Wicker Ave, St. John, Indiana. Family-owned breakfast and lunch. See the menu and hours.',home)
jump=''.join(f'<a href="#{t["id"]}">{e(t["name"])}</a>' for t in TABS)
def grp(g):
    h=f'<h3>{e(g["name"])}</h3>' if g['name'] else ''
    nt=f'<p class="note">{e(g["note"])}</p>' if g['note'] else ''
    return f'<div class="grp">{h}{nt}<ul class="mlist">{"".join(item(x) for x in g["items"])}</ul></div>'
secs=''.join(f'<section id="{t["id"]}"><h2>{e(t["name"])}</h2>{"".join(grp(g) for g in t["groups"])}</section>' for t in TABS)
menu=f'''<section class="phead"><div class="wrap"><h1>Menu</h1><p class="sub">Daily specials are posted on our <a href="{FB}">Facebook page</a>. Senior menu available (most plates $10, with soup and a side). Just ask.</p></div></section><div class="jump"><div class="wrap">{jump}</div></div>
<div class="wrap menu">{secs}<p class="fine">Menu transcribed from the printed menu and may be out of date. Please ask about items without listed prices.</p></div>'''
page('menu.html','Menu | The Olive Cafe, St. John, IN','Menu for The Olive Cafe: breakfast, lunch, dinners and drinks.',menu)

PH=[('pancakes','Pancakes with banana and chocolate'),('exterior','The Olive Cafe on Wicker Ave'),('chickenwaffles','Chicken and waffles'),('booths','Dining room with booths'),('frenchtoast','French toast with blueberries'),('skillet','Breakfast skillet'),('sandwich','Grilled sandwich with fruit'),('frenchsandwich','Ham and cheese on French toast'),('breakfastplate','Eggs, bacon, sausage and hash browns'),('dining2','Dining room by the windows'),('avocadotoast','Avocado toast with fruit'),('wrap','Chicken wrap with fries')]
gal=''.join(f'<a href="photos/{n}.jpg" target="_blank" rel="noopener"><img src="photos/{n}.jpg" alt="{e(a)}" loading="lazy"></a>' for n,a in PH)
about=f'''<section class="phead"><div class="wrap"><h1>About</h1></div></section>
<div class="wrap prose">
<p>The Olive Cafe is a family-owned cafe on Wicker Avenue in St. John, Indiana, serving breakfast and lunch. It is the kind of place where you can come in for a plate of pancakes on a weekday morning or sit down to a full dinner on a Friday night.</p>
<p>Breakfast is the heart of the menu. There are classic eggs with your choice of meat, Benedicts, omelettes and skillets, biscuits and gravy, and griddle plates like cinnamon swirl French toast, chicken and waffles, and pancakes with banana and chocolate. At lunch you will find chicken sandwiches, clubs, a Reuben, gyros, and Philly-style steak sandwiches.</p>
<p>On Fridays, the cafe stays open until 8 pm and offers a dinner menu with ribeye, barbecue ribs, lake perch, grilled salmon, jumbo shrimp and more, each served with soup or salad. There are also $5 student meals, a $5 kids menu, and a senior menu, so it works for the whole family.</p>
<p>Coffee and soft drinks include free refills with a meal, and the daily specials are posted on the cafe's <a href="{FB}" target="_blank" rel="noopener">Facebook page</a>.</p>
<p>You will find us at 8412 Wicker Ave. Stop in, or call <a href="tel:{S['tel']}">{S['phone']}</a>.</p>
<h2 class="ph2">Photos</h2><div class="gallery">{gal}</div></div>'''
page('about.html','About | The Olive Cafe, St. John, IN','About The Olive Cafe, a family-owned breakfast and lunch cafe on Wicker Ave in St. John, Indiana. Photos of the food and dining room.',about)
# ---- Order Online page. Service links live in content/order.json (an empty url shows "Link coming soon").
OR=json.load(open('content/order.json'))
def svc(s):
    inner=f'<span class="brand"><img src="logos/{s["logo"]}.png" alt="" style="transform:scale({s.get("zoom",1)})"></span><span class="stx"><b>{e(s["name"])}</b><small>{e(s["desc"])}</small></span>'
    if s.get('url'): return f'<a class="svc" href="{e(s["url"])}" target="_blank" rel="noopener">{inner}<span class="go">Order now &rarr;</span></a>'
    return f'<div class="svc off">{inner}<span class="go">Link coming soon</span></div>'
def find(n):
    for t in TABS:
        for g in t['groups']:
            for i in g['items']:
                if i['name']==n: return i
IDEAS=[('Breakfast',['Hash Stack','Classic Benedict','Cinnamon Swirl French Toast Combo']),('Lunch',['California Chicken','Reuben','Philly Cheesesteak']),('Dinner',['Lake Perch','Ribeye','Grilled Salmon'])]
pcols=''
for title,names in IDEAS:
    its=[find(n) for n in names];its=[x for x in its if x]
    if its: pcols+=f'<div class="pcol"><h3>{title}</h3><ul>'+''.join(f'<li><b>{e(x["name"])}</b>'+(f'<span>{e(x["desc"])}</span>' if x['desc'] else '')+'</li>' for x in its)+'</ul></div>'
STEPS=[('1','Pick a service','Choose one of the services below.'),('2','Choose your food','Browse the cafe\'s menu there and add what you want.'),('3','Delivery or pickup','Have it brought to you, or pick it up at the cafe.')]
steps=''.join(f'<div class="step"><span class="num">{a}</span><h3>{b2}</h3><p>{c}</p></div>' for a,b2,c in STEPS)
ideas=f'<section class="oideas"><div class="wrap"><h2>Not sure what to order?</h2><p class="osub">A few ideas from the menu.</p><div class="pcols">{pcols}</div><p class="osub" style="margin:26px 0 0"><a class="more" href="menu.html">See the full menu &rarr;</a></p></div></section>' if pcols else ''
order_html=f'''<section class="ohero"><div class="wrap ogrid"><div><h1>Order Online</h1>
<p class="olead">Breakfast and lunch from the Olive Cafe, brought to your door or ready for pickup.</p>
<p class="pills"><span>Delivery</span><span>Pickup</span><a href="visit.html">Hours &amp; directions</a></p></div>
<img class="oimg" src="photos/breakfastplate.jpg" alt="Eggs, bacon, sausage and hash browns"></div></section>
<section class="wrap osec"><h2>Choose a service</h2><p class="osub">Pick where you like to order. You will be taken to the cafe's page on that service.</p>
<div class="svcgrid">{"".join(svc(s) for s in OR)}</div>
<p class="fnote">Fees and prices may be different from in the cafe. Delivery and pickup are handled by these services.</p></section>
{DIV}
<section class="wrap osec"><h2>How it works</h2><div class="steps">{steps}</div></section>
{ideas}
<section class="wrap osec"><h2>Prefer to order direct?</h2><div class="direct2">
<div class="dcol"><h3>Call us</h3><p>Ask about pickup, or order over the phone.</p><p><a class="orderbtn" href="tel:{S['tel']}">{S['phone']}</a></p></div>
<div class="dcol"><h3>Stop by</h3><p>{S['addr1']}<br>{S['city']}</p><p><a class="btn alt pill" href="visit.html">Hours &amp; directions</a></p></div></div></section>'''
page('order.html','Order Online | The Olive Cafe, St. John, IN','Order breakfast and lunch from The Olive Cafe in St. John, Indiana for delivery or pickup.',order_html)
q=S['map'].replace(' ','+')
visit=f'''<section class="phead"><div class="wrap"><h1>Visit</h1></div></section><div class="wrap two"><div><h2>Hours</h2>{hours()}<h2>Where we are</h2><p>{S['addr1']}<br>{S['city']}<br><a class="phone" href="tel:{S['tel']}">{S['phone']}</a></p></div>
<div><div class="vph"><img src="photos/exterior.jpg" alt="The Olive Cafe from the parking lot"><img src="photos/booths.jpg" alt="Dining room with booths"></div><iframe class="map" title="Map" loading="lazy" src="https://www.google.com/maps?q={q}&output=embed"></iframe></div></div>'''
page('visit.html','Visit | The Olive Cafe, St. John, IN','Hours, address and phone for The Olive Cafe, 8412 Wicker Ave, St. John, Indiana.',visit)

print('built')
