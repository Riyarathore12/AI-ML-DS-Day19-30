import pandas as pd
import numpy as np

def analyze(df, query=""):
    from sklearn.ensemble import RandomForestRegressor
    x=df.select_dtypes('number').dropna();k=int(len(x)*.8)
    if len(x)<20 or x.shape[1]<2: raise ValueError('Need 20 rows and numeric features plus target')
    m=RandomForestRegressor(random_state=42).fit(x.iloc[:k,:-1],x.iloc[:k,-1]);p=m.predict(x.iloc[k:,:-1]);return pd.DataFrame({'actual':x.iloc[k:,-1],'predicted':p,'absolute_error':abs(x.iloc[k:,-1]-p)})
