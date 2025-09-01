import json

with open("query.json", "r", encoding="utf-8") as f:
    data = json.load(f)

battles = []

for i, item in enumerate(data):
    # Extract name from article URL
    name = item.get("article")
    if name:
        name = name.split("/wiki/")[-1].replace("_", " ")
    
    start = item.get("start")
    article = item.get("article")
    coord_raw = item.get("coord")

    print(f"Item {i}: name={name}, coord={coord_raw}, start={start}, article={article}")

    lat, lng = None, None
    if coord_raw:
        if coord_raw.startswith("Point(") and coord_raw.endswith(")"):
            parts = coord_raw.replace("Point(", "").replace(")", "").split()
            if len(parts) == 2:
                lng, lat = float(parts[0]), float(parts[1])

    if name and lat is not None and lng is not None:
        battles.append({
            "name": name,
            "start": start,
            "lat": lat,
            "lng": lng,
            "article": article
        })

with open("battles.js", "w", encoding="utf-8") as f:
    f.write("const battles = ")
    json.dump(battles, f, indent=2, ensure_ascii=False)
    f.write(";")

print(f"✅ Exported {len(battles)} battles into battles.js")
