"""
VortexCipher-64 Avalanche Etkisi Testi

Avalanche etkisi: Düz metinde veya anahtarda 1 bit değişiklik olduğunda,
şifreli metinde ortalama kaç bit değiştiğini ölçer.

İdeal durum: 64-bit blok için ortalama 32 bit değişmeli (50%)
"""

from vortexcipher64 import VortexCipher64
import random


def hamming_distance(bytes1: bytes, bytes2: bytes) -> int:
    """
    İki byte dizisi arasındaki Hamming mesafesini (farklı bit sayısını) hesaplar
    
    Args:
        bytes1: İlk byte dizisi
        bytes2: İkinci byte dizisi
        
    Returns:
        Toplam farklı bit sayısı
    """
    if len(bytes1) != len(bytes2):
        raise ValueError("Byte dizileri aynı uzunlukta olmalıdır")
    
    distance = 0
    for b1, b2 in zip(bytes1, bytes2):
        # XOR işlemi ile farklı bitleri bul
        xor_result = b1 ^ b2
        # Bit sayısını say
        distance += bin(xor_result).count('1')
    
    return distance


def avalanche_test_plaintext(num_tests: int = 1000) -> dict:
    """
    Düz metinde 1 bit değişikliğinin avalanche etkisini test eder
    
    Args:
        num_tests: Test sayısı
        
    Returns:
        İstatistikler sözlüğü
    """
    print("Düz Metin Avalanche Testi Başlatılıyor...")
    print(f"Test Sayısı: {num_tests}\n")
    
    key = b"KODLARIM"  # Sabit anahtar
    cipher = VortexCipher64(key)
    
    bit_changes = []
    
    for test_num in range(num_tests):
        # Rastgele 8 byte blok oluştur
        original_block = bytes([random.randint(0, 255) for _ in range(8)])
        
        # Şifrele
        original_ciphertext = cipher.encrypt_block(original_block)
        
        # 1 bit değiştir (rastgele pozisyonda)
        modified_block = bytearray(original_block)
        byte_pos = random.randint(0, 7)
        bit_pos = random.randint(0, 7)
        modified_block[byte_pos] ^= (1 << bit_pos)
        modified_block = bytes(modified_block)
        
        # Değiştirilmiş bloğu şifrele
        modified_ciphertext = cipher.encrypt_block(modified_block)
        
        # Bit farkını hesapla
        bit_diff = hamming_distance(original_ciphertext, modified_ciphertext)
        bit_changes.append(bit_diff)
        
        if (test_num + 1) % 100 == 0:
            avg_so_far = sum(bit_changes) / len(bit_changes)
            print(f"Test {test_num + 1}/{num_tests} - Ortalama bit değişimi: {avg_so_far:.2f}")
    
    # İstatistikler
    avg_bits = sum(bit_changes) / len(bit_changes)
    min_bits = min(bit_changes)
    max_bits = max(bit_changes)
    
    # Standart sapma
    variance = sum((x - avg_bits) ** 2 for x in bit_changes) / len(bit_changes)
    std_dev = variance ** 0.5
    
    results = {
        'average': avg_bits,
        'min': min_bits,
        'max': max_bits,
        'std_dev': std_dev,
        'percentage': (avg_bits / 64) * 100,  # 64-bit blok için yüzde
        'all_changes': bit_changes
    }
    
    return results


def avalanche_test_key(num_tests: int = 1000) -> dict:
    """
    Anahtarda 1 bit değişikliğinin avalanche etkisini test eder
    
    Args:
        num_tests: Test sayısı
        
    Returns:
        İstatistikler sözlüğü
    """
    print("\nAnahtar Avalanche Testi Başlatılıyor...")
    print(f"Test Sayısı: {num_tests}\n")
    
    original_key = b"KODLARIM"
    original_cipher = VortexCipher64(original_key)
    
    # Sabit test bloğu
    test_block = b"MERHABAA"
    original_ciphertext = original_cipher.encrypt_block(test_block)
    
    bit_changes = []
    
    for test_num in range(num_tests):
        # Anahtarda 1 bit değiştir
        modified_key = bytearray(original_key)
        byte_pos = random.randint(0, 7)
        bit_pos = random.randint(0, 7)
        modified_key[byte_pos] ^= (1 << bit_pos)
        modified_key = bytes(modified_key)
        
        # Yeni anahtar ile şifrele
        modified_cipher = VortexCipher64(modified_key)
        modified_ciphertext = modified_cipher.encrypt_block(test_block)
        
        # Bit farkını hesapla
        bit_diff = hamming_distance(original_ciphertext, modified_ciphertext)
        bit_changes.append(bit_diff)
        
        if (test_num + 1) % 100 == 0:
            avg_so_far = sum(bit_changes) / len(bit_changes)
            print(f"Test {test_num + 1}/{num_tests} - Ortalama bit değişimi: {avg_so_far:.2f}")
    
    # İstatistikler
    avg_bits = sum(bit_changes) / len(bit_changes)
    min_bits = min(bit_changes)
    max_bits = max(bit_changes)
    
    # Standart sapma
    variance = sum((x - avg_bits) ** 2 for x in bit_changes) / len(bit_changes)
    std_dev = variance ** 0.5
    
    results = {
        'average': avg_bits,
        'min': min_bits,
        'max': max_bits,
        'std_dev': std_dev,
        'percentage': (avg_bits / 64) * 100,  # 64-bit blok için yüzde
        'all_changes': bit_changes
    }
    
    return results


if __name__ == "__main__":
    print("=" * 70)
    print("VortexCipher-64 Avalanche Etkisi Testi")
    print("=" * 70)
    
    # Düz metin avalanche testi
    plaintext_results = avalanche_test_plaintext(num_tests=1000)
    
    print("\n" + "-" * 70)
    print("DÜZ METİN AVALANCHE TESTİ SONUÇLARI")
    print("-" * 70)
    print(f"Ortalama Bit Değişimi: {plaintext_results['average']:.2f} bit")
    print(f"Minimum Bit Değişimi: {plaintext_results['min']} bit")
    print(f"Maksimum Bit Değişimi: {plaintext_results['max']} bit")
    print(f"Standart Sapma: {plaintext_results['std_dev']:.2f} bit")
    print(f"Yüzde Değişim: {plaintext_results['percentage']:.2f}%")
    print(f"İdeal Değer (64-bit için): 32 bit (%50)")
    
    # Anahtar avalanche testi
    key_results = avalanche_test_key(num_tests=1000)
    
    print("\n" + "-" * 70)
    print("ANAHTAR AVALANCHE TESTİ SONUÇLARI")
    print("-" * 70)
    print(f"Ortalama Bit Değişimi: {key_results['average']:.2f} bit")
    print(f"Minimum Bit Değişimi: {key_results['min']} bit")
    print(f"Maksimum Bit Değişimi: {key_results['max']} bit")
    print(f"Standart Sapma: {key_results['std_dev']:.2f} bit")
    print(f"Yüzde Değişim: {key_results['percentage']:.2f}%")
    print(f"İdeal Değer (64-bit için): 32 bit (%50)")
    
    print("\n" + "=" * 70)
    print("Test Tamamlandı!")
    print("=" * 70)

