def add_features(df):
    df=df.copy()
    df['risk_change']=df.fraud_score*df.channel_shift
    return df
