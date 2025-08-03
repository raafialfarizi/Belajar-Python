import cv2


# mengonversi gambar menjadi Grayscale dan Biner
def convert_image(image_path):
    # Membaca citra
    image = cv2.imread(image_path)

    # Konversi citra ke Grayscale
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Konversi citra menjadi Biner (thresholding)
    # Nilai threshold ditetapkan 
    _, binary_image = cv2.threshold(gray_image, 127, 255, cv2.THRESH_BINARY)

    # memvisualisasikan Hasilnya
    cv2.imshow('Original Image', image)
    cv2.imshow('Grayscale Image', gray_image)
    cv2.imshow('Binary Image', binary_image)

    # Hasil Konversi Disimpan
    cv2.imwrite('grayscale_image.jpg', gray_image)
    cv2.imwrite('binary_image.jpg', binary_image)

    # Menunggu sampai tombolnya di tekan
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# Mengonversi citra berwarna dari gambar yang saya gunakan (gambarlucu.jpg)
convert_image('gambarlucu.jpg')
