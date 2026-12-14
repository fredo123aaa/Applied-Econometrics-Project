# Applied Econometrics Project

This repository contains the final project for the **Applied Econometrics** course.

## Overview

The project applies econometric methods to analyze real-world data using regression models, diagnostic testing, and hypothesis evaluation. The analysis is implemented in Jupyter notebooks and documented in the accompanying PDF report.

## Repository Structure

## Methods & Tools

The project includes:
- **Data cleaning and preprocessing**
- **Descriptive statistics and visualization**
- **Econometric modeling (OLS and extensions)**
- **Hypothesis testing**
- **Model diagnostics** (heteroskedasticity, multicollinearity, specification tests)
- **Interpretation of regression outputs**

### Libraries Used
- `pandas`
- `numpy`
- `matplotlib`
- `seaborn`
- `statsmodels`
- `scipy`
## How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/fredo123aaa/Applied-Econometrics-Project.git
   cd Applied-Econometrics-Project
   ```

2. (Optional) Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate     # macOS/Linux
   .\venv\Scripts\activate      # Windows
   ```

3. Install dependencies:
   ```bash
   pip install pandas numpy matplotlib seaborn statsmodels scipy
   ```

4. Open the notebooks:
   ```bash
   jupyter notebook Project_Fredo.ipynb
   ```

## Results Summary

The notebooks contain:
- Regression results with statistical significance tests.
- Visualizations illustrating relationships between key variables.
- Econometric interpretation of estimated coefficients and diagnostics.

Refer to **`MODS206_AppliedEconometrics.pdf`** for a full written report and discussion of results.

## License

This project is released under the [MIT License](LICENSE).

---

*Author: Fredo123aaa*  
*Course: Applied Econometrics*

## Data preparation and repository structure

- `dataset/dailyGrouping.feather`: the tracked daily observations (include binary data when cloning).
- `dataset/cityInfo.csv`: owner-supplied city covariates; required columns `city,popDensity,population,size`, one row per city.
- `dataset/trafficLevels.csv`: owner-supplied wide traffic table, city IDs in its first column/index and station IDs as column headings, matching the original notebook transpose/melt convention.
- `data_setup.py`: validated many-to-one merges, weather rounding, log population density, and optional Excel export.
- `Project_Fredo.ipynb`, `DataAnalysis2_AppliedEconometrics.ipynb`: analysis notebooks; run from the repository root.

The city/traffic metadata were not included in the public tree. Obtain the original files from the project/course owner with permission; a verified download URL, source attribution and redistribution terms are still needed. Move any existing `info/cityInfo.csv` and `info/trafficLevels.csv` into `dataset/`. Do not fabricate or impute unmatched metadata to make the analysis run. Missing files and ambiguous/unmatched joins now fail with actionable errors.

Install `python -m pip install -r requirements.txt`. Both notebooks build the same analysis table through `load_project_data()`. To export the previously missing workbook, run `python data_setup.py --output dataset/merged_data.xlsx`. Paths are resolved relative to this repository. `python -m pytest -q` checks the merge with synthetic inputs, including duplicate-key rejection and missing-input reporting. Real analysis has not been rerun because the metadata inputs are missing; stale saved outputs were cleared.

For causal interpretation, document the treatment assignment, timing, comparison group, identifying assumptions and potential confounders. Report pre-trend and robustness checks and justify the clustering level before labeling estimated associations as causal effects. Those empirical checks require the actual source data and remain pending.

The tested Python 3.12 CPU-check package versions are recorded in `requirements-checks.txt`. This is separate from the full notebook/training dependency environment.
