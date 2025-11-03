# Dosya Yönetici Betiği

Bu Python betiği, bilgisayarınızdaki dosyaları yönetmenize yardımcı olmak için tasarlanmıştır. Belirttiğiniz bir dizindeki tüm dosyaları tarar, bunları boyutlarına göre büyükten küçüğe doğru sıralar ve her dosya için size çeşitli seçenekler sunar.

## Özellikler

- **Dosya Tarama:** Belirtilen bir dizini ve tüm alt dizinlerini tarayarak dosyaları bulur.
- **Boyuta Göre Sıralama:** Dosyaları boyutlarına göre büyükten küçüğe doğru sıralar.
- **Etkileşimli Yönetim:** Her dosya için aşağıdaki seçenekleri sunar:
    - **Sil (d):** Dosyayı kalıcı olarak siler (onay istenir).
    - **Konum (l):** Dosyanın tam yolunu gösterir.
    - **Atla (s):** Mevcut dosyayı atlayıp bir sonrakine geçer.
    - **Çık (q):** Betiği sonlandırır.

## Gereksinimler

Bu betik, Python'un standart kütüphanesi olan `tkinter`'ı kullanır. Çoğu Python kurulumunda `tkinter` varsayılan olarak gelir. Eğer `tkinter`'ın eksik olduğuna dair bir hata alırsanız (örneğin, `No module named '_tkinter'`), manuel olarak kurmanız gerekebilir.

- **Debian/Ubuntu tabanlı Linux dağıtımları için:**
  ```bash
  sudo apt-get update
  sudo apt-get install python3-tk
  ```

## Nasıl Kullanılır

Betiği çalıştırmak için Python 3'ün yüklü olması gerekir.

### 1. Etkileşimli Mod

Betiği doğrudan çalıştırarak başlayabilirsiniz. Betik, sizden taranacak dizini girmenizi isteyecektir:

```bash
python dosya_yonetici.py
```

### 2. Komut Satırı Argümanı ile

Alternatif olarak, taranacak dizini komut satırı argümanı olarak da belirtebilirsiniz. Bu, özellikle otomasyon veya test için kullanışlıdır:

```bash
python dosya_yonetici.py /path/to/your/directory
```

Örnek (Windows):
```bash
python dosya_yonetici.py C:\\Users\\KullanıcıAdı\\Belgeler
```

Örnek (Linux/macOS):
```bash
python dosya_yonetici.py /home/kullanici/belgeler
```

## Hata Yönetimi

- **Geçersiz Dizin:** Eğer betiğe geçersiz veya var olmayan bir dizin yolu verirseniz, bir hata mesajı gösterir ve sonlanır.
- **Erişim Hataları:** Dosyaları tararken veya silerken izin sorunları gibi bir `OSError` oluşursa, betik hatayı bildirir ve çalışmaya devam eder.
