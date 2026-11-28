import json

KOMUT = {16: "WAYPOINT", 20: "RETURN", 21: "LAND", 22: "TAKEOFF"}   # MAV_CMD numaraları

with open("gorev.plan", encoding="utf-8") as f:
    plan = json.load(f)                       # .plan dosyası düz bir JSON

for oge in plan["mission"]["items"]:
    if oge["type"] == "SimpleItem":
        enlem, boylam, irtifa = oge["params"][4:7]
        print(f'{KOMUT.get(oge["command"], oge["command"]):9} {enlem} {boylam} {irtifa} m')
    else:
        print("Desen:", oge.get("complexItemType"))   # survey gibi hazır desenler

print("Geofence poligonu:", len(plan["geoFence"]["polygons"]))