# DS5110 HW1. Run everything with:  make
PY := python

# `make` always rebuilds from the raw data. In a fresh clone the committed
# reports/ files can look up to date to make, and it would skip the analysis.
all:
	$(MAKE) clean
	$(MAKE) reports/revenue_by_product.png

data/processed/sales.csv: data/raw/coffee_sales.csv src/clean.py
	$(PY) src/clean.py

reports/results.csv: data/processed/sales.csv src/analyze.py
	$(PY) src/analyze.py

reports/revenue_by_product.png: reports/results.csv src/figure.py
	$(PY) src/figure.py

# Delete everything the pipeline builds.
clean:
	rm -rf data/processed reports/results.csv reports/takeaway.txt reports/revenue_by_product.png

.PHONY: all clean
