# AutoEDA Web App

AutoEDA Web App is a Streamlit-based exploratory data analysis project built for a lab course. It lets users upload a CSV file and inspect the dataset through cleaning tools, statistics, visualizations, correlation analysis, outlier detection, and a downloadable text report.

## Features

- Upload CSV datasets through a web interface
- View dataset shape, preview, column names, and data types
- Check missing values and duplicate rows
- Remove duplicate rows
- Fill numeric missing values with mean
- Fill categorical missing values with mode
- Generate numerical and categorical summaries
- Visualize data using histograms, boxplots, bar charts, and a correlation heatmap
- Detect outliers using the IQR method
- Generate and download a text-based EDA report

## Tech Stack

- Python
- Streamlit
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy

## Project Structure

```text
app.py
eda_controller.py
dataset_loader.py
data_cleaner.py
stat_analyzer.py
visualizer.py
correlation_analyzer.py
outlier_detector.py
report_generator.py
requirements.txt
```

## Local Run

```powershell
cd C:\Users\Adib\Desktop\AutoEDA-Web
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m streamlit run app.py
```

If PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\.venv\Scripts\Activate.ps1
```

## Deployment

This project can be deployed for free on Streamlit Community Cloud.

Steps:

1. Push this project to a public GitHub repository.
2. Sign in to Streamlit Community Cloud with GitHub.
3. Select the repository and choose `app.py` as the main file.
4. Deploy the app.

## Notes

- Current version is the `v1` baseline deployment.
- A future `v2` can include better UI, richer plots, and stronger data-cleaning controls.
