def topla(a, b):
    return a + b


def cikar(a, b):
    return a - b


def carp(a, b):
    return a * b


def bol(a, b):
    return a / b


def sayi_al(mesaj):
    while True:
        try:
            sayi = float(input(mesaj))
            return sayi
        except ValueError:
            print("Lütfen bir sayı girin.")


def menu():
    print("\n1 - Toplama")
    print("2 - Çıkarma")
    print("3 - Çarpma")
    print("4 - Bölme")
    print("5 - Geçmiş")
    print("6 - Çıkış")


def main():
    gecmis = []

    while True:
        menu()
        secim = input("Seçiminiz: ")

        if secim == "6":
            print("Çıkış yapılıyor...")
            break

        if secim == "5":
            if len(gecmis) == 0:
                print("Henüz işlem yapılmadı.")
            else:
                for islem in gecmis:
                    print(islem)
            continue

        if secim not in ["1", "2", "3", "4"]:
            print("Geçersiz seçim.")
            continue

        a = sayi_al("Birinci sayı: ")
        b = sayi_al("İkinci sayı: ")

        if secim == "1":
            sonuc = topla(a, b)
            isaret = "+"
        elif secim == "2":
            sonuc = cikar(a, b)
            isaret = "-"
        elif secim == "3":
            sonuc = carp(a, b)
            isaret = "*"
        else:
            sonuc = bol(a, b)
            isaret = "/"

        islem = f"{a:.2f} {isaret} {b:.2f} = {sonuc:.2f}"
        print("Sonuç:", islem)
        gecmis.append(islem)


main()
