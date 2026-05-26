"""
VortexCipher-64: Özgün Blok Şifre Algoritması
Blok Boyutu: 8 byte (64-bit)
Anahtar Boyutu: 8 byte (64-bit)
Tur Sayısı: 4 tur

Kriptografik Prensipler:
1. XOR işlemi
2. Özel S-Box tablosu (8-bit → 8-bit)
3. Permütasyon tablosu
4. Döngüsel kaydırma (bit rotasyonu)
5. Modüler aritmetik (GF(2^8) benzeri)
"""

import struct
from typing import List, Tuple


class VortexCipher64:
    """
    VortexCipher-64 Blok Şifre Algoritması
    
    Algoritma, her turda şu işlemleri uygular:
    1. Anahtar XOR
    2. S-Box substitüsyonu
    3. Permütasyon
    4. Döngüsel kaydırma
    5. Modüler toplama
    """
    
    # Özel S-Box: 8-bit giriş → 8-bit çıkış
    # Non-linear dönüşüm için tasarlandı
    S_BOX = [
        0x63, 0x7c, 0x77, 0x7b, 0xf2, 0x6b, 0x6f, 0xc5, 0x30, 0x01, 0x67, 0x2b, 0xfe, 0xd7, 0xab, 0x76,
        0xca, 0x82, 0xc9, 0x7d, 0xfa, 0x59, 0x47, 0xf0, 0xad, 0xd4, 0xa2, 0xaf, 0x9c, 0xa4, 0x72, 0xc0,
        0xb7, 0xfd, 0x93, 0x26, 0x36, 0x3f, 0xf7, 0xcc, 0x34, 0xa5, 0xe5, 0xf1, 0x71, 0xd8, 0x31, 0x15,
        0x04, 0xc7, 0x23, 0xc3, 0x18, 0x96, 0x05, 0x9a, 0x07, 0x12, 0x80, 0xe2, 0xeb, 0x27, 0xb2, 0x75,
        0x09, 0x83, 0x2c, 0x1a, 0x1b, 0x6e, 0x5a, 0xa0, 0x52, 0x3b, 0xd6, 0xb3, 0x29, 0xe3, 0x2f, 0x84,
        0x53, 0xd1, 0x00, 0xed, 0x20, 0xfc, 0xb1, 0x5b, 0x6a, 0xcb, 0xbe, 0x39, 0x4a, 0x4c, 0x58, 0xcf,
        0xd0, 0xef, 0xaa, 0xfb, 0x43, 0x4d, 0x33, 0x85, 0x45, 0xf9, 0x02, 0x7f, 0x50, 0x3c, 0x9f, 0xa8,
        0x51, 0xa3, 0x40, 0x8f, 0x92, 0x9d, 0x38, 0xf5, 0xbc, 0xb6, 0xda, 0x21, 0x10, 0xff, 0xf3, 0xd2,
        0xcd, 0x0c, 0x13, 0xec, 0x5f, 0x97, 0x44, 0x17, 0xc4, 0xa7, 0x7e, 0x3d, 0x64, 0x5d, 0x19, 0x73,
        0x60, 0x81, 0x4f, 0xdc, 0x22, 0x2a, 0x90, 0x88, 0x46, 0xee, 0xb8, 0x14, 0xde, 0x5e, 0x0b, 0xdb,
        0xe0, 0x32, 0x3a, 0x0a, 0x49, 0x06, 0x24, 0x5c, 0xc2, 0xd3, 0xac, 0x62, 0x91, 0x95, 0xe4, 0x79,
        0xe7, 0xc8, 0x37, 0x6d, 0x8d, 0xd5, 0x4e, 0xa9, 0x6c, 0x56, 0xf4, 0xea, 0x65, 0x7a, 0xae, 0x08,
        0xba, 0x78, 0x25, 0x2e, 0x1c, 0xa6, 0xb4, 0xc6, 0xe8, 0xdd, 0x74, 0x1f, 0x4b, 0xbd, 0x8b, 0x8a,
        0x70, 0x3e, 0xb5, 0x66, 0x48, 0x03, 0xf6, 0x0e, 0x61, 0x35, 0x57, 0xb9, 0x86, 0xc1, 0x1d, 0x9e,
        0xe1, 0xf8, 0x98, 0x11, 0x69, 0xd9, 0x8e, 0x94, 0x9b, 0x1e, 0x87, 0xe9, 0xce, 0x55, 0x28, 0xdf,
        0x8c, 0xa1, 0x89, 0x0d, 0xbf, 0xe6, 0x42, 0x68, 0x41, 0x99, 0x2d, 0x0f, 0xb0, 0x54, 0xbb, 0x16
    ]
    
    # Ters S-Box: Deşifreleme için
    INV_S_BOX = [0] * 256
    for i in range(256):
        INV_S_BOX[S_BOX[i]] = i
    
    # Permütasyon tablosu: 8 byte'ı yeniden düzenler
    # Her byte'ın pozisyonunu değiştirir
    PERMUTATION = [3, 7, 1, 5, 0, 4, 2, 6]  # Pozisyonlar
    
    # Ters permütasyon tablosu
    INV_PERMUTATION = [0] * 8
    for i in range(8):
        INV_PERMUTATION[PERMUTATION[i]] = i
    
    # Tur sayısı
    NUM_ROUNDS = 4
    
    def __init__(self, key: bytes):
        """
        Anahtar ile VortexCipher-64 başlatıcı
        
        Args:
            key: 8 byte anahtar
        """
        if len(key) != 8:
            raise ValueError("Anahtar tam olarak 8 byte olmalıdır")
        self.key = key
        self.round_keys = self._key_schedule()
    
    def _key_schedule(self) -> List[bytes]:
        """
        Anahtar çizelgesi: Her tur için farklı alt anahtar üretir
        
        Returns:
            Her tur için 8 byte alt anahtar listesi
        """
        round_keys = []
        current_key = bytearray(self.key)
        
        for round_num in range(self.NUM_ROUNDS):
            # Her tur için anahtarı dönüştür
            round_key = bytearray(8)
            
            # Anahtarın her byte'ını S-Box ile dönüştür
            for i in range(8):
                round_key[i] = self.S_BOX[current_key[i]]
            
            # Döngüsel kaydırma: Her byte'ı tur numarası kadar sola kaydır
            shift_amount = (round_num + 1) % 8
            for i in range(8):
                round_key[i] = ((round_key[i] << shift_amount) | 
                               (round_key[i] >> (8 - shift_amount))) & 0xFF
            
            # Modüler toplama: Tur numarası ile XOR
            for i in range(8):
                round_key[i] ^= (round_num * 17 + i * 7) & 0xFF
            
            round_keys.append(bytes(round_key))
            
            # Sonraki tur için anahtarı güncelle
            for i in range(8):
                current_key[i] = ((current_key[i] << 1) | 
                                 (current_key[i] >> 7)) & 0xFF
                current_key[i] ^= 0xAA  # Sabit XOR
            
        return round_keys
    
    def _substitute(self, data: bytearray, inverse: bool = False) -> bytearray:
        """
        S-Box substitüsyonu
        
        Args:
            data: 8 byte veri
            inverse: True ise ters S-Box kullanılır
            
        Returns:
            S-Box ile dönüştürülmüş veri
        """
        sbox = self.INV_S_BOX if inverse else self.S_BOX
        result = bytearray(8)
        for i in range(8):
            result[i] = sbox[data[i]]
        return result
    
    def _permute(self, data: bytearray, inverse: bool = False) -> bytearray:
        """
        Permütasyon işlemi
        
        Args:
            data: 8 byte veri
            inverse: True ise ters permütasyon uygulanır
            
        Returns:
            Permütasyon uygulanmış veri
        """
        perm_table = self.INV_PERMUTATION if inverse else self.PERMUTATION
        result = bytearray(8)
        for i in range(8):
            result[i] = data[perm_table[i]]
        return result
    
    def _rotate_bits(self, data: bytearray, shift: int, inverse: bool = False) -> bytearray:
        """
        Döngüsel bit kaydırma (rotasyon)
        
        Args:
            data: 8 byte veri
            shift: Kaydırma miktarı
            inverse: True ise ters yönde kaydırır
            
        Returns:
            Rotasyon uygulanmış veri
        """
        result = bytearray(data)
        # Ters rotasyon için: sağa kaydırma = sola (8-shift) kaydırma
        if inverse:
            shift = 8 - shift
        
        shift = shift % 8  # 0-7 aralığına normalize et
        
        for i in range(8):
            result[i] = ((result[i] << shift) | (result[i] >> (8 - shift))) & 0xFF
        
        return result
    
    def _modular_add(self, data: bytearray, round_key: bytes, inverse: bool = False) -> bytearray:
        """
        Modüler aritmetik toplama (GF(2^8) benzeri)
        XOR kullanarak modüler toplama simüle eder
        
        Args:
            data: 8 byte veri
            round_key: Tur anahtarı
            inverse: True ise çıkarma (aynı XOR)
            
        Returns:
            Modüler toplama sonucu
        """
        result = bytearray(8)
        for i in range(8):
            if inverse:
                # Deşifreleme: XOR ile çıkarma (XOR kendi tersidir)
                result[i] = data[i] ^ round_key[i]
            else:
                # Şifreleme: XOR ile toplama
                result[i] = data[i] ^ round_key[i]
        return result
    
    def encrypt_block(self, block: bytes) -> bytes:
        """
        Tek bir 8 byte bloğu şifreler
        
        Args:
            block: 8 byte düz metin bloğu
            
        Returns:
            8 byte şifreli metin bloğu
        """
        if len(block) != 8:
            raise ValueError("Blok tam olarak 8 byte olmalıdır")
        
        state = bytearray(block)
        
        # 4 tur şifreleme
        for round_num in range(self.NUM_ROUNDS):
            # 1. Anahtar XOR (modüler toplama)
            state = self._modular_add(state, self.round_keys[round_num])
            
            # 2. S-Box substitüsyonu
            state = self._substitute(state)
            
            # 3. Permütasyon
            state = self._permute(state)
            
            # 4. Döngüsel kaydırma (her turda farklı miktar)
            shift_amount = (round_num * 2 + 1) % 8
            state = self._rotate_bits(state, shift_amount)
            
            # 5. Son XOR (Feistel benzeri)
            if round_num < self.NUM_ROUNDS - 1:
                for i in range(8):
                    state[i] ^= (round_num * 31 + i * 11) & 0xFF
        
        return bytes(state)
    
    def decrypt_block(self, block: bytes) -> bytes:
        """
        Tek bir 8 byte bloğu deşifreler
        
        Args:
            block: 8 byte şifreli metin bloğu
            
        Returns:
            8 byte düz metin bloğu
        """
        if len(block) != 8:
            raise ValueError("Blok tam olarak 8 byte olmalıdır")
        
        state = bytearray(block)
        
        # 4 tur deşifreleme (ters sırada)
        for round_num in range(self.NUM_ROUNDS - 1, -1, -1):
            # Son XOR'u geri al
            if round_num < self.NUM_ROUNDS - 1:
                for i in range(8):
                    state[i] ^= (round_num * 31 + i * 11) & 0xFF
            
            # Döngüsel kaydırma tersi
            shift_amount = (round_num * 2 + 1) % 8
            state = self._rotate_bits(state, shift_amount, inverse=True)
            
            # Permütasyon tersi
            state = self._permute(state, inverse=True)
            
            # S-Box tersi
            state = self._substitute(state, inverse=True)
            
            # Anahtar XOR tersi
            state = self._modular_add(state, self.round_keys[round_num], inverse=True)
        
        return bytes(state)


