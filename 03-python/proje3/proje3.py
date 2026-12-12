import time

# 1. Metni kullanıcıdan veya dosyadan alma
secim = input("Metni dosyadan okumak icin 1, kendiniz yazmak icin 2 girin: ")

if secim == "1":
    dosya_adi = input("Metin dosyasinin adini girin : ")
    with open(dosya_adi, "r", encoding="utf-8") as dosya:
        metin = dosya.read()
else:
    metin = input("Analiz edilecek metni yazin: ")

# 2. Metin Analizi (Toplam kelime, en sık kelime, cümle sayısı, ortalama uzunluk)
# Noktalama işaretlerini temizleyip kelimeleri ayırma
temiz_metin = metin.lower().replace(".", "").replace(",", "").replace("!", "").replace("?", "")
kelimeler = temiz_metin.split()

toplam_kelime = len(kelimeler)

# Cümle sayısı (Nokta, ünlem ve soru işaretlerine göre)
cumle_sayisi = metin.count(".") + metin.count("!") + metin.count("?")
if cumle_sayisi == 0 and len(metin.strip()) > 0:
    cumle_sayisi = 1

# En sık kullanılan kelimeyi bulma

en_sik_kelime = "-"
en_sik_adet = 0

for k in kelimeler:
    adet = kelimeler.count(k)
    if adet > en_sik_adet:
        en_sik_adet = adet
        en_sik_kelime = k

# Ortalama kelime uzunluğu
toplam_harf = 0

for k in kelimeler:
    toplam_harf = toplam_harf + len(k)

ortalama_uzunluk = 0

if toplam_kelime > 0:
    ortalama_uzunluk = toplam_harf / toplam_kelime

print("--- METIN ANALIZI ---")
print(f"Toplam Kelime Sayisi: {toplam_kelime}")
print(f"En Sik Kullanilan Kelime: '{en_sik_kelime}' ({en_sik_adet} kez)")
print(f"Cumle Sayisi: {cumle_sayisi}")
print(f"Ortalama Kelime Uzunlugu: {ortalama_uzunluk:.2f} harf\n")

# 3. Kelime Arama (Süre ölçümü ile)
aranan = input("Metinde aranacak kelimeyi girin: ")

baslangic_arama = time.perf_counter()
bulunan_adet = metin.lower().count(aranan.lower())
arama_suresi = time.perf_counter() - baslangic_arama

print(f"'{aranan}' kelimesi metinde {bulunan_adet} kez geciyor.")

# 4. Kelime Değiştirme (Kullanıcı onayı ve süre ölçümü ile)
degistirilen_adet = 0
degistirme_suresi = 0.0
yeni_kelime = "-"

if bulunan_adet > 0:
    onay = input("Bu kelimeleri degistirmek ister misiniz? (evet/hayır): ")
    if onay.lower() == "evet":
        yeni_kelime = input("Yerine yazilacak yeni kelimeyi girin: ")
        
        baslangic_degistirme = time.perf_counter()
        guncel_metin = metin.replace(aranan, yeni_kelime)
        degistirme_suresi = time.perf_counter() - baslangic_degistirme
        degistirilen_adet = bulunan_adet
        
        with open("guncel_metin.txt", "w", encoding="utf-8") as dosya:
            dosya.write(guncel_metin)
        print("Guncel metin 'guncel_metin.txt' dosyasina kaydedildi.")

# 5. Tüm sonuçları ve süreleri operation_report.txt dosyasına kaydetme
with open("operation_report.txt", "w", encoding="utf-8") as rapor:
    rapor.write("=== METIN ANALIZI VE ISLEM RAPORU ===\n\n")
    rapor.write(f"Toplam Kelime Sayisi: {toplam_kelime}\n")
    rapor.write(f"En Sik Kullanilan Kelime: {en_sik_kelime} ({en_sik_adet} kez)\n")
    rapor.write(f"Cumle Sayisi: {cumle_sayisi}\n")
    rapor.write(f"Ortalama Kelime Uzunlugu: {ortalama_uzunluk:.2f}\n\n")
    rapor.write("=== ARAMA VE DEGISTIRME SONUCLARI ===\n\n")
    rapor.write(f"Aranan Kelime: {aranan}\n")
    rapor.write(f"Bulunan Adet: {bulunan_adet}\n")
    rapor.write(f"Arama Suresi: {arama_suresi:.8f} saniye\n")
    rapor.write(f"Yeni Kelime: {yeni_kelime}\n")
    rapor.write(f"Degistirilen Kelime Sayisi: {degistirilen_adet}\n")
    rapor.write(f"Degistirme Suresi: {degistirme_suresi:.8f} saniye\n")

print("Tum rapor 'operation_report.txt' dosyasina kaydedildi!")