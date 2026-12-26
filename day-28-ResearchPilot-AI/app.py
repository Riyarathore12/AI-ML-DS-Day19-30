import streamlit as st
import pandas as pd
from core import analyze
st.set_page_config(page_title='ResearchPilot-AI',layout='wide')
st.title('ResearchPilot-AI')
st.caption('Day 28 / 30 | Research abstract retrieval')
st.info('CSV first column abstracts; enter search query. Lexical retrieval, not semantic embeddings.')
f=st.file_uploader('Upload CSV',type=['csv'])
q=st.text_input('Search query (for retrieval projects)')
if f:
 try:
  df=pd.read_csv(f);st.dataframe(df.head());out=analyze(df,q);st.dataframe(out);st.download_button('Export results',out.to_csv(index=True),'results.csv')
 except Exception as e: st.error(str(e))
