# STM32 (NUCLEO-C031C6) ile Servo Motor Kontrolü, I2C LCD ve UART Analizi

## Simülasyon Bağlantısı
- **Wokwi Proje Linki:** https://wokwi.com/projects/365421666018061313

## Projenin Amacı ve Çalışma Mantığı
Bu projede potansiyometre üzerinden okunan analog verinin mikrodenetleyicide işlenerek servo motora ve I2C LCD ekrana aktarılması, ayrıca UART haberleşme sinyalinin lojik analizör ile doğrulanması amaçlanmıştır.

1. **Analog Veri Okuma (ADC):** Potansiyometreden gelen gerilim `A0` pininden `analogRead()` ile 0–1023 aralığında okunur.
2. **Veri İşleme ve PWM Çıkışı:** Okunan değer `map()` fonksiyonu ile 0–180° açı aralığına dönüştürülerek `D3` pininden PWM sinyaliyle servo motor kontrol edilir.
3. **I2C Haberleşmesi:** Açı bilgisi `SDA/D14` ve `SCL/D15` pinleri üzerinden I2C protokolüyle `0x27` adresli 16x2 LCD ekrana yazdırılır (`Servo Kontrol / Aci: XX°`).
4. **UART Haberleşmesi ve Sinyal Analizi:** Sistem başlarken `Serial1` (`TX/D1`) üzerinden `9600 baud, 8N1` ayarlarıyla `"Program basladi"` mesajı gönderilmiştir. Sinyal Wokwi Logic Analyzer (`D0`) ile `wokwi-logic.vcd` olarak kaydedilmiş ve çevrim içi lojik analizörde çözümlenerek doğrulanmıştır.

## Pin Bağlantıları
- **Potansiyometre:** `VCC → 3V3`, `GND → GND`, `SIG → A0`
- **Servo Motor:** `V+ → 5V`, `GND → GND`, `PWM → D3`
- **16x2 I2C LCD:** `VCC → 5V`, `GND → GND`, `SDA → D14`, `SCL → D15`
- **Wokwi Logic Analyzer:** `D0 → TX/D1`, `GND → GND`

## Ekran Görüntüleri
### Çalışan Devre ve LCD Çıktısı
![Devre Şeması](gömülüprojeekrangörüntüsü3.png)

### UART Sinyal Analizi (9600 Baud, 8N1)
![UART Analizi](gömülüprojeekrangörüntüsü.png)
