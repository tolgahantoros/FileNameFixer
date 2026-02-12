#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
FileNameFixer - Dosya ve klasör isimlerini düzenleyen araç
Türkçe karakterleri İngilizce karakterlere dönüştürür ve boşlukları _ ile değiştirir.
"""

import os
import sys


def turkce_karakter_donustur(metin):
    """
    Türkçe karakterleri İngilizce karşılıklarına dönüştürür.
    
    Args:
        metin (str): Dönüştürülecek metin
        
    Returns:
        str: Dönüştürülmüş metin
    """
    # Türkçe karakterler ve İngilizce karşılıkları
    turkce_karakterler = {
        'ç': 'c', 'Ç': 'C',
        'ğ': 'g', 'Ğ': 'G',
        'ı': 'i', 'İ': 'I',
        'ö': 'o', 'Ö': 'O',
        'ş': 's', 'Ş': 'S',
        'ü': 'u', 'Ü': 'U',
        'â': 'a', 'Â': 'A',
        'î': 'i', 'Î': 'I',
        'û': 'u', 'Û': 'U',
        ' ': '_'
    }
    
    # Her Türkçe karakteri İngilizce karşılığı ile değiştir
    sonuc = ''
    for karakter in metin:
        sonuc += turkce_karakterler.get(karakter, karakter)
    
    return sonuc


def klasorleri_donustur(dizin_yolu):
    """
    Belirtilen dizindeki tüm klasör ve dosyaların isimlerini dönüştürür (recursive).
    
    Args:
        dizin_yolu (str): Taranacak dizin yolu
    """
    if not os.path.exists(dizin_yolu):
        print(f"HATA: '{dizin_yolu}' dizini bulunamadı!")
        return
    
    if not os.path.isdir(dizin_yolu):
        print(f"HATA: '{dizin_yolu}' bir dizin değil!")
        return
    
    # Tüm dosya ve klasörleri topla (recursive)
    tum_ogeler = []
    
    try:
        for root, dirs, files in os.walk(dizin_yolu, topdown=False):
            # Önce dosyaları ekle
            for dosya in files:
                tam_yol = os.path.join(root, dosya)
                tum_ogeler.append((tam_yol, dosya, False))  # False = dosya
            
            # Sonra klasörleri ekle
            for klasor in dirs:
                tam_yol = os.path.join(root, klasor)
                tum_ogeler.append((tam_yol, klasor, True))  # True = klasör
                
    except PermissionError:
        print(f"HATA: '{dizin_yolu}' dizinine erişim izni yok!")
        return
    
    if not tum_ogeler:
        print(f"'{dizin_yolu}' dizininde dosya veya klasör bulunamadı.")
        return
    
    # Dosya ve klasör sayılarını hesapla
    dosya_sayisi = sum(1 for _, _, is_dir in tum_ogeler if not is_dir)
    klasor_sayisi = sum(1 for _, _, is_dir in tum_ogeler if is_dir)
    
    print(f"\nToplam {len(tum_ogeler)} öğe bulundu ({dosya_sayisi} dosya, {klasor_sayisi} klasör)\n")
    print("=" * 60)
    
    # Her öğe için işlem yap
    donusturulen_sayi = 0
    atlanilan_sayi = 0
    degisiklik_yok = 0
    
    for tam_yol, eski_isim, is_dir in tum_ogeler:
        yeni_isim = turkce_karakter_donustur(eski_isim)
        
        # İsim değişmişse yeniden adlandır
        if eski_isim != yeni_isim:
            ust_dizin = os.path.dirname(tam_yol)
            yeni_tam_yol = os.path.join(ust_dizin, yeni_isim)
            
            oge_tipi = "[KLASÖR]" if is_dir else "[DOSYA]"
            
            # Aynı isimde bir öğe zaten var mı kontrol et
            if os.path.exists(yeni_tam_yol):
                print(f"⚠️  {oge_tipi} ATLANDI: '{eski_isim}'")
                print(f"   → '{yeni_isim}' zaten mevcut!")
                print(f"   Konum: {ust_dizin}\n")
                atlanilan_sayi += 1
            else:
                try:
                    os.rename(tam_yol, yeni_tam_yol)
                    print(f"✓ {oge_tipi} DEĞİŞTİRİLDİ: '{eski_isim}'")
                    print(f"{'   ' if is_dir else '  '}              → '{yeni_isim}'")
                    print(f"   Konum: {ust_dizin}\n")
                    donusturulen_sayi += 1
                except Exception as e:
                    print(f"⚠️  {oge_tipi} HATA: '{eski_isim}' yeniden adlandırılamadı!")
                    print(f"   Hata: {str(e)}\n")
                    atlanilan_sayi += 1
        else:
            degisiklik_yok += 1
    
    print("=" * 60)
    print(f"\nÖzet:")
    print(f"  • Toplam öğe: {len(tum_ogeler)} ({dosya_sayisi} dosya, {klasor_sayisi} klasör)")
    print(f"  • Dönüştürülen: {donusturulen_sayi}")
    print(f"  • Atlanan/Hata: {atlanilan_sayi}")
    print(f"  • Değişiklik gerektirmeyen: {degisiklik_yok}")


def main():
    """Ana fonksiyon"""
    print("=" * 60)
    print("FILENAMEFIXER")
    print("Dosya ve klasör isimlerini düzenleme aracı")
    print("=" * 60)
    
    # Komut satırından dizin yolu al
    if len(sys.argv) > 1:
        dizin_yolu = sys.argv[1]
    else:
        # Kullanıcıdan dizin yolu iste
        dizin_yolu = input("\nDönüştürmek istediğiniz dizin yolunu girin\n(boş bırakırsanız mevcut dizin kullanılır): ").strip()
        
        # Boş bırakılırsa mevcut dizini kullan
        if not dizin_yolu:
            dizin_yolu = os.getcwd()
    
    print(f"\nİşlem yapılacak dizin: {dizin_yolu}")
    
    # Onay al
    onay = input("\nDevam etmek istiyor musunuz? (E/H): ").strip().upper()
    
    if onay == 'E':
        klasorleri_donustur(dizin_yolu)
        print("\nİşlem tamamlandı!")
    else:
        print("\nİşlem iptal edildi.")


if __name__ == "__main__":
    main()
