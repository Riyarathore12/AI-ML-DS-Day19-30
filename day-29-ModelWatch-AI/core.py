import pandas as pd
import numpy as np

def analyze(df, query=""):
    from scipy.stats import ks_2samp
    x=df.select_dtypes('number');k=len(x)//2
    if k<5: raise ValueError('Need 10 rows')
    rows=[]
    for c in x:
     a=x[c].iloc[:k].dropna();b=x[c].iloc[k:].dropna()
     if len(a) and len(b):
      r=ks_2samp(a,b);rows.append({'feature':c,'ks_statistic':r.statistic,'p_value':r.pvalue,'possible_drift':r.pvalue<.05})
    return pd.DataFrame(rows)
