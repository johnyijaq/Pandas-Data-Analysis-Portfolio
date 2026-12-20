# Python & Pandas Data Analysis Portfolio

A collection of practical data analysis projects using **Python, Pandas, NumPy, Matplotlib, Seaborn, and Jupyter Notebook**. This repository demonstrates data manipulation, data cleaning, transformation, exploratory data analysis (EDA), and visualization through structured, hands-on examples.

## Overview

This portfolio covers key stages of a typical data analysis workflow, from creating and inspecting datasets to cleaning, transforming, aggregating, and visualizing data.

The notebooks use sample datasets, including the Iris dataset and synthetic datasets, to demonstrate practical approaches to working with structured data.

## Technical Skills

- **Programming:** Python
- **Data Analysis:** Pandas, NumPy
- **Data Visualization:** Matplotlib, Seaborn
- **Environment:** Jupyter Notebook
- **Data Operations:** Filtering, sorting, grouping, aggregation, merging, joining, reshaping, and missing-value handling
- **Exploratory Data Analysis:** Statistical summaries, correlation analysis, and data visualization

## Repository Structure

```text
Pandas-Data-Analysis-Portfolio/
│
├── data/
│   ├── Generated_Dataset.csv
│   ├── Iris.csv
│   ├── movies_data.csv
│   ├── generate_sample_datasets.py
│   └── README.md
│
├── images/
│   ├── iris_correlation.png
│   └── iris_pairplot.png
│
├── notebooks/
│   ├── 01_introduction_and_setup.ipynb
│   ├── 02_creating_dataframes_and_series.ipynb
│   ├── 03_inspecting_data.ipynb
│   ├── 04_selecting_and_slicing.ipynb
│   ├── 05_loc_and_iloc.ipynb
│   ├── 06_add_modify_drop.ipynb
│   ├── 07_sorting.ipynb
│   ├── 08_missing_values.ipynb
│   ├── 09_filtering.ipynb
│   ├── 10_unique_nunique_value_counts.ipynb
│   ├── 11_groupby_and_aggregation.ipynb
│   ├── 12_merge_and_join.ipynb
│   ├── 13_concat.ipynb
│   ├── 14_pivot_crosstab_reshape.ipynb
│   ├── 15_cleaning_and_transformation.ipynb
│   └── 16_eda_project_iris.ipynb
│
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

## Notebook Contents

| No. | Topic | Key Concepts |
|---|---|---|
| 01 | Introduction and Setup | Python and Pandas environment |
| 02 | Creating DataFrames and Series | Data structures and initialization |
| 03 | Inspecting Data | Shape, columns, data types, and summaries |
| 04 | Selecting and Slicing | Row and column selection |
| 05 | loc and iloc | Label-based and position-based indexing |
| 06 | Adding, Modifying, and Dropping | DataFrame manipulation |
| 07 | Sorting | Sorting rows and columns |
| 08 | Missing Values | Identifying and handling missing data |
| 09 | Filtering | Conditional data selection |
| 10 | Unique Values and Value Counts | Categorical data exploration |
| 11 | GroupBy and Aggregation | Group-wise analysis and summaries |
| 12 | Merge and Join | Combining datasets |
| 13 | Concatenation | Combining DataFrames |
| 14 | Pivot, Crosstab, and Reshape | Restructuring data |
| 15 | Cleaning and Transformation | Data preparation and transformation |
| 16 | Exploratory Data Analysis | Iris dataset analysis and visualization |

## Exploratory Data Analysis

The Iris dataset project demonstrates exploratory analysis using statistical summaries, correlation analysis, and visualizations.

### Correlation Analysis

![Iris Correlation Heatmap](images/iris_correlation.png)

### Pairwise Feature Relationships

![Iris Pairplot](images/iris_pairplot.png)

## Installation and Usage

Clone the repository:

```bash
git clone https://github.com/johnyijaq/Pandas-Data-Analysis-Portfolio.git
cd Pandas-Data-Analysis-Portfolio
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Launch Jupyter Notebook:

```bash
jupyter notebook
```

Open the `notebooks/` directory and explore the notebooks in sequence.

## Datasets

The repository includes:
- Iris dataset for exploratory data analysis and visualization.
- Synthetic datasets for practicing data manipulation and transformation.
- Movie dataset for working with structured tabular data.

Refer to `data/README.md` for additional dataset information.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

**Author:** Johny Ijaq  
**GitHub:** [johnyijaq](https://github.com/johnyijaq)
