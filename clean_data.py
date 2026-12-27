from pathlib import Path
import pandas as pd

cols = ["NATURE", "ACTI_NOM", "ARRONDISSEMENT", "DDS_DATE_CREATION", "LOC_LAT", "LOC_LONG", "DERNIER_STATUT"]
data_file = Path("data") / "requetes311.csv"
df = pd.read_csv(data_file, usecols=cols)

df = df[df["NATURE"] == "Requete"].copy()
df["datetimes"] = pd.to_datetime(df["DDS_DATE_CREATION"], errors="coerce")
df = df.drop(columns=["NATURE", "DDS_DATE_CREATION"])
df = df.dropna(subset=["datetimes", "ARRONDISSEMENT", "LOC_LAT", "LOC_LONG", "ACTI_NOM"])

df["year"] = df["datetimes"].dt.year

df = df[df["year"] >= 2024].copy()
df = df.reset_index(drop=True)

df["month"] = df["datetimes"].dt.month
df["day"] = df["datetimes"].dt.day
df["hour"] = df["datetimes"].dt.hour

req_per_month = df.groupby(["year", "month"], as_index=False).size()

req_per_hour = df.groupby("hour", as_index=False).size()

pothole_rank = df[df["ACTI_NOM"] == "Nid-de-poule"].groupby("ARRONDISSEMENT", as_index=False).size()

# print(req_per_month.sort_values("size", ascending=False))
# print(f'The busiest hours are:\n {req_per_hour.sort_values("size", ascending=False)}')
# print(pothole_rank.sort_values("size", ascending=False).reset_index(drop=True))

# print(set(df["DERNIER_STATUT"]))
# print(set(df["ACTI_NOM"]))

df.to_parquet("data/cleaned.parquet", index=False)