import matplotlib.pyplot as plt   
import numpy as np                

# Buat data acak normal (100 sampel)
data = np.random.randn(100)       # menghasilkan 100 angka acak dari distribusi normal (mean=0, std=1)

# Tampilkan boxplot
plt.boxplot(
    data,                         # data yang akan divisualisasikan
    notch=False,                  # True = kotak ada lekukan di median, False = kotak biasa
    vert=True,                    # True = orientasi vertikal, False = horizontal
    patch_artist=True,            # True = kotak diisi warna, False = hanya garis
    widths=0.5,                   # lebar kotak (default 0.5)
    showmeans=True                # tampilkan mean (rata-rata) sebagai simbol tambahan
)

plt.title("Contoh Boxplot dengan Properti")  # judul grafik
plt.xlabel("Sampel")                         # label sumbu X
plt.ylabel("Nilai")                          # label sumbu Y
plt.show()                                   # tampilkan grafik