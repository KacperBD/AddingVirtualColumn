import pandas as pd
import re

def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
    for col in list(df.columns) + [new_column]:
        if not re.match(r'^[a-zA-Z_]+$', str(col)):
            return pd.DataFrame([])
        
    try:
        if not re.match(r'^[a-zA-Z0-9_\s+\-*/.()]*$', role):
            return pd.DataFrame([])

        nowy_df = df.copy()
        nowy_df[new_column] = nowy_df.eval(role) 
        return nowy_df
        
    except:
        return pd.DataFrame([])
        


