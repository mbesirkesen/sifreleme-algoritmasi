"""
VortexCipher-64 Kapsamlı Test Senaryosu
"""

from vortexcipher64 import encrypt, decrypt, VortexCipher64
import binascii


def test_basic_encryption_decryption():
    """Temel şifreleme ve deşifreleme testi"""
    print("=" * 70)
    print("TEST 1: Temel Şifreleme ve Deşifreleme")
    print("=" * 70)
    
    plaintext = "MERHABAA"
    key = "KODLARIM"
    
    print(f"Düz Metin: {plaintext}")
    print(f"Anahtar: {key}")
    
    # Şifreleme
    ciphertext = encrypt(plaintext, key)
    print(f"\nŞifreli Metin (hex): {ciphertext.hex().upper()}")
    print(f"Şifreli Metin (bytes): {len(ciphertext)} byte")
    
    # Deşifreleme
    decrypted = decrypt(ciphertext, key)
    print(f"\nDeşifrelenmiş Metin: {decrypted}")
    
    # Doğrulama
    assert decrypted == plaintext, "Deşifreleme başarısız!"
    print("\n✓ TEST BAŞARILI: Şifreleme ve deşifreleme doğru çalışıyor!")
    print()


def test_different_texts():
    """Farklı metinlerle test"""
    print("=" * 70)
    print("TEST 2: Farklı Metinlerle Test")
    print("=" * 70)
    
    test_cases = [
        ("HELLO", "KODLARIM"),
        ("TEST123", "KODLARIM"),
        ("ABCDEFGH", "KODLARIM"),  # Tam 8 karakter
        ("A", "KODLARIM"),  # Kısa metin (padding testi)
        ("MERHABA DUNYA", "KODLARIM"),  # Uzun metin
    ]
    
    for plaintext, key in test_cases:
        ciphertext = encrypt(plaintext, key)
        decrypted = decrypt(ciphertext, key)
        
        assert decrypted == plaintext, f"Test başarısız: {plaintext}"
        print(f"✓ '{plaintext}' → Şifrelendi ve deşifrelendi")
    
    print("\n✓ TÜM TESTLER BAŞARILI!")
    print()


def test_different_keys():
    """Farklı anahtarlarla test"""
    print("=" * 70)
    print("TEST 3: Farklı Anahtarlarla Test")
    print("=" * 70)
    
    plaintext = "MERHABAA"
    keys = ["KODLARIM", "12345678", "ABCDEFGH", "SECRETK"]
    
    for key in keys:
        if len(key) < 8:
            key = key.ljust(8, 'X')
        
        ciphertext = encrypt(plaintext, key)
        decrypted = decrypt(ciphertext, key)
        
        assert decrypted == plaintext, f"Test başarısız: {key}"
        print(f"✓ Anahtar '{key}' ile şifreleme/deşifreleme başarılı")
    
    print("\n✓ TÜM TESTLER BAŞARILI!")
    print()


def test_block_level():
    """Blok seviyesinde test"""
    print("=" * 70)
    print("TEST 4: Blok Seviyesinde Test")
    print("=" * 70)
    
    key = b"KODLARIM"
    cipher = VortexCipher64(key)
    
    # Test bloğu
    test_block = b"MERHABAA"
    
    print(f"Test Bloğu: {test_block.hex().upper()}")
    
    # Şifreleme
    encrypted = cipher.encrypt_block(test_block)
    print(f"Şifreli Blok: {encrypted.hex().upper()}")
    
    # Deşifreleme
    decrypted = cipher.decrypt_block(encrypted)
    print(f"Deşifrelenmiş Blok: {decrypted.hex().upper()}")
    
    assert decrypted == test_block, "Blok seviyesinde test başarısız!"
    print("\n✓ TEST BAŞARILI: Blok seviyesinde şifreleme/deşifreleme doğru!")
    print()


def test_avalanche_effect():
    """Basit avalanche etkisi testi"""
    print("=" * 70)
    print("TEST 5: Avalanche Etkisi (Basit Test)")
    print("=" * 70)
    
    key = b"KODLARIM"
    cipher = VortexCipher64(key)
    
    # Orijinal blok
    original_block = b"MERHABAA"
    original_cipher = cipher.encrypt_block(original_block)
    
    print(f"Orijinal Blok: {original_block.hex().upper()}")
    print(f"Orijinal Şifreli: {original_cipher.hex().upper()}")
    
    # 1 bit değiştir (ilk byte'ın ilk biti)
    modified_block = bytearray(original_block)
    modified_block[0] ^= 0x01  # İlk biti değiştir
    modified_block = bytes(modified_block)
    
    modified_cipher = cipher.encrypt_block(modified_block)
    
    print(f"\nDeğiştirilmiş Blok: {modified_block.hex().upper()}")
    print(f"Değiştirilmiş Şifreli: {modified_cipher.hex().upper()}")
    
    # Bit farkını hesapla
    bit_diff = sum(bin(b1 ^ b2).count('1') for b1, b2 in zip(original_cipher, modified_cipher))
    
    print(f"\nBit Farkı: {bit_diff} bit / 64 bit")
    print(f"Yüzde Değişim: {(bit_diff/64)*100:.2f}%")
    print(f"İdeal Değer: 32 bit (%50)")
    
    if bit_diff > 20:  # En az 20 bit değişmeli
        print("\n✓ TEST BAŞARILI: Avalanche etkisi görülüyor!")
    else:
        print("\n⚠ UYARI: Avalanche etkisi beklenenden düşük")
    
    print()


if __name__ == "__main__":
    print("\n" + "=" * 70)
    print("VortexCipher-64 Kapsamlı Test Süiti")
    print("=" * 70 + "\n")
    
    import sys

    try:
        test_basic_encryption_decryption()
        test_different_texts()
        test_different_keys()
        test_block_level()
        test_avalanche_effect()

        print("=" * 70)
        print("TÜM TESTLER TAMAMLANDI!")
        print("=" * 70)

    except AssertionError as e:
        print(f"\n✗ TEST HATASI: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ BEKLENMEYEN HATA: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

