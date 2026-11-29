# pythonCode

## Histogram chart

`histogram.py` builds a histogram (with mean and median lines) and saves it as a PNG.

```bash
pip install -r requirements.txt

# Random sample data (normal distribution, 1000 points)
python histogram.py

# Your own data: CSV/text file, first column is used
python histogram.py --input data.csv --bins 30 --title "My Data" --output my_hist.png
```

Options: `--input`, `--bins` (default 20), `--size` (default 1000), `--seed` (default 42), `--title`, `--output` (default `histogram.png`).