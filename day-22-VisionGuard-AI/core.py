import pandas as pd
import numpy as np

def analyze(df, query=""):
    from sklearn.ensemble import IsolationForest
    x=df.select_dtypes('number').dropna()
    if len(x)<10: raise ValueError('Need 10 image feature rows')
    m=IsolationForest(random_state=42).fit(x);return x.assign(defect_candidate=m.predict(x)==-1,score=-m.score_samples(x))
