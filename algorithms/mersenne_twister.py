class MersenneTwister:
    """Mersenne Twister (MT19937) algoritmasının sıfırdan implementasyonu"""
    
    def __init__(self, seed=5489):
        # MT19937 parametreleri
        self.w = 32  # word size (bits)
        self.n = 624  # degree of recurrence
        self.m = 397  # middle word, offset used in the recurrence relation
        self.r = 31   # separation point of one word
        self.a = 0x9908B0DF  # coefficients of the rational normal form twist matrix
        self.u = 11  # additional Mersenne Twister tempering bit shifts/masks
        self.d = 0xFFFFFFFF
        self.s = 7
        self.b = 0x9D2C5680
        self.t = 15
        self.c = 0xEFC60000
        self.l = 18
        self.f = 1812433253
        
        # State array
        self.mt = [0] * self.n
        self.index = self.n + 1
        self.lower_mask = (1 << self.r) - 1  # 0x7FFFFFFF
        self.upper_mask = (~self.lower_mask) & 0xFFFFFFFF  # 0x80000000
        
        self.seed_mt(seed)
    
    def seed_mt(self, seed):
        """Generator'ı verilen seed ile başlat"""
        self.index = self.n
        self.mt[0] = seed & 0xFFFFFFFF
        for i in range(1, self.n):
            self.mt[i] = (self.f * (self.mt[i-1] ^ (self.mt[i-1] >> (self.w-2))) + i) & 0xFFFFFFFF
    
    def twist(self):
        """State array'i twist et"""
        for i in range(self.n):
            x = (self.mt[i] & self.upper_mask) + (self.mt[(i + 1) % self.n] & self.lower_mask)
            xA = x >> 1
            if x % 2 != 0:
                xA = xA ^ self.a
            self.mt[i] = self.mt[(i + self.m) % self.n] ^ xA
        self.index = 0
    
    def extract_number(self):
        """Bir sonraki rastgele sayıyı üret"""
        if self.index >= self.n:
            if self.index > self.n:
                raise Exception("Generator was never seeded")
            self.twist()
        
        y = self.mt[self.index]
        y = y ^ ((y >> self.u) & self.d)
        y = y ^ ((y << self.s) & self.b)
        y = y ^ ((y << self.t) & self.c)
        y = y ^ (y >> self.l)
        
        self.index += 1
        return y & 0xFFFFFFFF


def generate_mersenne_numbers(count=1000000, seed=12345, filename='../outputs/mersenne.txt'):
    """Mersenne Twister ile sayı üret ve dosyaya kaydet"""
    print(f"Mersenne Twister ile {count:,} sayı üretiliyor...")
    
    mt = MersenneTwister(seed)
    numbers = []
    
    for i in range(count):
        numbers.append(mt.extract_number())
        if (i + 1) % 100000 == 0:
            print(f"Mersenne Twister: {i + 1:,}/{count:,} sayı üretildi")
    
    # Sayıları dosyaya kaydet
    with open(filename, 'w') as f:
        for num in numbers:
            f.write(f"{num}\n")
    
    print(f"Mersenne Twister sayıları '{filename}' dosyasına kaydedildi.")
    return numbers


if __name__ == "__main__":
    # Test için
    numbers = generate_mersenne_numbers(10, 12345, 'test_mersenne.txt')
    print(f"İlk 10 sayı: {numbers}")