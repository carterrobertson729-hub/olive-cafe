import json,html
S=json.load(open('content/site.json'));M=json.load(open('content/menu.json'))['cats'];e=html.escape
NAV=[('index.html','Home'),('menu.html','Menu'),('visit.html','Visit')]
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
<div>Breakfast &amp; lunch<br>Open daily 7 am. Closes 3 pm, Fridays 8 pm</div>
<div class="fine">Prices can change. Call us if you want to check something before you come in.</div></div></footer></body></html>''')
def hours():
    return '<table class="hrs">'+''.join(f'<tr><td>{d}</td><td>{a} – {b}</td></tr>' for d,a,b in S['hours'])+'</table>'
def item(x):
    n,d,p=x;dd=f'<span class="d">{e(d)}</span>' if d else ''
    pr=f'<i></i><span class="p">{e(p)}</span>' if p else ''
    return f'<li><span class="n">{e(n)}</span>{pr}{dd}</li>'
C={c['id']:c for c in M}
st=C['student']['items'];kids=C['kids']['items']
bk=[x for x in st if x[0].startswith('Breakfast')];lu=[x for x in st if not x[0].startswith('Breakfast')]
TABS=[('breakfast','Breakfast','$5 student breakfasts and kids breakfast. The full breakfast menu is coming soon.',bk+kids[:3],'Breakfast'),
('lunch','Lunch','$5 student lunches and kids lunch. The full lunch menu is coming soon.',lu+kids[3:],'Lunch'),
('dinners','Dinners',C['dinners']['note'],C['dinners']['items'],'Dinners'),
('drinks','Drinks',C['drinks']['note'],C['drinks']['items'],'Drinks')]
def prev(items,n=4):
    return ''.join(f'<li><span class="n">{e(x[0])}</span>'+(f'<i></i><span class="p">{e(x[2])}</span>' if x[2] else '')+(f'<span class="d">{e(x[1])}</span>' if x[1] else '')+'</li>' for x in items[:n])
HSEC=''.join(f'<div class="hs"><h2>{n}</h2><ul class="mlist">{prev(it,4 if i<3 else 0)}</ul><a class="more" href="menu.html#{i2}">See all {n.lower()} →</a></div>' for (i2,n,_,it,_x),i in zip(TABS[:3],range(3)))
home=f'''<section class="hero"><div class="wrap"><p class="kick">St. John, Indiana</p><h1>The Olive Cafe</h1>
<p class="lead">A family-owned cafe for breakfast and lunch. Pancakes, waffles, skillets, sandwiches, and a few big dinner plates.</p>
<p><a class="btn" href="menu.html">See the menu</a> <a class="btn alt" href="visit.html">Hours &amp; directions</a></p>
</div></section>
<section class="wrap strip"><img src="photos/pancakes.jpg" alt="Pancakes with banana and chocolate"><img src="photos/chickenwaffles.jpg" alt="Chicken and waffles"><img src="photos/frenchtoast.jpg" alt="French toast with blueberries"><img src="photos/skillet.jpg" alt="Breakfast skillet with eggs"></section>
<section class="wrap hsec">{HSEC}</section>
<section class="band"><div class="wrap"><div><h2>Come by</h2><p>{S['addr1']}, {S['city']}<br><a href="tel:{S['tel']}">{S['phone']}</a></p></div><div>{hours()}</div></div></section>'''
page('index.html','The Olive Cafe | Breakfast & Lunch in St. John, IN','The Olive Cafe, 8412 Wicker Ave, St. John, Indiana. Family-owned breakfast and lunch. See the menu and hours.',home)
jump=''.join(f'<a href="#{i}">{n}</a>' for i,n,_,_,_ in TABS)
secs=''.join(f'<section id="{i}"><h2>{n}</h2><p class="note">{e(note)}</p><ul class="mlist">{"".join(item(x) for x in it)}</ul></section>' for i,n,note,it,_ in TABS)
menu=f'''<section class="phead"><div class="wrap"><h1>Menu</h1></div></section><div class="jump"><div class="wrap">{jump}</div></div>
<div class="wrap menu">{secs}<p class="fine">The full breakfast and lunch menu is coming soon. Menu typed from the printed menus and may be out of date.</p></div>'''
page('menu.html','Menu | The Olive Cafe, St. John, IN','Menu for The Olive Cafe: breakfast, lunch, dinners and drinks.',menu)
q=S['map'].replace(' ','+')
visit=f'''<section class="phead"><div class="wrap"><h1>Visit</h1></div></section><div class="wrap two"><div><h2>Hours</h2>{hours()}<h2>Where we are</h2><p>{S['addr1']}<br>{S['city']}<br><a class="phone" href="tel:{S['tel']}">{S['phone']}</a></p></div>
<div><div class="vph"><img src="photos/exterior.jpg" alt="The Olive Cafe from the parking lot"><img src="photos/booths.jpg" alt="Dining room with booths"></div><iframe class="map" title="Map" loading="lazy" src="https://www.google.com/maps?q={q}&output=embed"></iframe></div></div>'''
page('visit.html','Visit | The Olive Cafe, St. John, IN','Hours, address and phone for The Olive Cafe, 8412 Wicker Ave, St. John, Indiana.',visit)

print('built')
