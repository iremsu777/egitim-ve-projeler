# Python Uygulama Projeleri

Bu klasörde Python eğitimi kapsamında geliştirilen 1., 3. ve 4. uygulama projelerinin kaynak kodları, örnek giriş dosyaları ve üretilen rapor/çıktı dosyaları yer almaktadır. *(Not: PyQt5 ve ZeroMQ tabanlı 2. proje kütüphane çalışmaları tamamlandıktan sonra eklenecektir.)*

## 1. Proje 1: Kümelerle Temel İşlemler (`proje-1-kume-islemleri/`)
- **Amaç:** JSON dosyasından okunan iki sayı listesini kümeye (`set`) dönüştürerek birleşim, kesişim ve fark ($A-B$, $B-A$) işlemlerini yapmak ve sürelerini `time.perf_counter()` ile ölçmek.
- **Çalıştırma:** `python proje1_kumeler.py` komutu çalıştırılır ve giriş dosyası olarak `giris.json` girilir. Sonuçlar `sonuc.json` dosyasına kaydedilir.

## 2. Proje 3: Metin Analizi, Kelime Arama ve Değiştirme (`proje-3-metin-analizi/`)
- **Amaç:** Metin dosyasındaki toplam kelime sayısını, en sık geçen kelimeyi, cümle sayısını ve ortalama kelime uzunluğunu hesaplamak; aranan kelimeyi kullanıcı onayıyla değiştirmek.
- **Ayrım Kuralları:** Kelimeler boşluk karakterine göre (`split()`), cümleler ise noktalama işaretlerine (`.`, `!`, `?`) göre ayrılmıştır.
- **Çalıştırma:** `python proje3.py` çalıştırılır, giriş `.txt` dosyası ve aranacak kelime girilir. Sonuçlar `guncel_metin.txt` ve `operation_report.txt` dosyalarına kaydedilir.

## 3. Proje 4: Türkçe Karakter Destekli Atbash Şifreleme (`proje-4-atbash-sifreleme/`)
- **Amaç:** 29 harflik Türk alfabesini (`ç, ğ, ı, İ, ö, ş, ü` dahil) ters harf eşlemesiyle şifrelemek ve geri çözmek. Büyük/küçük harf yapısı korunur, boşluk ve noktalama işaretleri değiştirilmez.
- **Çalıştırma:** `python proje4_atbash.py` çalıştırılır ve `ornek_metin.txt` seçilir. Çıktılar `sifreli_metin.txt`, `cozulmus_metin.txt` ve rapor dosyasına kaydedilir.
