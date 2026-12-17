# CG-008 nutrition estimates

One complete serving, including all listed ingredients. Weight in grams controls the model; household units are practical approximations. No oil/sauces beyond listed ingredients included. Generated image is not a measurement. Recipe has not been kitchen-tested.

| Ingredient | Grams | kcal | Protein | Carbs | Fat |
| --- | ---: | ---: | ---: | ---: | ---: |
| Cereals, oats, regular and quick, not fortified, dry | 40 | 151.60 | 5.26 | 27.08 | 2.61 |
| Milk, lowfat, fluid, 1% milkfat, with added vitamin A and vitamin D | 122 | 51.24 | 4.11 | 6.09 | 1.18 |
| Bananas, raw | 60 | 53.40 | 0.65 | 13.70 | 0.20 |
| Peanut butter, smooth style, with salt (Includes foods for USDA's Food Distribution Program) | 16 | 95.68 | 3.55 | 3.57 | 8.22 |
| Chobani plain nonfat Greek yogurt | 170 | 90.00 | 16.00 | 6.00 | 0.00 |

Display: {"kcal": 440, "protein_g": 30, "carbs_g": 56, "fat_g": 12}. Calories rounded to nearest 10; macros to whole grams. Energy is summed from source energy, not reconstructed from rounded macros.

Reproduce with `python3 ../../batches/WEEK-001/source/calculate_nutrition.py`. See research.md and the selected USDA records.

Yogurt uses the Chobani plain nonfat Greek reference label; milk uses USDA 1% at 244g per cup, so half a cup is 122g. Oats 40g, peanut butter 16g and peeled banana 60g are the specified model quantities.
