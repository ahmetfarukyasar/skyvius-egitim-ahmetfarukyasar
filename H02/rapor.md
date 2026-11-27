-> [PX4 Position - ArduPilot Litter Karşılaştırması](#px4-position---ardupilot-litter-karşılaştırması)

## **PX4 Autopilot** (2021)
Pixhawk donanımına odaklanan bir uçuş kontrol yazılımıdır. <br>
BSD 3-Clause License: Değişiklikler kapalı kaynak şeklinde ticari amaçla kullanılabilir <br>
Küçük ama aktif topluluk <br>
QGroundControl <br>

### Multicopter Uçuş Modları

**Position Mode (Konum Modu) IMU + Barometre + GPS** <br>
Kumanda kolları bırakılınca araç üç boyutlu eksende sabit konumda kendini dış etkenlere karşı dengede tutar. <br>

**Altitude Mode (İrtifa Modu) IMU + Barometre** <br>
Araç irtifasını sabit tutar ama yatay eksende dış etkenlerle konumu değişebilir.

**Stabilized Mode (IMU)** <br>
Aracın attitude'u korunurken irtifa ve konum kontrolü tamamen pilottadır.

### Fixed-Wing Uçuş Modları

**Position Mode** <br>
Kollar bırakılınca uçak, yönünü koruyarak sabit irtifada uçar. <br>

**Altitude Mode** <br>
Pilot roll açısını doğrudan kontrol ederken irtifa otomatik korunur. <br>

**Stabilized Mode** <br>
Pilot roll ve pitch açılarını ile hızı ve irtifayı kumanda eder.

**Otonom Modlar** <br>
- *Mission* <br>
- *Hold* <br>
- *Return* <br>
- *Takeoff / Land* <br>
- *Orbit / Follow Me* 

## Ardupilot (2009)
Geniş donanım yelpazesini destekleyen otopilot yazılım paketidir. Zengin özellik setleri ve kanıtlanmış kararlılığı ile bilinir. <br>
GPLv3 License: Ticari dağıtımında değişiklikler açık kaynak paylaşım gerekli <br>
Büyük Topluluk <br>
Mission Planner <br>

## İletişim Protokolleri ve Kütüphaneler

**İletişim Protokolleri** <br>
- *MAVLink* <br>
- *DDS* <br>

**Drone Programlama Kütüphaneleri** <br>
- *Pymavlink* <br>
- *MAVSDK* <br>
- *ROS / ROS 2* <br>
- *DroneKit* <br>

## Simülasyon Ortamları
- *Gazebo* <br>
- *AirSim* <br>
- *Matlab/Simulink* <br>
- *Jmavsim* <br>
- *Nvidia Isaac Sim* <br>

## PX4 Position - ArduPilot Litter Karşılaştırması


<table>
  <thead>
    <tr>
      <th style="text-align: center;">Uçuş Modu</th>
      <th style="text-align: center;">İşi</th>
      <th style="text-align: center;">İhtiyaç Duyduğu Bilgi</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style="text-align: center;">Position (PX4)</td>
      <td style="text-align: center;">Kumanda kolları bırakıldığında/merkezlendiğinde, araç aktif olarak fren yapar, dengelenir ve 3 boyutlu uzayda bir pozisyona kilitlenir; böylece rüzgar ve diğer kuvvetleri telafi eder.</td>
      <td style="text-align: center;">Açısal hız (Angular velocity), Attitude, EKF2 başlangıç konumuna göre yerel yükseklik ve konum</td>
    </tr>
    <tr>
      <td style="text-align: center;">Loiter (ArduPilot)</td>
      <td style="text-align: center;">Mevcut konumu, yönü ve irtifayı otomatik olarak korumaya çalışır. Pilot, bekleme modunda helikopteri daha manuel bir uçuş modundaymış gibi uçurabilir, ancak kumanda kolları bırakıldığında araç yavaşlayarak duracak ve konumunu koruyacaktır.</td>
      <td style="text-align: center;">GPS 3D kilidi, HDOP (Yatay Konum Hassasiyet Seyrelmesi) < 1.4</td>
    </tr>
    <tr>
      <td style="text-align: center;">Altitude (PX4)</td>
      <td style="text-align: center;">Kumanda kolları bırakıldığında/merkezlendiğinde araç dengelenir ve mevcut irtifayı korur. Yatay düzlemde hareket ediyorsa, rüzgar direnci nedeniyle momentumu kaybolana kadar araç hareketine devam eder. Rüzgar eserse, uçak rüzgar yönünde sürüklenir.</td>
      <td style="text-align: center;">Açısal hız (Angular velocity), Attitude, EKF2 başlangıç konumuna göre yerel yükseklik</td>
    </tr>
  </tbody>
</table>

**Kaynakça:**<br>
https://docs.px4.io/main/en/flight_modes_mc/position  
https://ardupilot.org/copter/docs/loiter-mode.html#loiter-mode

