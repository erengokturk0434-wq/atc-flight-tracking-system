import tkinter as tk
from tkinter import messagebox

# DOSYA YOLU: Verilerin kalıcı olarak yazılacağı masaüstü adresi
DOSYA_YOLU = "C:/Users/ereng/OneDrive/Desktop/ucus_raporu.txt"

# 1. ORTAK KAYIT FONKSİYONU: Durum her değiştiğinde dosyayı günceller
def durumu_dosyaya_yaz(yeni_durum):
    try:
        with open(DOSYA_YOLU, "w", encoding="utf-8") as dosya:
            dosya.write(f"Uçuş Kodu: TK1920\nModel: Boeing 727\nSon Durum: {yeni_durum}")
    except Exception as hata:
        messagebox.showerror("Dosya Hatası", f"Veri kaydedilemedi: {hata}")

# 2. BUTON FONKSİYONLARI (Hem ekranı hem dosyayı güncelliyor!)
def ucusu_kalkis_yap():
    durum_degeri.config(text="HAVADA 🛫", fg="#2ecc71")
    durumu_dosyaya_yaz("HAVADA")

def ucusu_rotarla():
    durum_degeri.config(text="RÖTARLI ⚠️", fg="#e74c3c")
    durumu_dosyaya_yaz("RÖTARLI")

def ucusu_indir():
    durum_degeri.config(text="İNDİ 🛬", fg="#3498db")
    durumu_dosyaya_yaz("İNDİ")


# 3. PENCERE VE GRID TASARIMI
pencere = tk.Tk()
pencere.title("ATC Görsel Entegre Panel v3.0")
pencere.geometry("450x250")
pencere.configure(bg="#1a1a2e")

# --- Row 0 ---
etiket_kod = tk.Label(pencere, text="Uçuş Kodu:", font=("Arial", 11, "bold"), fg="#8e9bb0", bg="#1a1a2e")
etiket_kod.grid(row=0, column=0, padx=20, pady=15, sticky="w")

deger_kod = tk.Label(pencere, text="TK1920 (Boeing 727)", font=("Arial", 11), fg="white", bg="#1a1a2e")
deger_kod.grid(row=0, column=1, padx=20, pady=15, sticky="w")

# --- Row 1 ---
etiket_durum = tk.Label(pencere, text="Mevcut Durum:", font=("Arial", 11, "bold"), fg="#8e9bb0", bg="#1a1a2e")
etiket_durum.grid(row=1, column=0, padx=20, pady=15, sticky="w")

durum_degeri = tk.Label(pencere, text="Kalkışa Hazır 🕒", font=("Arial", 12, "bold"), fg="#f1c40f", bg="#1a1a2e")
durum_degeri.grid(row=1, column=1, padx=20, pady=15, sticky="w")

# --- Row 2 - BUTONLAR ---
btn_kalkis = tk.Button(pencere, text="Kalkış Yap", command=ucusu_kalkis_yap, bg="#2ecc71", fg="white", font=("Arial", 10, "bold"))
btn_kalkis.grid(row=2, column=0, padx=10, pady=30)

btn_rotar = tk.Button(pencere, text="Rötar Ver", command=ucusu_rotarla, bg="#e74c3c", fg="white", font=("Arial", 10, "bold"))
btn_rotar.grid(row=2, column=1, padx=10, pady=30)

btn_inis = tk.Button(pencere, text="İniş Yap", command=ucusu_indir, bg="#3498db", fg="white", font=("Arial", 10, "bold"))
btn_inis.grid(row=2, column=2, padx=10, pady=30)

pencere.mainloop()