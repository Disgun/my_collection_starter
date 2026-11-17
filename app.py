from flask import Flask, render_template, request, redirect, url_for, jsonify
import sqlite3
import re

app = Flask(__name__)
app.json.ensure_ascii = False


# Функция для подключения к БД
def get_db():
    conn = sqlite3.connect('collection.db')
    conn.row_factory = sqlite3.Row  # Чтобы можно было обращаться по именам колонок
    return conn

# === ГЛАВНАЯ СТРАНИЦА ===
@app.route('/')
def index():
    # Задание: Получи все элементы из БД и передай в шаблон
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM items")
    items = cursor.fetchall()
    return render_template('index.html', items=items)

# === СТРАНИЦА ЭЛЕМЕНТА ===
@app.route('/item/<int:item_id>')
def item(item_id):
    # Задание: Получи один элемент по ID из БД
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM items WHERE id = ?", (item_id,))
    item = cursor.fetchone()
    return render_template('item.html', item=item)
    
    #return "Страница элемента (доделай!)"

# === ФОРМА ДОБАВЛЕНИЯ ===
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        # Задание: Получи данные из формы и сохрани в БД
        title = request.form.get('title','')
        year = request.form.get('year','')
        genre = request.form.get('genre','')
        image_url = request.form.get('image_url','')
        description = request.form.get('description','')

        errors = {}

        #Проверка поля Название
        if len(title.strip())<3:
            errors['title'] = "Название должно содержать минимум 3 символа"
            
        if not re.match(r"^\d{4}$", year): # Проверка года
            errors['year'] = "Год должен состоять ровно из 4 цифр."

        if not genre or not re.match(r"^[а-яА-Яa-zA-Z\s]+$", genre): # Проверка жанра 
            errors['genre'] = "Жанр должен содержать только буквы."

        if image_url and not re.match(r"^https?://", image_url): # Проверка URL (если заполнено)
            errors['image_url'] = "Ссылка должна начинаться с http:// или https://"

        if description and len(description.strip()) < 20: # Проверка описания 
            errors['description'] = "Описание должно содержать минимум 20 символов."

        if errors:
            return render_template('add.html', errors=errors)
        
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("""
             INSERT INTO items (title, year, genre, image_url, description)
             VALUES (?, ?, ?, ?, ?)
         """, (title, year, genre, image_url, description))
        conn.commit()
        
        return redirect(url_for('index'))
    
    return render_template('add.html',errors={})

# === СТРАНИЦА "О ПРОЕКТЕ" ===
@app.route('/about')
def about():
    return render_template('about.html')

# === API (для JS-фильтров) ===
@app.route('/api/items')
def api_items():
    # Задание: Верни все элементы в формате JSON
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM items")
    items = [dict(row) for row in cursor.fetchall()]
    return jsonify(items)

if __name__ == '__main__':
    app.run(debug=True)