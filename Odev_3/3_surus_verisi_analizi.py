def dosyayi_oku(dosya_adi):
    zamanlar = []
    hizlar = []
    eksik = 0

    with open(dosya_adi, "r") as dosya:
        satirlar = dosya.readlines()

    for satir in satirlar[1:]:
        parcalar = satir.strip().split(",")
        if len(parcalar) < 2 or parcalar[1] == "":
            eksik = eksik + 1
            continue
        zamanlar.append(int(parcalar[0]))
        hizlar.append(float(parcalar[1]))

    return zamanlar, hizlar, eksik


def ortalama_hiz(hizlar):
    toplam = 0
    for hiz in hizlar:
        toplam = toplam + hiz
    return toplam / len(hizlar)


def maksimum_hiz(zamanlar, hizlar):
    en_buyuk = hizlar[0]
    saniye = zamanlar[0]
    for i in range(len(hizlar)):
        if hizlar[i] > en_buyuk:
            en_buyuk = hizlar[i]
            saniye = zamanlar[i]
    return en_buyuk, saniye


def durma_suresi(hizlar):
    sayac = 0
    for hiz in hizlar:
        if hiz == 0:
            sayac = sayac + 1
    return sayac


def limit_asimi(hizlar):
    sayac = 0
    for hiz in hizlar:
        if hiz > 30:
            sayac = sayac + 1
    return sayac


def mesafe(hizlar):
    toplam = 0
    for hiz in hizlar:
        toplam = toplam + hiz / 3.6
    return toplam


def main():
    zamanlar, hizlar, eksik = dosyayi_oku("surus_verisi.csv")

    en_buyuk, saniye = maksimum_hiz(zamanlar, hizlar)

    sonuclar = []
    sonuclar.append(f"Toplam ölçüm sayısı: {len(hizlar) + eksik}")
    sonuclar.append(f"Eksik ölçüm sayısı: {eksik}")
    sonuclar.append(f"Ortalama hız: {ortalama_hiz(hizlar):.2f} km/h")
    sonuclar.append(f"Maksimum hız: {en_buyuk} km/h ({saniye}. saniye)")
    sonuclar.append(f"Aracın durduğu süre: {durma_suresi(hizlar)} saniye")
    sonuclar.append(f"30 km/h limitinin aşıldığı ölçüm sayısı: {limit_asimi(hizlar)}")
    sonuclar.append(f"Kat edilen yaklaşık mesafe: {mesafe(hizlar):.2f} m")

    for satir in sonuclar:
        print(satir)

    with open("sonuc.txt", "w") as dosya:
        for satir in sonuclar:
            dosya.write(satir + "\n")

    print("Sonuçlar sonuc.txt dosyasına kaydedildi.")


main()
