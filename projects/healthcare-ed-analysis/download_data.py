"""Reproduce the official Socialstyrelsen public-table extracts.
The public form uses semicolon-delimited selections; no credentials are needed.
Run from the project directory: python download_data.py
"""
from urllib.request import build_opener, HTTPCookieProcessor, Request
from urllib.parse import urlencode
from http.cookiejar import CookieJar
from pathlib import Path
from datetime import datetime, timezone
from lxml import html
import csv
import json

BASE = "https://sdb.socialstyrelsen.se/if_avt_manad/"
DATA = Path(__file__).resolve().parent / "data"
DATA.mkdir(exist_ok=True)
MEASURES = ['Antal besök', 'Median tid till läkare i minuter',
            '90:e percentilen för tid till läkare i minuter',
            'Median total vistelsetid i minuter',
            '90:e percentilen för total vistelsetid i minuter']
COLS = ['visits', 'median_wait_min', 'p90_wait_min', 'median_stay_min', 'p90_stay_min']
YEARS = ['2022','2023','2024','2025']
MONTHS = ['Januari','Februari','Mars','April','Maj','Juni','Juli','Augusti','September','Oktober','November','December']

def retrieve(frequency):
    op = build_opener(HTTPCookieProcessor(CookieJar()))
    form = html.fromstring(op.open(BASE,timeout=60).read())
    regions = {a.get('for'):a.text_content().strip() for a in form.xpath(
        '//label[starts-with(@for,"o_") and substring(@for,string-length(@for)-1)="_1"]')}
    areas = list(regions) if frequency == 'annual' else ['o_0_1','o_14_1']
    selections = {'ARMANAD_IND':['AR' if frequency=='annual' else 'MANKONALD'],
                  'IND':['1','3','4','6','7'], 'KON':['3'], 'AGI':['7']}
    if frequency == 'annual':
        selections.update(DIAGR=['1'], INSKRIVEN=['3'], AR=YEARS)
    else:
        selections.update(AR_MANAD=YEARS, MANAD=[str(n) for n in range(1,13)])
    values = {a.get('name'):a.get('value','') for a in form.xpath('//form//input[@type="hidden"]') if a.get('name')}
    wrap = lambda choices: ''.join(';'+i+';' for i in choices)
    for k,v in selections.items():
        values['v'+k] = wrap(v)
    values.update(haOMR=str(len(areas)),hvOMR=wrap([a[2:-2] for a in areas]),
                  hvOMR2=wrap(areas),clientScreenWidth='1100',clientScreenHeight='800',OMR_TOP='0')
    req = Request(BASE+'resultat.aspx',data=urlencode(list(values.items())+
                  [(k,i) for k,v in selections.items() for i in v]).encode(),
                  headers={'Referer':BASE,'Content-Type':'application/x-www-form-urlencoded'})
    result = op.open(req,timeout=120).read()
    (DATA/f'{frequency}_source.html').write_bytes(result)
    table = html.fromstring(result).xpath('//table[@id="ph1_GridView1"]')
    if not table: raise ValueError('No result table; check official source and selection')
    rows = table[0].xpath('./tr')
    (DATA/f'{frequency}_query.json').write_text(json.dumps({'source':BASE,'retrieved_at_utc':datetime.now(timezone.utc).isoformat(),
       'selection':selections,'areas':{a:regions[a] for a in areas}},ensure_ascii=False,indent=2))
    return rows

def parse_tables():
    records = []
    for frequency in ['annual','monthly']:
        rows = html.parse(str(DATA/f'{frequency}_source.html')).xpath('//table[@id="ph1_GridView1"]/tr')
        get = lambda row: [c.text_content().strip() for c in row.xpath('./th|./td')]
        years = get(rows[0])[1:]
        assert years == YEARS, years
        months = get(rows[1])[1:] if frequency=='monthly' else []
        if months:
            assert months == MONTHS*len(YEARS), months
        periods = [(y,m) for y in years for m in (range(1,13) if months else [None])]
        headings = get(rows[2 if months else 1])[1:]
        assert headings == MEASURES*len(periods), headings
        for row in rows[3 if months else 2:]:
            cells = get(row)
            assert len(cells)==1+len(periods)*len(COLS), cells[:8]
            for i,(year,month) in enumerate(periods):
                values = cells[1+i*len(COLS):1+(i+1)*len(COLS)]
                records.append([frequency,year,month or '',cells[0],*values])
    with (DATA/'ed_source_values.csv').open('w',encoding='utf-8',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['period_type','year','month','area_sv',*COLS])
        writer.writerows(records)
    print(f'Extracted {len(records)} official table rows.')

if __name__ == '__main__':
    import sys
    if '--parse-only' not in sys.argv:
        for frequency in ['annual','monthly']:
            retrieve(frequency)
    parse_tables()
