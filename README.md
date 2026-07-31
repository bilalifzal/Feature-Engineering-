# 🐍 Python → Data Science → Machine Learning Practice Lab

A personal, hands-on learning repository documenting the journey from core Python fundamentals through NumPy, Pandas, Exploratory Data Analysis, Feature Engineering, and into introductory Machine Learning with scikit-learn.

Every file here was written while practicing a concept — the comments are intentionally informal (Roman Urdu + English) because they were written as learning notes, not production code.

---

## 📌 About This Repository

This repo tracks a self-driven Data Science / AI-ML learning path, built on a strong existing background in **PHP/Laravel** and full-stack web development. The goal is to layer Python, data analysis, and machine learning skills on top of that foundation — moving from raw syntax practice to real dataset workflows.

---

## 🗂️ Repository Structure

```
├── Python Fundamentals
│   ├── third.py
│   ├── tuples.py
│   └── while.py
│
├── NumPy Practice
│   ├── vactor.py
│   └── student_tracker.py
│
├── Pandas & Data Handling
│   ├── dataread.py
│   ├── dataclean.py
│   └── dataaaa.py
│
├── EDA & Feature Engineering
│   └── Data_Cleaning_Feature_Engineering-checkpoint.ipynb
│
├── Machine Learning
│   └── ski.py
│
├── Mini Projects
│   ├── student_tracker.ipynb / -checkpoint.ipynb
│   └── webscrap.py
│
├── Scratch / Notebooks
│   ├── Untitled.ipynb / -checkpoint.ipynb
│   └── datacollection.py
│
└── Datasets
    ├── sorted.csv / sorted_data.csv
    ├── train.csv
    └── test.csv
```

---

## 📖 File-by-File Breakdown

### 1. Python Fundamentals

| File | Concepts Covered |
|---|---|
| `third.py` | Arithmetic operators (`//`, `%`, `**`), comparison operators, logical operators (`and`, `or`) |
| `tuples.py` | Tuple creation, immutability, `type()` checks |
| `while.py` | `while` loops, loop counters, infinite loop patterns |

### 2. NumPy Practice

| File | Concepts Covered |
|---|---|
| `vactor.py` | Array creation, element-wise operations, broadcasting, `mean`/`std`/`median`/`var`, normalization, `sum`/`prod`/`min`/`max`/`argmin`/`argmax`, power & log functions (`square`, `sqrt`, `log`, `log10`, `log2`, `exp`), `abs`, `sort`, `unique` |
| `student_tracker.py` | A complete **NumPy mini-project** — builds a random student-marks matrix, demonstrates slicing/indexing, vectorized math (bonus marks + `np.clip`), axis-wise averages (`axis=0` vs `axis=1`), and boolean masking to flag failing students |

### 3. Pandas & Data Handling

| File | Concepts Covered |
|---|---|
| `dataread.py` | Reading CSVs, `.head()`, `.tail()`, `.info()`, `.sample()`, `.describe()` |
| `dataclean.py` | Detecting nulls (`isnull().sum()`), `dropna()`, `fillna()` with mean imputation, forward-fill (`ffill()`), duplicate detection |
| `dataaaa.py` | A small end-to-end cleaning pipeline: drop duplicates → fill nulls → sort by column → export to `sorted.csv` |

### 4. EDA & Feature Engineering

**`Data_Cleaning_Feature_Engineering-checkpoint.ipynb`** — the most complete notebook in the repo, built on the classic **insurance charges dataset** (`age`, `bmi`, `children`, `sex`, `smoker`, `region`, `charges`). It walks through:

- **EDA:** `.info()`, `.describe()`, null/duplicate checks, distribution plots (`sns.histplot` with KDE) for all numeric columns, count plots for categorical columns, boxplots for outlier detection, and a correlation heatmap
- **Cleaning & Encoding:** manual label mapping (`male`/`female` → `0`/`1`, `yes`/`no` → `0`/`1`), one-hot encoding with `pd.get_dummies()` for the `region` column
- **Feature Engineering:** feature scaling with `StandardScaler` on `age`, `bmi`, and `children`

