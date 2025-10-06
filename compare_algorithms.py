import time
import statistics
from algorithms.mersenne_twister import MersenneTwister, generate_mersenne_numbers
from algorithms.xorshift import Xorshift32, generate_xorshift_numbers
from algorithms.pcg import PCG32, generate_pcg_numbers
from algorithms.blum_blum_shub import BlumBlumShub, generate_bbs_numbers


def measure_generation_time(algorithm_class, seed, count):
    """Belirli bir algoritmanın sayı üretim süresini ölç"""
    generator = algorithm_class(seed)
    
    start_time = time.time()
    for _ in range(count):
        generator.extract_number()
    end_time = time.time()
    
    return end_time - start_time


def calculate_statistics(numbers):
    """Sayı listesinin istatistiklerini hesapla"""
    return {
        'mean': statistics.mean(numbers),
        'variance': statistics.variance(numbers),
        'min': min(numbers),
        'max': max(numbers),
        'count': len(numbers)
    }


def compare_algorithms(count=1000000, seed=12345):
    """Dört algoritmanın performansını ve istatistiklerini karşılaştır"""
    print("\n" + "="*70)
    print("RASTGELE SAYI ÜRETİCİLERİ KARŞILAŞTIRMASI (4 ALGORİTMA)")
    print("="*70)
    
    # Mersenne Twister sayıları üret ve süre ölç
    print("\n1. MERSENNE TWISTER SAYILARI ÜRETİLİYOR...")
    mt_start = time.time()
    mt_numbers = generate_mersenne_numbers(count, seed, 'outputs/mersenne.txt')
    mt_time = time.time() - mt_start
    
    # Xorshift32 sayıları üret ve süre ölç
    print("\n2. XORSHIFT32 SAYILARI ÜRETİLİYOR...")
    xs_start = time.time()
    xs_numbers = generate_xorshift_numbers(count, seed, 'outputs/xorshift.txt')
    xs_time = time.time() - xs_start
    
    # PCG32 sayıları üret ve süre ölç
    print("\n3. PCG32 SAYILARI ÜRETİLİYOR...")
    pcg_start = time.time()
    pcg_numbers, pcg_gen_time = generate_pcg_numbers(count, seed, 'outputs/pcg.txt')
    pcg_time = time.time() - pcg_start
    
    # Blum Blum Shub sayıları üret ve süre ölç
    print("\n4. BLUM BLUM SHUB SAYILARI ÜRETİLİYOR...")
    bbs_start = time.time()
    bbs_numbers, bbs_gen_time = generate_bbs_numbers(count, seed, 'outputs/blum_blum_shub.txt')
    bbs_time = time.time() - bbs_start
    
    # İstatistikleri hesapla
    mt_stats = calculate_statistics(mt_numbers)
    xs_stats = calculate_statistics(xs_numbers)
    pcg_stats = calculate_statistics(pcg_numbers)
    bbs_stats = calculate_statistics(bbs_numbers)
    
    # Sonuçları yazdır
    print("\n" + "="*70)
    print("İSTATİSTİKSEL SONUÇLAR")
    print("="*70)
    
    print(f"\n📊 MERSENNE TWISTER (MT19937) İSTATİSTİKLERİ:")
    print(f"   Ortalama (Mean):     {mt_stats['mean']:,.2f}")
    print(f"   Varyans:             {mt_stats['variance']:,.2f}")
    print(f"   Minimum:             {mt_stats['min']:,}")
    print(f"   Maksimum:            {mt_stats['max']:,}")
    print(f"   Üretim Süresi:       {mt_time:.4f} saniye")
    print(f"   Sayı/Saniye:         {count/mt_time:,.0f}")
    
    print(f"\n📊 XORSHIFT32 İSTATİSTİKLERİ:")
    print(f"   Ortalama (Mean):     {xs_stats['mean']:,.2f}")
    print(f"   Varyans:             {xs_stats['variance']:,.2f}")
    print(f"   Minimum:             {xs_stats['min']:,}")
    print(f"   Maksimum:            {xs_stats['max']:,}")
    print(f"   Üretim Süresi:       {xs_time:.4f} saniye")
    print(f"   Sayı/Saniye:         {xs_time > 0 and count/xs_time or 0:,.0f}")
    
    print(f"\n📊 PCG32 İSTATİSTİKLERİ:")
    print(f"   Ortalama (Mean):     {pcg_stats['mean']:,.2f}")
    print(f"   Varyans:             {pcg_stats['variance']:,.2f}")
    print(f"   Minimum:             {pcg_stats['min']:,}")
    print(f"   Maksimum:            {pcg_stats['max']:,}")
    print(f"   Üretim Süresi:       {pcg_time:.4f} saniye")
    print(f"   Sayı/Saniye:         {pcg_time > 0 and count/pcg_time or 0:,.0f}")
    
    print(f"\n📊 BLUM BLUM SHUB İSTATİSTİKLERİ:")
    print(f"   Ortalama (Mean):     {bbs_stats['mean']:,.2f}")
    print(f"   Varyans:             {bbs_stats['variance']:,.2f}")
    print(f"   Minimum:             {bbs_stats['min']:,}")
    print(f"   Maksimum:            {bbs_stats['max']:,}")
    print(f"   Üretim Süresi:       {bbs_time:.4f} saniye")
    print(f"   Sayı/Saniye:         {bbs_time > 0 and count/bbs_time or 0:,.0f}")
    
    # Performans karşılaştırması
    print(f"\n⚡ PERFORMANS KARŞILAŞTIRMASI:")
    times = [
        ("Mersenne Twister", mt_time),
        ("Xorshift32", xs_time),
        ("PCG32", pcg_time),
        ("Blum Blum Shub", bbs_time)
    ]
    times.sort(key=lambda x: x[1])  # Süreye göre sırala
    
    print(f"   🥇 En Hızlı:    {times[0][0]} ({count/times[0][1]:,.0f} sayı/saniye)")
    print(f"   🥈 İkinci:      {times[1][0]} ({count/times[1][1]:,.0f} sayı/saniye)")
    print(f"   🥉 Üçüncü:      {times[2][0]} ({count/times[2][1]:,.0f} sayı/saniye)")
    print(f"   4️⃣  En Yavaş:   {times[3][0]} ({count/times[3][1]:,.0f} sayı/saniye)")
    
    # Kalite değerlendirmesi
    print(f"\n📈 KALİTE DEĞERLENDİRMESİ:")
    
    # Teorik ortalama (32-bit unsigned integer için)
    theoretical_mean = (2**32 - 1) / 2
    mt_mean_error = abs(mt_stats['mean'] - theoretical_mean) / theoretical_mean * 100
    xs_mean_error = abs(xs_stats['mean'] - theoretical_mean) / theoretical_mean * 100
    pcg_mean_error = abs(pcg_stats['mean'] - theoretical_mean) / theoretical_mean * 100
    bbs_mean_error = abs(bbs_stats['mean'] - theoretical_mean) / theoretical_mean * 100
    
    print(f"   Teorik Ortalama:     {theoretical_mean:,.0f}")
    print(f"   MT Ortalama Hatası:  %{mt_mean_error:.3f}")
    print(f"   XS Ortalama Hatası:  %{xs_mean_error:.3f}")
    print(f"   PCG Ortalama Hatası: %{pcg_mean_error:.3f}")
    print(f"   BBS Ortalama Hatası: %{bbs_mean_error:.3f}")
    
    # En iyi kaliteyi bul
    errors = [
        ("Mersenne Twister", mt_mean_error),
        ("Xorshift32", xs_mean_error),
        ("PCG32", pcg_mean_error),
        ("Blum Blum Shub", bbs_mean_error)
    ]
    errors.sort(key=lambda x: x[1])  # Hataya göre sırala
    print(f"   🎯 En İyi Kalite: {errors[0][0]} (%{errors[0][1]:.3f} hata)")
    
    print(f"\n📁 OLUŞTURULAN DOSYALAR:")
    print(f"   📄 outputs/mersenne.txt        - Mersenne Twister sayıları ({count:,} adet)")
    print(f"   📄 outputs/xorshift.txt        - Xorshift32 sayıları ({count:,} adet)")
    print(f"   📄 outputs/pcg.txt             - PCG32 sayıları ({count:,} adet)")
    print(f"   📄 outputs/blum_blum_shub.txt  - Blum Blum Shub sayıları ({count:,} adet)")
    
    return {
        'mersenne_twister': {
            'stats': mt_stats,
            'time': mt_time,
            'numbers': mt_numbers
        },
        'xorshift32': {
            'stats': xs_stats,
            'time': xs_time,
            'numbers': xs_numbers
        }
    }


