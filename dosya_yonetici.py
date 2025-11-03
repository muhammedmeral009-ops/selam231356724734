import os
import sys

def get_file_size(file_path):
    """Bayt cinsinden bir dosyanın boyutunu döndürür."""
    return os.path.getsize(file_path)

def find_files(directory):
    """Belirtilen dizindeki tüm dosyaları ve boyutlarını döndürür."""
    file_list = []
    for root, _, files in os.walk(directory):
        for name in files:
            path = os.path.join(root, name)
            try:
                size = get_file_size(path)
                file_list.append((path, size))
            except OSError as e:
                print(f"Hata: {path} dosyasına erişilemedi - {e}")
    return file_list

def main():
    """Ana fonksiyon."""
    if len(sys.argv) > 1:
        start_path = sys.argv[1]
    else:
        start_path = input("Taranacak dizini girin (örn. C:\\Users\\KullanıcıAdı): ")

    if not os.path.isdir(start_path):
        print("Hata: Geçersiz dizin.")
        return

    all_files = find_files(start_path)
    all_files.sort(key=lambda x: x[1], reverse=True)  # Dosyaları boyuta göre sırala

    for path, size in all_files:
        print(f"\nDosya: {path} (Boyut: {size / 1024 / 1024:.2f} MB)")
        action = input("Seçenekler: [d] Sil, [l] Konum, [s] Atla, [q] Çık: ").lower()

        if action == 'd':
            confirm = input(f"Emin misiniz? '{path}' kalıcı olarak silinecek. [e]vet/[h]ayır: ").lower()
            if confirm == 'e':
                try:
                    os.remove(path)
                    print(f"'{path}' silindi.")
                except OSError as e:
                    print(f"Hata: '{path}' silinemedi - {e}")
        elif action == 'l':
            print(f"Konum: {os.path.abspath(path)}")
        elif action == 's':
            continue
        elif action == 'q':
            break

if __name__ == "__main__":
    main()
