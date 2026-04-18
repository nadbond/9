from PIL import Image, ImageDraw

# Папка, где лежат картинки и куда будем сохранять
folder_path = r'C:\Users\111\Desktop\картинки до'

# Список файлов
files = ['1.jpg', '2.jpg', '3.jpg', '4.jpg', '5.jpg']

for filename in files:
    try:
        # Полный путь к файлу
        file_path = f'{folder_path}/{filename}'
        
        # Открываем изображение
        image = Image.open(file_path)
        
        # Создаем объект для рисования
        draw = ImageDraw.Draw(image)
        
        # Текст водяного знака
        text = 'Жулик, не воруй'
        
        # Получаем размеры
        width, height = image.size
        
        # Координаты (правый нижний угол)
        x = width - 200
        y = height - 30
        
        # Рисуем текст белым цветом
        draw.text((x, y), text, fill=(255, 255, 255))
        
        # Новое имя файла (добавляем _wm, чтобы не затереть оригинал)
        new_filename = f"{filename[:-4]}_wm.jpg"
        new_file_path = f'{folder_path}/{new_filename}'
        
        # Сохраняем
        image.save(new_file_path)
        print(f" {filename} → {new_filename}")
        
    except Exception as e:
        print(f" Ошибка с {filename}: {e}")