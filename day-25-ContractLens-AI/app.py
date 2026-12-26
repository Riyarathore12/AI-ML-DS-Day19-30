import streamlit as st
import pandas as pd
from core import analyze
st.set_page_config(page_title='ContractLens-AI',layout='wide')
st.title('ContractLens-AI')
st.caption('Day 25 / 30 | Contract clause retrieval')
st.info('CSV first column contract clauses; enter a query. Lexical retrieval, not legal advice or LLM.')
f=st.file_uploader('Upload CSV',type=['csv'])
q=st.text_input('Search query (for retrieval projects)')
if f:
 try:
  df=pd.read_csv(f);st.dataframe(df.head());out=analyze(df,q);st.dataframe(out);st.download_button('Export results',out.to_csv(index=True),'results.csv')
 except Exception as e: st.error(str(e))
