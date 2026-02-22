#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Mac Encoding Fixer - Mac'ten gelen ciddi bozuk karakterleri düzelten araç
"""

import os
import sys


def mac_karakter_duzelt(metin):
    """
    Mac'ten gelen bozuk karakterleri düzeltir.
    """
    # Önce özel karakter kombinasyonlarını düzelt
    # İki karakterli kombinasyonlar (sıra önemli!)
    duzeltmeler_2 = {
        'c╠g': 'ç',
        'c╠ğ': 'ç',
        's╠g': 'ş',
        's╠ğ': 'ş',
        'g╠g': 'ğ',
        'g╠ğ': 'ğ',
        'g╠å': 'ğ',
        'o╠ê': 'ö',
        'u╠ê': 'ü',
        'u╠å': 'ü',
        'c╠ğ': 'ç',
        'C╠G': 'Ç',
        'S╠G': 'Ş',
        'G╠G': 'Ğ',
        'O╠Ê': 'Ö',
        'U╠Ê': 'Ü',
        '─▒': 'ı',
        '─░': 'ı',
        '\u2500\u2592': 'ı',
        '\u2500\u2593': 'ı',
    }
    
    sonuc = metin
    
    # İki karakterli kombinasyonları düzelt
    for bozuk, duzgun in duzeltmeler_2.items():
        sonuc = sonuc.replace(bozuk, duzgun)
    
    # Kalan combining karakterleri temizle
    temizlenecek = ['╠ğ', '╠g', '╠å', '╠ê', '╠Ê', '╠G', '╠c', '╠C']
    for karakter in temizlenecek:
        sonuc = sonuc.replace(karakter, '')
    
    return sonuc


def turkce_ingilizceye_cevir(metin):
    """
    Türkçe karakterleri İngilizce'ye çevirir.
    """
    ceviri = {
        'ç': 'c', 'Ç': 'C',
        'ğ': 'g', 'Ğ': 'G',
        'ı': 'i', 'İ': 'I',
        'ö': 'o', 'Ö': 'O',
        'ş': 's', 'Ş': 'S',
        'ü': 'u', 'Ü': 'U',
        ' ': '_'
    }
    
    sonuc = ''
    for karakter in metin:
        sonuc += ceviri.get(karakter, karakter)
    
    return sonuc


def klasorleri_donustur(dizin_yolu, ingilizceye_cevir=True):
    """
    Tüm klasör ve dosyaları düzeltir.
    """
    if not os.path.exists(dizin_yolu):
        print(f"HATA: '{dizin_yolu}' bulunamadı!")
        return
    
    tum_ogeler = []
    
    try:
        for root, dirs, files in os.walk(dizin_yolu, topdown=False):
            for dosya in files:
                tam_yol = os.path.join(root, dosya)
                tum_ogeler.append((tam_yol, dosya, False))
            
            for klasor in dirs:
                tam_yol = os.path.join(root, klasor)
                tum_ogeler.append((tam_yol, klasor, True))
                
    except Exception as e:
        print(f"HATA: {e}")
        return
    
    dosya_sayisi = sum(1 for _, _, is_dir in tum_ogeler if not is_dir)
    klasor_sayisi = sum(1 for _, _, is_dir in tum_ogeler if is_dir)
    
    print(f"\nToplam {len(tum_ogeler)} öğe bulundu ({dosya_sayisi} dosya, {klasor_sayisi} klasör)\n")
    print("=" * 70)
    
    donusturulen = 0
    atlanilan = 0
    degisiklik_yok = 0
    
    for tam_yol, eski_isim, is_dir in tum_ogeler:
        # Önce Mac karakterlerini düzelt
        yeni_isim = mac_karakter_duzelt(eski_isim)
        
        # Türkçe'den İngilizce'ye çevir
        if ingilizceye_cevir:
            yeni_isim = turkce_ingilizceye_cevir(yeni_isim)
        
        if eski_isim != yeni_isim:
            ust_dizin = os.path.dirname(tam_yol)
            yeni_tam_yol = os.path.join(ust_dizin, yeni_isim)
            
            oge_tipi = "[KLASÖR]" if is_dir else "[DOSYA]"
            
            if os.path.exists(yeni_tam_yol):
                print(f"⚠️  {oge_tipi} ATLANDI: '{eski_isim}'")
                print(f"   → '{yeni_isim}' zaten mevcut!\n")
                atlanilan += 1
            else:
                try:
                    os.rename(tam_yol, yeni_tam_yol)
                    print(f"✓ {oge_tipi} '{eski_isim}' → '{yeni_isim}'")
                    donusturulen += 1
                except Exception as e:
                    print(f"⚠️  HATA: '{eski_isim}' - {e}\n")
                    atlanilan += 1
        else:
            degisiklik_yok += 1
    
    print("=" * 70)
    print(f"\nÖzet:")
    print(f"  Toplam: {len(tum_ogeler)} ({dosya_sayisi} dosya, {klasor_sayisi} klasör)")
    print(f"  Düzeltilen: {donusturulen}")
    print(f"  Atlanan: {atlanilan}")
    print(f"  Değişiklik gerektirmeyen: {degisiklik_yok}")


def main():
    print("=" * 70)
    print("MAC ENCODING FIXER")
    print("=" * 70)
    
    if len(sys.argv) > 1:
        dizin_yolu = sys.argv[1]
        ingilizceye_cevir = False
        
        # 2. parametre varsa İngilizce'ye çevirme seçeneği
        if len(sys.argv) > 2 and sys.argv[2] == '--turkce':
            ingilizceye_cevir = False
            print("\n→ Sadece bozuk karakterler düzeltilecek (Türkçe korunacak)")
        elif len(sys.argv) > 2 and sys.argv[2] == '--ingilizce':
            ingilizceye_cevir = True
            print("\n→ Düzelt + Türkçe → İngilizce")
        else:
            print("\n→ Sadece bozuk karakterler düzeltilecek (varsayılan)")
        
        print(f"\nİşlem yapılacak: {dizin_yolu}")
        klasorleri_donustur(dizin_yolu, ingilizceye_cevir)
        print("\n✓ İşlem tamamlandı!")
    else:
        dizin_yolu = input("\nDizin yolu: ").strip()
        if not dizin_yolu:
            dizin_yolu = os.getcwd()
        
        print(f"\nİşlem yapılacak: {dizin_yolu}")
        
        print("\n1) Sadece bozuk karakterleri düzelt")
        print("2) Düzelt + Türkçe → İngilizce")
        
        secim = input("\nSeçim (1/2): ").strip()
        ingilizceye_cevir = (secim == '2')
        
        onay = input("\nDevam? (E/H): ").strip().upper()
        
        if onay == 'E':
            klasorleri_donustur(dizin_yolu, ingilizceye_cevir)
            print("\n✓ İşlem tamamlandı!")
        else:
            print("\nİptal edildi.")


if __name__ == "__main__":
    main()