def detailed_performance_test():
    """Detaylı performans testi"""
    print("\n" + "="*70)
    print("DETAYLI PERFORMANS TESTİ")
    print("="*70)
    
    test_sizes = [1000, 10000, 100000]
    
    for size in test_sizes:
        print(f"\n🔬 {size:,} sayı için performans testi:")
        
        # Mersenne Twister test
        mt_time = measure_generation_time(MersenneTwister, 12345, size)
        print(f"   Mersenne Twister: {mt_time:.6f} saniye ({size/mt_time:,.0f} sayı/saniye)")
        
        # Xorshift32 test
        xs_time = measure_generation_time(Xorshift32, 12345, size)
        print(f"   Xorshift32:       {xs_time:.6f} saniye ({size/xs_time:,.0f} sayı/saniye)")
        
        # Hız farkı
        if xs_time < mt_time:
            ratio = mt_time / xs_time
            print(f"   📊 Xorshift32, {ratio:.1f}x daha hızlı")
        else:
            ratio = xs_time / mt_time
            print(f"   📊 Mersenne Twister, {ratio:.1f}x daha hızlı")


if __name__ == "__main__":
    # Ana karşılaştırma
    results = compare_algorithms(1000000, 12345)
    
    # Detaylı performans testi
    detailed_performance_test()
    
    print("\n" + "="*70)
    print("KARŞILAŞTIRMA TAMAMLANDI! 🎉")
    print("="*70)