### 5. Machine Learning

**`ski.py`** — first scikit-learn model in the repo: a **Logistic Regression classifier** predicting pass/fail outcomes from `Study_Hours` and `Sleep_Hours`, using `train_test_split` and `accuracy_score` for evaluation.

### 6. Mini Projects

| File | Description |
|---|---|
| `student_tracker.py` | NumPy-based student performance tracker (see above) |
| `student_tracker.ipynb` / `student_tracker-checkpoint.ipynb` | Pandas version of the same idea — reads `raw_data.csv`, cleans it, and uses `groupby("country")["income"]` to compute mean/min/max income per country, plus a `.hist()` visualization |
| `webscrap.py` | Pulls live book data from the [Gutendex API](https://gutendex.com/books) using `requests`, loads it into a DataFrame, and inspects it with `.head()` / `.info()` |

### 7. Scratch / Notebooks

`Untitled.ipynb`, `Untitled-checkpoint.ipynb`, and `datacollection.py` are exploratory scratch files (mostly empty or import-only) — kept as a record of the working process.

---

## 🗃️ Datasets

| File | Rows × Cols | Description |
|---|---|---|
| `sorted.csv` / `sorted_data.csv` | 10 × 7 | Small toy customer dataset (`id`, `name`, `age`, `country`, `gender`, `income`) — output of the `dataaaa.py` cleaning pipeline |
| `train.csv` | ~45,600 × 20 | Food delivery dataset — delivery person details, restaurant/drop-off coordinates, weather, traffic density, vehicle type, and the target column `Time_taken(min)` |
| `test.csv` | ~11,400 × 19 | Same schema as `train.csv`, without the target column — held out for model evaluation |

> ⚠️ Some scripts reference local CSVs not included in this repo (`raw_data.csv`, `insurance.csv`, `employee_data.csv`) — drop those files in the working directory before running the corresponding script/notebook.

---

## 🛠️ Tech Stack

![Python](https://img.shields.io/badge/Python-3.x-blue)
![NumPy](https://img.shields.io/badge/NumPy-Array%20Computing-informational)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Wrangling-informational)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-orange)
![Seaborn](https://img.shields.io/badge/Seaborn-Statistical%20Plots-yellowgreen)
![scikit-learn](https://img.shields.io/badge/scikit--learn-Machine%20Learning-red)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-critical)

---

## ⚙️ Setup & Usage

```bash
# Clone the repo
git clone https://github.com/bilalifzal/<repo-name>.git
cd <repo-name>

# Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# Install dependencies
pip install numpy pandas matplotlib seaborn scikit-learn requests jupyter

# Run a script
python vactor.py

# Or launch a notebook
jupyter notebook Data_Cleaning_Feature_Engineering-checkpoint.ipynb
```

---

## 🎯 Learning Path Reflected in This Repo

```
Python Basics  →  NumPy  →  Pandas  →  Data Cleaning  →  EDA  →  Feature Engineering  →  ML Modeling
```

Each folder/group above roughly represents one stage of that progression — from operators and loops, to array math, to real-world messy data, to a trained classifier.

---

## 👤 Author

**Muhammad Bilal Ifzal**
Final-year BSCS Student | PHP/Laravel Developer transitioning into Data Science & AI/ML

- 🔗 GitHub: [github.com/bilalifzal](https://github.com/bilalifzal)
- 💼 LinkedIn: [linkedin.com/in/muhammad-bilal-ifzal-a82649375](https://linkedin.com/in/muhammad-bilal-ifzal-a82649375)
- 🌐 Portfolio: [muhammad-bilal-ifzal-portfolio.lovestoblog.com](https://muhammad-bilal-ifzal-portfolio.lovestoblog.com)
- 📧 mbilalifzal82@gmail.com

---

*This repository is a living record of a self-taught learning journey — expect it to keep growing as new concepts are practiced.*
