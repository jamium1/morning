import json,sys
raw=json.load(open(sys.argv[1]));d=json.loads(raw[0]['text'])['content']
days=['dates','week','Mon','Tue','Wed','Thu','Fri','Sat/Sun']
for e in d['pageElements']:
  rows=e['table']['tableRows']
  for ri in range(8,11):
    for ci,c in enumerate(rows[ri]['tableCells']):
      runs=[t['textRun'] for t in c.get('text',{}).get('textElements',[]) if 'textRun' in t]
      txt=''.join(r['content'] for r in runs).strip()
      if txt and ci>=1:
        red=any(r.get('style',{}).get('foregroundColor',{}).get('opaqueColor',{}).get('rgbColor',{}).get('red',0)>0.4 for r in runs if r['content'].strip())
        print(ri,days[ci],repr(txt),'RED' if red else '')
