import sqlite3
from datetime import datetime

# Her fonksiyonda tekrar tekrar veritabanına bağlanmak için yardımcı bir fonksiyon
def baglanti_al():
    return sqlite3.connect("kutuphane.db")

# ==========================================
# 1. KİTAP İŞLEMLERİ (CRUD)
# ==========================================

# [CREATE] Yeni Kitap Ekleme
def kitap_ekle(baslik, yazar, sayfa_sayisi):
    baglanti = baglanti_al()
    imlec = baglanti.cursor()
    imlec.execute("INSERT INTO kitaplar (baslik, yazar, sayfa_sayisi) VALUES (?, ?, ?)", 
                  (baslik, yazar, sayfa_sayisi))
    baglanti.commit()
    baglanti.close()
    print(f"'{baslik}' kitabı başarıyla eklendi!")

# [READ] Tüm Kitapları Listeleme
def kitaplari_listele():
    baglanti = baglanti_al()
    imlec = baglanti.cursor()
    imlec.execute("SELECT * FROM kitaplar")
    kitaplar = imlec.fetchall()
    baglanti.close()
    return kitaplar

# [DELETE] Kitap Silme
def kitap_sil(kitap_id):
    baglanti = baglanti_al()
    imlec = baglanti.cursor()
    imlec.execute("DELETE FROM kitaplar WHERE id = ?", (kitap_id,))
    baglanti.commit()
    baglanti.close()
    print(f"{kitap_id} ID'li kitap silindi!")

# ==========================================
# 2. ÜYE İŞLEMLERİ (CRUD)
# ==========================================

# [CREATE] Yeni Üye Ekleme
def uye_ekle(isim, eposta):
    baglanti = baglanti_al()
    imlec = baglanti.cursor()
    try:
        imlec.execute("INSERT INTO uyeler (isim, eposta) VALUES (?, ?)", (isim, eposta))
        baglanti.commit()
        print(f"'{isim}' isimli üye başarıyla kaydedildi!")
    except sqlite3.IntegrityError:
        print("Hata: Bu e-posta adresiyle zaten bir üye var!")
    baglanti.close()

# [READ] Tüm Üyeleri Listeleme
def uyeleri_listele():
    baglanti = baglanti_al()
    imlec = baglanti.cursor()
    imlec.execute("SELECT * FROM uyeler")
    uyeler = imlec.fetchall()
    baglanti.close()
    return uyeler

# ==========================================
# 3. ÖDÜNÇ ALMA / İADE İŞLEMLERİ
# ==========================================

# Kitap Ödünç Verme
def odunc_ver(kitap_id, uye_id):
    baglanti = baglanti_al()
    imlec = baglanti.cursor()
    
    # Kitap mevcut mu kontrol et
    imlec.execute("SELECT durum FROM kitaplar WHERE id = ?", (kitap_id,))
    kitap = imlec.fetchone()
    
    if kitap and kitap[0] == 'Mevcut':
        bugun = datetime.now().strftime("%Y-%m-%d")
        # Ödünç tablosuna ekle
        imlec.execute("INSERT INTO odunc_alma (kitap_id, uye_id, alis_tarihi) VALUES (?, ?, ?)", 
                      (kitap_id, uye_id, bugun))
        # Kitabın durumunu güncelle
        imlec.execute("UPDATE kitaplar SET durum = 'Ödünç Verildi' WHERE id = ?", (kitap_id,))
        baglanti.commit()
        print("Kitap başarıyla ödünç verildi!")
    else:
        print("Hata: Kitap bulunamadı veya zaten ödünç verilmiş!")
    baglanti.close()

# Kitap İade Alma
def iade_al(kitap_id):
    baglanti = baglanti_al()
    imlec = baglanti.cursor()
    bugun = datetime.now().strftime("%Y-%m-%d")
    
    # Ödünç tablosunda teslim tarihini güncelle
    imlec.execute("UPDATE odunc_alma SET teslim_tarihi = ? WHERE kitap_id = ? AND teslim_tarihi IS NULL", 
                  (bugun, kitap_id))
    # Kitabın durumunu tekrar 'Mevcut' yap
    imlec.execute("UPDATE kitaplar SET durum = 'Mevcut' WHERE id = ?", (kitap_id,))
    
    baglanti.commit()
    baglanti.close()
    print("Kitap başarıyla iade alındı!")