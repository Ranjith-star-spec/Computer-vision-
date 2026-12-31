from PIL import Image

# 1. Read the image
image = Image.open("sample.jpg")

# 2. Convert the image to Grayscale ('L' stands for Luminance)
gray_image = image.convert("L")

# 3. Display the images
image.show()
gray_image.show()

# 4. Save the grayscale image
gray_image.save("gray_sample.jpg")
