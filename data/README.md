# Data

| File | Source | Used in |
|---|---|---|
| `Iris.csv` | Classic public dataset (R. A. Fisher, 1936), 150 rows, 3 species | 01, 02, 03, 04, 05, 06, 07, 16 |
| `movies_data.csv` | **Synthetic** (300 rows) – created by `generate_sample_datasets.py`; same columns as the IMDb movies file used in the original course notebook | 09, 10, 11, 14 |
| `Generated_Dataset.csv` | **Synthetic** (1000 rows) with deliberately missing values | 08 |

The synthetic files are random practice data, **not real movie ratings or real people**.
Re-create them any time with:

```bash
python data/generate_sample_datasets.py
```
