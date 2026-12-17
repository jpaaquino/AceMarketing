"""Recalculate estimates from selected official USDA records and reference yogurt label."""
import json
from pathlib import Path
P=Path(__file__).resolve().parent
foods=json.loads((P/'usda-selected.json').read_text())['foods']
recipes={'CG-006':[(171477,85),(174081,45),(174289,30),(170457,50),(168462,15),(171688,182)],'CG-008':[(173904,40),(170872,122),(173944,60),(174266,16)]}
out={}
for key,rows in recipes.items():
 totals=dict.fromkeys(['kcal','protein_g','carbs_g','fat_g'],0); ingredients=[]
 for food_id,grams in rows:
  food=foods[str(food_id)]; value={k:v*grams/100 for k,v in food['per_100g'].items()}
  ingredients.append({'fdc_id':food_id,'description':food['description'],'grams':grams,'contribution':value})
  totals={k:totals[k]+value[k] for k in totals}
 if key=='CG-008':
  value={'kcal':90,'protein_g':16,'carbs_g':6,'fat_g':0}
  ingredients.append({'description':'Chobani plain nonfat Greek yogurt','grams':170,'contribution':value,'source':'https://chobani.com/products/yogurt-greek-nonfat-plain-large-size-tub'})
  totals={k:totals[k]+value[k] for k in totals}
 out[key]={'ingredients':ingredients,'totals_unrounded':totals,'display':{k:round(v/10)*10 if k=='kcal' else round(v) for k,v in totals.items()}}
(P/'nutrition-calculations.json').write_text(json.dumps(out,indent=2))
print({k:v['display'] for k,v in out.items()})
