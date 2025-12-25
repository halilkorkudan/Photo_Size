"""
Fotoğraf Yeniden Boyutlandırma Uygulaması
==========================================
Yatay fotoğraflar: 1920 x 1080
Dikey fotoğraflar: 1080 x 1920

Kullanım:
    python resize_photos.py <kaynak_klasör> [hedef_klasör]
    
Örnek:
    python resize_photos.py ./input ./output
    python resize_photos.py ./input  (çıktı: ./input_resized)
"""

import os
import sys
from pathlib import Path
from PIL import Image

# Desteklenen resim formatları
SUPPORTED_FORMATS = {'.jpg', '.jpeg', '.png', '.bmp', '.webp', '.tiff', '.tif'}

# Hedef boyutlar
HORIZONTAL_SIZE = (1920, 1080)  # Yatay fotoğraflar için
VERTICAL_SIZE = (1080, 1920)    # Dikey fotoğraflar için


def resize_image(input_path: Path, output_path: Path) -> bool:
    """
    Tek bir fotoğrafı yeniden boyutlandırır.
    
    Args:
        input_path: Kaynak fotoğraf yolu
        output_path: Hedef fotoğraf yolu
        
    Returns:
        bool: Başarılı ise True, değilse False
    """
    try:
        with Image.open(input_path) as img:
            original_width, original_height = img.size
            
            # Yatay mı dikey mi kontrol et
            if original_width >= original_height:
                # Yatay veya kare fotoğraf
                target_size = HORIZONTAL_SIZE
                orientation = "Yatay"
            else:
                # Dikey fotoğraf
                target_size = VERTICAL_SIZE
                orientation = "Dikey"
            
            # En-boy oranını koruyarak yeniden boyutlandır
            # thumbnail metodu oranı korur ve belirtilen boyuta sığdırır
            img_copy = img.copy()
            img_copy.thumbnail(target_size, Image.Resampling.LANCZOS)
            
            # Çıktı klasörünü oluştur
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            # EXIF bilgisini koru (varsa)
            exif_data = img.info.get('exif')
            
            # Kaydet
            save_kwargs = {'quality': 95}
            if exif_data:
                save_kwargs['exif'] = exif_data
            
            # PNG için quality parametresi çalışmaz
            if output_path.suffix.lower() == '.png':
                save_kwargs = {}
                if exif_data:
                    save_kwargs['exif'] = exif_data
            
            img_copy.save(output_path, **save_kwargs)
            
            new_width, new_height = img_copy.size
            print(f"  ✓ {input_path.name}")
            print(f"    {orientation}: {original_width}x{original_height} → {new_width}x{new_height}")
            
            return True
            
    except Exception as e:
        print(f"  ✗ {input_path.name} - Hata: {e}")
        return False


def process_folder(input_folder: str, output_folder: str = None) -> tuple:
    """
    Klasördeki tüm fotoğrafları işler.
    
    Args:
        input_folder: Kaynak klasör yolu
        output_folder: Hedef klasör yolu (opsiyonel)
        
    Returns:
        tuple: (başarılı sayısı, hatalı sayısı, toplam)
    """
    input_path = Path(input_folder)
    
    if not input_path.exists():
        print(f"Hata: '{input_folder}' klasörü bulunamadı!")
        return (0, 0, 0)
    
    if not input_path.is_dir():
        print(f"Hata: '{input_folder}' bir klasör değil!")
        return (0, 0, 0)
    
    # Çıktı klasörünü belirle
    if output_folder:
        output_path = Path(output_folder)
    else:
        output_path = input_path.parent / f"{input_path.name}_resized"
    
    print(f"\n{'='*60}")
    print(f"Fotoğraf Yeniden Boyutlandırma")
    print(f"{'='*60}")
    print(f"Kaynak : {input_path.absolute()}")
    print(f"Hedef  : {output_path.absolute()}")
    print(f"{'='*60}\n")
    
    # Desteklenen dosyaları bul
    image_files = [
        f for f in input_path.iterdir() 
        if f.is_file() and f.suffix.lower() in SUPPORTED_FORMATS
    ]
    
    if not image_files:
        print("Klasörde desteklenen fotoğraf bulunamadı!")
        print(f"Desteklenen formatlar: {', '.join(SUPPORTED_FORMATS)}")
        return (0, 0, 0)
    
    print(f"Bulunan fotoğraf sayısı: {len(image_files)}\n")
    
    success_count = 0
    error_count = 0
    
    for image_file in sorted(image_files):
        output_file = output_path / image_file.name
        
        if resize_image(image_file, output_file):
            success_count += 1
        else:
            error_count += 1
    
    # Özet
    print(f"\n{'='*60}")
    print(f"İşlem Tamamlandı!")
    print(f"{'='*60}")
    print(f"Başarılı : {success_count}")
    print(f"Hatalı   : {error_count}")
    print(f"Toplam   : {len(image_files)}")
    print(f"\nÇıktı klasörü: {output_path.absolute()}")
    print(f"{'='*60}\n")
    
    return (success_count, error_count, len(image_files))


def main():
    """Ana fonksiyon - komut satırı argümanlarını işler."""
    if len(sys.argv) < 2:
        print(__doc__)
        print("\nHata: Lütfen kaynak klasör yolunu belirtin!")
        print("\nÖrnek kullanım:")
        print("  python resize_photos.py ./input")
        print("  python resize_photos.py ./input ./output")
        sys.exit(1)
    
    input_folder = sys.argv[1]
    output_folder = sys.argv[2] if len(sys.argv) > 2 else None
    
    process_folder(input_folder, output_folder)


if __name__ == "__main__":
    main()
