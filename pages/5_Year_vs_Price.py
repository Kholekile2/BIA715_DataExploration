import os
import streamlit as st
from google.cloud import bigquery
import pandas as pd
import plotly.express as px

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = r"c:\Work\Streamlit_Project1\bia712-470518-356a57810dfd.json"
TABLE = "`bia712-470518.CarPricePredictionDataset.CarPricePredictionDatasetTable`"

st.title("📈 Year vs Price — Do newer cars cost more?")

query = f"""
SELECT 
  Year, 
  ROUND(AVG(Price), 2) AS avg_price
FROM {TABLE}
GROUP BY Year
ORDER BY Year DESC
"""

@st.cache_data(ttl=600)
def run_query(sql):
    client = bigquery.Client()
    return client.query(sql).to_dataframe()

df = run_query(query)

if not df.empty:
    fig = px.line(df, x="Year", y="avg_price", markers=True,
                  title="Average Price by Year")
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(df)
