## H07: Havada Sekiz

### Çizilecek Olan Sekizin Parametreleri
**Radius (Yarıçap):** 40 m  
**Altitude (Yükseklik):** 20 m  
**Speed (Hız):** 4 m/s

### Yörüngeyi Belirleyen Satır
```
lon = base_lon + (side * radius * (1 - math.cos(angle_rad))) * METRE_TO_DEG / math.cos(math.radians(base_lat))
```

Başlangıç noktasından teğet geçerek başlayan sekiz çizen yolun üzerindeki bir noktanın longtitude değerini hesaplar.  


[Video: Sekiz Çizen Dönerkanatın Bir Turu (Google Drive)](https://drive.google.com/file/d/1YPeqdv0_nNLLkeoC3rkOPt9wPFj53oa8/view?usp=sharing)