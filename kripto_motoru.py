from cryptography.fernet import Fernet
import os

class KriptoIslem:
    def __init__(self, anahtar_dosyasi="anahtar.key"):
        self.anahtar_dosyasi = anahtar_dosyasi
        self.anahtar = self._anahtar_olustur_veya_yukle()

    def _anahtar_olustur_veya_yukle(self):
        if not os.path.exists(self.anahtar_dosyasi):
            anahtar = Fernet.generate_key()
            with open(self.anahtar_dosyasi, "wb") as f:
                f.write(anahtar)
            return anahtar
        with open(self.anahtar_dosyasi, "rb") as f:
            return f.read()

    def islemi_yap(self, dosya_yolu, mod="sifrele"):
        f = Fernet(self.anahtar)
        with open(dosya_yolu, "rb") as file:
            veri = file.read()
        
        if mod == "sifrele":
            sonuc_veri = f.encrypt(veri)
            yeni_isim = dosya_yolu + ".cipher"
        else:
            sonuc_veri = f.decrypt(veri)
            yeni_isim = dosya_yolu.replace(".cipher", "")

        with open(yeni_isim, "wb") as file:
            file.write(sonuc_veri)
        return yeni_isim