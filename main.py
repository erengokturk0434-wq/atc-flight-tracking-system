import tkinter as tk
from tkinter import messagebox
import random

class FlightTrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("ATC Akıllı Entegre Panel v5.0")
        self.root.geometry("480x360")
        self.root.configure(bg="#1a1a2e")
        
        # Sabit Dosya Yolu
        self.DOSYA_YOLU = "C:/Users/ereng/OneDrive/Desktop/Ucus-Takip-Sistemi/ucus_raporu.txt"
        
        # Değişkenler
        self.aktif_model = "Boeing 727-100"
        self.aktif_ucus_kodu = "---"
        
        # Arayüzü oluştur
        self.arayuz_tasarla()

    def ucus_kodu_uret(self):
        firmalar = ["THY", "PGT", "SXS", "KKK"]
        return f"{random.choice(firmalar)}{random.randint(100, 999)}{random.choice(['A', 'X', 'Y'])}"

    def tahmin_motoru(self):
        """Yapay Zeka / Karar Mekanizması Mantığı: 
        Hava durumuna göre rötar olasılığını hesaplar."""
        hava_durumlari = ["Açık (Clear)", "Hafif Yağmurlu (Rainy)", "Fırtınalı (Stormy)", "Yoğun Sisli (Foggy)"]
        mevcut_hava = random.choice(hava_durumlari)
        
        # Basit bir kural tabanlı (Rule-Based) tahmin olasılığı kuralım
        if mevcut_hava == "Açık (Clear)":
            rotar_ihtimali = random.randint(5, 15)  # %5 - %15 arası düşük ihtimal
        elif mevcut_hava == "Hafif Yağmurlu (Rainy)":
            rotar_ihtimali = random.randint(20, 45) # %20 - %45 arası orta ihtimal
        else:  # Fırtınalı veya Yoğun Sisli ise
            rotar_ihtimali = random.randint(70, 95) # %70 - %95 arası çok yüksek ihtimal
            
        return mevcut_hava, rotar_ihtimali

    def dosya_yaz(self, yeni_durum, hava, ihtimal):
        try:
            with open(self.DOSYA_YOLU, "w", encoding="utf-8") as dosya:
                dosya.write(f"Uçuş Kodu: {self.aktif_ucus_kodu}\n")
                dosya.write(f"Model: {self.aktif_model}\n")
                dosya.write(f"Hava Durumu: {hava}\n")
                dosya.write(f"Hesaplanan Rötar Riski: %{ihtimal}\n")
                dosya.write(f"Son Durum: {yeni_durum}\n")
        except Exception as hata:
            messagebox.showerror("Dosya Hatası", f"Veri kaydedilemedi: {hata}")

    def kalkis_yap(self):
        """Kalkış butonuna basıldığında tahmin motorunu çalıştırır"""
        self.aktif_ucus_kodu = self.ucus_kodu_uret()
        self.lbl_kod_degeri.config(text=self.aktif_ucus_kodu)
        
        # Akıllı tahmin motorundan verileri alalım
        hava, risk = self.tahmin_motoru()
        
        # Ekrandaki rapor panelini güncelleyelim
        self.lbl_hava_degeri.config(text=hava)
        self.lbl_risk_degeri.config(text=f"%{risk}")
        
        # Eğer risk %60'tan büyükse sistem otomatik olarak uçağı RÖTAR'a çeksin (Karar mekanizması)
        if risk > 60:
            durum = "RÖTARLI ⚠️ (Hava Muhalefeti)"
            renk = "#e74c3c"
        else:
            durum = "HAVADA 🛫"
            renk = "#2ecc71"
            
        self.lbl_durum_degeri.config(text=durum, fg=renk)
        self.dosya_yaz(durum, hava, risk)

    def durum_guncelle(self, durum, renk):
        """Diğer butonlar (Rötar/İniş) için manuel güncelleme"""
        self.lbl_durum_degeri.config(text=durum, fg=renk)
        # Manuel müdahalede o anki hava sabit kalabilir
        self.dosya_yaz(durum, self.lbl_hava_degeri["text"], self.lbl_risk_degeri["text"])

    def arayuz_tasarla(self):
        # --- ÜST BİLGİ PANELİ ---
        tk.Label(self.root, text="Uçak Modeli:", font=("Arial", 10, "bold"), fg="#8e9bb0", bg="#1a1a2e").grid(row=0, column=0, padx=20, pady=5, sticky="w")
        tk.Label(self.root, text=self.aktif_model, font=("Arial", 10), fg="#ffffff", bg="#1a1a2e").grid(row=0, column=1, padx=20, pady=5, sticky="w")

        tk.Label(self.root, text="Uçuş Kodu:", font=("Arial", 10, "bold"), fg="#8e9bb0", bg="#1a1a2e").grid(row=1, column=0, padx=20, pady=5, sticky="w")
        self.lbl_kod_degeri = tk.Label(self.root, text=self.aktif_ucus_kodu, font=("Arial", 10), fg="#ffffff", bg="#1a1a2e")
        self.lbl_kod_degeri.grid(row=1, column=1, padx=20, pady=5, sticky="w")

        # --- YAPAY ZEKA TAHMİN PANELİ ---
        tk.Label(self.root, text="Anlık Hava Durumu:", font=("Arial", 10, "bold"), fg="#a29bfe", bg="#1a1a2e").grid(row=2, column=0, padx=20, pady=5, sticky="w")
        self.lbl_hava_degeri = tk.Label(self.root, text="Bilinmiyor", font=("Arial", 10, "italic"), fg="#ffffff", bg="#1a1a2e")
        self.lbl_hava_degeri.grid(row=2, column=1, padx=20, pady=5, sticky="w")

        tk.Label(self.root, text="Rötar Riski (AI):", font=("Arial", 10, "bold"), fg="#a29bfe", bg="#1a1a2e").grid(row=3, column=0, padx=20, pady=5, sticky="w")
        self.lbl_risk_degeri = tk.Label(self.root, text="%0", font=("Arial", 10), fg="#ffffff", bg="#1a1a2e")
        self.lbl_risk_degeri.grid(row=3, column=1, padx=20, pady=5, sticky="w")

        # --- DURUM PANELİ ---
        tk.Label(self.root, text="Mevcut Durum:", font=("Arial", 10, "bold"), fg="#8e9bb0", bg="#1a1a2e").grid(row=4, column=0, padx=20, pady=15, sticky="w")
        self.lbl_durum_degeri = tk.Label(self.root, text="Kalkışa Hazır ⏱️", font=("Arial", 11, "bold"), fg="#f1c40f", bg="#1a1a2e")
        self.lbl_durum_degeri.grid(row=4, column=1, padx=20, pady=15, sticky="w")

        # --- BUTONLAR ---
        tk.Button(self.root, text="🛫 Kalkış Yap", command=self.kalkis_yap, bg="#2ecc71", fg="white", font=("Arial", 10, "bold"), width=12).grid(row=5, column=0, padx=15, pady=20)
        tk.Button(self.root, text="⚠️ Manuel Rötar", command=lambda: self.durum_guncelle("RÖTARLI ⚠️", "#e74c3c"), bg="#e74c3c", fg="white", font=("Arial", 10, "bold"), width=12).grid(row=5, column=1, padx=10, pady=20)
        tk.Button(self.root, text="🛬 İniş Yap", command=lambda: self.durum_guncelle("İNDİ 🛬", "#3498db"), bg="#3498db", fg="white", font=("Arial", 10, "bold"), width=12).grid(row=5, column=2, padx=10, pady=20)

if __name__ == "__main__":
    pencere = tk.Tk()
    app = FlightTrackerApp(pencere)
    pencere.mainloop()