def pkcs7_pad(data: bytes, block_size: int = 8) -> bytes:
    """
    PKCS7 padding ekler
    
    Args:
        data: Padding eklenecek veri
        block_size: Blok boyutu (varsayılan 8)
        
    Returns:
        Padding eklenmiş veri
    """
    padding_length = block_size - (len(data) % block_size)
    padding = bytes([padding_length] * padding_length)
    return data + padding


def pkcs7_unpad(data: bytes) -> bytes:
    """
    PKCS7 padding kaldırır
    
    Args:
        data: Padding kaldırılacak veri
        
    Returns:
        Padding kaldırılmış veri
    """
    padding_length = data[-1]
    if padding_length > len(data) or padding_length == 0:
        raise ValueError("Geçersiz padding")
    return data[:-padding_length]


def Anahtar_Uret(parola: str) -> str:
    """
    Kullanıcı parolası veya rastgele veri alarak 8 byte anahtar üretir.
    
    Args:
        parola: Kullanıcı parolası veya rastgele veri (herhangi bir uzunlukta)
        
    Returns:
        8 karakter anahtar (str)
    """
    import hashlib
    
    # Parolayı hash'le ve 8 byte al
    hash_obj = hashlib.sha256(parola.encode('utf-8'))
    hash_bytes = hash_obj.digest()[:8]
    
    # Her byte'ı ASCII karaktere çevir (printable karakterler)
    key_chars = []
    for byte_val in hash_bytes:
        # 32-126 arası printable ASCII karakterler
        char_val = 32 + (byte_val % 95)  # 95 printable karakter
        key_chars.append(chr(char_val))
    
    return ''.join(key_chars)


