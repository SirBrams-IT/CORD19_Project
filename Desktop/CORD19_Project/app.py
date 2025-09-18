# app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import re

st.set_page_config(page_title="CORD-19 Data Explorer", layout="wide")

@st.cache_data
def load_data(path, nrows=None):
    try:
        df = pd.read_csv(path, low_memory=False, on_bad_lines="skip", quoting=3, nrows=nrows)
    except Exception:
        # fallback chunked load
        chunks = pd.read_csv(path, low_memory=False, on_bad_lines="skip", quoting=3, chunksize=100000)
        df = pd.concat(chunks, ignore_index=True)
    df.columns = [c.strip() for c in df.columns]

    # parse dates
    df['publish_time_parsed'] = pd.to_datetime(df.get('publish_time'), errors='coerce')
    df['year'] = df['publish_time_parsed'].dt.year
    df['abstract'] = df.get('abstract', "").fillna("").astype(str)
    df['abstract_word_count'] = df['abstract'].str.split().apply(len)

    if 'journal' not in df.columns:
        df['journal'] = pd.NA
    if 'source' not in df.columns and 'source_x' in df.columns:
        df['source'] = df['source_x']

    return df


st.sidebar.title("Controls")
csv_path = st.sidebar.text_input("CSV path", "metadata.csv")
use_sample = st.sidebar.checkbox("Use sample (nrows=200k)", value=True)
nrows = 200000 if use_sample else None

if st.sidebar.button("Load data"):
    with st.spinner("Loading..."):
        df = load_data(csv_path, nrows=nrows)
    st.success(f"Loaded {len(df):,} rows")

    # --- Filters ---
    st.sidebar.subheader("Filters")
    # Year filter
    years = sorted(df['year'].dropna().unique())
    year_sel = st.sidebar.multiselect("Filter by Year", years, default=years)

    # Journal filter
    journals = df['journal'].dropna().value_counts().index.tolist()
    journal_sel = st.sidebar.multiselect("Filter by Journal", journals[:50])  # show top 50 in dropdown

    # Keyword search
    keyword = st.sidebar.text_input("Search in Title/Abstract")

    # Apply filters
    filtered = df[df['year'].isin(year_sel)]
    if journal_sel:
        filtered = filtered[filtered['journal'].isin(journal_sel)]
    if keyword:
        keyword = keyword.lower()
        filtered = filtered[
            filtered['title'].astype(str).str.lower().str.contains(keyword) |
            filtered['abstract'].astype(str).str.lower().str.contains(keyword)
        ]

    st.write("### Data summary (Filtered)")
    c1, c2, c3 = st.columns(3)
    c1.metric("Rows", f"{filtered.shape[0]:,}")
    c2.metric("Cols", f"{filtered.shape[1]}")
    c3.metric("Years present", f"{filtered['year'].dropna().nunique()}")

    # --- Charts ---
    # Publications by year
    st.subheader("Publications by year")
    year_counts = filtered['year'].dropna().value_counts().sort_index()
    fig, ax = plt.subplots(figsize=(10,3))
    sns.barplot(x=year_counts.index.astype(int), y=year_counts.values, ax=ax)
    ax.set_ylabel("Count"); ax.set_xlabel("Year")
    st.pyplot(fig)

    # Top journals
    st.subheader("Top journals")
    top_n = st.sidebar.slider("Top N journals", 5, 50, 20)
    top_j = filtered['journal'].dropna().value_counts().nlargest(top_n)
    fig2, ax2 = plt.subplots(figsize=(8, min(0.35*len(top_j)+1, 10)))
    sns.barplot(x=top_j.values, y=top_j.index, ax=ax2)
    st.pyplot(fig2)

    # Title words
    st.subheader("Top words in titles")
    titles = " ".join(filtered['title'].dropna().astype(str).str.lower().tolist())
    words = re.findall(r'\b[a-z]{3,}\b', titles)
    stop = {'the','and','for','with','from','this','that','are','was','have',
            'using','use','can','via','in','on','of','to','a','an',
            'covid','covid19','sars','coronavirus','19'}
    words = [w for w in words if w not in stop]
    topw = Counter(words).most_common(20)
    if topw:
        tw_df = pd.DataFrame(topw, columns=['word','count'])
        fig3, ax3 = plt.subplots(figsize=(8,4))
        sns.barplot(x='count', y='word', data=tw_df, ax=ax3)
        st.pyplot(fig3)

    # --- Data Sample & Download ---
    st.subheader("Filtered Data Sample")
    st.dataframe(filtered[['publish_time_parsed','year','title','journal','source','abstract_word_count']].head(50))

    st.download_button(
        "Download filtered data",
        filtered.to_csv(index=False).encode("utf-8"),
        "cord19_filtered.csv",
        "text/csv"
    )

else:
    st.title("CORD-19 Data Explorer")
    st.write("Open the sidebar and click **Load data**. Ensure metadata.csv is in this folder or provide path.")
