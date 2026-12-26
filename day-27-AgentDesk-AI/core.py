import pandas as pd
import numpy as np

def analyze(df, query=""):
    s=df.iloc[:,0].fillna('').astype(str);rules={'research':['find','search','research'],'analysis':['analyze','data','calculate'],'writing':['write','draft','email']};return pd.DataFrame({'task':s,'route':[max(rules,key=lambda k:sum(w in t.lower() for w in rules[k])) if any(w in t.lower() for ws in rules.values() for w in ws) else 'review' for t in s]})
