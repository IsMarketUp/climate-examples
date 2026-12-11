# Python 3, no extra package: python3 examples/history.py
import json
from urllib.request import urlopen

with urlopen("https://ismarketup.com/api/climate/history") as res:
    data = json.load(res)

for day in data["days"][-7:]:
    print(day["date"], day["value"], day["label_en"])

print(data["attribution"])
