import os
import streamlit as st
from google.cloud import bigquery
import pandas as pd
import plotly.express as px

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = r"c:\Work\Streamlit_Project1\bia712-470518-356a57810dfd.json"
TABLE = "`bia712-470518.CarPricePredictionDataset.CarPricePredictionDatasetTable`"

st.title("🧩 Model Analysis — Which models are more expensive?")

query = f"""
SELECT 
  Model, 
  ROUND(AVG(Price), 2) AS avg_price
FROM {TABLE}
GROUP BY Model
ORDER BY avg_price DESC
LIMIT 15
"""

@st.cache_data(ttl=600)
def run_query(sql):
    client = bigquery.Client()
    return client.query(sql).to_dataframe()

df = run_query(query)

if not df.empty:
    fig = px.bar(df, x="Model", y="avg_price", title="Top 5 Most Expensive Models")
    fig.update_layout(xaxis_tickangle=-45)
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(df)
