import pandas as pd

 

df = pd.read_csv("logs.csv")

 

df["total_bytes"] = df["bytes_sent"] + df["bytes_received"]

df["login_ratio"] = df["failed_logins"] / (df["request_count"] + 1)

df["is_suspicious_port"] = df["port"].apply(lambda x: 1 if x in [4444, 5555] else 0)

 

features = df[[

    "total_bytes",

    "login_ratio",

    "is_suspicious_port",

    "request_count"

]]

 

features.to_csv("features.csv", index=False)

 

print("Features created!")