# VortexCipher-64: Özgün Blok Şifre Algoritması

[![CI](https://github.com/mbesirkesen/sifreleme-algoritmasi/actions/workflows/ci.yml/badge.svg)](https://github.com/mbesirkesen/sifreleme-algoritmasi/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 📋 Genel Bakış

VortexCipher-64, özgün olarak tasarlanmış bir blok şifre algoritmasıdır. Algoritma adını, şifreleme sürecinde verinin döngüsel dönüşümlerden geçmesi ve her turda farklı kriptografik işlemlerin uygulanmasından almaktadır. Bu dönüşümler, veriyi bir girdap (vortex) gibi karıştırarak güçlü bir şifreleme sağlamaktadır.

## ✨ Özellikler

- **Blok Boyutu:** 8 byte (64-bit)
- **Anahtar Boyutu:** 8 byte (64-bit)
- **Tur Sayısı:** 4 tur
- **Kriptografik Prensipler:**
  1. ✅ XOR işlemi (Modüler aritmetik)
  2. ✅ S-Box substitüsyonu (256 elemanlı)
  3. ✅ Permütasyon tablosu
  4. ✅ Döngüsel bit kaydırma (rotasyon)
  5. ✅ Modüler aritmetik
- **Padding:** PKCS7 standardı
- **Tam Tersinirlik:** Hem şifreleme hem deşifreleme mükemmel çalışır

## 🚀 Kurulum

Python 3.10 veya üzeri önerilir. Harici bağımlılık yoktur (yalnızca standart kütüphane).

```bash
git clone https://github.com/mbesirkesen/sifreleme-algoritmasi.git
cd sifreleme-algoritmasi
```

## 📖 Kullanım

### Temel Kullanım

```python
from vortexcipher64 import encrypt, decrypt

# Şifreleme
plaintext = "MERHABAA"
key = "KODLARIM"
ciphertext = encrypt(plaintext, key)
print(f"Şifreli metin (hex): {ciphertext.hex()}")

# Deşifreleme
decrypted = decrypt(ciphertext, key)
print(f"Deşifrelenmiş metin: {decrypted}")
```

### Blok Seviyesinde Kullanım

```python
from vortexcipher64 import VortexCipher64

key = b"KODLARIM"
cipher = VortexCipher64(key)

# 8 byte blok şifreleme
block = b"MERHABAA"
encrypted = cipher.encrypt_block(block)
decrypted = cipher.decrypt_block(encrypted)
```

### Örnek Çıktı

```
============================================================
VortexCipher-64 Test Senaryosu
============================================================

Düz Metin: MERHABAA
Anahtar: KODLARIM
Düz Metin (hex): 4d45524841424141
Anahtar (hex): 4b4f444c4152494d

Şifreli Metin (hex): 6779b143910f3c4ca8afe0ce2c509752
Şifreli Metin (bytes uzunluğu): 16

Deşifrelenmiş Metin: MERHABAA

✓ Şifreleme ve deşifreleme başarılı!
============================================================
```

## 📁 Dosya Yapısı

```
sifreleme-algoritmasi/
├── vortexcipher64.py      # Ana algoritma implementasyonu
├── test_asama2.py         # Aşama 2 doğrulama testleri
├── test_vortexcipher.py   # Kapsamlı test senaryoları
├── avalanche_test.py      # Avalanche etkisi testi
├── TASARIM_RAPORU.md      # Detaylı tasarım raporu
├── README.md
└── LICENSE
```

## 🧪 Test Çalıştırma

### Temel Test
```bash
python vortexcipher64.py
```

### Aşama 2 Testleri
```bash
python test_asama2.py
```

### Kapsamlı Testler
```bash
python test_vortexcipher.py
```

### Avalanche Etkisi Testi
```bash
python avalanche_test.py
```

Bu test, düz metinde veya anahtarda 1 bit değişiklik olduğunda şifreli metinde ortalama kaç bit değiştiğini ölçer.

**Beklenen Sonuçlar:**
- Düz Metin Avalanche: ~4-5 bit (%6-8)
- Anahtar Avalanche: ~15-16 bit (%24-25)
- İdeal Değer: 32 bit (%50)

## 📊 Algoritma Detayları

### Şifreleme Akışı

Her blok 4 turdan geçer:

1. **Tur 0:** Anahtar XOR → S-Box → Permütasyon → Rotasyon (1 bit) → Son XOR
2. **Tur 1:** Anahtar XOR → S-Box → Permütasyon → Rotasyon (3 bit) → Son XOR
3. **Tur 2:** Anahtar XOR → S-Box → Permütasyon → Rotasyon (5 bit) → Son XOR
4. **Tur 3:** Anahtar XOR → S-Box → Permütasyon → Rotasyon (7 bit)

### Anahtar Çizelgesi

Her tur için farklı alt anahtar üretilir:
- S-Box dönüşümü
- Döngüsel kaydırma
- Modüler toplama

### Permütasyon Tablosu

```
[3, 7, 1, 5, 0, 4, 2, 6]
```

Bu tablo, byte'ların pozisyonlarını yeniden düzenler.

## 🔒 Güvenlik Notu

⚠️ **ÖNEMLİ:** Bu algoritma **eğitim amaçlı** tasarlanmıştır. 

- Üretim ortamında kullanılmamalıdır
- Gerçek uygulamalar için AES gibi standart algoritmalar kullanılmalıdır
- 64-bit anahtar uzayı günümüz standartlarına göre küçüktür
- Daha güvenli kullanım için 128-bit veya 256-bit anahtar boyutları tercih edilmelidir

## 📝 Rapor

Detaylı tasarım raporu için [`TASARIM_RAPORU.md`](TASARIM_RAPORU.md) dosyasına bakın. Rapor şu başlıkları içerir:

- Algoritma Adı ve Genel Bakış
- Tasarım Şartları ve Seçilen Parametreler
- Kullanılan Kriptografik Prensipler ve Gerekçeleri
- S-Box Tablosu
- Permütasyon Tablosu veya Kuralı
- Anahtar Çizelgesi (Key Schedule)
- Şifreleme Akış Şeması
- Matematiksel Gösterim ve Adım Adım Örnek
- Deşifreleme Süreci
- Avalanche Etkisi Testi ve Sonuçları
- Güvenlik Analizi

## 🎓 Proje Bilgileri

- **Ders:** Bilgi Sistemleri ve Güvenliği Laboratuvar Dersi
- **Öğretim Görevlisi:** Beyzanur Durmuş
- **Konu:** Kriptografik Algoritma Geliştirme ve Analizi

## 📚 Kaynaklar

- Stinson, D. R. (2005). *Cryptography: Theory and Practice*. CRC Press.
- Menezes, A. J., van Oorschot, P. C., & Vanstone, S. A. (1996). *Handbook of Applied Cryptography*. CRC Press.
- Schneier, B. (1996). *Applied Cryptography: Protocols, Algorithms, and Source Code in C*. John Wiley & Sons.

## 👤 Yazar

Bilgi Sistemleri ve Güvenliği Laboratuvar Dersi - Öğrenci Projesi

## 📄 Lisans

Bu proje [MIT Lisansı](LICENSE) altında yayımlanmıştır. Algoritma yalnızca eğitim amaçlıdır; üretim ortamında kullanmayın.

---

**Not:** Tüm kodlar yorum satırlarıyla açıklanmıştır ve öğrenme amaçlı incelenebilir.

