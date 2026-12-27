from pathlib import Path
import pandas as pd

cols = ["NATURE", "ACTI_NOM", "ARRONDISSEMENT", "DDS_DATE_CREATION", "LOC_LAT", "LOC_LONG", "DERNIER_STATUT"]
data_file = Path("data") / "requetes311.csv"
df = pd.read_csv(data_file, usecols=cols)

print(df.shape)
print()
print(df["NATURE"].value_counts())
print()
print(df["ARRONDISSEMENT"].value_counts().head(5))
print()
print(df["ACTI_NOM"].value_counts().head(5))
print()
print(f'Count of requests with location: {df["LOC_LAT"].notna().sum()}')
print()
print(f'Earliest date: {df["DDS_DATE_CREATION"].min()}, Latest date: {df["DDS_DATE_CREATION"].max()}')

