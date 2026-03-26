
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Patient Segmentation Dashboard", layout="wide")
st.title("Patient Segmentation For Preventive Healthcare")

uploaded_file = st.file_uploader("Upload clustered patient CSV", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

# ✅ FIX: clean column names
    df.columns = df.columns.str.strip().str.replace(" ", "_")

    st.write("Columns in dataset:", df.columns)  # debug line

    st.success("Dataset loaded successfully")

    # ✅ Check column safely
    if 'Risk_Level' in df.columns:
        filter_col = 'Risk_Level'
    else:
        filter_col = 'Cluster'

    st.sidebar.header(f"Filter by {filter_col}")

    risk = st.sidebar.multiselect(
    filter_col,
    df[filter_col].unique(),
    default=df[filter_col].unique()
)

    df_f = df[df[filter_col].isin(risk)]

    st.subheader("Patient Data")
    st.dataframe(df_f)

    st.subheader("Cluster Distribution")
    fig, ax = plt.subplots()
    fig, ax = plt.subplots()
    df[filter_col].value_counts().plot(kind='bar', ax=ax)

    st.pyplot(fig)

    st.subheader("Ejection Fraction vs Serum Creatinine")
    fig2, ax2 = plt.subplots()
    sns.scatterplot(
        data=df_f,
        x='serum_creatinine',
        y='ejection_fraction',
        hue=filter_col,
        ax=ax2
    )
    st.pyplot(fig2)

else:
    st.warning("Upload final_clustered_patients.csv")
