# FileNameFixer

Dosya ve klasör isimlerini otomatik olarak düzenleyen araç koleksiyonu.

## Araçlar

### 1. File_Name_Fixer.py
Temel dosya adı düzenleme aracı.

**Özellikler:**
✓ Türkçe karakterleri İngilizce karakterlere dönüştürür  
✓ Boşlukları alt çizgi (_) ile değiştirir  
✓ Tüm alt klasörleri ve dosyaları recursive olarak işler  
✓ Hem dosya hem klasör isimlerini düzenler  
✓ İşlem öncesi onay alır  
✓ Detaylı işlem raporu gösterir

### 2. Mac_Encoding_Fixer.py
Mac'ten gelen ZIP dosyalarındaki bozuk karakterleri düzelten araç.

**Özellikler:**
✓ Mac OS X NFD encoding sorunlarını düzeltir  
✓ "kad─▒n" gibi bozuk karakterleri "kadın" olarak düzeltir  
✓ İsteğe bağlı olarak Türkçe karakterleri İngilizce'ye çevirir  
✓ Combining karakterleri (╠g, ╠ê, vb.) temizler  
✓ Komut satırı parametreleriyle otomatik çalışabilir  

## Dönüşüm Tablosu

| Türkçe | İngilizce |
|--------|-----------|
| ç, Ç   | c, C      |
| ğ, Ğ   | g, G      |
| ı, İ   | i, I      |
| ö, Ö   | o, O      |
| ş, Ş   | s, S      |
| ü, Ü   | u, u      |
| â, Â   | a, A      |
| î, Î   | i, I      |
| û, Û   | u, U      |
| boşluk | _         |

## Kullanım

### File_Name_Fixer.py

**Komut Satırından:**
```bash
python File_Name_Fixer.py "C:\dizin\yolu"
```

**İnteraktif Mod:**
```bash
python File_Name_Fixer.py
```

### Mac_Encoding_Fixer.py

**Sadece bozuk karakterleri düzelt (Türkçe koru):**
```bash
python Mac_Encoding_Fixer.py "C:\dizin\yolu" --turkce
```

**Düzelt ve İngilizce'ye çevir:**
```bash
python Mac_Encoding_Fixer.py "C:\dizin\yolu" --ingilizce
```

**İnteraktif Mod:**
```bash
python Mac_Encoding_Fixer.py
```

## Örnekler

### File_Name_Fixer.py

**Öncesi:**
```
Öğrenci Dökümanları/
  Çalışma Notları.txt
  Üniversite İşleri/
    Sınav Soruları.pdf
```

**Sonrası:**
```
Ogrenci_Dokumanlari/
  Calisma_Notlari.txt
  Universite_Isleri/
    Sinav_Sorulari.pdf
```

### Mac_Encoding_Fixer.py

**Öncesi (Mac ZIP'ten çıkan bozuk karakterler):**
```
kad─▒n/
  c╠gocuk_u╠êru╠ênleri.txt
  yes╠gil_s╠gapka.png
```

**Sonrası (--turkce ile):**
```
kadın/
  çocuk_ürünleri.txt
  yeşil_şapka.png
```

**Sonrası (--ingilizce ile):**
```
kadin/
  cocuk_urunleri.txt
  yesil_sapka.png
```

## Güvenlik

- Her iki script de işlem yapmadan önce onay alır (interaktif modda)
- Aynı isimde dosya varsa üzerine yazmaz, atlar
- Hata durumlarında detaylı mesaj gösterir
- Orijinal dosyalara zarar vermez (sadece yeniden adlandırır)
- Komut satırı parametreleriyle otomatik çalışabilir

## Gereksinimler

- Python 3.6 veya üzeri
- Standart Python kütüphaneleri (ek kurulum gerektirmez)

## Lisans

MIT License

## Geliştirici

Toros - 2026
