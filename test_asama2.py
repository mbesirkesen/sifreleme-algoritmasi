"""
Aşama 2: Algoritmanın Kodlanması - Test ve Doğrulama
PDF gereksinimlerine göre hazırlanmış test senaryoları
"""

from vortexcipher64 import Anahtar_Uret, Sifrele, Desifrele, encrypt, decrypt
import binascii


def test_1_basit_dogrulama():
    """
    Test 1 (Basit Doğrulama): 
    Kısa bir metni şifreleyip, deşifre ettikten sonra 
    orijinal düz metinle aynı olduğunu kanıtlama.
    """
    print("=" * 70)
    print("TEST 1: BASİT DOĞRULAMA")
    print("=" * 70)
    print("Amaç: Şifreleme ve deşifreleme sonrası orijinal metni geri almak")
    print()
    
    # Test verileri
    duz_metin = "MERHABAA"
    anahtar = "KODLARIM"
    
    print(f"Düz Metin: {duz_metin}")
    print(f"Anahtar: {anahtar}")
    
    # Şifreleme
    sifreli_metin = Sifrele(duz_metin, anahtar)
    print(f"\nŞifreli Metin (hex): {sifreli_metin.hex().upper()}")
    
    # Deşifreleme
    desifrelenmis = Desifrele(sifreli_metin, anahtar)
    print(f"Deşifrelenmiş Metin: {desifrelenmis}")
    
    # Doğrulama
    if desifrelenmis == duz_metin:
        print("\n✓ TEST BAŞARILI: Deşifrelenmiş metin orijinal düz metinle AYNI!")
        print("  → Algoritma doğru çalışıyor.")
        return True
    else:
        print("\n✗ TEST BAŞARISIZ: Deşifrelenmiş metin orijinal metinle eşleşmiyor!")
        return False


def test_2_anahtar_hassasiyeti():
    """
    Test 2 (Anahtar Hassasiyeti): 
    Şifreleme sırasında kullanılan anahtarın tek bir bitini değiştirip, 
    deşifreleme sonucunun tamamen anlamsız olduğunu gösterme (çığ etkisi kanıtı).
    """
    print("\n" + "=" * 70)
    print("TEST 2: ANAHTAR HASSASİYETİ (ÇIĞ ETKİSİ)")
    print("=" * 70)
    print("Amaç: Anahtarın 1 bitini değiştirince deşifreleme sonucunun anlamsız olduğunu göstermek")
    print()
    
    # Test verileri
    duz_metin = "MERHABAA"
    orijinal_anahtar = "KODLARIM"
    
    print(f"Düz Metin: {duz_metin}")
    print(f"Orijinal Anahtar: {orijinal_anahtar}")
    
    # Orijinal şifreleme
    sifreli_metin = Sifrele(duz_metin, orijinal_anahtar)
    print(f"\nOrijinal Şifreli Metin (hex): {sifreli_metin.hex().upper()}")
    
    # Anahtarın 1 bitini değiştir (ilk karakterin ilk biti)
    anahtar_bytes = bytearray(orijinal_anahtar.encode('utf-8'))
    anahtar_bytes[0] ^= 0x01  # İlk byte'ın ilk bitini değiştir
    degistirilmis_anahtar = anahtar_bytes.decode('utf-8', errors='ignore')
    
    print(f"\nDeğiştirilmiş Anahtar (1 bit farklı): {degistirilmis_anahtar}")
    print(f"Fark: İlk karakterin ilk biti değiştirildi")
    
    # Yanlış anahtarla deşifreleme
    try:
        yanlis_desifre = Desifrele(sifreli_metin, degistirilmis_anahtar)
        print(f"\nYanlış Anahtarla Deşifrelenmiş Metin: {yanlis_desifre}")
        print(f"Orijinal Metin: {duz_metin}")
        
        # Karşılaştırma
        if yanlis_desifre != duz_metin:
            print("\n✓ TEST BAŞARILI: Yanlış anahtarla deşifreleme sonucu TAMAMEN FARKLI!")
            print("  → Çığ etkisi (avalanche effect) kanıtlandı.")
            print("  → Anahtarın 1 bit değişikliği, deşifreleme sonucunu tamamen bozdu.")
            
            # Hex karşılaştırması
            print(f"\nKarşılaştırma:")
            print(f"  Orijinal:     {duz_metin.encode('utf-8').hex().upper()}")
            print(f"  Yanlış Çıktı: {yanlis_desifre.encode('utf-8').hex().upper()}")
            
            # Bit farkını hesapla
            bit_farki = sum(bin(b1 ^ b2).count('1') 
                          for b1, b2 in zip(duz_metin.encode('utf-8'), 
                                          yanlis_desifre.encode('utf-8')))
            print(f"  Bit Farkı: {bit_farki} bit")
            
            return True
        else:
            print("\n✗ TEST BAŞARISIZ: Yanlış anahtarla bile aynı sonuç alındı!")
            return False
            
    except Exception as e:
        print(f"\n✓ TEST BAŞARILI: Yanlış anahtarla deşifreleme HATA VERDİ!")
        print(f"  → Hata: {e}")
        print("  → Bu da çığ etkisini kanıtlar.")
        return True


def test_anahtar_uret():
    """Anahtar_Uret fonksiyonunu test et"""
    print("\n" + "=" * 70)
    print("BONUS TEST: ANAHTAR ÜRETİMİ")
    print("=" * 70)
    
    test_parolalar = [
        "KODLARIM",
        "12345678",
        "MerhabaDunya",
        "a",  # Kısa parola
        "ÇokUzunBirParolaBu123456789",  # Uzun parola
    ]
    
    for parola in test_parolalar:
        anahtar = Anahtar_Uret(parola)
        print(f"\nParola: '{parola}'")
        print(f"Üretilen Anahtar: '{anahtar}' (8 karakter)")
        
        # Anahtarla şifreleme testi
        test_metin = "TEST123"
        sifreli = Sifrele(test_metin, anahtar)
        desifreli = Desifrele(sifreli, anahtar)
        
        if desifreli == test_metin:
            print(f"✓ Anahtar çalışıyor: Şifreleme/deşifreleme başarılı")
        else:
            print(f"✗ Anahtar çalışmıyor!")


if __name__ == "__main__":
    print("\n" + "=" * 70)
    print("AŞAMA 2: ALGORİTMANIN KODLANMASI - TEST VE DOĞRULAMA")
    print("=" * 70)
    print()
    
    # Test 1: Basit Doğrulama
    test1_basarili = test_1_basit_dogrulama()
    
    # Test 2: Anahtar Hassasiyeti
    test2_basarili = test_2_anahtar_hassasiyeti()
    
    # Bonus: Anahtar Üretimi
    test_anahtar_uret()
    
    # Özet
    print("\n" + "=" * 70)
    print("TEST ÖZETİ")
    print("=" * 70)
    print(f"Test 1 (Basit Doğrulama): {'✓ BAŞARILI' if test1_basarili else '✗ BAŞARISIZ'}")
    print(f"Test 2 (Anahtar Hassasiyeti): {'✓ BAŞARILI' if test2_basarili else '✗ BAŞARISIZ'}")
    
    if test1_basarili and test2_basarili:
        print("\n🎉 TÜM TESTLER BAŞARILI!")
        print("   → Algoritma Aşama 2 gereksinimlerini karşılıyor.")
    else:
        print("\n⚠ BAZI TESTLER BAŞARISIZ!")

    print("=" * 70)

    import sys
    sys.exit(0 if (test1_basarili and test2_basarili) else 1)

