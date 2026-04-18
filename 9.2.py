from PIL import Image

img = Image.open('Crazy_Frog.jpg')

# Уменьшенная в 3 раза
img_small = img.reduce(3)
img_small.save('Crazy_Frog_small.jpg')
print("Сохранено: Crazy_Frog_small.jpg (уменьшено в 3 раза)")

# Горизонтально
img_h_mirror = img.transpose(Image.FLIP_LEFT_RIGHT)
img_h_mirror.save('Crazy_Frog_h_mirror.jpg')
print("Сохранено: Crazy_Frog_h_mirror.jpg (горизонтальное зеркало)")

# Вертикально
img_v_mirror = img.transpose(Image.FLIP_TOP_BOTTOM)
img_v_mirror.save('Crazy_Frog_v_mirror.jpg')
print("Сохранено: Crazy_Frog_v_mirror.jpg (вертикальное зеркало)")
