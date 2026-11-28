class Hesap:
    def __init__(self, ad, hesap_no):
        self.ad = ad
        self.hesap_no = hesap_no
        self.bakiye = 0
        self.gecmis = []

    def para_yatir(self, tutar):
        if tutar <= 0:
            print("Tutar 0'dan büyük olmalı.")
            return
        self.bakiye = self.bakiye + tutar
        self.gecmis.append(f"Yatırma: {tutar} TL, Bakiye: {self.bakiye} TL")
        print("Para yatırıldı.")

    def para_cek(self, tutar):
        if tutar <= 0:
            print("Tutar 0'dan büyük olmalı.")
            return
        if tutar > self.bakiye:
            print("Yetersiz bakiye.")
            return
        self.bakiye = self.bakiye - tutar
        self.gecmis.append(f"Çekme: {tutar} TL, Bakiye: {self.bakiye} TL")
        print("Para çekildi.")

    def bakiye_goster(self):
        print(f"{self.ad} - Bakiye: {self.bakiye} TL")

    def gecmis_goster(self):
        if len(self.gecmis) == 0:
            print("Henüz işlem yok.")
        for islem in self.gecmis:
            print(islem)


hesaplar = {}


def hesap_bul():
    no = input("Hesap numarası: ")
    if no in hesaplar:
        return hesaplar[no]
    print("Böyle bir hesap yok.")
    return None


def tutar_al():
    try:
        return float(input("Tutar: "))
    except ValueError:
        print("Lütfen sayı girin.")
        return None


def menu():
    print("\n1 - Hesap aç")
    print("2 - Para yatır")
    print("3 - Para çek")
    print("4 - Bakiye görüntüle")
    print("5 - İşlem geçmişi")
    print("6 - Çıkış")


def main():
    sonraki_no = 1001

    while True:
        menu()
        secim = input("Seçiminiz: ")

        if secim == "1":
            ad = input("Ad: ")
            hesaplar[str(sonraki_no)] = Hesap(ad, str(sonraki_no))
            print(f"Hesap açıldı. Hesap numaranız: {sonraki_no}")
            sonraki_no = sonraki_no + 1
        elif secim == "2":
            hesap = hesap_bul()
            if hesap != None:
                tutar = tutar_al()
                if tutar != None:
                    hesap.para_yatir(tutar)
        elif secim == "3":
            hesap = hesap_bul()
            if hesap != None:
                tutar = tutar_al()
                if tutar != None:
                    hesap.para_cek(tutar)
        elif secim == "4":
            hesap = hesap_bul()
            if hesap != None:
                hesap.bakiye_goster()
        elif secim == "5":
            hesap = hesap_bul()
            if hesap != None:
                hesap.gecmis_goster()
        elif secim == "6":
            print("Çıkış yapılıyor...")
            break
        else:
            print("Geçersiz seçim.")


main()
