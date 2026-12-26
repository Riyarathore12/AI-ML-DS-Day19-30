import pandas as pd
import numpy as np

def analyze(df, query=""):
    from sklearn.ensemble import IsolationForest
    x=df.select_dtypes('number').dropna()
    if len(x)<10: raise ValueError('Need at least 10 complete numeric rows')
    m=IsolationForest(random_state=42,contamination=0.1).fit(x)
    out=df.loc[x.index].copy();out['anomaly_score']=-m.score_samples(x);out['flagged']=m.predict(x)==-1
    return out.sort_values('anomaly_score',ascending=False)
