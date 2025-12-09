import numpy as np
import matplotlib.pyplot as plt

# Membuat data

sudut = np.arange(0,360,1)
y = np.sin(np.deg2rad(sudut))

# Membuat plot

plt.plot(sudut, y)
plt.ylabel("magnituda")
plt.xlabel("sudut")

plt.yticks([-1,0,1]) # sticks pada axis-y hanya ada 3 titik, yaitu -1, 0, 1 (tanda skala)
plt.xticks([0,90,180,270,360],
           [r"$ {0}^0$", r"$ {90}^0$", r"$ {180}^0$", r"$ {270}^0$", r"$ {360}^0$"]) # meanambahkan pangkat derajat pada masing2 sticks

# Menampilkan plot

plt.show()