import cv2
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import pyplot
from os.path import basename
from os.path import splitext
from PIL import Image

# membaca gambar/citra
image = cv2.imread('jambu-merah.jpg')  # jambu-merah.jpg

# konversi RGB
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)



# Inisialisasi warna untuk setiap kanal
colors = ('r', 'g', 'b')
channel_names = ('Red', 'Green', 'Blue')

# Plot histogram untuk setiap kanal warna
plt.figure(figsize=(10, 5))
plt.title("Grafik histogram")
plt.xlabel("Intensitas Piksel")
plt.ylabel("Jumlah Piksel")

# Menghitung dan menampilkan histogram
for i, color in enumerate(colors):
    histogram = cv2.calcHist([image], [i], None, [256], [0, 256])
    plt.plot(histogram, color=color, label=f'{channel_names[i]} channel')
    plt.xlim([0, 256])

# Menampilkan legenda
plt.legend()
plt.show()