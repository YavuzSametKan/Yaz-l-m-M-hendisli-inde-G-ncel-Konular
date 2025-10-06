"""
Blum Blum Shub (BBS) Algoritması
Lenore Blum, Manuel Blum ve Michael Shub tarafından 1986'da geliştirilen
kriptografik güvenliği kanıtlanmış rastgele sayı üretici.
"""

import time
import math


class BlumBlumShub:
    """
    Blum Blum Shub (BBS) rastgele sayı üretici implementasyonu
    
    BBS, x_{n+1} = x_n^2 mod M formülünü kullanır
    M = p * q (p ve q, 4k+3 formunda asal sayılar)
    
    Özellikler:
    - Kriptografik güvenlik: Kanıtlanmış güvenli
    - Periyot: Çok uzun (M'ye bağlı)
    - Hız: Yavaş (modüler üs alma nedeniyle)
    - Kalite: Çok yüksek kaliteli
    - Bellek: Minimal (sadece mevcut state)
    """
    
    def __init__(self, seed=None, p=None, q=None):
        """
        BBS başlatıcı
        
        Args:
            seed (int): Başlangıç seed değeri
            p (int): İlk asal sayı (4k+3 formunda)
            q (int): İkinci asal sayı (4k+3 formunda)
        """
        # Varsayılan asal sayılar (4k+3 formunda)
        if p is None:
            p = 383  # 4*95 + 3
        if q is None:
            q = 503  # 4*125 + 3
            
        self.p = p
        self.q = q
        self.M = p * q  # Modulus
        
        if seed is None:
            seed = int(time.time() * 1000) % self.M
        
        # Seed, M ile aralarında asal olmalı
        while math.gcd(seed, self.M) != 1:
            seed = (seed + 1) % self.M
            if seed == 0:
                seed = 1
        
        self.state = seed
        self.initial_seed = seed
        
        print(f"🔐 BBS başlatıldı: p={self.p}, q={self.q}, M={self.M}, seed={seed}")
    
    def extract_number(self):
        """
        BBS algoritması ile rastgele sayı üret
        
        Returns:
            int: 32-bit rastgele sayı
        """
        # x_{n+1} = x_n^2 mod M
        self.state = (self.state * self.state) % self.M
        
        # 32-bit çıktı için state'i ölçekle
        # State'in en anlamlı bitlerini kullan
        result = (self.state * 4294967296) // self.M
        return result & 0xFFFFFFFF
    
    def extract_bit(self):
        """
        BBS algoritması ile tek bit üret (orijinal BBS)
        
        Returns:
            int: 0 veya 1
        """
        self.state = (self.state * self.state) % self.M
        return self.state & 1  # En düşük bit
    
    def extract_bits(self, num_bits):
        """
        Belirtilen sayıda bit üret
        
        Args:
            num_bits (int): Üretilecek bit sayısı
            
        Returns:
            int: Üretilen bitlerden oluşan sayı
        """
        result = 0
        for i in range(num_bits):
            bit = self.extract_bit()
            result = (result << 1) | bit
        return result
    
    def random_range(self, min_val, max_val):
        """Belirli aralıkta rastgele sayı üret"""
        if min_val >= max_val:
            raise ValueError("min_val, max_val'den küçük olmalı")
        
        range_size = max_val - min_val
        return min_val + (self.extract_number() % range_size)
    
    def random_float(self):
        """0.0 ile 1.0 arasında rastgele float üret"""
        return self.extract_number() / (2**32 - 1)
    
    def reset(self):
        """BBS'yi başlangıç durumuna sıfırla"""
        self.state = self.initial_seed


def find_blum_prime(start, limit=1000):
    """
    4k+3 formunda asal sayı bul
    
    Args:
        start (int): Arama başlangıcı
        limit (int): Maksimum arama sayısı
        
    Returns:
        int: Bulunan asal sayı veya None
    """
    def is_prime(n):
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        for i in range(3, int(math.sqrt(n)) + 1, 2):
            if n % i == 0:
                return False
        return True
    
    for i in range(start, start + limit):
        if (i - 3) % 4 == 0 and is_prime(i):
            return i
    return None


