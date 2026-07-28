import requests
import pandas as pd
import time

prefectures = ["大分県"]

url = "https://overpass.kumi.systems/api/interpreter"

headers = {
    "User-Agent": "sauna-analysis-student/1.0 (learning project)"
}

results = []

for pref in prefectures:
    print(f"{pref} を取得中...")

    query = f"""
    [out:json][timeout:180];
    area["name"="{pref}"]->.searchArea;
    (
      node["amenity"="public_bath"](area.searchArea);
      way["amenity"="public_bath"](area.searchArea);
      relation["amenity"="public_bath"](area.searchArea);

      node["leisure"="sauna"](area.searchArea);
      way["leisure"="sauna"](area.searchArea);
      relation["leisure"="sauna"](area.searchArea);
    );
    out center tags;
    """

    response = requests.post(
        url,
        data={"data": query},
        headers=headers,
        timeout=240
    )

    if response.status_code != 200:
        print(f"{pref} HTTPエラー: {response.status_code}")
        print(response.text[:500])
        results.append({
            "都道府県": pref,
            "温浴施設数": None,
            "取得状況": "HTTPエラー"
        })
        continue

    data = response.json()
    count = len(data.get("elements", []))

    results.append({
        "都道府県": pref,
        "温浴施設数": count,
        "取得状況": "成功"
    })

    print(f"{pref}: {count}件")
    time.sleep(10)

df = pd.DataFrame(results)
df.to_csv("onsen_facilities_by_prefecture.csv", index=False, encoding="utf-8-sig")

print("保存完了: onsen_facilities_by_prefecture.csv")
print(df)