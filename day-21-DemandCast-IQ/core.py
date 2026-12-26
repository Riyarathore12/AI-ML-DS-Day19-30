import pandas as pd
import numpy as np

def analyze(df, query=""):
    from sklearn.ensemble import RandomForestRegressor
    y=pd.to_numeric(df.iloc[:,0],errors='coerce').dropna().to_numpy()
    if len(y)<30: raise ValueError('Need 30 chronological observations')
    x=np.array([y[i-7:i] for i in range(7,len(y))]);t=y[7:];k=int(len(t)*.8)
    m=RandomForestRegressor(n_estimators=100,random_state=42).fit(x[:k],t[:k]);p=m.predict(x[k:]);return pd.DataFrame({'actual':t[k:],'forecast':p,'absolute_error':abs(t[k:]-p)})