def Sifrele(duz_metin: str, anahtar: str) -> bytes:
    """
    Düz metni girdi olarak alır ve şifreli metni döndürür.
    
    Args:
        duz_metin: Şifrelenecek düz metin
        anahtar: 8 karakter anahtar
        
    Returns:
        Şifreli metin (bytes)
    """
    return encrypt(duz_metin, anahtar)


def encrypt(plaintext: str, key: str) -> bytes:
    """
    Metin şifreleme fonksiyonu
    
    Args:
        plaintext: Şifrelenecek düz metin
        key: 8 karakter anahtar
        
    Returns:
        Şifreli metin (bytes)
    """
    if len(key) != 8:
        raise ValueError("Anahtar tam olarak 8 karakter olmalıdır")
    
    # Anahtarı bytes'a çevir
    key_bytes = key.encode('utf-8')[:8]
    if len(key_bytes) < 8:
        key_bytes = key_bytes.ljust(8, b'\x00')
    
    # Düz metni bytes'a çevir
    plaintext_bytes = plaintext.encode('utf-8')
    
    # Padding ekle
    padded_data = pkcs7_pad(plaintext_bytes, block_size=8)
    
    # Şifreleme nesnesi oluştur
    cipher = VortexCipher64(key_bytes)
    
    # Her bloğu şifrele
    ciphertext = bytearray()
    for i in range(0, len(padded_data), 8):
        block = padded_data[i:i+8]
        encrypted_block = cipher.encrypt_block(block)
        ciphertext.extend(encrypted_block)
    
    return bytes(ciphertext)


