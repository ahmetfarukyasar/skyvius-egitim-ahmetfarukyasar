## Kullanılan Sürümler  

|**MAVSDK**|**PX4**|**Python**|
|:---:|:---:|:---:|
|3.17.4 |v1.18.0-beta1-1794-g91e37e39cb|3.10.22|

**Hedef İrtifa:** 50.00 m  
**Ulaşılan İrtifa:** 49.50 m  
**Kalan Batarya:** %55.0

## Gözlemler

[Python](arm_takeoff_land.py) dosyasını ilk çalıştırdığımda MavSDK sürümüm 4 üzeri olduğu için  
>from mavsdk import System

satırı hata verdi. MavSDK 4 ve üzeri sürümlerinde yeni yapıyla gRPC ara katmanı kaldırılmış. Eski gRPC tabanlı yapı da `mavsdk_grpc` adıyla ayrı bir pakete taşınmış.  
İki farklı çözüm yolu vardı:  
1. Eski yapıdaki son sürümü indirmek (`pip install "mavsdk<4"`)  
2. Error veren satırı `from mavsdk_grpc import System` olarak değiştirmek  

Ben ilk çözümü uyguladım ileriki adımlarda sorun yaşamamak için.