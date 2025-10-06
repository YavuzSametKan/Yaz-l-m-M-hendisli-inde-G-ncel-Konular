# Rastgele Sayı Üreticileri Karşılaştırması

Bu proje, dört farklı rastgele sayı üretici algoritmasını implement eder ve karşılaştırır:
- **Mersenne Twister (MT19937)**
- **Xorshift32**
- **PCG32 (Permuted Congruential Generator)**
- **Blum Blum Shub (BBS)**

## 📁 Proje Yapısı

```
├── main.py                 # Ana program dosyası
├── compare_algorithms.py   # Karşılaştırma ve analiz modülü
├── README.md              # Bu dokümantasyon
├── algorithms/            # Algoritma implementasyonları
│   ├── __init__.py        # Paket başlatma dosyası
│   ├── mersenne_twister.py # Mersenne Twister implementasyonu
│   ├── xorshift.py        # Xorshift32 implementasyonu
│   ├── pcg.py             # PCG32 implementasyonu
│   └── blum_blum_shub.py  # Blum Blum Shub implementasyonu
└── outputs/               # Çıktı dosyaları
    ├── mersenne.txt       # Mersenne Twister çıktı dosyası
    ├── xorshift.txt       # Xorshift32 çıktı dosyası
    ├── pcg.txt            # PCG32 çıktı dosyası
    └── blum_blum_shub.txt # Blum Blum Shub çıktı dosyası
```

## 🔧 Mersenne Twister (MT19937) Algoritması

Makoto Matsumoto ve Takuji Nishimura tarafından 1997'de geliştirilen yüksek kaliteli rastgele sayı üretici.

### Temel Özellikleri:
- **Periyot**: 2^19937 - 1 (astronomik uzunlukta)
- **Kalite**: Çok yüksek kaliteli rastgele sayılar
- **Hız**: Orta düzeyde hızlı
- **Bellek**: 624 × 32-bit = 2.5KB state
- **Güvenlik**: Kriptografik güvenlik yok

### Çalışma Prensibi:
1. 624 elemanlı state array kullanır
2. Her 624 sayı sonrası "twist" operasyonu
3. Linear feedback shift register mantığı
4. Tempering ile çıktı kalitesi artırımı

## ⚡ Xorshift32 Algoritması

George Marsaglia tarafından 2003'te geliştirilen hızlı ve basit algoritma.

### Temel Özellikleri:
- **Periyot**: 2^32 - 1
- **Kalite**: Orta düzeyde kaliteli
- **Hız**: Çok hızlı
- **Bellek**: Sadece 32-bit state
- **Güvenlik**: Kriptografik güvenlik yok

### Çalışma Prensibi:
```python
x ^= (x << 13) & 0xFFFFFFFF
x ^= (x >> 17) & 0xFFFFFFFF  
x ^= (x << 5) & 0xFFFFFFFF
```

## 🎲 PCG32 Algoritması

Melissa O'Neill tarafından 2014'te geliştirilen modern ve yüksek performanslı algoritma.

### Temel Özellikleri:
- **Periyot**: 2^64 (çok uzun)
- **Kalite**: Çok yüksek kaliteli
- **Hız**: Çok hızlı
- **Bellek**: 128-bit state (16 byte)
- **Güvenlik**: Kriptografik güvenlik yok

### Çalışma Prensibi:
1. Linear Congruential Generator (LCG) tabanlı
2. Permutation fonksiyonu ile çıktı kalitesi artırımı
3. XOR-shift ve rotation operasyonları
4. Modern CPU'larda optimize edilmiş

## 🔐 Blum Blum Shub Algoritması

Lenore Blum, Manuel Blum ve Michael Shub tarafından 1986'da geliştirilen kriptografik güvenli algoritma.

### Temel Özellikleri:
- **Periyot**: Çok uzun (asal sayılara bağlı)
- **Kalite**: Kriptografik güvenlik seviyesinde
- **Hız**: Yavaş (modüler aritmetik nedeniyle)
- **Bellek**: Minimal (sadece state ve modül)
- **Güvenlik**: Kriptografik güvenlik var

