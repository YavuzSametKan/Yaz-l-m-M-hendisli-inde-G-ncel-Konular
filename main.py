"""
Rastgele Sayı Üreticileri Projesi - Ana Program
Bu dosya tüm modülleri koordine eder ve projeyi çalıştırır.
"""

from compare_algorithms import compare_algorithms


def main():
    """Ana program fonksiyonu"""
    print("🎲 RASTGELE SAYI ÜRETİCİLERİ PROJESİ")
    print("=" * 50)
    print("Bu proje 4 farklı rastgele sayı üretici algoritmasını karşılaştırır:")
    print("• Mersenne Twister (MT19937)")
    print("• Xorshift32")
    print("• PCG32")
    print("• Blum Blum Shub\n")
    
    try:
        # Ana karşılaştırmayı çalıştır
        print("🚀 Karşılaştırma başlatılıyor...")
        results = compare_algorithms(1000000, 12345)
        
        # Karşılaştırma tamamlandı
        print("\n📝 Karşılaştırma tamamlandı!")
        
        print("\n" + "="*70)
        print("✅ PROJE BAŞARIYLA TAMAMLANDI!")
        print("="*70)
        print("📁 Oluşturulan dosyalar:")
        print("   📄 outputs/mersenne.txt        - Mersenne Twister sayıları")
        print("   📄 outputs/xorshift.txt        - Xorshift32 sayıları")
        print("   📄 outputs/pcg.txt             - PCG32 sayıları")
        print("   📄 outputs/blum_blum_shub.txt  - Blum Blum Shub sayıları")
        print("\n🎉 Tüm analizler tamamlandı!")
        
    except Exception as e:
        print(f"❌ Hata oluştu: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0


if __name__ == "__main__":
    exit_code = main()
    exit(exit_code)
