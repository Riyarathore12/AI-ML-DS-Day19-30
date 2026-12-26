import pandas as pd
import numpy as np

def analyze(df, query=""):
    from sklearn.feature_extraction.text import TfidfVectorizer
    s=df.iloc[:,0].fillna('').astype(str);v=TfidfVectorizer(ngram_range=(1,2));x=v.fit_transform(s);score=(x@v.transform([query]).T).toarray().ravel();return pd.DataFrame({'abstract':s,'relevance':score}).sort_values('relevance',ascending=False)
