import streamlit as st
import pandas as pd
from core import analyze
st.set_page_config(page_title='VisionGuard-AI',layout='wide')
st.title('VisionGuard-AI')
st.caption('Day 22 / 30 | Visual defect screening')
st.info('CSV of image features such as brightness, edge density and texture. Feature-based screening, not a CNN or image upload.')
f=st.file_uploader('Upload CSV',type=['csv'])
q=st.text_input('Search query (for retrieval projects)')
if f:
 try:
  df=pd.read_csv(f);st.dataframe(df.head());out=analyze(df,q);st.dataframe(out);st.download_button('Export results',out.to_csv(index=True),'results.csv')
 except Exception as e: st.error(str(e))
