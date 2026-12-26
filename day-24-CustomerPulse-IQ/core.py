import pandas as pd
import numpy as np

def analyze(df, query=""):
    from sklearn.model_selection import train_test_split
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.metrics import classification_report
    y=df.iloc[:,-1];x=pd.get_dummies(df.iloc[:,:-1]).fillna(0);a,b,c,d=train_test_split(x,y,test_size=.3,random_state=42,stratify=y);m=RandomForestClassifier(random_state=42).fit(a,c);return pd.DataFrame(classification_report(d,m.predict(b),output_dict=True,zero_division=0)).T
