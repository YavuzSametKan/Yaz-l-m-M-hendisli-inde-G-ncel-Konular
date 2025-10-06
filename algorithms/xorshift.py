class Xorshift32:
    """Xorshift32 algoritmasının implementasyonu"""
    
    def __init__(self, seed=1):
        if seed == 0:
            seed = 1  # Xorshift sıfır seed ile çalışmaz
        self.state = seed & 0xFFFFFFFF
    
    def extract_number(self):
        """Bir sonraki rastgele sayıyı üret"""
        x = self.state
        x ^= (x << 13) & 0xFFFFFFFF
        x ^= (x >> 17) & 0xFFFFFFFF
        x ^= (x << 5) & 0xFFFFFFFF
        self.state = x
        return x


def generate_xorshift_numbers(count=1000000, seed=12345, filename='../outputs/xorshift.txt'):
    """Xorshift32 ile sayı üret ve dosyaya kaydet"""
    print(f"Xorshift32 ile {count:,} sayı üretiliyor...")
    
    xs = Xorshift32(seed)
    numbers = []
    
    for i in range(count):
        numbers.append(xs.extract_number())
        if (i + 1) % 100000 == 0:
            print(f"Xorshift32: {i + 1:,}/{count:,} sayı üretildi")
    
    # Sayıları dosyaya kaydet
    with open(filename, 'w') as f:
        for num in numbers:
            f.write(f"{num}\n")
    
    print(f"Xorshift32 sayıları '{filename}' dosyasına kaydedildi.")
    return numbers


if __name__ == "__main__":
    # Test için
    numbers = generate_xorshift_numbers(10, 12345, 'test_xorshift.txt')
    print(f"İlk 10 sayı: {numbers}")