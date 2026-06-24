import pandas as pd

def clean_data(df):
    
    # Remove duplicates
    df = df.drop_duplicates()
    
    # Clean column names
    df.columns = df.columns.str.strip()
    
    # Clean string values
    for col in df.select_dtypes(include=['object']).columns:
        df[col] = df[col].astype(str).str.strip()
    
    # Fill missing values
    for col in df.select_dtypes(include=['int64', 'float64']).columns:
        df[col] = df[col].fillna(df[col].mean())
    
    for col in df.select_dtypes(include=['object']).columns:
        df[col] = df[col].fillna('Unknown')

    # ❌ NO datetime conversion here (important)

    return df