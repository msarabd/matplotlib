import matplotlib.pyplot as plt
import numpy as np

# Buat data acak normal (1000 sampel)
data = np.random.randn(1000)       # menghasilkan 1000 angka acak dari distribusi normal

# Tampilkan histogram
plt.hist(
    data,                          # data yang akan diplot
    bins=30,                       # jumlah bin (interval) untuk membagi data
    color='skyblue',               # warna batang histogram
    edgecolor='black',             # warna garis tepi batang
    alpha=0.7,                     # transparansi (1 = solid, 0 = transparan)
    density=False                  # False = frekuensi, True = probabilitas (normalisasi)
)

plt.title("Contoh Histogram dengan Properti")  # judul grafik
plt.xlabel("Nilai")                            # label sumbu X
plt.ylabel("Frekuensi")                        # label sumbu Y
plt.show()                                     # tampilkan grafik