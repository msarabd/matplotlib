import matplotlib.pyplot as plt  

# Data kategori dan nilai
kategori = ['A', 'B', 'C', 'D']  # List berisi label kategori (sumbu X)
nilai = [10, 15, 7, 12]          # List berisi nilai tiap kategori (sumbu Y)

# Membuat bar chart
plt.bar(kategori, nilai, color='skyblue')  # Membuat batang vertikal; argumen:
                                           # - kategori = posisi X
                                           # - nilai = tinggi batang
                                           # - color = warna batang

plt.title("Contoh Bar Chart")   # Memberi judul pada grafik
plt.xlabel("Kategori")          # Label untuk sumbu X
plt.ylabel("Nilai")             # Label untuk sumbu Y
plt.show()                      # Menampilkan grafik ke layar