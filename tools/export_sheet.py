"""Writes Menu.csv, Groups.csv and Info.csv (the three tabs of the owner's Google Sheet) from the current site content.
Run from the olive-cafe folder:  python3 tools/export_sheet.py   (files appear in sheet-template/)"""
import csv, json
S=json.load(open('content/site.json'));T=json.load(open('content/menu_all.json'))['tabs']
def w(name,header,rows):
    with open('sheet-template/'+name,'w',newline='',encoding='utf-8') as f:
        c=csv.writer(f);c.writerow(header);c.writerows(rows)
w('Menu.csv',['Menu section','Group (heading on the page, can be blank)','Item','Price','Description'],
  [[t['name'],g['name'],i['name'],i['price'],i['desc']] for t in T for g in t['groups'] for i in g['items']])
w('Groups.csv',['Menu section','Group','Note shown under the group heading'],
  [[t['name'],g['name'],g['note']] for t in T for g in t['groups'] if g['note']])
info=[['name',S['name']],['phone',S['phone']],['address',S['addr1']],['city',S['city']],['facebook','https://www.facebook.com/olivecafein/'],
      ['announcement',''],['about_home',S.get('about_home','')],['quote',S.get('quote','')],['quote_by',S.get('quote_by','')]]+[['hours',f'{d} | {a} | {b}'] for d,a,b in S['hours']]
w('Info.csv',['Setting (do not change this column)','Value'],info)
print('Wrote sheet-template/Menu.csv, Groups.csv, Info.csv')
