def detect_anomalies(df, selected_cols):
    mean = df[selected_cols].mean()
    std = df[selected_cols].std()

    df['anomaly'] = False

    for col in selected_cols:
        df['anomaly'] |= abs(df[col] - mean[col]) > 3 * std[col]

    return df[df['anomaly']]