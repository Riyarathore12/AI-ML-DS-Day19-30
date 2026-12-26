import streamlit as st
import pandas as pd
from core import analyze
st.set_page_config(page_title='CustomerPulse-IQ',layout='wide')
st.title('CustomerPulse-IQ')
st.caption('Day 24 / 30 | Customer churn prediction')
st.info('CSV last column churn label; remaining columns features; remove customer IDs. Holdout metrics, no SHAP.')
f=st.file_uploader('Upload CSV',type=['csv'])
q=st.text_input('Search query (for retrieval projects)')
if f:
 try:
  df=pd.read_csv(f);st.dataframe(df.head());out=analyze(df,q);st.dataframe(out);st.download_button('Export results',out.to_csv(index=True),'results.csv')
 except Exception as e: st.error(str(e))
