📘 CORD-19 Metadata Analysis

This project analyzes the CORD-19 metadata.csv dataset, exploring publication trends, top journals, and keyword patterns. It also includes an interactive Streamlit dashboard for data exploration.

🔧 Setup Instructions
1. Clone Repository
git clone <your-repo-url>
cd CORD19_Project

2. Install Dependencies
pip install -r requirements.txt

📄 Example requirements.txt:

pandas
numpy
matplotlib
seaborn
streamlit

📂 Dataset

Download and Place metadata.csv in the project root (CORD19_Project/).

The dataset can be downloaded from CORD-19 Kaggle
.

▶️ Running the Project
1. Run Jupyter Notebook (Exploratory Analysis)
jupyter notebook

Open analysis.ipynb and run all cells.

2. Run Streamlit Dashboard
streamlit run app.py

This launches the interactive dashboard in your browser.

📊 Features

Notebook (cord19_exploration.ipynb)

Missing values analysis

Publications by year

Top journals visualization

Abstract length distribution

Title word frequency

Dashboard (app.py)

Sidebar controls (sample size, top N journals)

Interactive plots

Data preview

📑 Report

A detailed analysis and findings are documented in report.md .


✅ With this README, anyone can:

Install dependencies

Load the dataset

Run both the Jupyter notebook and Streamlit app

Read the full analysis report