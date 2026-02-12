# FileNameFixer

Dosya ve klasör isimlerini otomatik olarak düzenleyen araç.

## Özellikler

✓ Türkçe karakterleri İngilizce karakterlere dönüştürür  
✓ Boşlukları alt çizgi (_) ile değiştirir  
✓ Tüm alt klasörleri ve dosyaları recursive olarak işler  
✓ Hem dosya hem klasör isimlerini düzenler  
✓ İşlem öncesi onay alır  
✓ Detaylı işlem raporu gösterir  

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

### Komut Satırından

```bash
python dizin_converter.py "C:\dizin\yolu"
```

### İnteraktif Mod

Yol parametresi olmadan çalıştırırsanız, size dizin yolu sorulacaktır:

```bash
python dizin_converter.py
```

## Örnekler

### Öncesi
```
Öğrenci Dökümanları/
  Çalışma Notları.txt
  Üniversite İşleri/
    Sınav Soruları.pdf
```

### Sonrası
```
Ogrenci_Dokumanlari/
  Calisma_Notlari.txt
  Universite_Isleri/
    Sinav_Sorulari.pdf
```

## Gereksinimler

- Python 3.6 veya üzeri

## Güvenlik

- Script işlem yapmadan önce onay alır
- Aynı isimde dosya varsa üzerine yazmaz
- Hata durumlarında detaylı mesaj gösterir
- Orijinal dosyalara zarar vermez (sadece yeniden adlandırır)

## Lisans

MIT License

## Geliştirici

Toros - 2026
