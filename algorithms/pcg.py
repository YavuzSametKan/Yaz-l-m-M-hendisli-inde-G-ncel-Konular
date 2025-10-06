"""
PCG (Permuted Congruential Generator) Algoritması
Melissa O'Neill tarafından 2014'te geliştirilen modern rastgele sayı üretici.
"""

import time


class PCG32:
    """
    PCG32 (Permuted Congruential Generator 32-bit) implementasyonu
    
    PCG, Linear Congruential Generator (LCG) tabanlı ancak çıktısı permütasyon
    fonksiyonu ile işlenmiş gelişmiş bir algoritmadır.
    
    Özellikler:
    - Periyot: 2^64
    - Çıktı: 32-bit sayılar
    - Hız: Çok hızlı
    - Kalite: Yüksek kaliteli rastgele sayılar
    - Bellek: 16 byte (state + inc)
    """
    
    def __init__(self, seed=None, sequence=1):
        """
        PCG32 başlatıcı
        
        Args:
            seed (int): Başlangıç seed değeri (None ise mevcut zaman kullanılır)
            sequence (int): Sequence değeri (farklı akışlar için)
        """
        if seed is None:
            seed = int(time.time() * 1000000) % (2**64)
        
        self.state = 0
        self.inc = (sequence << 1) | 1  # inc değeri tek olmalı
        
        # Seed'i ayarla
        self.seed_pcg(seed)
    
    def seed_pcg(self, seed):
        """PCG'yi verilen seed ile başlat"""
        self.state = 0
        self.inc = self.inc
        self.extract_number()  # Bir kez çalıştır
        self.state += seed
        self.extract_number()  # Tekrar çalıştır
    
    def extract_number(self):
        """
        PCG32 algoritması ile rastgele sayı üret
        
        Returns:
            int: 32-bit rastgele sayı
        """
        # LCG step: state = state * multiplier + increment
        oldstate = self.state
        self.state = ((oldstate * 6364136223846793005) + self.inc) & 0xFFFFFFFFFFFFFFFF
        
        # XorShift ve rotation ile permütasyon
        xorshifted = (((oldstate >> 18) ^ oldstate) >> 27) & 0xFFFFFFFF
        rot = (oldstate >> 59) & 0x1F
        
        # Rotate right
        result = ((xorshifted >> rot) | (xorshifted << (32 - rot))) & 0xFFFFFFFF
        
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


def generate_pcg_numbers(count=1000000, seed=12345, filename="../outputs/pcg.txt"):
    """
    PCG algoritması ile belirtilen sayıda rastgele sayı üret ve dosyaya kaydet
    
    Args:
        count (int): Üretilecek sayı adedi
        seed (int): Başlangıç seed değeri
        filename (str): Kaydedilecek dosya adı
    
    Returns:
        tuple: (üretilen_sayılar_listesi, üretim_süresi)
    """
    print(f"🎲 PCG32 ile {count:,} sayı üretiliyor...")
    
    # PCG32 başlat
    pcg = PCG32(seed=seed)
    
    # Sayı üretimi ve zaman ölçümü
    start_time = time.time()
    numbers = []
    
    for i in range(count):
        number = pcg.extract_number()
        numbers.append(number)
        
        # İlerleme göstergesi
        if (i + 1) % 100000 == 0:
            print(f"PCG32: {i+1:,}/{count:,} sayı üretildi")
    
    end_time = time.time()
    generation_time = end_time - start_time
    
    # Dosyaya kaydet
    with open(filename, 'w') as f:
        for number in numbers:
            f.write(f"{number}\n")
    
    print(f"PCG32 sayıları '{filename}' dosyasına kaydedildi.")
    print(f"⏱️ Üretim süresi: {generation_time:.4f} saniye")
    print(f"🚀 Hız: {count/generation_time:,.0f} sayı/saniye")
    
    return numbers, generation_time


def test_pcg():
    """PCG algoritmasını test et"""
    print("🧪 PCG32 Algoritması Test Ediliyor...")
    print("=" * 50)
    
    # Test 1: Temel üretim
    pcg = PCG32(seed=42)
    print("📊 İlk 10 sayı:")
    for i in range(10):
        print(f"  {i+1}: {pcg.extract_number()}")
    
    # Test 2: Aralık testi
    print("\n📊 1-100 arasında 10 sayı:")
    pcg_range = PCG32(seed=123)
    for i in range(10):
        print(f"  {i+1}: {pcg_range.random_range(1, 101)}")
    
    # Test 3: Float testi
    print("\n📊 0.0-1.0 arasında 5 float:")
    pcg_float = PCG32(seed=456)
    for i in range(5):
        print(f"  {i+1}: {pcg_float.random_float():.6f}")
    
    print("\n✅ PCG32 test tamamlandı!")


if __name__ == "__main__":
    # Test çalıştır
    test_pcg()
    
    # Küçük bir örnek üret
    print(f"\n{'='*50}")
    print("📝 Örnek sayı üretimi (1000 adet)...")
    numbers, time_taken = generate_pcg_numbers(1000, 12345, "pcg_test.txt")
    
    print(f"\n📊 İstatistikler:")
    print(f"   Ortalama: {sum(numbers)/len(numbers):,.2f}")
    print(f"   Minimum: {min(numbers):,}")
    print(f"   Maksimum: {max(numbers):,}")
    print(f"   İlk 5: {numbers[:5]}")
    print(f"   Son 5: {numbers[-5:]}")