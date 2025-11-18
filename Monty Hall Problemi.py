import random

def detayli_monty_hall_analizi(simulasyon_sayisi):
    # Sayaçlarımızı sıfırlayalım
    degistirerek_kazanma = 0
    sabit_kalarak_kazanma = 0
    
    # Detaylı istatistik sayaçları
    ilk_secim_araba = 0  # Şans eseri ilk başta arabayı bulduklarımız
    ilk_secim_keci = 0   # İlk başta keçiyi seçtiklerimiz
    
    # Kapı istatistikleri (Rastgeleliğin ispatı için)
    araba_hangi_kapida = {0: 0, 1: 0, 2: 0}
    secilen_kapilar = {0: 0, 1: 0, 2: 0}

    print(f"\n{'='*40}")
    print(f"MONTY HALL SİMÜLASYONU")
    print(f"{'='*40}")
    print(f"Toplam Tur Sayısı: {simulasyon_sayisi:,}")
    print("-" * 40)

    for _ in range(simulasyon_sayisi):
        kapilar = [0, 1, 2]
        
        # Rastgele dağılım
        araba = random.choice(kapilar)
        secim = random.choice(kapilar)
        
        # İstatistikleri güncelle
        araba_hangi_kapida[araba] += 1
        secilen_kapilar[secim] += 1
        
        # İlk seçim durumu analizi
        if secim == araba:
            ilk_secim_araba += 1
        else:
            ilk_secim_keci += 1
            
        # Sunucu (Monty) keçi olan bir kapıyı açar
        # Kural: Seçilen kapı OLAMAZ ve Araba olan kapı OLAMAZ
        acilan_kapi = next(k for k in kapilar if k != secim and k != araba)
        
        # Strateji 1: Sabit Kal
        if secim == araba:
            sabit_kalarak_kazanma += 1
            
        # Strateji 2: Değiştir
        # Kural: İlk seçim DEĞİL ve Sunucunun açtığı DEĞİL
        yeni_secim = next(k for k in kapilar if k != secim and k != acilan_kapi)
        if yeni_secim == araba:
            degistirerek_kazanma += 1

    # --- RAPORLAMA KISMI ---
    print("\n1. ORTAM ANALİZİ (ADİL DAĞILIM KONTROLÜ)")
    print(f"Araba Kapı 0'da: %{100 * araba_hangi_kapida[0]/simulasyon_sayisi:.2f}")
    print(f"Araba Kapı 1'de: %{100 * araba_hangi_kapida[1]/simulasyon_sayisi:.2f}")
    print(f"Araba Kapı 2'de: %{100 * araba_hangi_kapida[2]/simulasyon_sayisi:.2f}")
    
    print("\n2. OYUNCU ŞANSI (BAŞLANGIÇ)")
    print(f"İlk Seçimde Arabayı Tutturma: {ilk_secim_araba:,} kez (%{100 * ilk_secim_araba/simulasyon_sayisi:.2f})")
    print(f"İlk Seçimde Keçiye Denk Gelme: {ilk_secim_keci:,} kez (%{100 * ilk_secim_keci/simulasyon_sayisi:.2f})")
    print("(Not: Teorik olarak bu oran %33.3 vs %66.6 olmalıdır)")

    print("\n3. STRATEJİ SONUÇLARI (FİNAL)")
    print(f"KAPIYI DEĞİŞTİREN KAZANDI: {degistirerek_kazanma:,} kez")
    print(f"-> Kazanma Oranı: %{100 * degistirerek_kazanma / simulasyon_sayisi:.2f}")
    print("-" * 30)
    print(f"SABİT KALAN KAZANDI: {sabit_kalarak_kazanma:,} kez")
    print(f"-> Kazanma Oranı: %{100 * sabit_kalarak_kazanma / simulasyon_sayisi:.2f}")
    print("="*40)

# Simülasyonu 1.000.000 kez çalıştır
detayli_monty_hall_analizi(1000000)