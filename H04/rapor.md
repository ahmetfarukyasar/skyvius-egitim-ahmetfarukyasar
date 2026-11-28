## Ana Görev

**Waypoint Sayısı:** 2 <br>
**İrtifa Referansı:** Home Position <br>
**İrtifa:** 10.0 m <br>

**Gözlenen Sonuç:** Araç ilk waypointe varmadan kavisli bir dönüş aldı. Bunun sebebine baktığımda NAV_ACC_RAD (Acceptance Radius) değerinin 10.0 m olması olduğunu öğrendim. Araç hedefteki waypoint merkezli 10.0 m yarıçaplı alana girdiğinde waypointe vardığını sayarak diğer adıma geçiyor. NAV_ACC_RAD değerini 1.0 m'ye düşürdüm ve tekrar denedim. Araç her waypointin neredeyse merkezine gidip oradan dönüş yaptı. En son safe recovery (return) moduna girip home positiona iniş yaptı. <br>

**Failsafe/Geofence Ayarlarının Yeri:** Configuration > Failsafes > Navigation & Environment > Geofence

## Seçmeli Görev 3

![Deneme 1](./images/secmeli3_1.png)
![Deneme 2](./images/secmeli3_2.png)

Son durumda tamamen aynı olmasa da çok yakın değerlerde tamamladılar.
* **Ortalama Hız:** 6.3 km/h -> 6.4 km/h
* **Maksimum Hız:** 18.8 km/h -> 18.9 km/h
* **Uçuş Süresi:** 00:12:46 -> 00:14:00