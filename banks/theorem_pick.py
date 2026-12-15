"""Pick (and optionally install) the Theorem of the day.

  python3 banks/theorem_pick.py data.json          # print the next id and whether it's written
  python3 banks/theorem_pick.py data.json --set    # put the bank entry into data.json and mark it used

Rule: walk the queue in order, skip used ids, prefer priority 1 before 2 before 3,
and don't repeat yesterday's subject letter if any other candidate in the same
priority tier is available.
"""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__))
Q = json.load(open(os.path.join(H, 'theorem_queue.json')))
BP = os.path.join(H, 'theorem_bank.json')
B = json.load(open(BP)) if os.path.exists(BP) else {}
d = json.load(open(sys.argv[1]))
used = d.setdefault('used', {}).setdefault('theorems', [])
last = used[-1][0] if used else ''
todo = [q for q in Q if q['id'] not in used]
if not todo: sys.exit('queue empty: ask Jamie for more theorems')
tier = min(q.get('pri', 2) for q in todo)
cands = [q for q in todo if q.get('pri', 2) == tier]
pick = next((q for q in cands if q['s'] != last), cands[0])
print(pick['id'], '| written' if pick['id'] in B else '| NOT WRITTEN YET', '|', pick['title'], '|', pick['focus'])
if '--set' in sys.argv:
    if pick['id'] not in B: sys.exit('write the bank entry first (see RUNBOOK, Theorem of the day)')
    d['theorem'] = dict(B[pick['id']], id=pick['id'])
    used.append(pick['id'])
    json.dump(d, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
    print('set', pick['id'])
