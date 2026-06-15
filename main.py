from islemler import (
    kitap_ekle, kitaplari_listele, kitap_sil,
    uye_ekle, uyeleri_listele,
    odunc_ver, iade_al
)

def menü_goster():
    print("\n--- KÜTÜPHANE YÖNETİM SİSTEMİ ---")
    print("1. Yeni Kitap Ekle")
    print("2. Tüm Kitapları Listele")
    print("3. Kitap Sil")
    print("4. Yeni Üye Ekle")
    print("5. Tüm Üyeleri Listele")
    print("6. Kitap Ödünç Ver")
    print("7. Kitap İade Al")
    print("0. Çıkış")
    print("---------------------------------")

def ana_program():
    while True:
        menü_goster()
        secim = input("Yapmak istediğiniz işlemin numarasını girin: ")

        if secim == "1":
            baslik = input("Kitap Adı: ")
            yazar = input("Yazar Adı: ")
            sayfa = int(input("Sayfa Sayısı: "))
            kitap_ekle(baslik, yazar, sayfa)

        elif secim == "2":
            kitaplar = kitaplari_listele()
            print("\n=== KİTAP LİSTESİ ===")
            for k in kitaplar:
                # k[0]: ID, k[1]: Başlık, k[2]: Yazar, k[3]: Sayfa, k[4]: Durum
                print(f"ID: {k[0]} | İsim: {k[1]} | Yazar: {k[2]} | Sayfa: {k[3]} | Durum: {k[4]}")

        elif secim == "3":
            kitap_id = int(input("Silmek istediğiniz kitabın ID numarasını girin: "))
            kitap_sil(kitap_id)

        elif secim == "4":
            isim = input("Üye Adı Soyadı: ")
            eposta = input("E-posta Adresi: ")
            uye_ekle(isim, eposta)

        elif secim == "5":
            uyeler = uyeleri_listele()
            print("\n=== ÜYE LİSTESİ ===")
            for u in uyeler:
                # u[0]: ID, u[1]: İsim, u[2]: E-posta
                print(f"ID: {u[0]} | İsim: {u[1]} | E-posta: {u[2]}")

        elif secim == "6":
            kitap_id = int(input("Ödünç verilecek Kitap ID: "))
            uye_id = int(input("Ödünç alacak Üye ID: "))
            odunc_ver(kitap_id, uye_id)

        elif secim == "7":
            kitap_id = int(input("İade edilecek Kitap ID: "))
            iade_al(kitap_id)

        elif secim == "0":
            print("Sistemden çıkılıyor. İyi günler!")
            break
        else:
            print("Geçersiz seçim! Lütfen tekrar deneyin.")

if __name__ == "__main__":
    ana_program()