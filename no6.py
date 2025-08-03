import cv2
import numpy as np
import matplotlib.pyplot as plt

# histogram quantization 
def quantize_image(image, k):
    # Mengubah gambar menjadi array 2D untuk K-means (setiap piksel diwakili oleh 3 nilai RGB)
    data = image.reshape((-1, 3))
    data = np.float32(data)
    
    # Kriteria K-means: berhenti setelah 10 iterasi atau perbedaan < 1.0
    criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 10, 1.0)
    _, labels, centers = cv2.kmeans(data, k, None, criteria, 10, cv2.KMEANS_RANDOM_CENTERS)
    
    # Ubah nilai centroid (centers) ke bentuk integer
    centers = np.uint8(centers)
    
    # Gantikan setiap piksel dengan centroid terdekat
    quantized_data = centers[labels.flatten()]
    quantized_image = quantized_data.reshape((image.shape))
    
    return quantized_image

# Membaca gambar
image = cv2.imread("jambu-merah.jpg")
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Mengatur jumlah cluster (warna) yang diinginkan
k = 8  # Anda bisa mencoba berbagai nilai k untuk hasil yang berbeda
quantized_image = quantize_image(image_rgb, k)

# Tampilanan citra asli dan citra setelah quantization
plt.figure(figsize=(12, 6))
plt.subplot(1, 2, 1)
plt.imshow(image_rgb)
plt.title("Citra Asli")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(quantized_image)
plt.title(f"Citra Setelah Quantization (k={k})")
plt.axis("off")

plt.show()