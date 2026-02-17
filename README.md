Project: Distribution visualization (bar chart / histogram)

This small project loads a CSV dataset and creates a distribution plot (bar chart for categorical variables, histogram for continuous variables).

Quick setup (Windows PowerShell):

```powershell
# create virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# install dependencies
pip install -r requirements.txt
```

Run the visualizer (example):

```powershell
python src\visualize.py --csv data/sample_dataset.csv --column age
```

Files created by this scaffold:
- `src/visualize.py` : main script to create and save plots to `outputs/`.
- `data/sample_dataset.csv` : a tiny sample dataset to test with.
- `requirements.txt`, `.gitignore`, `README.md`.

Notes:
- Place your dataset CSV in `data/` and supply the `--column` argument with the column you want to visualize.
- Outputs will be written to `outputs/` as PNG files.
