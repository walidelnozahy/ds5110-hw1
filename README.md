# HW1: Coffee cart sales, made reproducible

A notebook that only worked on its author's machine (`notebooks/messy_analysis.ipynb`, kept as it
arrived), turned into a pipeline that gives the same result on any machine.

## How to run

Needs Python 3.14 and `make`. Set up the environment once:

```
python3.14 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

Then run the whole pipeline with one command:

```
make
```

To check the result matches: `git status` should show no changed files in `reports/`.
`make` always rebuilds everything from the raw data, so every run is a real check.

## What I fixed

- **Paths that only worked on one computer.** The notebook read the data from, and saved the chart to,
  `/Users/jmwaura/Desktop/...`, a folder that doesn't exist on anyone else's machine. The scripts now
  use paths inside the repo, like `data/raw/coffee_sales.csv`.
- **Cells that only worked in the wrong order.** The average daily revenue was printed one cell before
  the cell that calculates it. The scripts now run from top to bottom, so each value is calculated
  before it's used.
- **A random split that changed every run.** The rows were shuffled with no seed, so the two groups
  were different each time. I fixed the seed (`random_state=5110`), so the split is the same on every run.
- **Files that were never in the repo.** The data and the chart only existed on the author's Desktop.
  The raw data is now committed in `data/raw/`, and the results are committed in `reports/`.
- **No list of packages.** Nothing said which versions of Python, pandas or matplotlib to use.
  `requirements.txt` now lists the exact versions.

I also fixed two mistakes in the analysis itself:

- The heading said "split of the days", but the code split the rows (each day has 3 rows, one per
  product). It now splits the 10 days into two groups of 5.
- The takeaway said Drip Coffee brings in the most money. The numbers show it brings in the least, and
  Latte brings in the most. The takeaway is now worked out by the code, so it always matches the numbers.

## Use of AI

I used Claude to help planning and writing the scripts and reviewing my findings.