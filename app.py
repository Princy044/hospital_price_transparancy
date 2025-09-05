import streamlit as st
import pandas as pd
from data_prep import summary_df

df = summary_df.copy()

# Fill missing final_price values
df["final_price"] = (
    df["final_price"]
    .fillna(df["max_price"])
    .fillna(df["min_price"])
    .fillna("-")
)

st.title("🏥 Hospital Price Transparency Dashboard")

st.sidebar.header("Filters")

procedure_filter = st.sidebar.multiselect(
    "Select Procedure(s):",
    options=sorted(df["procedure"].dropna().unique()),
    default=[]
)

filtered_df = df.copy()
if procedure_filter:
    filtered_df = filtered_df[filtered_df["procedure"].isin(procedure_filter)]

st.subheader("Procedure Cost Comparison by Hospital & Insurance Plan")

if not filtered_df.empty:
    pivot_df = filtered_df.pivot_table(
        index=["procedure", "insurance_plan"],
        columns="hospital",
        values="final_price",
        aggfunc="first"
    ).reset_index()

    st.dataframe(pivot_df)

st.subheader("Raw Data (after filters)")
safe_filtered_df = filtered_df.astype(str)
st.dataframe(safe_filtered_df)
