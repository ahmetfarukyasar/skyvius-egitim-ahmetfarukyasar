# H03 · Kurulum günlüğü

- Yöntem: Distrobox
- Ubuntu sürümü: 22.04
- PX4 sürümü: v1.18.0-beta1-1794-g91e37e39cb

## Hatalar ve çözümler

| Hata mesajı | Neden oldu | Nasıl çözdüm |
|---|---|---|
| `cd: no such file or directory: /PX4-Autopilot` | PX4'ü Ubuntu'ya özel açtığım home dizini yerine yanlışlıkla kişisel Fedora home dizinine kurdum. | Fedora terminalinden `mv /home/ahmet/PX4-Autopilot /home/ahmet/distrobox-homes/ubuntu/` yazarak Ubuntu'ya taşıdım. |

## Başlatma Komutu ve Ekran görüntüsü
`make px4_sitl gz_x500`

![Ekran Görüntüsü](./ortam.png)
