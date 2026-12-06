import json,html
S=json.load(open('content/site.json'));M=json.load(open('content/menu.json'))['cats'];e=html.escape
NAV=[('index.html','Home'),('breakfast.html','Breakfast'),('lunch.html','Lunch'),('dinners.html','Dinners'),('menu.html','Full menu'),('visit.html','Visit')]
OLIVE='<svg class="olive" viewBox="0 0 64 40" aria-hidden="true"><path d="M3 30 C20 28 38 20 60 8" fill="none" stroke="#5d6b27" stroke-width="2"/><g fill="#7d8c3a"><ellipse cx="14" cy="24" rx="7" ry="3" transform="rotate(-25 14 24)"/><ellipse cx="26" cy="19" rx="7" ry="3" transform="rotate(-30 26 19)"/><ellipse cx="38" cy="14" rx="7" ry="3" transform="rotate(-30 38 14)"/><ellipse cx="50" cy="9" rx="6" ry="2.6" transform="rotate(-30 50 9)"/></g><g fill="#4a5420"><ellipse cx="20" cy="32" rx="4" ry="5"/><ellipse cx="33" cy="27" rx="4" ry="5"/></g></svg>'
def page(fn,title,desc,body):
    nav=''.join(f'<a href="{h}"{" class=on" if h==fn else ""}>{t}</a>' for h,t in NAV)
    open(fn,'w').write(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lora:wght@500;600;700&family=Source+Sans+3:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css"></head><body>
<header class="top"><a class="logo" href="index.html">{OLIVE}<span>The Olive Cafe</span></a>
<button class="burger" aria-expanded="false">Menu</button><nav>{nav}<a class="call" href="tel:{S['tel']}">{S['phone']}</a></nav></header>
<div class="check"></div>
{body}
<footer><div class="wrap fgrid"><div><b>The Olive Cafe</b><br>{S['addr1']}<br>{S['city']}<br><a href="tel:{S['tel']}">{S['phone']}</a></div>
<div>Breakfast &amp; lunch<br>Open daily 7 am – 3 pm</div>
<div class="fine">Prices can change. Call us if you want to check something before you come in.</div></div></footer></body></html>''')
def hours():
    return '<table class="hrs">'+''.join(f'<tr><td>{d}</td><td>{a} – {b}</td></tr>' for d,a,b in S['hours'])+'</table>'
def item(x):
    n,d,p=x;dd=f'<span class="d">{e(d)}</span>' if d else ''
    pr=f'<i></i><span class="p">{e(p)}</span>' if p else ''
    return f'<li><span class="n">{e(n)}</span>{pr}{dd}</li>'
home=f'''<section class="hero"><div class="wrap"><p class="kick">St. John, Indiana</p><h1>The Olive Cafe</h1>
<p class="lead">A family-owned cafe for breakfast and lunch. Pancakes, waffles, skillets, sandwiches, and a few big dinner plates.</p>
<p><a class="btn" href="menu.html">See the menu</a> <a class="btn alt" href="visit.html">Hours &amp; directions</a></p>
</div></section>
<section class="wrap three"><a class="box" href="breakfast.html"><h2>Breakfast</h2><p>Pancakes, French toast, waffles, eggs, hash browns and skillets.</p><span>See breakfast →</span></a>
<a class="box" href="lunch.html"><h2>Lunch</h2><p>Sandwiches, salads, soup and a $5 student menu with plenty of choices.</p><span>See lunch →</span></a>
<a class="box" href="dinners.html"><h2>Dinners</h2><p>Rib eye, barbecue ribs, perch, shrimp and more, each with soup or salad.</p><span>See dinners →</span></a></section>
<section class="band"><div class="wrap"><div><h2>Come by</h2><p>{S['addr1']}, {S['city']}<br><a href="tel:{S['tel']}">{S['phone']}</a></p></div><div>{hours()}</div></div></section>'''
page('index.html','The Olive Cafe | Breakfast & Lunch in St. John, IN','The Olive Cafe, 8412 Wicker Ave, St. John, Indiana. Family-owned breakfast and lunch. See the menu and hours.',home)
jump=''.join(f'<a href="#{c["id"]}">{e(c["name"])}</a>' for c in M)
secs=''.join(f'<section id="{c["id"]}"><h2>{e(c["name"])}</h2><p class="note">{e(c["note"])}</p><ul class="mlist">{"".join(item(x) for x in c["items"])}</ul></section>' for c in M)
menu=f'''<section class="phead"><div class="wrap"><h1>Menu</h1></div></section><div class="jump"><div class="wrap">{jump}</div></div>
<div class="wrap menu">{secs}<p class="fine">Breakfast and lunch menu to come. Menu typed from the printed menus and may be out of date.</p></div>'''
page('menu.html','Menu | The Olive Cafe, St. John, IN','Menu for The Olive Cafe: dinners, $5 student meals, kids menu and drinks.',menu)
q=S['map'].replace(' ','+')
visit=f'''<section class="phead"><div class="wrap"><h1>Visit</h1></div></section><div class="wrap two"><div><h2>Hours</h2>{hours()}<h2>Where we are</h2><p>{S['addr1']}<br>{S['city']}<br><a class="phone" href="tel:{S['tel']}">{S['phone']}</a></p></div>
<div><iframe class="map" title="Map" loading="lazy" src="https://www.google.com/maps?q={q}&output=embed"></iframe></div></div>'''
page('visit.html','Visit | The Olive Cafe, St. John, IN','Hours, address and phone for The Olive Cafe, 8412 Wicker Ave, St. John, Indiana.',visit)

def sec(cid,name,note,items):
    return f'<section id="{cid}"><h2>{e(name)}</h2><p class="note">{e(note)}</p><ul class="mlist">{"".join(item(x) for x in items)}</ul></section>'
def sub(pg,title,blurb,secs,tail):
    page(pg+'.html',f'{title} | The Olive Cafe, St. John, IN',blurb,f'<section class="phead"><div class="wrap"><h1>{title}</h1></div></section><div class="wrap menu one">{secs}<p class="fine">{tail}</p></div>')
C={c['id']:c for c in M}
st=C['student']['items']
bk=[x for x in st if x[0].startswith('Breakfast')]
lu=[x for x in st if not x[0].startswith('Breakfast')]
kids=C['kids']['items']
sub('breakfast','Breakfast','Breakfast at The Olive Cafe in St. John.',
 sec('student-b','$5 Student Breakfasts','One plate of eggs, meat and a side.',bk)+sec('kids-b','Kids Breakfast','$5 kids meals, 12 and under. With bacon or sausage.',kids[:3]),
 'The full breakfast menu is coming soon. Menu typed from the printed menus and may be out of date.')
sub('lunch','Lunch','Lunch at The Olive Cafe in St. John.',
 sec('student-l','$5 Student Lunch','Pick one.',lu)+sec('kids-l','Kids Lunch','$5 kids meals, 12 and under. With fruit or fries.',kids[3:]),
 'The full lunch menu is coming soon. Menu typed from the printed menus and may be out of date.')
sub('dinners','Dinners','Dinners at The Olive Cafe in St. John.',sec('dinners-all','Dinners',C['dinners']['note'],C['dinners']['items']),'Menu typed from the printed menu and may be out of date.')
print('built')
