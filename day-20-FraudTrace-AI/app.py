import streamlit as st
import pandas as pd
from core import analyze
st.set_page_config(page_title='FraudTrace-AI',layout='wide')
st.title('FraudTrace-AI')
st.caption('Day 20 / 30 | Transaction anomaly detection')
st.info('CSV with numeric transaction features; remove IDs. Flags are anomalies, not confirmed fraud.')
f=st.file_uploader('Upload CSV',type=['csv'])
q=st.text_input('Search query (for retrieval projects)')
if f:
 try:
  df=pd.read_csv(f);st.dataframe(df.head());out=analyze(df,q);st.dataframe(out);st.download_button('Export results',out.to_csv(index=True),'results.csv')
 except Exception as e: st.error(str(e))
