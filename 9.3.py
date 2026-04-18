from PIL import Image, ImageFilter

# Список файлов
files = ['1.jpg', '2.jpg', '3.jpg', '4.jpg', '5.jpg']

for filename in files:
    try:
        # Открываем из папки "картинки до"
        img = Image.open(f'картинки до/{filename}')
        
        # Применяем фильтр (увеличение резкости)
        sharpened = img.filter(ImageFilter.SHARPEN)
        
        # Сохраняем в папку "картинки после" с новым именем
        new_name = f'картинки после/{filename[:-4]}_sharp.jpg'
        sharpened.save(new_name)
        
        print(f"Обработан: {filename} → {new_name}")
        
    except FileNotFoundError:
        print(f"Файл '{filename}' не найден в папке 'картинки до'!")
    except Exception as e:
        print(f"Ошибка при обработке '{filename}': {e}")