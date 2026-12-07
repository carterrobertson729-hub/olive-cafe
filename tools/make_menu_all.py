"""One-time: turn the old menu files into content/menu_all.json (the shape the Google Sheet uses)."""
import json
M=json.load(open('content/menu.json'))['cats'];C={c['id']:c for c in M}
F=json.load(open('content/menu_full.json'))
st=C['student']['items'];kids=C['kids']['items']
bk=[x for x in st if x[0].startswith('Breakfast')];lu=[x for x in st if not x[0].startswith('Breakfast')]
TABS=[('breakfast','Breakfast',F['breakfast']+[{'name':'$5 Student Breakfasts','note':'Eggs, meat and a side.','items':bk},{'name':'Kids Breakfast','note':'$5 kids’ meals for children 12 and under. Served with bacon or sausage.','items':kids[:3]}]),
('lunch','Lunch',F['lunch']+[{'name':'$5 Student Lunch','note':'Pick one.','items':lu},{'name':'Kids Lunch','note':'$5 kids’ meals for children 12 and under. Served with fruit or fries.','items':kids[3:]}]),
('dinners','Dinners',[{'name':'','note':C['dinners']['note'],'items':C['dinners']['items']}]),
('drinks','Drinks',[{'name':'','note':C['drinks']['note'],'items':C['drinks']['items']}])]
PREV={'breakfast':F['breakfast'][0]['items'][1:5],'lunch':F['lunch'][0]['items']+F['lunch'][1]['items'][:2],'dinners':C['dinners']['items'][:4]}
out=[]
for i,n,gs in TABS:
    pv=[tuple(x) for x in PREV.get(i,[])]
    out.append({'id':i,'name':n,'groups':[{'name':g['name'],'note':g['note'],'items':[{'name':x[0],'desc':x[1],'price':x[2],'home':tuple(x) in pv} for x in g['items']]} for g in gs]})
json.dump({'tabs':out},open('content/menu_all.json','w'),indent=1,ensure_ascii=False)
for t in out: print(t['name'],sum(len(g['items']) for g in t['groups']),'items',sum(i['home'] for g in t['groups'] for i in g['items']),'on home')
