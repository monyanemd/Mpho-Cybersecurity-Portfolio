import pandas as pd
from sklearn.ensemble import IsolationForest

df = pd.read_csv("/home/kali/ssh_logins.csv")
df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True, format="mixed")
df["hour"] = df["timestamp"].dt.hour

# Feature engineering: hour of day, source IP (encoded), result (encoded)
df["ip_code"] = df["source_ip"].astype("category").cat.codes
df["result_code"] = df["result"].map({"success": 0, "failed": 1, "invalid_user": 1})

features = df[["hour", "ip_code", "result_code"]]

model = IsolationForest(n_estimators=100, contamination=0.15, random_state=42)
df["anomaly_score"] = model.fit_predict(features)
# anomaly_score: -1 = flagged as anomaly, 1 = normal

df["flag"] = df["anomaly_score"].map({1: "normal", -1: "ANOMALY"})

out_cols = ["timestamp", "user", "source_ip", "result", "flag"]
df[out_cols].to_csv("/home/kali/ssh_logins_scored.csv", index=False)

print(df[out_cols].to_string(index=False))
print(f"\nTotal events: {len(df)}, flagged anomalies: {(df['flag']=='ANOMALY').sum()}")
