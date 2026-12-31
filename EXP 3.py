from PIL import Image, ImageFilter

image = Image.open("sample.jpg")
gray_image = image.convert("L")
edges = gray_image.filter(ImageFilter.FIND_EDGES)

image.show()
edges.show()

edges.save("edges_sample.jpg")
