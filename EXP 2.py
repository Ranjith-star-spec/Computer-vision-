from PIL import Image, ImageFilter

# 1. Read the image
image = Image.open("sample.jpg")

# 2. Apply Gaussian Blur
# radius controls the intensity of the blur (higher = blurrier)
blurred_image = image.filter(ImageFilter.GaussianBlur(radius=5))

# 3. Display the images
image.show()
blurred_image.show()

# 4. Save the blurred image
blurred_image.save("blurred_sample.jpg")
