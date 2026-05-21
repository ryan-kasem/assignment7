import pandas as pd
import os

df = pd.read_csv("data/raw/events.csv")
df = df.dropna()

valid_events = {"click", "scroll", "login", "view", "purchase"}
df = df[df["event_type"].isin(valid_events)]
df = df[df["duration_seconds"] > 0]

def parse_ts(ts):
    return pd.to_datetime(ts, dayfirst=False).strftime("%Y-%m-%dT%H:%M:%S")

df["timestamp"] = df["timestamp"].apply(parse_ts)
df["duration_seconds"] = df["duration_seconds"].astype(int)

os.makedirs("data/clean", exist_ok=True)
df.to_csv("data/clean/events.csv", index=False)
print("Clean done:", len(df), "rows")
