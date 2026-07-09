# Task 5: Exploratory Data Analysis (EDA)

## Objective
Extract insights from a customer sales dataset using visual and statistical
exploration — univariate, bivariate, and multivariate analysis.

## Files
- `generate_dataset.py` — generates the synthetic `customer_data.csv` dataset (300 rows: Age, Gender, Region, Annual Income, Spending Score, Number of Purchases, Purchase Amount), with realistic missing values and outliers baked in.
- `customer_data.csv` — the dataset used for analysis.
- `build_notebook.py` — script that programmatically builds `EDA_Task5.ipynb`.
- `EDA_Task5.ipynb` — **the Jupyter Notebook deliverable**, fully executed with outputs (all cells run, charts embedded, markdown observations after each visual).
- `build_pdf_report.py` — script that builds the PDF report from the notebook's chart outputs.
- `EDA_Findings_Report.pdf` — **the PDF report deliverable**, summarizing all findings with embedded charts.
- Chart PNGs (`histograms.png`, `boxplots.png`, `heatmap.png`, `pairplot.png`, etc.) — supporting images used in the PDF report.

## How to Reproduce
```
pip install pandas numpy matplotlib seaborn nbformat nbconvert jupyter reportlab

python generate_dataset.py                                   # creates customer_data.csv
python build_notebook.py                                     # builds EDA_Task5.ipynb
jupyter nbconvert --to notebook --execute --inplace EDA_Task5.ipynb   # runs all cells, saves charts
python build_pdf_report.py                                    # builds EDA_Findings_Report.pdf
```

## What I Did
1. Generated a synthetic but realistic customer dataset (300 rows) with demographic,
   income, and purchase-behavior columns, including some missing values and outliers
   to make the EDA meaningful.
2. Used `.info()`, `.describe()`, and `.value_counts()` to understand structure, data
   types, and category distributions.
3. Checked and handled missing values (imputed `AnnualIncome_k` with the median, since
   the column is right-skewed).
4. **Univariate analysis:** histograms + KDE and boxplots for Age, Annual Income,
   Spending Score, and Purchase Amount — identified skew and outliers.
5. **Bivariate analysis:** scatterplots (Income vs Spending Score, Num Purchases vs
   Purchase Amount) and a boxplot of Purchase Amount by Region — identified
   relationships and category-level differences.
6. **Multivariate analysis:** a correlation heatmap and a `sns.pairplot()` across all
   numeric columns (colored by Gender) to see all relationships at once and check for
   multicollinearity.
7. Wrote an observation after every visual, and a final summary of findings with a
   business takeaway.
8. Exported everything into a polished PDF report (`EDA_Findings_Report.pdf`) with the
   same structure and charts.

## Key Findings
- `AnnualIncome_k` and `PurchaseAmount` are right-skewed with a few high-value outliers.
- Annual Income and Spending Score are moderately positively correlated (r ≈ 0.55).
- Number of Purchases and Purchase Amount are strongly positively correlated (r ≈ 0.50).
- Age has little relationship with spending behavior in this dataset.
- No strong multicollinearity among the numeric features.
- Region and Gender don't show large differences in overall purchasing behavior.

## Interview Questions & Answers

**1. Which plots do you use to check correlation?**
Scatterplots (for a pair of numeric variables) and a correlation heatmap
(`sns.heatmap()` on `df.corr()`) for many variables at once. A pairplot combines
scatterplots for every numeric pair into one grid.

**2. How do you handle skewed data?**
Options include: applying a log or square-root transform to reduce skew, using
robust statistics like the median instead of the mean for imputation/summary, using
models/tests that don't assume normality, or capping/removing extreme outliers if
they're data errors. In this analysis, the median was used to impute missing values
in the skewed `AnnualIncome_k` column specifically because the mean would be pulled
by the long tail.

**3. How to detect multicollinearity?**
Check pairwise correlation between independent variables via a correlation heatmap —
values close to ±1 suggest strong linear relationships. A more formal approach is to
calculate the Variance Inflation Factor (VIF) for each feature; a VIF above ~5–10
usually indicates problematic multicollinearity.

**4. What are univariate, bivariate, and multivariate analyses?**
- **Univariate:** examining one variable at a time (e.g. a histogram of Age).
- **Bivariate:** examining the relationship between two variables (e.g. Income vs
  Spending Score scatterplot).
- **Multivariate:** examining relationships among three or more variables at once
  (e.g. a correlation heatmap across all numeric columns, or a pairplot colored by
  a categorical variable).

**5. Difference between heatmap and pairplot?**
A **heatmap** (of a correlation matrix) shows a single summary number — the
correlation coefficient — for every pair of variables, in a compact grid of colored
cells. A **pairplot** shows the actual scatterplots (and diagonal histograms/KDEs)
for every pair of variables, giving a more detailed, visual picture of the
relationship shape (linear, curved, clustered, etc.), not just a single number.

**6. How do you summarize your insights?**
By tying each visual observation back to a plain-language statement of what it means
for the business or the data-generating process, then grouping related observations
into a short bullet-point summary, and ending with an actionable takeaway (e.g. who
to target, what to investigate further).

**7. What is EDA and why is it important?**
Exploratory Data Analysis is the process of investigating a dataset — using
summary statistics and visualizations — to understand its structure, spot patterns,
relationships, missing data, and anomalies before doing any modeling or drawing
conclusions. It's important because it surfaces data quality issues early, guides
feature engineering and model choice, and prevents building conclusions or models
on data that is misunderstood or flawed.
