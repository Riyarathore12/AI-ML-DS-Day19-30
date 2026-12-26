import pandas as pd
import numpy as np

def analyze(df, query=""):
    x=df.select_dtypes('number');return pd.DataFrame({'dtype':df.dtypes.astype(str),'missing':df.isna().sum(),'unique':df.nunique(),'mean':x.mean(),'std':x.std()})
