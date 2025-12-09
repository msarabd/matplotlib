import matplotlib.pyplot as plt
import numpy as np

# Label kategori
labels = np.array(['A', 'B', 'C', 'D', 'E'])   # nama kategori
values = np.array([4, 3, 5, 2, 4])             # nilai tiap kategori

# Hitung sudut untuk tiap kategori
angles = np.linspace(0, 2*np.pi, len(labels), endpoint=False)

# Tutup lingkaran (tambahkan nilai pertama di akhir agar grafik tertutup)
values = np.concatenate((values, [values[0]]))
angles = np.concatenate((angles, [angles[0]]))

# Buat subplot dengan koordinat polar (lingkaran)
fig, ax = plt.subplots(subplot_kw={'polar': True})

# Plot garis radar
ax.plot(
    angles, values,
    'o-', linewidth=2,   # 'o-' = garis dengan titik
    color='blue'
)

# Isi area radar
ax.fill(
    angles, values,
    alpha=0.25,          # transparansi area
    color='blue'
)

# Atur label kategori di sumbu lingkaran
ax.set_xticks(angles[:-1])       # posisi label
ax.set_xticklabels(labels)       # nama kategori

plt.title("Contoh Radar Chart")  # judul grafik
plt.show()                       # tampilkan grafik