def Desifrele(sifreli_metin: bytes, anahtar: str) -> str:
    """
    Şifreli metni girdi olarak alır ve düz metni döndürür.
    
    Args:
        sifreli_metin: Deşifrelenecek şifreli metin
        anahtar: 8 karakter anahtar
        
    Returns:
        Düz metin (str)
    """
    return decrypt(sifreli_metin, anahtar)


def decrypt(ciphertext: bytes, key: str) -> str:
    """
    Metin deşifreleme fonksiyonu
    
    Args:
        ciphertext: Deşifrelenecek şifreli metin
        key: 8 karakter anahtar
        
    Returns:
        Düz metin (str)
    """
    if len(key) != 8:
        raise ValueError("Anahtar tam olarak 8 karakter olmalıdır")
    
    # Anahtarı bytes'a çevir
    key_bytes = key.encode('utf-8')[:8]
    if len(key_bytes) < 8:
        key_bytes = key_bytes.ljust(8, b'\x00')
    
    # Deşifreleme nesnesi oluştur
    cipher = VortexCipher64(key_bytes)
    
    # Her bloğu deşifrele
    plaintext_bytes = bytearray()
    for i in range(0, len(ciphertext), 8):
        block = ciphertext[i:i+8]
        decrypted_block = cipher.decrypt_block(block)
        plaintext_bytes.extend(decrypted_block)
    
    # Padding kaldır
    unpadded_data = pkcs7_unpad(bytes(plaintext_bytes))
    
    # String'e çevir
    return unpadded_data.decode('utf-8', errors='ignore')


if __name__ == "__main__":
    # Test senaryosu
    print("=" * 60)
    print("VortexCipher-64 Test Senaryosu")
    print("=" * 60)
    
    plaintext = "MERHABAA"
    key = "KODLARIM"
    
    print(f"\nDüz Metin: {plaintext}")
    print(f"Anahtar: {key}")
    print(f"Düz Metin (hex): {plaintext.encode('utf-8').hex()}")
    print(f"Anahtar (hex): {key.encode('utf-8').hex()}")
    
    # Şifreleme
    ciphertext = encrypt(plaintext, key)
    print(f"\nŞifreli Metin (hex): {ciphertext.hex()}")
    print(f"Şifreli Metin (bytes uzunluğu): {len(ciphertext)}")
    
    # Deşifreleme
    decrypted = decrypt(ciphertext, key)
    print(f"\nDeşifrelenmiş Metin: {decrypted}")
    
    # Doğrulama
    if decrypted == plaintext:
        print("\n✓ Şifreleme ve deşifreleme başarılı!")
    else:
        print("\n✗ Hata: Deşifrelenmiş metin orijinal metinle eşleşmiyor!")
    
    print("\n" + "=" * 60)

