from pathlib import Path
import pandas as pd
import requests

URL = "https://disease.sh/v3/covid-19/countries"

response = requests.get(URL)
response.raise_for_status()

data = response.json()

df = pd.DataFrame(data)

df = df[[
    "country",
    "cases",
    "todayCases",
    "deaths",
    "todayDeaths",
    "recovered",
    "active",
    "critical",
    "casesPerOneMillion",
    "deathsPerOneMillion",
    "population",
    "continent",
]]

file_path = Path.cwd() / "DATA" / "raw.csv"
df.to_csv(file_path, index=False)

print(df.head())
