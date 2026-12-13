"""Build CL with correct numbering from word->clue.
Usage: python3 banks/crossword_clues.py '<json: {"SOL":[5 rows], "clues":{"WORD":"clue",...}}>'
Numbering for the #....../.....# grid: across 1=row0, 5=row1, 6=row2, 7=row3, 8=row4;
down 1=col1, 2=col2, 3=col3, 4=col4 (all from row0), 5=col0 (from row1)."""
import json,sys
d=json.loads(sys.argv[1]);R=d['SOL'];C=d['clues']
col=lambda c:''.join(R[i][c] for i in range(5)).strip('#')
A={'1':R[0].strip('#'),'5':R[1],'6':R[2],'7':R[3],'8':R[4].strip('#')}
D={'1':col(1),'2':col(2),'3':col(3),'4':col(4),'5':col(0)}
missing=[w for w in list(A.values())+list(D.values()) if w not in C]
if missing: sys.exit('no clue for: '+', '.join(missing))
print(json.dumps({"SOL":R,"CL":{"a":{k:C[w] for k,w in A.items()},"d":{k:C[w] for k,w in D.items()}}}))
for k,w in D.items(): print(f"  d{k} {w}: {C[w]}",file=sys.stderr)
