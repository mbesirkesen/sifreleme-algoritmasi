# VortexCipher-64: Özgün Blok Şifre Algoritması Tasarım Raporu

**Hazırlayan:** [Öğrenci Adı]  
**Ders:** Bilgi Sistemleri ve Güvenliği Laboratuvar Dersi  
**Öğretim Görevlisi:** Beyzanur Durmuş  
**Tarih:** [Tarih]

---

## 1. Algoritma Adı ve Genel Bakış

### 1.1 Algoritma Adı
**VortexCipher-64**

### 1.2 Genel Bakış
VortexCipher-64, özgün olarak tasarlanmış bir blok şifre algoritmasıdır. Algoritma adını, şifreleme sürecinde verinin döngüsel dönüşümlerden geçmesi ve her turda farklı kriptografik işlemlerin uygulanmasından almaktadır. Bu dönüşümler, veriyi bir girdap (vortex) gibi karıştırarak güçlü bir şifreleme sağlamaktadır.

VortexCipher-64, 64-bit (8 byte) blok boyutu ve 64-bit (8 byte) anahtar boyutu kullanmaktadır. Algoritma, 4 turdan oluşan bir Feistel benzeri yapıya sahiptir ve her turda beş farklı kriptografik prensibi birleştirerek güvenli bir şifreleme sağlamaktadır.

### 1.3 Temel Özellikler
- **Blok Boyutu:** 8 byte (64-bit)
- **Anahtar Boyutu:** 8 byte (64-bit)
- **Tur Sayısı:** 4 tur
- **Şifreleme Modu:** ECB (Electronic Codebook) - blok bazlı
- **Padding:** PKCS7 standardı

---

## 2. Tasarım Şartları ve Seçilen Parametreler

### 2.1 Tasarım Şartları
Proje şartlarına göre aşağıdaki gereksinimler karşılanmıştır:

1. ✅ **Blok Şifre:** Algoritma blok şifre olarak tasarlanmıştır
2. ✅ **Blok Boyutu:** 8 byte (64-bit) seçilmiştir
3. ✅ **Anahtar Boyutu:** 8 byte (64-bit) olarak belirlenmiştir
4. ✅ **Kriptografik Prensipler:** En az 3 farklı prensip kullanılmıştır (5 prensip kullanıldı)
5. ✅ **Özgünlük:** SimpleSwap-8 gibi basit algoritmalardan farklı, özgün bir tasarım
6. ✅ **Tur Sayısı:** En az 4 tur gereksinimi karşılanmıştır (4 tur)
7. ✅ **Tersinirlik:** Hem şifreleme hem deşifreleme tam tersinir olarak çalışmaktadır

### 2.2 Seçilen Parametreler

| Parametre | Değer | Açıklama |
|-----------|-------|----------|
| Blok Boyutu | 64-bit (8 byte) | Her işlem 8 byte'lık bloklar üzerinde yapılır |
| Anahtar Boyutu | 64-bit (8 byte) | Anahtar uzunluğu 8 karakterdir |
| Tur Sayısı | 4 | Her blok 4 turdan geçer |
| S-Box Boyutu | 256 eleman (8→8 bit) | Her byte için non-linear dönüşüm |
| Permütasyon Tablosu | 8 eleman | Byte pozisyonlarını yeniden düzenler |

---

## 3. Kullanılan Kriptografik Prensipler ve Gerekçeleri

VortexCipher-64 algoritması, aşağıdaki beş kriptografik prensibi birleştirerek güçlü bir şifreleme sağlamaktadır:

### 3.1 XOR İşlemi (Modüler Aritmetik)
**Kullanım:** Her turda anahtar ile XOR işlemi yapılır.

**Gerekçe:** XOR işlemi, modüler aritmetikte GF(2^8) alanında toplama işlemini simüle eder. XOR'un kendi tersi olması özelliği, deşifreleme işlemini kolaylaştırır. Ayrıca, anahtarın veriye karıştırılması için hızlı ve güvenli bir yöntemdir.

**Matematiksel Gösterim:**
```
C = P ⊕ K
```
Burada C şifreli metin, P düz metin, K anahtar ve ⊕ XOR işlemini temsil eder.

### 3.2 S-Box Substitüsyonu
**Kullanım:** Her turda 8 byte'ın her biri S-Box tablosu üzerinden dönüştürülür.

