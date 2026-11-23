``` mermaid
flowchart TD
    %% Güç Yolu
    Batarya["<b>Batarya</b><br/>Enerji sağlar"] ==>|"Güç"| ESC["<b>ESC</b><br/>Bataryadan gelen doğru akımı motoru döndürecek üç fazlı alternatif akıma dönüştürür."]
    Batarya ==>|"Güç"| UK
    Batarya ==>|"Güç"| GorevPC
    ESC ==>|"Güç"| Motor["<b>Motor</b><br/>İtki üretir"]
    UK ==>|"Güç"| Alici
    UK ==>|"Güç"| Telemetri
    GorevPC ==>|"Güç"| Kamera

    %% Veri Yolu
    Alici["<b>Alıcı</b><br/>Pilot komutunu taşır"] -.->|"Veri"| UK["<b>Uçuş Kontrolcüsü</b><br/>Entegre sensörlerden gelen tüm veriler sayesinde İHA'nın anlık durumunu en doğru şekilde değerlendirir ve stabil şekilde uçmasını sağlar."]
    Telemetri["<b>Telemetri</b><br/>İHA ile Yer Kontrol İstasyonu arasında çift yönlü şifreli veya şifresiz iletişim sağlar. İHA'nın anlık hızı, yüksekliği, pil durumu gibi kritik verilerini iletir."] <-.->|"Veri"| UK
    UK -.->|"Komut"| ESC

    Kamera["<b>Kamera</b><br/>Görev bilgisayarına anlık görüntü gönderir."] -.->|"Veri"| GorevPC["<b>Görev Bilgisayarı</b><br/>İHA'nın karmaşık hesaplama ve otonom karar verme yeteneklerini sağlar. "]
    GorevPC <-.->|"Veri"| UK
```
---
**Companion Computer (Görev Bilgisayarı)**<br>
Linux işletim sistemi barındır. İHA'nın içinde yer aldığından çok hızlı şekilde araca emir verebilir.<br>

**Telemetry System (Telemetri)**<br>
İnsansız hava aracıyla yer istasyonu arasındaki iletişimi sağlar.<br>

**Flight Controller (Uçuş Kontrolcüsü)**<br>
Verilen komutu ve sensörlerden aldığı bilgileri İHA'da işleyip çıktıya çeviren ve İHA'nın aksiyon almasını sağlayan bileşendir.<br>

**Ground Control Station (Yer İstasyonu)**<br>
Telemetri cihazına bağlanılan ve İHA'yı kontrol etmemize, görev tasarlayıp atamamıza yarayan yazılımlardır.<br>

---