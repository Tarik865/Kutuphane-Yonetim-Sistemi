import sqlite3

def veritabani_kur():
    # Kütüphane veritabanı dosyasına bağlanıyoruz (Yoksa otomatik oluşturulur)
    baglanti = sqlite3.connect("kutuphane.db")
    imlec = baglanti.cursor()

    # 1. Kitaplar Tablosu
    imlec.execute("""
    CREATE TABLE IF NOT EXISTS kitaplar (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        baslik TEXT NOT NULL,
        yazar TEXT NOT NULL,
        sayfa_sayisi INTEGER,
        durum TEXT DEFAULT 'Mevcut'
    )
    """)

    # 2. Üyeler Tablosu
    imlec.execute("""
    CREATE TABLE IF NOT EXISTS uyeler (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        isim TEXT NOT NULL,
        eposta TEXT UNIQUE
    )
    """)

    # 3. Ödünç Alma Tablosu
    imlec.execute("""
    CREATE TABLE IF NOT EXISTS odunc_alma (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        kitap_id INTEGER,
        uye_id INTEGER,
        alis_tarihi TEXT,
        teslim_tarihi TEXT,
        FOREIGN KEY(kitap_id) REFERENCES kitaplar(id),
        FOREIGN KEY(uye_id) REFERENCES uyeler(id)
    )
    """)

    # Değişiklikleri kaydedip bağlantıyı kapatıyoruz
    baglanti.commit()
    baglanti.close()
    print("Veritabanı ve tablolar başarıyla oluşturuldu!")

# Bu dosya doğrudan çalıştırıldığında fonksiyonu devreye sok
if __name__ == "__main__":
    veritabani_kur()