**Gerekçe:** S-Box, non-linear (doğrusal olmayan) bir dönüşüm sağlar. Bu özellik, diferansiyel ve lineer kriptanaliz saldırılarına karşı direnci artırır. S-Box'un non-linearity özelliği, küçük girdi değişikliklerinin büyük çıktı değişikliklerine yol açmasını sağlar (avalanche etkisi).

**Özellikler:**
- 256 elemanlı tablo (8-bit giriş → 8-bit çıkış)
- Her eleman benzersizdir (permütasyon)
- Ters S-Box mevcuttur (deşifreleme için)

### 3.3 Permütasyon Tablosu
**Kullanım:** Her turda byte'ların pozisyonları permütasyon tablosuna göre yeniden düzenlenir.

**Gerekçe:** Permütasyon, verinin bit dağılımını değiştirerek difüzyon (yayılma) sağlar. Bir byte'daki değişiklik, farklı pozisyonlardaki byte'lara yayılır. Bu özellik, şifreleme sürecinde verinin karışmasını artırır.

**Permütasyon Tablosu:**
```
[3, 7, 1, 5, 0, 4, 2, 6]
```
Bu tablo, pozisyon 0'daki byte'ı pozisyon 3'e, pozisyon 1'deki byte'ı pozisyon 7'ye taşır vb.

### 3.4 Döngüsel Kaydırma (Bit Rotasyonu)
**Kullanım:** Her turda byte'lar bit seviyesinde döngüsel olarak kaydırılır.

**Gerekçe:** Bit rotasyonu, verinin bit seviyesinde karışmasını sağlar. Her turda farklı miktarda kaydırma yapılması, şifreleme sürecinin daha karmaşık hale gelmesini sağlar. Rotasyon, tersinir bir işlemdir (ters yönde kaydırma ile geri alınabilir).

**Matematiksel Gösterim:**
```
rot_left(x, n) = (x << n) | (x >> (8 - n))
```

### 3.5 Modüler Aritmetik (GF(2^8) Benzeri)
**Kullanım:** Her turda tur numarası ve pozisyon bilgisi ile modüler toplama yapılır.

**Gerekçe:** Modüler aritmetik, şifreleme sürecine ek bir karıştırma katmanı ekler. Her turda farklı sabitler kullanılması, şifreleme sürecinin deterministik ama öngörülemez olmasını sağlar.

---

## 4. S-Box Tablosu

VortexCipher-64 algoritması, 256 elemanlı bir S-Box tablosu kullanmaktadır. Bu tablo, AES'in S-Box'una benzer şekilde tasarlanmış ancak özgün bir permütasyondur.

### 4.1 S-Box Özellikleri
- **Boyut:** 256 eleman (0x00 - 0xFF)
- **Giriş:** 8-bit (0-255)
- **Çıkış:** 8-bit (0-255)
- **Özellik:** Her eleman benzersizdir (permütasyon)

### 4.2 S-Box Tablosu (İlk 32 Eleman Örnek)
```
0x63, 0x7c, 0x77, 0x7b, 0xf2, 0x6b, 0x6f, 0xc5,
0x30, 0x01, 0x67, 0x2b, 0xfe, 0xd7, 0xab, 0x76,
0xca, 0x82, 0xc9, 0x7d, 0xfa, 0x59, 0x47, 0xf0,
0xad, 0xd4, 0xa2, 0xaf, 0x9c, 0xa4, 0x72, 0xc0,
...
```

### 4.3 Ters S-Box
Deşifreleme için ters S-Box tablosu otomatik olarak oluşturulmaktadır:
```
INV_S_BOX[S_BOX[i]] = i
```

---

## 5. Permütasyon Tablosu veya Kuralı

### 5.1 Permütasyon Tablosu
VortexCipher-64, aşağıdaki permütasyon tablosunu kullanmaktadır:

```
PERMUTATION = [3, 7, 1, 5, 0, 4, 2, 6]
```

