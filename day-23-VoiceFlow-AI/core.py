import pandas as pd
import numpy as np

def analyze(df, query=""):
    from sklearn.feature_extraction.text import TfidfVectorizer
    s=df.iloc[:,0].fillna('').astype(str);v=TfidfVectorizer(stop_words='english');x=v.fit_transform(s);terms=v.get_feature_names_out();return pd.DataFrame({'term':terms,'weight':np.asarray(x.sum(axis=0)).ravel()}).sort_values('weight',ascending=False).head(30)
