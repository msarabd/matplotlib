import matplotlib.pyplot as plt  

# Data x dan y
x = [5, 7, 8, 7, 6, 9, 5, 6, 7]   # List berisi koordinat X (variabel pertama)
y = [99, 86, 87, 88, 100, 86, 103, 87, 94]  # List berisi koordinat Y (variabel kedua)

# Membuat scatter plot
plt.scatter(x, y, color='red', marker='o')  # Membuat titik-titik sebar; argumen:
                                            # - x = posisi horizontal
                                            # - y = posisi vertikal
                                            # - color = warna titik
                                            # - marker = bentuk titik ('o', 'x', '^', dll)

plt.title("Contoh Scatter Plot")  # Memberi judul grafik
plt.xlabel("X")                   # Label sumbu X
plt.ylabel("Y")                   # Label sumbu Y
plt.show()                        # Menampilkan grafik ke layar