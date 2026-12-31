import cv2
import matplotlib.pyplot as plt

image = cv2.imread("sample.jpg", cv2.IMREAD_GRAYSCALE)

if image is None:
    print("Error: Could not load the image. Check the file path.")
else:
    equalized = cv2.equalizeHist(image)

    plt.figure(figsize=(12, 8))

    plt.subplot(2, 2, 1)
    plt.title("Original Image")
    plt.imshow(image, cmap="gray")
    plt.axis("off")

    plt.subplot(2, 2, 2)
    plt.title("Histogram Equalized Image")
    plt.imshow(equalized, cmap="gray")
    plt.axis("off")

    plt.subplot(2, 2, 3)
    plt.title("Original Histogram")
    plt.hist(image.ravel(), bins=256, range=[0, 256], color="gray")
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Frequency")

    plt.subplot(2, 2, 4)
    plt.title("Equalized Histogram")
    plt.hist(equalized.ravel(), bins=256, range=[0, 256], color="black")
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Frequency")

    plt.tight_layout()
    plt.show()

    cv2.imwrite("equalized_sample.jpg", equalized)
