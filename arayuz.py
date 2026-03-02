import customtkinter as ctk
from tkinter import filedialog, messagebox
from kripto_motoru import KriptoIslem

class CipherFileArayuz(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("CipherFile | MUH1001 Projesi")
        self.geometry("450x350")
        
        ctk.set_appearance_mode("dark")
        self.motor = KriptoIslem()

        self.baslik = ctk.CTkLabel(self, text="</> CIPHERFILE", 
                                   font=("Consolas", 26, "bold"), text_color="#00FFCC")
        self.baslik.pack(pady=(35, 5))
        
        self.alt_baslik = ctk.CTkLabel(self, text="AES-256 Kriptografi Motoru", 
                                       font=("Arial", 12), text_color="gray")
        self.alt_baslik.pack(pady=(0, 30))

        
        self.btn_kriptola = ctk.CTkButton(self, text="VERİYİ KRİPTOLA", 
                                         font=("Consolas", 14, "bold"), height=45,
                                         fg_color="#8A2BE2", hover_color="#4B0082", 
                                         command=lambda: self.calistir("sifrele"))
        self.btn_kriptola.pack(pady=10, padx=60, fill="x")

        self.btn_coz = ctk.CTkButton(self, text="ORİJİNALE DÖNDÜR", 
                                     font=("Consolas", 14, "bold"), height=45,
                                     fg_color="#00CED1", hover_color="#008B8B", 
                                     command=lambda: self.calistir("coz"))
        self.btn_coz.pack(pady=10, padx=60, fill="x")

    def calistir(self, mod):
        
        baslik = "Kriptolanacak Veriyi Seçin" if mod == "sifrele" else "Geri Yüklenecek .cipher Dosyasını Seçin"
        dosya = filedialog.askopenfilename(title=baslik)
        
        if dosya:
            try:
                cikti = self.motor.islemi_yap(dosya, mod)
                messagebox.showinfo("Başardınızz", f"İşlem başarılı 👌👌👌 Dosya yolunuz ise şöyle:\n{cikti}")
            except Exception:
                messagebox.showerror("Sistem Hatası", "Anahtar uyuşmazlığı veya bozuk veri bloğu!😢")

