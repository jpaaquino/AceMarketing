"""Recalculate CG-004 estimates from retained primary-source ingredient records."""
from pathlib import Path
import json,math
P=Path(__file__).parent
D=json.loads((P/'ingredients.json').read_text())
N=['kcal','protein_g','carbs_g','fat_g']
results={}
for dish in D['dishes']:
 total={n:0. for n in N}
 for item in dish['ingredients']:
  food=D['foods'][item['food']];scale=item['grams']/food.get('basis_grams',100)
  for n in N:total[n]+=food[n]*scale
 rounded={n:int(math.floor(total[n]/(10 if n=='kcal' else 1)+.5))*(10 if n=='kcal' else 1) for n in N}
 results[dish['slide']]={'name':dish['name'],'unrounded':total,'display':rounded}
(P/'totals.json').write_text(json.dumps(results,indent=2)+'\n')
for v in results.values():print(v['name'],v['display'])
