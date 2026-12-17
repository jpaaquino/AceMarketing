# CG-004 v0.4 — estimated calories and macros

Calculated 2026-12-06 from explicit ingredient quantities. Estimates describe one listed serving, including bread/toast, mayonnaise and salsa. They are not inferred from generated images and are not laboratory measurements.

Calories are rounded to the nearest 10 kcal; protein, total carbohydrate and fat to the nearest gram. Ingredient brands, draining, bread thickness and cooking method can change the results. Energy is taken from each source record and may differ from 4P + 4C + 9F because of fiber, specific Atwater factors and rounding.

## Displayed totals

| Dish | Calories | Protein | Carbs | Fat |
| --- | ---: | ---: | ---: | ---: |
| Chicken burrito bowl | 510 kcal | 45g | 68g | 6g |
| Tuna salad sandwich | 350 kcal | 29g | 29g | 13g |
| Tomato and white bean stew with toast | 330 kcal | 21g | 56g | 4g |

## Ingredient calculations

### Chicken burrito bowl

| Ingredient | Modelled amount | kcal | Protein g | Carbs g | Fat g |
| --- | --- | ---: | ---: | ---: | ---: |
| [Chicken, broilers or fryers, breast, meat only, cooked, roasted](https://fdc.nal.usda.gov/food-details/171477/nutrients) | 113.40g; 4 oz cooked skinless breast | 187.11 | 35.18 | 0.00 | 4.05 |
| [Rice, white, long-grain, regular, enriched, cooked](https://fdc.nal.usda.gov/food-details/168878/nutrients) | 158.00g; 1 cup cooked rice | 205.40 | 4.25 | 44.51 | 0.44 |
| [Beans, black, canned, sodium added, drained and rinsed](https://fdc.nal.usda.gov/food-details/2644285/nutrients) | 60.00g; 1/3 cup drained/rinsed; assumes 180g per cup | 69.00 | 4.15 | 11.88 | 0.76 |
| [Corn, sweet, yellow, frozen, kernels cut off cob, unprepared (Includes foods for USDA's Food Distribution Program)](https://fdc.nal.usda.gov/food-details/168398/nutrients) | 45.33g; 1/3 cup frozen corn; USDA reference 136g per cup | 39.89 | 1.37 | 9.39 | 0.35 |
| [Sauce, salsa, ready-to-serve](https://fdc.nal.usda.gov/food-details/174524/nutrients) | 36.00g; 2 tbsp | 10.44 | 0.55 | 2.39 | 0.06 |

### Tuna salad sandwich

| Ingredient | Modelled amount | kcal | Protein g | Carbs g | Fat g |
| --- | --- | ---: | ---: | ---: | ---: |
| [StarKist Chunk Light Tuna in Water, 5 oz can, drained](https://starkist.com/product/chunk-light-tuna-in-water-can/) | 113.00g; 1 drained 5 oz can, water-packed | 90.00 | 20.00 | 0.00 | 0.50 |
| [Bread, whole-wheat, commercially prepared](https://fdc.nal.usda.gov/food-details/172688/nutrients) | 64.00g; 2 slices, 32g each | 161.28 | 7.97 | 27.33 | 2.24 |
| [Salad dressing, mayonnaise, regular](https://fdc.nal.usda.gov/food-details/171009/nutrients) | 13.80g; 1 tbsp regular mayonnaise | 93.84 | 0.13 | 0.08 | 10.33 |
| [Lettuce, green leaf, raw](https://fdc.nal.usda.gov/food-details/169249/nutrients) | 10.00g; assumed lettuce quantity | 1.50 | 0.14 | 0.29 | 0.01 |
| [Tomatoes, red, ripe, raw, year round average](https://fdc.nal.usda.gov/food-details/170457/nutrients) | 40.00g; assumed sliced tomato quantity | 7.20 | 0.35 | 1.56 | 0.08 |

### Tomato and white bean stew with toast

| Ingredient | Modelled amount | kcal | Protein g | Carbs g | Fat g |
| --- | --- | ---: | ---: | ---: | ---: |
| [Beans, cannellini, canned, sodium added, drained and rinsed](https://fdc.nal.usda.gov/food-details/2644287/nutrients) | 180.00g; 1 cup drained/rinsed; assumed 180g | 201.60 | 13.34 | 33.84 | 2.11 |
| [Tomatoes, red, ripe, canned, packed in tomato juice](https://fdc.nal.usda.gov/food-details/170051/nutrients) | 120.00g; 1/2 cup including juice | 19.20 | 0.95 | 4.16 | 0.30 |
| [Spinach, frozen, chopped or leaf, unprepared (Includes foods for USDA's Food Distribution Program)](https://fdc.nal.usda.gov/food-details/169287/nutrients) | 78.00g; 1/2 cup frozen, before cooking | 22.62 | 2.83 | 3.28 | 0.44 |
| [Spices, garlic powder](https://fdc.nal.usda.gov/food-details/171325/nutrients) | 0.78g; 1/4 tsp assumed seasoning | 2.57 | 0.13 | 0.56 | 0.01 |
| [Bread, whole-wheat, commercially prepared](https://fdc.nal.usda.gov/food-details/172688/nutrients) | 32.00g; 1 slice, weighed before toasting; no butter | 80.64 | 3.98 | 13.67 | 1.12 |

## Assumptions

- No extra cooking oil, butter or toppings. Water and salt have zero macros.
- Lemon is optional and excluded. Garlic powder modelled at 1/4 tsp.
- 1 cup drained beans assumed 180g; actual draining/packing varies.
- Energy comes from reported source values; Foundation beans use Atwater specific factors.
- Total carbohydrate, not net carbs. Calories rounded to nearest 10 kcal; macros to whole grams.
- Skinless roasted breast is the rotisserie chicken proxy; actual brand/seasoning varies.
- Estimates derived from ingredient amounts, not generated meal images.

The corn quantity is 45.33g, one-third of the USDA frozen-corn 136g cup; rice is 158g cooked; frozen spinach is 78g. Beans use current Foundation values for drained and rinsed canned beans, with an explicit 180g-per-cup volume assumption. The tuna uses the current StarKist water-packed 5 oz can label (113g drained), not the unopened net weight. These references are calculation assumptions, not brand endorsements.

## Source and reproducibility

- [USDA FoodData Central datasets](https://fdc.nal.usda.gov/download-datasets/): selected SR Legacy April 2018 records read directly from the official CSV archive. Drained black/cannellini beans use Foundation records 2644285 and 2644287 retrieved through the public USDA API. API demo rate limit reached during research; no retries or key changes were used, and remaining generic-food records came from the official downloadable archive.
- [StarKist manufacturer nutrition panel](https://starkist.com/product/chunk-light-tuna-in-water-can/), accessed 2026-12-06: one drained 5 oz can = 90 kcal, 20g protein, 0g carbohydrate, 0.5g fat.
- `source/nutrition/ingredients.json` retains selected source nutrients, USDA IDs, portion records and modelled weights; `calculate.py` writes `totals.json`. Temporary full-dataset CSV files were removed after selective extraction.
- To recalculate: `python3 source/nutrition/calculate.py` from this content folder, then run the renderer with the existing Pillow environment. The renderer reads totals.json; never separately type figures into exports.

No individual protein requirement, health outcome or high-protein claim is inferred from these numbers.
