# Iris Exploratory Data Analysis and Visualization

An exploratory analysis of the Iris dataset, using visual diagnostics to compare the three flower species and identify informative features.

## Highlights

- Loaded the canonical Iris dataset with scikit-learn.
- Compared feature distributions with class-wise histograms and boxplots.
- Used pairplots and a correlation matrix to examine relationships between measurements.
- Built 3D scatter plots for feature-combination exploration.
- Identified petal length and petal width as especially useful for separating species.

## Repository structure

- `notebooks/iris_eda.ipynb` - complete analysis and visualizations.
- `docs/portfolio_summary.pdf` - anonymous one-page project summary.
- `scripts/build_portfolio_pdf.py` - reproducibly generates the summary PDF.

## Run locally

```bash
python -m pip install -r requirements.txt
jupyter notebook notebooks/iris_eda.ipynb
```

The notebook uses `sklearn.datasets.load_iris`, so no external dataset download is required.

