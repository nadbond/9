from PIL import Image

image = Image.open(r'C:\Users\111\Desktop\Crazy_Frog.jpg')

print(f"Размер изображения: {image.size}")
print(f"Формат: {image.format}")
print(f"Цветовая модель: {image.mode}")

image.show()