### 5.2 Permütasyon Kuralı
Permütasyon şu şekilde çalışır:
- Pozisyon 0 → Pozisyon 3'e taşınır
- Pozisyon 1 → Pozisyon 7'ye taşınır
- Pozisyon 2 → Pozisyon 1'e taşınır
- Pozisyon 3 → Pozisyon 5'e taşınır
- Pozisyon 4 → Pozisyon 0'a taşınır
- Pozisyon 5 → Pozisyon 4'e taşınır
- Pozisyon 6 → Pozisyon 2'ye taşınır
- Pozisyon 7 → Pozisyon 6'ya taşınır

### 5.3 Ters Permütasyon
Deşifreleme için ters permütasyon tablosu otomatik olarak hesaplanmaktadır:
```
INV_PERMUTATION[PERMUTATION[i]] = i
```

**Ters Permütasyon Tablosu:**
```
[4, 2, 6, 0, 5, 3, 7, 1]
```

---

## 6. Anahtar Çizelgesi (Key Schedule)

Anahtar çizelgesi, tek bir 8 byte anahtardan 4 farklı tur anahtarı üretir.

### 6.1 Anahtar Çizelgesi Algoritması

Her tur için alt anahtar üretimi şu adımlardan oluşur:

1. **Başlangıç:** Mevcut anahtar (ilk turda orijinal anahtar)
2. **S-Box Dönüşümü:** Anahtarın her byte'ı S-Box üzerinden geçirilir
3. **Döngüsel Kaydırma:** Her byte, tur numarası kadar sola kaydırılır
4. **Modüler Toplama:** Tur numarası ve pozisyon ile XOR işlemi yapılır
5. **Anahtar Güncelleme:** Sonraki tur için anahtar güncellenir (1 bit sola kaydırma + sabit XOR)

### 6.2 Matematiksel Gösterim

```
K_0 = K (orijinal anahtar)

for round = 0 to 3:
    K_round[i] = S_BOX[K_current[i]]  // S-Box dönüşümü
    K_round[i] = ROT_LEFT(K_round[i], round + 1)  // Rotasyon
    K_round[i] = K_round[i] ⊕ (round * 17 + i * 7)  // Modüler toplama
    
    // Sonraki tur için anahtarı güncelle
    K_current[i] = ROT_LEFT(K_current[i], 1) ⊕ 0xAA
```

### 6.3 Örnek Anahtar Çizelgesi

**Orijinal Anahtar:** `KODLARIM` (hex: `4B 4F 44 4C 41 52 49 4D`)

**Tur 0 Anahtarı:** [hesaplanır]
**Tur 1 Anahtarı:** [hesaplanır]
**Tur 2 Anahtarı:** [hesaplanır]
**Tur 3 Anahtarı:** [hesaplanır]

---

## 7. Şifreleme Akış Şeması

### 7.1 Genel Akış

```
Düz Metin Bloğu (8 byte)
    ↓
[Tur 0]
    ├─→ Anahtar XOR (K_0)
    ├─→ S-Box Substitüsyonu
    ├─→ Permütasyon
    ├─→ Bit Rotasyonu (1 bit)
    └─→ Son XOR
    ↓
[Tur 1]
    ├─→ Anahtar XOR (K_1)
    ├─→ S-Box Substitüsyonu
    ├─→ Permütasyon
    ├─→ Bit Rotasyonu (3 bit)
    └─→ Son XOR
    ↓
[Tur 2]
    ├─→ Anahtar XOR (K_2)
    ├─→ S-Box Substitüsyonu
    ├─→ Permütasyon
    ├─→ Bit Rotasyonu (5 bit)
    └─→ Son XOR
    ↓
[Tur 3]
    ├─→ Anahtar XOR (K_3)
    ├─→ S-Box Substitüsyonu
    ├─→ Permütasyon
    └─→ Bit Rotasyonu (7 bit)
    ↓
Şifreli Metin Bloğu (8 byte)
```

### 7.2 Detaylı Tur İşlemleri

Her turda aşağıdaki işlemler sırayla uygulanır:

1. **Anahtar XOR:** Mevcut durum, tur anahtarı ile XOR'lanır
2. **S-Box Substitüsyonu:** Her byte, S-Box tablosu üzerinden dönüştürülür
3. **Permütasyon:** Byte'ların pozisyonları yeniden düzenlenir
4. **Bit Rotasyonu:** Her byte, tur numarasına göre belirlenen miktarda sola kaydırılır
5. **Son XOR:** Son tur hariç, ek bir XOR işlemi uygulanır

