import pandas as pd
def preprocess_data(df):
    columns = df.columns.tolist()

    # detect time column
    time_col = None
    for col in columns:
        if "time" in col.lower():
            time_col = col
            break

    if time_col:
        df[time_col] = pd.to_datetime(df[time_col], errors='coerce')
        df = df.sort_values(by=time_col)

    numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns.tolist()

    return df, time_col, numeric_cols