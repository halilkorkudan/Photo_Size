# Fotoğraf Yeniden Boyutlandırma

Fotoğrafları otomatik olarak yeniden boyutlandıran basit bir Python aracı.

## Özellikler

- Yatay fotoğraflar → 1920 x 1080
- Dikey fotoğraflar → 1080 x 1920
- En-boy oranı korunur
- EXIF bilgileri korunur

## Kurulum

```bash
pip install Pillow
```

## Kullanım

```bash
# Temel kullanım (çıktı: input_resized klasörü)
python resize_photos.py ./input

# Özel çıktı klasörü
python resize_photos.py ./input ./output
```

## Desteklenen Formatlar

JPG, JPEG, PNG, BMP, WEBP, TIFF
