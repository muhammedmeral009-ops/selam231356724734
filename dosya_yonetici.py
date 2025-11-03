import os
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext

def get_sorted_files(directory):
    """Belirtilen dizindeki tüm dosyaları bulur ve boyuta göre sıralanmış olarak döndürür."""
    file_list = []
    for root, _, files in os.walk(directory):
        for name in files:
            path = os.path.join(root, name)
            try:
                size = os.path.getsize(path)
                file_list.append((path, size))
            except OSError as e:
                print(f"Hata: {path} dosyasına erişilemedi - {e}")

    file_list.sort(key=lambda x: x[1], reverse=True)
    return file_list

class FileManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Dosya Yönetici")
        self.root.geometry("800x600")

        # Çerçeveler
        top_frame = tk.Frame(root, padding=10)
        top_frame.pack(fill=tk.X)

        middle_frame = tk.Frame(root, padding=10)
        middle_frame.pack(fill=tk.BOTH, expand=True)

        bottom_frame = tk.Frame(root, padding=10)
        bottom_frame.pack(fill=tk.X)

        # Üst Çerçeve Widget'ları
        self.dir_label = tk.Label(top_frame, text="Henüz dizin seçilmedi.", wraplength=780, justify="left")
        self.dir_label.pack(side=tk.LEFT, fill=tk.X, expand=True)

        browse_button = tk.Button(top_frame, text="Dizin Seç", command=self.browse_directory)
        browse_button.pack(side=tk.RIGHT)

        # Orta Çerçeve Widget'ları
        self.file_listbox = tk.Listbox(middle_frame, selectmode=tk.EXTENDED)
        self.file_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        scrollbar = tk.Scrollbar(middle_frame, orient=tk.VERTICAL, command=self.file_listbox.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.file_listbox.config(yscrollcommand=scrollbar.set)

        # Alt Çerçeve Widget'ları
        delete_button = tk.Button(bottom_frame, text="Seçilenleri Sil", command=self.delete_selected_files)
        delete_button.pack(side=tk.LEFT, padx=5)

        location_button = tk.Button(bottom_frame, text="Seçilenlerin Konumunu Göster", command=self.show_selected_locations)
        location_button.pack(side=tk.LEFT, padx=5)

        self.files_data = [] # (path, size) çiftlerini tutacak

    def browse_directory(self):
        directory = filedialog.askdirectory()
        if not directory:
            return

        self.dir_label.config(text=f"Seçilen Dizin: {directory}")
        self.root.update_idletasks()

        # Önceki listeyi temizle
        self.file_listbox.delete(0, tk.END)
        self.files_data.clear()

        self.files_data = get_sorted_files(directory)

        for path, size in self.files_data:
            filename = os.path.basename(path)
            display_text = f"({size / 1024 / 1024:.2f} MB) - {filename}"
            self.file_listbox.insert(tk.END, display_text)

    def delete_selected_files(self):
        selected_indices = self.file_listbox.curselection()
        if not selected_indices:
            messagebox.showwarning("Uyarı", "Silmek için en az bir dosya seçin.")
            return

        confirm = messagebox.askyesno("Onay", f"{len(selected_indices)} adet dosyayı kalıcı olarak silmek istediğinizden emin misiniz?")
        if not confirm:
            return

        # Listeyi tersten dolaşarak silme işlemi yapıyoruz ki indisler kaymasın
        for i in sorted(selected_indices, reverse=True):
            file_path_to_delete = self.files_data[i][0]
            try:
                os.remove(file_path_to_delete)
                self.file_listbox.delete(i)
                del self.files_data[i]
            except OSError as e:
                messagebox.showerror("Hata", f"'{os.path.basename(file_path_to_delete)}' silinemedi:\n{e}")

    def show_selected_locations(self):
        selected_indices = self.file_listbox.curselection()
        if not selected_indices:
            messagebox.showwarning("Uyarı", "Konumunu görmek için en az bir dosya seçin.")
            return

        locations = ""
        for i in selected_indices:
            locations += os.path.abspath(self.files_data[i][0]) + "\n"

        # Konumları göstermek için yeni bir pencere oluştur
        location_window = tk.Toplevel(self.root)
        location_window.title("Dosya Konumları")
        location_window.geometry("600x400")

        text_area = scrolledtext.ScrolledText(location_window, wrap=tk.WORD, width=80, height=20)
        text_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        text_area.insert(tk.INSERT, locations)
        text_area.config(state=tk.DISABLED)

if __name__ == "__main__":
    root = tk.Tk()
    app = FileManagerApp(root)
    root.mainloop()
