"""Lets the owner edit the site from a Google Sheet.

If sheet.json has a sheet_id, build.py calls apply(). It reads three tabs (Menu, Groups, Info) and replaces the
menu, hours, phone and address from them. If the sheet can't be read for any reason (not shared, offline, a tab
renamed), the site is built from content/*.json exactly as before, so a bad edit never takes the site down.

Local testing without Google: set SHEET_BASE to a folder holding Menu.csv, Groups.csv and Info.csv.
"""
import csv, io, json, os, re, urllib.parse, urllib.request

YES = {'y', 'yes', 'true', 'x', '1', '✓'}


def _rows(cfg, tab):
    """Rows of a tab without its header line, or None if it could not be read."""
    try:
        override = os.environ.get('SHEET_BASE')
        if override:
            txt = open(os.path.join(override, tab + '.csv'), encoding='utf-8-sig').read()
        else:
            url = ('https://docs.google.com/spreadsheets/d/%s/gviz/tq?tqx=out:csv&sheet=%s'
                   % (cfg['sheet_id'], urllib.parse.quote(tab)))
            req = urllib.request.Request(url, headers={'User-Agent': 'site-builder'})
            txt = urllib.request.urlopen(req, timeout=30).read().decode('utf-8-sig')
        if txt.lstrip().lower().startswith(('<!doctype', '<html')):
            raise ValueError('sheet is not shared (got a web page instead of data)')
        return [r for r in csv.reader(io.StringIO(txt)) if any(c.strip() for c in r)][1:]
    except Exception as ex:
        print(f'  [sheet] could not read tab "{tab}": {ex}')
        return None


def _slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def _price(p):
    """Bare numbers get a $; Google Sheets sometimes turns $9 into $9.00, so a trailing .00 is dropped."""
    p = p.strip()
    m = re.fullmatch(r'\$?(\d+)(?:\.(\d{1,2}))?', p)
    if not m:
        return p
    whole, cents = m.groups()
    cents = (cents or '').ljust(2, '0') if cents else ''
    return '$' + whole + ('' if cents in ('', '00') else '.' + cents)


def _parts(v, n):
    p = [x.strip() for x in v.split('|')]
    return (p + [''] * n)[:n]


def apply(site, tabs, base):
    """site: dict from site.json. tabs: list from menu_all.json. Returns (site, tabs)."""
    try:
        cfg = json.load(open(base + 'sheet.json', encoding='utf-8'))
    except Exception:
        cfg = {}
    if not (cfg.get('sheet_id') or os.environ.get('SHEET_BASE')):
        return site, tabs
    print('Reading the Google Sheet...')
    site = json.loads(json.dumps(site))

    info = _rows(cfg, 'Info')
    if info:
        hours = []
        for r in info:
            key = r[0].strip().lower().replace(' ', '_')
            val = (r[1] if len(r) > 1 else '').strip()
            if key == 'hours' and val:
                d, a, b = _parts(val, 3)
                if d:
                    hours.append([d, a, b])
            elif key in ('phone', 'city', 'facebook', 'announcement', 'name', 'about_home', 'quote', 'quote_by'):
                site[key] = val
            elif key == 'address':
                site['addr1'] = val
        if hours:
            site['hours'] = hours
        digits = re.sub(r'\D', '', site.get('phone', ''))
        if digits:
            site['tel'] = '+1' + digits if len(digits) == 10 else '+' + digits
        site['map'] = f"{site['name']}, {site['addr1']}, {site['city']}"

    rows = _rows(cfg, 'Menu')
    if rows:
        notes = {}
        for r in _rows(cfg, 'Groups') or []:
            r += [''] * 3
            notes[(r[0].strip().lower(), r[1].strip().lower())] = r[2].strip()
        out, byname = [], {}
        for r in rows:
            r += [''] * 6
            sec, grp, item, price, desc, home = (c.strip() for c in r[:6])
            if not sec or not item:
                continue
            if sec.lower() not in byname:
                byname[sec.lower()] = {'id': _slug(sec), 'name': sec, 'groups': [], '_g': {}}
                out.append(byname[sec.lower()])
            t = byname[sec.lower()]
            if grp.lower() not in t['_g']:
                g = {'name': grp, 'note': notes.get((sec.lower(), grp.lower()), ''), 'items': []}
                t['_g'][grp.lower()] = g
                t['groups'].append(g)
            t['_g'][grp.lower()]['items'].append(
                {'name': item, 'desc': desc, 'price': _price(price), 'home': home.lower() in YES})
        for t in out:
            del t['_g']
        if out:
            tabs = out
    print('  Info tab: ' + ('read' if info else 'NOT read, saved info kept') + '. Menu tab: ' + ('read' if rows else 'NOT read, saved menu kept') + '.')
    return site, tabs