def generate_bbs_numbers(count=1000000, seed=12345, filename="../outputs/blum_blum_shub.txt"):
    """
    Blum Blum Shub algoritması ile belirtilen sayıda rastgele sayı üret ve dosyaya kaydet
    
    Args:
        count (int): Üretilecek sayı adedi
        seed (int): Başlangıç seed değeri
        filename (str): Kaydedilecek dosya adı
    
    Returns:
        tuple: (üretilen_sayılar_listesi, üretim_süresi)
    """
    print(f"🔐 Blum Blum Shub ile {count:,} sayı üretiliyor...")
    
    # Daha büyük asal sayılar kullan (daha iyi güvenlik için)
    p = find_blum_prime(1000) or 1019  # 4*254 + 3
    q = find_blum_prime(1500) or 1523  # 4*380 + 3
    
    # BBS başlat
    bbs = BlumBlumShub(seed=seed, p=p, q=q)
    
    # Sayı üretimi ve zaman ölçümü
    start_time = time.time()
    numbers = []
    
    for i in range(count):
        number = bbs.extract_number()
        numbers.append(number)
        
        # İlerleme göstergesi
        if (i + 1) % 100000 == 0:
            print(f"BBS: {i+1:,}/{count:,} sayı üretildi")
    
    end_time = time.time()
    generation_time = end_time - start_time
    
    # Dosyaya kaydet
    with open(filename, 'w') as f:
        for number in numbers:
            f.write(f"{number}\n")
    
    print(f"Blum Blum Shub sayıları '{filename}' dosyasına kaydedildi.")
    print(f"⏱️ Üretim süresi: {generation_time:.4f} saniye")
    print(f"🚀 Hız: {count/generation_time:,.0f} sayı/saniye")
    
    return numbers, generation_time


def test_bbs():
    """Blum Blum Shub algoritmasını test et"""
    print("🧪 Blum Blum Shub Algoritması Test Ediliyor...")
    print("=" * 60)
    
    # Test 1: Temel üretim
    bbs = BlumBlumShub(seed=42)
    print("📊 İlk 10 sayı:")
    for i in range(10):
        print(f"  {i+1}: {bbs.extract_number()}")
    
    # Test 2: Bit üretimi
    print("\n📊 İlk 10 bit:")
    bbs.reset()
    for i in range(10):
        print(f"  {i+1}: {bbs.extract_bit()}")
    
    # Test 3: Aralık testi
    print("\n📊 1-100 arasında 10 sayı:")
    bbs_range = BlumBlumShub(seed=123)
    for i in range(10):
        print(f"  {i+1}: {bbs_range.random_range(1, 101)}")
    
    # Test 4: Float testi
    print("\n📊 0.0-1.0 arasında 5 float:")
    bbs_float = BlumBlumShub(seed=456)
    for i in range(5):
        print(f"  {i+1}: {bbs_float.random_float():.6f}")
    
    # Test 5: Asal sayı bulma
    print(f"\n📊 4k+3 formunda asal sayılar:")
    for start in [100, 200, 300]:
        prime = find_blum_prime(start, 100)
        if prime:
            print(f"  {start}'den sonra: {prime} (4*{(prime-3)//4}+3)")
    
    print("\n✅ Blum Blum Shub test tamamlandı!")


if __name__ == "__main__":
    # Test çalıştır
    test_bbs()
    
    # Küçük bir örnek üret
    print(f"\n{'='*60}")
    print("📝 Örnek sayı üretimi (1000 adet)...")
    numbers, time_taken = generate_bbs_numbers(1000, 12345, "bbs_test.txt")
    
    print(f"\n📊 İstatistikler:")
    print(f"   Ortalama: {sum(numbers)/len(numbers):,.2f}")
    print(f"   Minimum: {min(numbers):,}")
    print(f"   Maksimum: {max(numbers):,}")
    print(f"   İlk 5: {numbers[:5]}")
    print(f"   Son 5: {numbers[-5:]}")