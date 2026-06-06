import tkinter as tk
from tkinter import messagebox
import random

class FlightTrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("ATC Görsel Entegre Panel v4.0")
        self.root.geometry("450x300")
        self.root.configure(bg="#1a1a2e")
        
        # Sabit Dosya Yolu
        self.DOSYA_YOLU = "C:/Users/ereng/OneDrive/Desktop/Ucus-Takip-Sistemi/ucus_raporu.txt"
        
        # Aktif uçuşun bilgilerini tutacak değişkenler
        self.aktif_model = "Boeing 727-100"
        self.aktif_ucus_kodu = "---"
        
        # Arayüz Elemanlarını Oluştur
        self.arayuz_tasarla()

    def ucus_kodu_uret(self):
        """Havayolu firmalarına uygun rastgele uçuş kodu üretir (Örn: THY45A, PGT82X)"""
        firmalar = ["THY", "PGT", "SXS", "KKK"]
        firma = random.choice(firmalar)
        sayi = random.randint(100, 999)
        harf = random.choice(["A", "X", "Y", "B", "K"])
        return f"{firma}{sayi}{harf}"

    def dosya_yaz(self, yeni_durum):
        """Uçuş durumunu ve üretilen kodu dosyaya kaydeder"""
        try:
            with open(self.DOSYA_YOLU, "w", encoding="utf-8") as dosya:
                dosya.write(f"Uçuş Kodu: {self.aktif_ucus_kodu}\n")
                dosya.write(f"Model: {self.aktif_model}\n")
                dosya.write(f"Son Durum: {yeni_durum}\n")
        except Exception as hata:
            messagebox.showerror("Dosya Hatası", f"Veri kaydedilemedi: {hata}")

    def durum_guncelle(self, durum, renk):
        """Butonlara basıldığında durumu, rengi ve uçuş kodunu günceller"""
        if durum == "HAVADA":
            # Her yeni kalkışta yepyeni bir uçuş kodu üretilsin
            self.aktif_ucus_kodu = self.ucus_kodu_uret()
        elif durum == "İNDİ":
            # İndikten sonra kod sıfırlanabilir veya kalabilir, net görmek için tutalım
            pass
            
        self.lbl_kod_degeri.config(text=self.aktif_ucus_kodu)
        self.lbl_durum_degeri.config(text=durum, fg=renk)
        self.dosya_yaz(durum)

    def arayuz_tasarla(self):
        """Pencere üzerindeki tüm buton ve etiketlerin tasarımı"""
        # --- ÜST BİLGİ PANELİ ---
        tk.Label(self.root, text="Uçak Modeli:", font=("Arial", 11, "bold"), fg="#8e9bb0", bg="#1a1a2e").grid(row=0, column=0, padx=20, pady=10, sticky="w")
        tk.Label(self.root, text=self.aktif_model, font=("Arial", 11), fg="#ffffff", bg="#1a1a2e").grid(row=0, column=1, padx=20, pady=10, sticky="w")

        tk.Label(self.root, text="Uçuş Kodu:", font=("Arial", 11, "bold"), fg="#8e9bb0", bg="#1a1a2e").grid(row=1, column=0, padx=20, pady=5, sticky="w")
        self.lbl_kod_degeri = tk.Label(self.root, text=self.aktif_ucus_kodu, font=("Arial", 11), fg="#ffffff", bg="#1a1a2e")
        self.lbl_kod_degeri.grid(row=1, column=1, padx=20, pady=5, sticky="w")

        tk.Label(self.root, text="Mevcut Durum:", font=("Arial", 11, "bold"), fg="#8e9bb0", bg="#1a1a2e").grid(row=2, column=0, padx=20, pady=5, sticky="w")
        self.lbl_durum_degeri = tk.Label(self.root, text="Kalkışa Hazır ⏱️", font=("Arial", 12, "bold"), fg="#f1c40f", bg="#1a1a2e")
        self.lbl_durum_degeri.grid(row=2, column=1, padx=20, pady=5, sticky="w")

        # --- BUTONLAR ---
        tk.Button(self.root, text="🛫 Kalkış Yap", command=lambda: self.durum_guncelle("HAVADA", "#2ecc71"), bg="#2ecc71", fg="white", font=("Arial", 10, "bold"), width=12).grid(row=3, column=0, padx=20, pady=30)
        tk.Button(self.root, text="⚠️ Rötar Ver", command=lambda: self.durum_guncelle("RÖTARLI ⚠️", "#e74c3c"), bg="#e74c3c", fg="white", font=("Arial", 10, "bold"), width=12).grid(row=3, column=1, padx=10, pady=30)
        tk.Button(self.root, text="🛬 İniş Yap", command=lambda: self.durum_guncelle("İNDİ 🛬", "#3498db"), bg="#3498db", fg="white", font=("Arial", 10, "bold"), width=12).grid(row=3, column=2, padx=10, pady=30)

# Programı Çalıştır
if __name__ == "__main__":
    pencere = tk.Tk()
    app = FlightTrackerApp(pencere)
    pencere.mainloop()