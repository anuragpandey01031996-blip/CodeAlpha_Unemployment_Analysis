# CodeAlpha Task 2 – Unemployment Analysis with Python

## Objective
Analyze unemployment-rate data, identify trends and patterns, investigate the impact of COVID-19, and present useful regional and seasonal insights.

This matches CodeAlpha Task 2, which asks for data cleaning, exploration, visualization, COVID-19 impact analysis, pattern/seasonal analysis and actionable insights.

## Dataset
**Unemployment in India.csv**

The project can use a local copy named `Unemployment in India.csv`. If it is not present, the Python script/notebook automatically reads the dataset from this public CSV source:

https://raw.githubusercontent.com/deepanshudagdi/Unemployment-in-India/main/Unemployment%20in%20India.csv

The dataset contains fields such as Region, Date, Frequency, Estimated Unemployment Rate (%), Estimated Employed, Estimated Labour Participation Rate (%), and Area. The source CSV contains 768 data records plus the header.

## Analysis Included
1. Dataset loading and inspection
2. Column cleaning and date conversion
3. Missing-value handling
4. Descriptive statistics
5. Overall unemployment trend
6. COVID-19 impact comparison from March 2020 onward
7. Region-wise unemployment analysis
8. Rural vs Urban comparison
9. Month-wise/seasonal trend
10. Correlation heatmap

## Technologies
Python, Pandas, NumPy, Matplotlib, Seaborn, Jupyter Notebook.

## Run
```bash
pip install -r requirements.txt
python unemployment_analysis.py
```

Or open the notebook in Jupyter Notebook / Google Colab.

## Important
The exact numerical results are generated when the project is executed. The code does not hard-code results, so the analysis remains reproducible.