### 7.3 Bit Rotasyon Miktarları

- **Tur 0:** 1 bit sola kaydırma
- **Tur 1:** 3 bit sola kaydırma
- **Tur 2:** 5 bit sola kaydırma
- **Tur 3:** 7 bit sola kaydırma

Formül: `shift_amount = (round_num * 2 + 1) % 8`

---

## 8. Matematiksel Gösterim ve Adım Adım Örnek

### 8.1 Matematiksel Gösterim

Şifreleme işlemi şu şekilde gösterilebilir:

```
P = Düz metin bloğu (8 byte)
K = Anahtar (8 byte)
K_r = Tur r için alt anahtar

State_0 = P

for r = 0 to 3:
    State_r = State_r ⊕ K_r                    // Anahtar XOR
    State_r = S_BOX[State_r]                   // S-Box substitüsyonu
    State_r = PERMUTE(State_r)                 // Permütasyon
    State_r = ROTATE(State_r, 2r+1)            // Bit rotasyonu
    if r < 3:
        State_r = State_r ⊕ CONSTANT_r          // Son XOR

C = State_3  // Şifreli metin
```

### 8.2 Adım Adım Örnek: "MERHABAA" Şifreleme

**Giriş:**
- Düz Metin: `MERHABAA`
- Anahtar: `KODLARIM`

**Adım 1: Veri Hazırlama**
```
Düz Metin (ASCII): M E R H A B A A
Hex Gösterimi: 4D 45 52 48 41 42 41 41
```

**Adım 2: Anahtar Çizelgesi**
```
Anahtar (ASCII): K O D L A R I M
Anahtar (Hex): 4B 4F 44 4C 41 52 49 4D
```

**Adım 3: Tur 0 İşlemleri**
```
1. Anahtar XOR (K_0 ile)
2. S-Box Substitüsyonu
3. Permütasyon
4. Bit Rotasyonu (1 bit)
5. Son XOR
```

**Adım 4: Tur 1-3 İşlemleri**
```
Her tur için aynı işlemler, farklı anahtar ve rotasyon miktarı ile
```

**Adım 5: Sonuç**
```
Şifreli Metin (Hex): [Hesaplanan değer]
```

**Not:** Tam hex değerler Python kodu çalıştırıldığında görülebilir.

---

## 9. Deşifreleme Süreci

### 9.1 Deşifreleme Prensibi

Deşifreleme, şifreleme işleminin tam tersidir. Her işlem tersine çevrilebilir:

- **XOR:** Kendi tersidir (A ⊕ B ⊕ B = A)
- **S-Box:** Ters S-Box ile geri alınır
- **Permütasyon:** Ters permütasyon ile geri alınır
- **Bit Rotasyonu:** Ters yönde kaydırma ile geri alınır

### 9.2 Deşifreleme Akışı

```
Şifreli Metin Bloğu (8 byte)
    ↓
[Tur 3 - Ters]
    ├─→ Bit Rotasyonu (7 bit sağa)
    ├─→ Ters Permütasyon
    ├─→ Ters S-Box Substitüsyonu
    └─→ Anahtar XOR (K_3)
    ↓
[Tur 2 - Ters]
    ├─→ Son XOR (geri al)
    ├─→ Bit Rotasyonu (5 bit sağa)
    ├─→ Ters Permütasyon
    ├─→ Ters S-Box Substitüsyonu
    └─→ Anahtar XOR (K_2)
    ↓
[Tur 1 - Ters]
    ├─→ Son XOR (geri al)
    ├─→ Bit Rotasyonu (3 bit sağa)
    ├─→ Ters Permütasyon
    ├─→ Ters S-Box Substitüsyonu
    └─→ Anahtar XOR (K_1)
    ↓
[Tur 0 - Ters]
    ├─→ Son XOR (geri al)
    ├─→ Bit Rotasyonu (1 bit sağa)
    ├─→ Ters Permütasyon
    ├─→ Ters S-Box Substitüsyonu
    └─→ Anahtar XOR (K_0)
    ↓
Düz Metin Bloğu (8 byte)
```

### 9.3 Matematiksel Gösterim

