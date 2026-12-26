import pandas as pd
import numpy as np

def analyze(df, query=""):
    from sklearn.feature_extraction.text import TfidfVectorizer
    s=df.iloc[:,0].fillna('').astype(str);v=TfidfVectorizer();x=v.fit_transform(s);score=(x@v.transform([query]).T).toarray().ravel();return pd.DataFrame({'clause':s,'relevance':score}).sort_values('relevance',ascending=False)