### Çalışma Prensibi:
```python
x_{n+1} = (x_n)^2 mod M
# M = p × q (iki büyük asal sayının çarpımı)
```

## 🚀 Çalıştırma

### Tüm projeyi çalıştır:
```bash
python main.py
```

### Sadece belirli modülleri test et:
```bash
python algorithms/mersenne_twister.py    # Mersenne Twister testi
python algorithms/xorshift.py            # Xorshift32 testi
python algorithms/pcg.py                 # PCG32 testi
python algorithms/blum_blum_shub.py      # Blum Blum Shub testi
python compare_algorithms.py             # Karşılaştırma testi
```

## 📈 Çıktılar

Program çalıştırıldığında:
1. ✅ Her dört algoritmadan 1 milyon sayı üretir
2. 💾 Sayıları outputs/ klasöründeki ayrı txt dosyalarına kaydeder
3. 📊 İstatistiksel analiz yapar (ortalama, varyans, min, max)
4. ⏱️ Performans ölçümü yapar
5. 📋 Detaylı karşılaştırma raporu sunar
6. 🏆 Hız ve kalite sıralaması yapar

## 🎯 Algoritma Karşılaştırması

| Kriter | Mersenne Twister | Xorshift32 | PCG32 | Blum Blum Shub |
|--------|------------------|------------|-------|----------------|
| **Hız** | Orta | Çok Hızlı | Çok Hızlı | Yavaş |
| **Kalite** | Çok Yüksek | Orta | Çok Yüksek | Mükemmel |
| **Bellek** | 2.5KB | 4 byte | 16 byte | Minimal |
| **Periyot** | 2^19937-1 | 2^32-1 | 2^64 | Çok Uzun |
| **Basitlik** | Karmaşık | Basit | Orta | Karmaşık |
| **Güvenlik** | ❌ | ❌ | ❌ | ✅ |

## 🏆 Performans Beklentileri

### Hız Sıralaması (Tahmini):
1. 🥇 **Xorshift32** - En hızlı (basit XOR operasyonları)
2. 🥈 **PCG32** - Çok hızlı (modern optimizasyonlar)
3. 🥉 **Mersenne Twister** - Orta hızlı (karmaşık state)
4. 4️⃣ **Blum Blum Shub** - En yavaş (modüler aritmetik)

### Kalite Sıralaması:
1. 🥇 **Blum Blum Shub** - Kriptografik güvenlik
2. 🥈 **PCG32** - Modern yüksek kalite
3. 🥉 **Mersenne Twister** - Kanıtlanmış kalite
4. 4️⃣ **Xorshift32** - Temel kalite

## 💡 Seçim Rehberi

### 🚀 **Hız Öncelikliyse:**
- **Birinci Seçim**: Xorshift32
- **İkinci Seçim**: PCG32

### 🎯 **Kalite Öncelikliyse:**
- **Birinci Seçim**: PCG32 (hız + kalite dengesi)
- **İkinci Seçim**: Mersenne Twister

### 🔐 **Güvenlik Gerekiyorsa:**
- **Tek Seçim**: Blum Blum Shub

### 💾 **Bellek Sınırlıysa:**
- **Birinci Seçim**: Xorshift32
- **İkinci Seçim**: PCG32

### ⚖️ **Genel Amaçlı Kullanım:**
- **Önerilen**: PCG32 (modern, hızlı, kaliteli)

## 🔬 Teknik Detaylar

### Test Parametreleri:
- **Sayı Adedi**: 1,000,000 per algoritma
- **Çıktı Formatı**: 32-bit unsigned integer
- **Test Ortamı**: Python 3.x
- **Ölçüm**: CPU zamanı ve istatistiksel analiz

### İstatistiksel Metrikler:
- Ortalama (Mean)
- Varyans (Variance)
- Minimum/Maksimum değerler
- Teorik ortalamadan sapma yüzdesi

---
*Bu proje eğitim amaçlıdır ve farklı rastgele sayı üretici algoritmalarının kapsamlı karşılaştırmalı analizini gösterir.*
