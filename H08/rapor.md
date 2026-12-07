## ROS2 Topic Kontrolü

**Topic Adı:** vehicle_local_position_v1  
**Mesaj Türü:** px4_msgs/msg/VehicleLocalPosition  
**Seçilen Alan:** ax  
**Birimi:** metres/sec^2  

### 5 Örnek Değer:

- 0.005061474163085222

- 0.0024518556892871857

- 0.004095487296581268

- 0.003826596774160862

- 0.004726146347820759

## Telemetry Ekran Görüntüsü

![telemetry](telemetry.png)

[Kaynak Kodu](telemetry.py)

```
Github'daki startup bash scriptini hem zsh hem de distrobox'dan dolayı çalıştıramadım. Manuel çalıştırırken tek drone ile simülasyonu başlattığım için python kodu ros2'den gelen verileri okumadı. Sebebi tek araç olmasıymış. /px4_1/.. kısmımlarını silip /vehicle_status_v1'deki v1'i de v5'e çevirince sorunsuz çalıştı.