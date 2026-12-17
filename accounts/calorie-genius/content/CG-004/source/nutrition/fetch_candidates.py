import urllib.request,json,concurrent.futures
from pathlib import Path
P=Path(__file__).parent
queries=['Rice white long-grain enriched cooked','Beans black canned drained solids','Beans white canned drained','Corn sweet yellow frozen kernels','Bread whole-wheat commercially prepared','Salad dressing mayonnaise regular','Tomatoes red ripe canned packed tomato juice','Spinach frozen chopped unprepared','Lettuce green leaf raw','Tomatoes red ripe raw','Sauce salsa ready-to-serve','Spices garlic powder']
def fetch(q):
 request=urllib.request.Request('https://api.nal.usda.gov/fdc/v1/foods/search?api_key=DEMO_KEY',data=json.dumps({'query':q,'dataType':['SR Legacy','Foundation'],'pageSize':4}).encode(),headers={'Content-Type':'application/json'})
 try:
  data=json.load(urllib.request.urlopen(request,timeout=25));(P/(q.replace(' ','-')+'.json')).write_text(json.dumps(data,indent=2));return {'query':q,'foods':[(f['fdcId'],f['description'],f['dataType']) for f in data.get('foods',[])]}
 except Exception as e:return {'query':q,'error':str(e)}
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
 for out in pool.map(fetch,queries):print(json.dumps(out))
