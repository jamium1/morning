"""Build the iPhone widget's data.json from the paper's data.json.
Usage: python3 banks/widget_data.py data.json OUT_DIR/data.json"""
import json, sys, datetime
d = json.load(open(sys.argv[1]))
pts = d.get('terrain', {}).get('points') or []
ys = [p[1] for p in pts]
lo, hi = (min(ys), max(ys)) if ys else (0, 1)
xs = [p[0] for p in pts]; xmax = max(xs) if xs else 1
ridge = [[round(p[0] / xmax, 3), round(0.15 + 0.7 * ((p[1] - lo) / (hi - lo) if hi > lo else 0.5), 3)] for p in pts]
news = []
for sec in d.get('news', []):
    if sec.get('heading') == 'Chess':
        continue
    for it in sec.get('items', [])[:2]:
        news.append({"title": it['title'][:90], "section": sec['heading'][:22], "url": (it.get('url') or '')[:400]})
order = []
# interleave sections: 1st item of each, then 2nd
for k in range(2):
    for sec in d.get('news', []):
        if sec.get('heading') == 'Chess': continue
        its = sec.get('items', [])
        if len(its) > k:
            it = its[k]
            if len(it.get('short') or it['title']) > 44: continue
            order.append({"title": (it.get('short') or it['title'])[:44], "section": sec['heading'][:22], "url": (it.get('url') or '')[:400]})
def short(txt, n=40):
    parts, out = txt.split(' · '), ''
    for q in parts:
        cand = (out + ' · ' + q) if out else q
        if len(cand) <= n: out = cand
        else: break
    return (out or txt[:n].rsplit(' ', 1)[0]).rstrip(' ,;:·–')
coming = [{"day": c['d'][:7], "what": short(c['text'])} for c in d.get("coming", [])][:2]
out = {"at": datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
       "date": d['date_iso'], "headline": d['headline'][:110], "ridge": ridge[:12],
       "coming": coming, "news": order[:8], "question": (d.get('widget_question') or d.get('journal_prompt', ''))[:80]}
json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(json.dumps(out, ensure_ascii=False)), 'bytes', len(out['news']), 'news', len(coming), 'coming')