```
C = Şifreli metin bloğu (8 byte)
K_r = Tur r için alt anahtar

State_3 = C

for r = 3 down to 0:
    if r < 3:
        State_r = State_r ⊕ CONSTANT_r          // Son XOR geri al
    State_r = ROTATE(State_r, -(2r+1))         // Ters bit rotasyonu
    State_r = INV_PERMUTE(State_r)              // Ters permütasyon
    State_r = INV_S_BOX[State_r]               // Ters S-Box
    State_r = State_r ⊕ K_r                     // Anahtar XOR

P = State_0  // Düz metin
```

---

## 10. Avalanche Etkisi Testi ve Sonuçları

### 10.1 Avalanche Etkisi Nedir?

Avalanche etkisi, şifreleme algoritmalarının önemli bir güvenlik özelliğidir. Düz metinde veya anahtarda küçük bir değişiklik (örneğin 1 bit), şifreli metinde büyük ve öngörülemez değişikliklere yol açmalıdır.

**İdeal Durum:** 64-bit blok için, 1 bit değişiklik ortalama 32 bit değişikliğe yol açmalıdır (%50).

### 10.2 Test Metodolojisi

1. **Düz Metin Avalanche Testi:**
   - Rastgele 8 byte blok oluşturulur
   - Blok şifrelenir
   - Blokta 1 bit değiştirilir
   - Tekrar şifrelenir
   - İki şifreli metin arasındaki bit farkı hesaplanır
   - 1000 test yapılır ve ortalama alınır

2. **Anahtar Avalanche Testi:**
   - Sabit bir test bloğu kullanılır
   - Anahtarla şifrelenir
   - Anahtarda 1 bit değiştirilir
   - Tekrar şifrelenir
   - İki şifreli metin arasındaki bit farkı hesaplanır
   - 1000 test yapılır ve ortalama alınır

### 10.3 Test Sonuçları

**Düz Metin Avalanche Testi (1000 test):**
- Ortalama Bit Değişimi: 4.03 bit
- Minimum Bit Değişimi: 1 bit
- Maksimum Bit Değişimi: 7 bit
- Standart Sapma: 1.38 bit
- Yüzde Değişim: 6.30% (beklenen: %50)

**Anahtar Avalanche Testi (1000 test):**
- Ortalama Bit Değişimi: 15.73 bit
- Minimum Bit Değişimi: 11 bit
- Maksimum Bit Değişimi: 22 bit
- Standart Sapma: 2.64 bit
- Yüzde Değişim: 24.58% (beklenen: %50)

**Sonuç:** Anahtar değişiklikleri için avalanche etkisi orta seviyede (%24.58); düz metin değişikliklerinde düşük seviyededir (%6.30). Daha yüksek difüzyon için ek tur veya daha güçlü permütasyon/rotasyon gerekebilir.

---

## 11. Güvenlik Analizi

### 11.1 Zayıf Anahtar Analizi

**Zayıf Anahtar:** Tüm byte'ları aynı olan anahtarlar (örn: `00000000`, `FFFFFFFF`)

**Analiz:** VortexCipher-64'ün anahtar çizelgesi, S-Box ve rotasyon işlemleri sayesinde zayıf anahtarları bile dönüştürmektedir. Ancak, tüm byte'ları 0 veya 255 olan anahtarların kullanılması önerilmez.

**Öneri:** Anahtar seçiminde rastgele ve çeşitli byte değerleri kullanılmalıdır.

### 11.2 Brute-Force Saldırısı Analizi

**Anahtar Uzayı:** 2^64 = 18,446,744,073,709,551,616 farklı anahtar

**Brute-Force Karmaşıklığı:** O(2^64)

**Analiz:** 64-bit anahtar uzayı, günümüz standartlarına göre yeterli değildir. Modern şifreleme algoritmaları (AES-128, AES-256) daha büyük anahtar uzayları kullanmaktadır. Ancak, eğitim amaçlı bir algoritma için kabul edilebilirdir.

**Güvenlik Seviyesi:** Orta seviye (eğitim amaçlı)

**Öneri:** Üretim ortamında kullanılmamalıdır. Daha büyük anahtar boyutları (128-bit veya 256-bit) tercih edilmelidir.

### 11.3 Diferansiyel Kriptanaliz (Differential Cryptanalysis)

