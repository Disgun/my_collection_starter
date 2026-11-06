import sqlite3

# 1. Создаем (или подключаемся к) файлу базы данных
conn = sqlite3.connect('collection.db')
cursor = conn.cursor()

# 2. Создаем таблицу 'items', если её еще не существует
cursor.execute('''
    CREATE TABLE IF NOT EXISTS items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        year INTEGER,
        genre TEXT,
        image_url TEXT,
        description TEXT
    )
''')

# 3. Добавляем тестовые записи по одной (максимально просто и понятно)
cursor.execute("""
    INSERT INTO items (title, year, genre, image_url, description) 
    VALUES ('Поднятие уровня в одиночку', 2018, 'Экшен, Фэнтези', 'https://clck.ru/3WiGxp', 'Охотник ранга E получает уникальную систему.')
""")

cursor.execute("""
    INSERT INTO items (title, year, genre, image_url, description) 
    VALUES ('Человек-бензопила', 2018, 'Экшен, Ужасы', 'https://clck.ru/3WiH2b', 'Дэндзи сливается со своим демоном-питомцем.')
""")

cursor.execute("""
    INSERT INTO items (title, year, genre, image_url, description) 
    VALUES ('dfvvd', 2000, 'Экшен, Ужасы', 'https://clck.ru/3WiH2b', 'sdcdccsdc.')
""")

# 4. Сохраняем изменения и закрываем файл
conn.commit()
conn.close()

print("База данных collection.db успешно создана с тестовыми данными!")
