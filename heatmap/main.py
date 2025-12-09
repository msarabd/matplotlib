import matplotlib.pyplot as plt
import numpy as np

# Buat data matriks 6x6 acak
data = np.random.rand(6, 6)

# Tampilkan heatmap
plt.imshow(
    data, 
    cmap='coolwarm',        # colormap: skema warna (biru = rendah, merah = tinggi)
    interpolation='nearest',# cara isi antar piksel ('nearest' = kotak jelas)
    aspect='equal',         # rasio sumbu, 'equal' = kotak tetap persegi
    vmin=0, vmax=1,         # batas minimum & maksimum nilai untuk skala warna
    alpha=1.0,              # transparansi (1 = solid, 0 = transparan)
    extent=[0,6,0,6]        # koordinat batas (xmin, xmax, ymin, ymax)
)

plt.colorbar(label="Skala Nilai")  # tambahkan legenda skala warna
plt.title("Contoh Heatmap dengan Properti")
plt.xlabel("Sumbu X")
plt.ylabel("Sumbu Y")
plt.show()