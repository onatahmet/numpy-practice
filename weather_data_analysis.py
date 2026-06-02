import numpy as np

sehirler = np.array(["Istanbul", "Ankara", "Izmir", "Antalya"])

# sehirler arrayinin shape ve ndim(boyut) yazdiralim

print(
    f"sehirler array shape :{sehirler.shape} boyut:{sehirler.ndim} dtype : {sehirler.dtype}"
)

print("*****************")
# Bu arrayimizde sicakliklar tutulacak

# Her satır bir şehir, her sütun bir ay (Ocak - Aralık)
sicakliklar = np.array(
    [
        [5, 6, 8, 13, 18, 23, 25, 25, 21, 16, 11, 7],  # Istanbul
        [0, 2, 7, 12, 17, 22, 25, 25, 20, 13, 6, 2],  # Ankara
        [8, 9, 12, 17, 22, 27, 30, 30, 26, 20, 14, 9],  # Izmir
        [10, 11, 14, 18, 23, 28, 32, 32, 28, 22, 16, 11],  # Antalya
    ],
    dtype=np.float32,
)
# sicakliklar array shape boyut ve dtype
print(
    f"Sicakliklar array shape :{sicakliklar.shape} boyut:{sicakliklar.ndim} dtype : {sicakliklar.dtype}"
)

# her sehrin yillik ortalama sıcaklıgını bulalım
ortalama_array = np.mean(sicakliklar, axis=1)
print(f"Sehirlierin ortalama sicakliklari : {ortalama_array}")

en_sicak_Sehir_index = np.argmax(ortalama_array)
print(f"en sicak sehir : {sehirler[en_sicak_Sehir_index]}")

en_soguk_sehir_index = np.argmin(ortalama_array)
print(f"en soguk sehir : {sehirler[en_soguk_sehir_index]}")


# aylik analiz

# her ayın ortalama sıcaklıgı
aylik_ortalama = np.mean(sicakliklar, axis=0)
print(f"aylik ortalama sicakliklar : {aylik_ortalama}")

en_sicak_ay = np.argmax(aylik_ortalama)
print(f"en sicak ay : {en_sicak_ay+1}")

en_soguk_ay = np.argmin(aylik_ortalama)
print(f"en soguk ay : {en_soguk_ay + 1}")


# mevsimler icin analiz :

kis_mevsimi = sicakliklar[:, [11, 0, 1]].copy()
print(kis_mevsimi.base is None)

ilk_bahar_mevsimi = sicakliklar[:, [2, 3, 4]].copy()
yaz_mevsimi = sicakliklar[:, [5, 6, 7]].copy()

son_bahar_mevsimi = sicakliklar[:, [8, 9, 10]].copy()


print(kis_mevsimi)
kis_ortalama = np.mean(kis_mevsimi)
print(kis_ortalama)

ilk_bahar_ort = np.mean(ilk_bahar_mevsimi)
print(ilk_bahar_ort)

yaz_ort = np.mean(yaz_mevsimi)
print(yaz_ort)

son_ort = np.mean(son_bahar_mevsimi)
print(son_ort)


# her sehir icin standart sapma = array

sehir_std = np.std(sicakliklar, axis=1)
# sicaklik olarak en dalgalı ve degısken sıcaklıktakı sehır
index = np.argmax(sehir_std)
print(f"Standart sapmasi en yuksek (sicaklik) olan sehir : {sehirler[index]}")


# Q1 , Q2 , IQR

q1 = np.percentile(sicakliklar, 25)
q3 = np.percentile(sicakliklar, 75)
iqr = q3 - q1
print(f"ceyrekler arasi aciklik : {iqr}")

# 0ın altında deger var mı ?
kosul = sicakliklar < 0
print(f"0 in altindaki sicakliklar {sicakliklar[kosul]}")

# sıcaklıklarda donusum fahreniht cinsinden
yeni_sicaklik = (sicakliklar * 1.8) + 32

# sıcakliklari normalize et 0 - 1 arasi
normalize_sicaklik = (yeni_sicaklik - np.min(yeni_sicaklik)) / (
    np.max(yeni_sicaklik) - np.min(yeni_sicaklik)
)
print(f":normalize edilmis sicakliklar : {normalize_sicaklik}")

# sıcaklıkları kategorize et

sicakliklar_kategori = np.where(
    sicakliklar > 25,
    "sicak",
    np.where(sicakliklar > 10, "iliman", "soguk"),  # En sonda iki parantez )) olmalı
)

print(sicakliklar_kategori)

# her sehrin kumulatıf ortalama sıcaklıgını hesapla
kumulatif_toplam = np.cumsum(sicakliklar, axis=1)  # Ayları birbiri üstüne toplar
aylar_dizisi = np.arange(1, 13)  # [1, 2, 3 ... 12] dizisi oluşturur
kumulatif_ortalama = kumulatif_toplam / aylar_dizisi


# en sıcak sehrin en soguk ayını bul
# 1. Adım: En sıcak şehrin (Antalya) 12 aylık sıcaklık verisini çekiyoruz
en_sicak_sehir_verisi = sicakliklar[en_sicak_Sehir_index]

# 2. Adım: Bu 12 ay içindeki EN SOĞUK (minimum) ayın indeksini buluyoruz
en_soguk_ay_idx = np.argmin(en_sicak_sehir_verisi)

print(
    f"En sıcak şehrin ({sehirler[en_sicak_Sehir_index]}) en soğuk ayı: {en_soguk_ay_idx + 1}. ay"
)
print(f"Sıcaklık değeri: {en_sicak_sehir_verisi[en_soguk_ay_idx]} derece")
# en soguk sehrin en sıcak ayını bul
