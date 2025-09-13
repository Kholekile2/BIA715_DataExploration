import os
import streamlit as st
from google.cloud import bigquery
import pandas as pd
import plotly.express as px

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = r"c:\Work\Streamlit_Project1\bia712-470518-356a57810dfd.json"
TABLE = "`bia712-470518.CarPricePredictionDataset.CarPricePredictionDatasetTable`"

st.title("🏷️ Brand Analysis — Which makes are more expensive?")

query = f"""
SELECT 
  Make, 
  ROUND(AVG(Price), 2) AS avg_price
FROM {TABLE}
GROUP BY Make
ORDER BY avg_price DESC
"""

@st.cache_data(ttl=600)
def run_query(sql):
    client = bigquery.Client()
    return client.query(sql).to_dataframe()

df = run_query(query)

if not df.empty:
    fig = px.bar(df.head(20), x="Make", y="avg_price", title="List of Models by Average Price")
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(df)
