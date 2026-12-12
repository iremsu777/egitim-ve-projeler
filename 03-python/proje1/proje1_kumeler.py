import json
import time

dosya_adi = input("JSON dosyasinin adini girin: ")

try:
    # JSON dosyasini oku
    dosya = open(dosya_adi, "r", encoding="utf-8")
    veri = json.load(dosya)
    dosya.close()

    # Listeleri kumeye donustur
    kume_a = set(veri["liste_a"])
    kume_b = set(veri["liste_b"])

    # Birlesim
    baslangic = time.perf_counter()
    birlesim = kume_a | kume_b
    bitis = time.perf_counter()
    birlesim_suresi = bitis - baslangic

    # Kesisim
    baslangic = time.perf_counter()
    kesisim = kume_a & kume_b
    bitis = time.perf_counter()
    kesisim_suresi = bitis - baslangic

    # A - B farki
    baslangic = time.perf_counter()
    fark_a_b = kume_a - kume_b
    bitis = time.perf_counter()
    fark_a_b_suresi = bitis - baslangic

    # B - A farki
    baslangic = time.perf_counter()
    fark_b_a = kume_b - kume_a
    bitis = time.perf_counter()
    fark_b_a_suresi = bitis - baslangic

    # Sonuclari ve sureleri hazirla
    sonuclar = {
        "kume_a": list(kume_a),
        "kume_b": list(kume_b),
        "birlesim": {
            "sonuc": list(birlesim),
            "sure": birlesim_suresi
        },
        "kesisim": {
            "sonuc": list(kesisim),
            "sure": kesisim_suresi
        },
        "fark_A_B": {
            "sonuc": list(fark_a_b),
            "sure": fark_a_b_suresi
        },
        "fark_B_A": {
            "sonuc": list(fark_b_a),
            "sure": fark_b_a_suresi
        }
    }

    # Sonuclari dosyaya kaydet
    dosya = open("sonuc.json", "w", encoding="utf-8")
    json.dump(sonuclar, dosya, indent=4)
    dosya.close()

    print("Islemler tamamlandi!")

except FileNotFoundError:
    print("Dosya bulunamadi!")

except KeyError:
    print("JSON dosyasinda liste_a veya liste_b eksik!")