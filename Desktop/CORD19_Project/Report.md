📄 Report Outline (CORD-19 Data Exploration Assignment)

Title:
📘 Analysis and Visualization of the CORD-19 Research Dataset

1. Introduction

The COVID-19 Open Research Dataset (CORD-19) is a large collection of scholarly articles about COVID-19 and related topics.

Objective: Perform exploratory data analysis (EDA) to identify trends in publications, journals, and research focus.

Tools: Python (Pandas, Matplotlib, Seaborn) for data analysis; Streamlit for interactive exploration.

2. Data Overview

Source: metadata.csv from CORD-19.

Size: ~1500MB, >1M records (depending on version).

Key fields:

title – paper title

abstract – research abstract

publish_time – publication date

journal – journal name

source – dataset source

Data issues handled:

Missing values in titles, abstracts, and journals.

Parsing errors (fixed with on_bad_lines="skip" and quoting=3).

Standardized dates (publish_time_parsed).

Derived fields: year, abstract_word_count.

3. Data Cleaning & Processing

Converted publish_time → proper datetime.

Extracted year for trend analysis.

Filled missing abstracts with "" to allow word count.

Added abstract_word_count column.

Removed broken/malformed rows.

4. Exploratory Analysis
4.1 Publications Over Time

Sharp spike in 2020 with the COVID-19 outbreak.

Publications dropped gradually in later years but remain higher than pre-2020 levels.

Figure 1: Publications by Year (bar chart)

4.2 Top Journals

Leading journals include: Journal of Medical Virology, PLoS ONE, Nature, BMJ, Lancet.

Figure 2: Top 20 Journals (bar chart)

4.3 Word Analysis (Titles)

Frequent words: health, pandemic, infection, clinical, patients, risk, model, vaccine.

Indicates focus on clinical and epidemiological research.

Figure 3: Top 20 Words in Titles

4.4 Abstract Word Counts

Abstract lengths vary widely:

Some papers missing abstracts.

Median ~150–200 words.

Outliers with extremely long abstracts.

5. Interactive Dashboard (Streamlit App)

To improve usability, a Streamlit app was built with:

Filters: by year, journal, and keyword (title + abstract).

Charts: publications by year, top journals, most frequent title words.

Data sample: preview of filtered rows.

Download option: export filtered subset as CSV.

Figure 4: Screenshot of the CORD-19 Data Explorer (publications by year).
Figure 5: Screenshot of top journals chart.

6. Insights

CORD-19 dataset confirms a huge surge in publications in 2020.

Research heavily concentrated in medical and epidemiological journals.

Key research themes: pandemic response, clinical management, public health, vaccines.

Abstract length distribution suggests variability in documentation quality.

7. Conclusion

The dataset provides a comprehensive view of global COVID-19 research.

Cleaning + exploration highlight trends and challenges.

The Streamlit app makes the dataset accessible and searchable for further study.

8. References

CORD-19 Dataset: Allen Institute for AI

Python libraries: Pandas, Matplotlib, Seaborn, Streamlit

✅ Deliverables for Submission

Jupyter Notebook (cord19_analysis.ipynb) – with all cleaning & EDA steps.

Streamlit App (app.py) – interactive dashboard.
