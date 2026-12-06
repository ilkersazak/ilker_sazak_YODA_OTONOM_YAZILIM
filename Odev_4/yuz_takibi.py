import cv2
import time


def kamerayi_ac(kaynak):
    kamera = cv2.VideoCapture(kaynak)
    if not kamera.isOpened():
        return None
    return kamera


def yuz_tespitciyi_yukle():
    dosya = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    tespitci = cv2.CascadeClassifier(dosya)
    if tespitci.empty():
        return None
    return tespitci


def en_buyuk_yuzu_bul(gri_kare, tespitci):
    # 1.1 ölçek adımı, 5 de bir yüz sayılması için gereken komşu sayısı oluyor
    yuzler = tespitci.detectMultiScale(gri_kare, 1.1, 5)
    if len(yuzler) == 0:
        return None

    en_buyuk = yuzler[0]
    # karşılaştırıyorum alanlarını, w*h hangisinde büyükse onu alıyorum
    for yuz in yuzler:
        if yuz[2] * yuz[3] > en_buyuk[2] * en_buyuk[3]:
            en_buyuk = yuz
    return en_buyuk


def merkez_hesapla(x, y, w, h):
    # sol üst köşeye ekleniyor genişliğin ve yüksekliğin yarısı, merkez böyle çıkıyor
    merkez_x = x + w // 2
    merkez_y = y + h // 2
    return merkez_x, merkez_y


def yazi_yaz(kare, yazi, konum):
    cv2.putText(kare, yazi, konum, cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)


def main():
    kamera = kamerayi_ac(0)
    if kamera is None:
        print("Hata: Kamera açılamadı. Kameranın bağlı olduğundan ve başka bir programda açık olmadığından emin olun.")
        return

    tespitci = yuz_tespitciyi_yukle()
    if tespitci is None:
        print("Hata: Yüz tespit dosyası yüklenemedi.")
        kamera.release()
        return

    baslangic_zamani = None

    while True:
        okundu, kare = kamera.read()
        if not okundu:
            print("Kameradan görüntü alınamadı.")
            break

        gri_kare = cv2.cvtColor(kare, cv2.COLOR_BGR2GRAY)
        yuz = en_buyuk_yuzu_bul(gri_kare, tespitci)
        genislik = kare.shape[1]

        if yuz is not None:
            x, y, w, h = yuz
            cv2.rectangle(kare, (x, y), (x + w, y + h), (0, 255, 0), 2)

            merkez_x, merkez_y = merkez_hesapla(x, y, w, h)
            cv2.circle(kare, (merkez_x, merkez_y), 4, (0, 0, 255), -1)
            yazi_yaz(kare, f"Merkez: ({merkez_x}, {merkez_y})", (10, 30))

            # başlatıyorum sayacı yüz ilk göründüğünde, sonra hep bu zamandan farkı alınıyor
            if baslangic_zamani is None:
                baslangic_zamani = time.time()
            gecen_sure = time.time() - baslangic_zamani
        else:
            # sıfırlanıyor sayaç yüz kaybolunca
            baslangic_zamani = None
            gecen_sure = 0

        # sağ üste yazmak için çıkardım genişlikten 170 pikseli
        yazi_yaz(kare, f"Sure: {gecen_sure:.1f} sn", (genislik - 170, 30))

        cv2.imshow("Yuz Takibi", kare)

        # 1 ms bekliyor tuş için, & 0xFF ile son 8 biti alınıyor ki q ile karşılaştırılabilsin
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    kamera.release()
    cv2.destroyAllWindows()


main()