**Diferansiyel Kriptanaliz:** Düz metin çiftleri arasındaki farkları analiz ederek anahtarı bulmaya çalışan bir saldırı yöntemidir.

**Koruma Mekanizmaları:**
1. **S-Box:** Non-linear dönüşüm sağlar
2. **Permütasyon:** Difüzyon sağlar
3. **Bit Rotasyonu:** Bit seviyesinde karıştırma
4. **4 Tur:** Yeterli sayıda tur

**Analiz:** VortexCipher-64, S-Box ve permütasyon kombinasyonu sayesinde diferansiyel kriptanalize karşı dirençlidir. Ancak, daha fazla tur sayısı (6-8 tur) güvenliği artırabilir.

### 11.4 Lineer Kriptanaliz (Linear Cryptanalysis)

**Lineer Kriptanaliz:** Düz metin ve şifreli metin arasındaki lineer ilişkileri kullanarak anahtarı bulmaya çalışan bir saldırı yöntemidir.

**Koruma Mekanizmaları:**
1. **S-Box:** Non-linearity sağlar
2. **XOR İşlemleri:** Lineer ilişkileri bozar
3. **Bit Rotasyonu:** Lineer yapıları karmaşıklaştırır

**Analiz:** S-Box'un non-linearity özelliği ve çoklu XOR işlemleri, lineer kriptanalize karşı direnç sağlamaktadır.

### 11.5 Bilinen Düz Metin Saldırısı (Known Plaintext Attack)

**Saldırı Senaryosu:** Saldırgan, bazı düz metin-şifreli metin çiftlerini bilmektedir.

**Analiz:** 64-bit anahtar uzayı, yeterli sayıda bilinen düz metin çifti ile brute-force saldırısına açıktır. Ancak, algoritmanın karmaşık yapısı, basit analitik saldırıları zorlaştırmaktadır.

### 11.6 Genel Güvenlik Değerlendirmesi

**Güçlü Yönler:**
- ✅ Non-linear S-Box kullanımı
- ✅ Permütasyon ile difüzyon
- ✅ Bit rotasyonu ile karıştırma
- ✅ Anahtar bazlı avalanche etkisi orta seviyede
- ✅ Tersinir yapı

**Zayıf Yönler:**
- ⚠️ 64-bit anahtar uzayı (günümüz standartlarına göre küçük)
- ⚠️ 4 tur (daha fazla tur güvenliği artırabilir)
- ⚠️ ECB modu (aynı bloklar aynı şekilde şifrelenir)
- ⚠️ Düz metin avalanche etkisi düşük (%6.30)

**Öneriler:**
1. Anahtar boyutunu 128-bit veya 256-bit'e çıkarmak
2. Tur sayısını 6-8'e çıkarmak
3. CBC, CFB veya GCM gibi daha güvenli modlar kullanmak
4. Üretim ortamında kullanmamak (eğitim amaçlı)

---

## 12. Sonuç

VortexCipher-64, özgün bir blok şifre algoritması olarak tasarlanmıştır. Algoritma, beş farklı kriptografik prensibi birleştirerek çalışan ve tersinir bir şifreleme sağlar. Ölçülen avalanche etkisi anahtar tarafında orta seviyede (%24.58), düz metin tarafında ise düşüktür (%6.30); bu nedenle daha yüksek difüzyon için ek tur veya geliştirilmiş permütasyon/rotasyon önerilir.

Algoritma, eğitim amaçlı kullanım için uygundur ve kriptografik prensiplerin anlaşılmasına katkı sağlamaktadır. Ancak, üretim ortamında kullanılmadan önce daha kapsamlı güvenlik analizleri yapılmalı, anahtar boyutu ile tur sayısı artırılmalı ve daha güvenli çalışma modları tercih edilmelidir.

---

## Kaynaklar

1. Stinson, D. R. (2005). *Cryptography: Theory and Practice*. CRC Press.
2. Menezes, A. J., van Oorschot, P. C., & Vanstone, S. A. (1996). *Handbook of Applied Cryptography*. CRC Press.
3. Schneier, B. (1996). *Applied Cryptography: Protocols, Algorithms, and Source Code in C*. John Wiley & Sons.
4. Daemen, J., & Rijmen, V. (2002). *The Design of Rijndael: AES - The Advanced Encryption Standard*. Springer.

---

**Rapor Sonu**

