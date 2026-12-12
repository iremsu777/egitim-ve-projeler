import time

# 1. Türk alfabesi (küçük ve büyük harfler) ve ters halleri
kucuk_alfabe = "abcçdefgğhıijklmnoöprsştuüvyz"
ters_kucuk = "zyvüutşsrpöonmlkjiıhğgfedçcba"

buyuk_alfabe = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ"
ters_buyuk = "ZYVÜUTŞSRPÖONMLKJIİHĞGFEDÇCBA"

# 2. Kullanıcıdan okunacak dosya adını alma
dosya_adi = input("Sifrelenecek metin dosyasinin adini girin : ")

try:
    dosya = open(dosya_adi, "r", encoding="utf-8")
    orijinal_metin = dosya.read()
    dosya.close()

    # 3. ŞİFRELEME İŞLEMİ VE SÜRE ÖLÇÜMÜ
    baslangic_sifrele = time.perf_counter()
    sifreli_metin = ""

    for harf in orijinal_metin:
        if harf in kucuk_alfabe:
            sira = kucuk_alfabe.index(harf)
            sifreli_metin = sifreli_metin + ters_kucuk[sira]
        elif harf in buyuk_alfabe:
            sira = buyuk_alfabe.index(harf)
            sifreli_metin = sifreli_metin + ters_buyuk[sira]
        else:
            sifreli_metin = sifreli_metin + harf

    bitis_sifrele = time.perf_counter()
    sifreleme_suresi = bitis_sifrele - baslangic_sifrele

    dosya_sifre = open("sifreli_metin.txt", "w", encoding="utf-8")
    dosya_sifre.write(sifreli_metin)
    dosya_sifre.close()

    # 4. ŞİFRE ÇÖZME İŞLEMİ VE SÜRE ÖLÇÜMÜ
    baslangic_coz = time.perf_counter()
    cozulmus_metin = ""

    for harf in sifreli_metin:
        if harf in ters_kucuk:
            sira = ters_kucuk.index(harf)
            cozulmus_metin = cozulmus_metin + kucuk_alfabe[sira]
        elif harf in ters_buyuk:
            sira = ters_buyuk.index(harf)
            cozulmus_metin = cozulmus_metin + buyuk_alfabe[sira]
        else:
            cozulmus_metin = cozulmus_metin + harf

    bitis_coz = time.perf_counter()
    cozme_suresi = bitis_coz - baslangic_coz

    dosya_coz = open("cozulmus_metin.txt", "w", encoding="utf-8")
    dosya_coz.write(cozulmus_metin)
    dosya_coz.close()

    # 5. RAPOR DOSYASINI OLUŞTURMA
    rapor = open("atbash_rapor.txt", "w", encoding="utf-8")
    rapor.write("TURKCE ATBASH SIFRELEME RAPORU\n\n")
    rapor.write("Okunan Dosya: " + dosya_adi + "\n")
    rapor.write("Sifreli Cikti Dosyasi: sifreli_metin.txt\n")
    rapor.write("Cozulmus Cikti Dosyasi: cozulmus_metin.txt\n\n")
    rapor.write("Sifreleme Suresi: " + str(sifreleme_suresi) + " saniye\n")
    rapor.write("Sifre Cozme Suresi: " + str(cozme_suresi) + " saniye\n")
    rapor.close()

    print("Islem tamamlandi! 3 yeni dosya olusturuldu.")

except FileNotFoundError:
    print("Hata: Girdiginiz isimde bir dosya bulunamadi!")