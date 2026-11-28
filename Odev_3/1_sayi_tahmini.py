import random


def sayi_al():
    while True:
        try:
            tahmin = int(input("Tahminin (1-100): "))
        except ValueError:
            print("Lütfen sadece sayı gir!")
            continue

        if 1 <= tahmin <= 100:
            return tahmin
        print("Sayı 1 ile 100 arasında olmalı!")


def oyun_oyna():
    tutulan_sayi = random.randint(1, 100)
    hak_sayisi = 10

    print("\n1 ile 100 arasında bir sayı tuttum. 10 hakkın var!")

    for deneme in range(1, hak_sayisi + 1):
        tahmin = sayi_al()

        if tahmin == tutulan_sayi:
            print(f"Tebrikler! {deneme}. denemede bildin.")
            return
        elif tahmin < tutulan_sayi:
            print("Daha YÜKSEK bir sayı dene.")
        else:
            print("Daha DÜŞÜK bir sayı dene.")

        print(f"Kalan hak: {hak_sayisi - deneme}")

  
    print(f"Hakkın bitti! Tuttuğum sayı {tutulan_sayi} idi.")


def tekrar_oynansin_mi():
    while True:
        cevap = input("Tekrar oynamak ister misin? (e/h): ").strip().lower()
        if cevap == "e":
            return True
        if cevap == "h":
            return False
        print("Lütfen sadece 'e' ya da 'h' gir.")


def main():
    while True:
        oyun_oyna()
        if not tekrar_oynansin_mi():
            print("Oynadığın için teşekkürler, görüşmek üzere!")
            break


main()
