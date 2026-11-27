# pip install pymavlink
import math
from pymavlink import mavutil

baglanti = mavutil.mavlink_connection("udpin:0.0.0.0:14540")
baglanti.wait_heartbeat()
print("Bağlandı, sistem:", baglanti.target_system)

while True:
    msg = baglanti.recv_match(type=["ATTITUDE", "GLOBAL_POSITION_INT", "SYS_STATUS"], blocking=True)
    if msg.get_type() == "ATTITUDE":
        print(f"Yatış: {math.degrees(msg.roll):.1f}°")
    elif msg.get_type() == "GLOBAL_POSITION_INT":
        print(f"İrtifa: {msg.relative_alt / 1000:.1f} m")
    elif msg.get_type() == "SYS_STATUS":
        print(f"Batarya: {msg.voltage_battery / 1000:.2f} V")