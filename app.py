from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

test_items = [
    {
        "title": "Поднятие уровня в одиночку (Solo Leveling)",
        "year": 2018,
        "genre": "Экшен, Фэнтези",
        "image_url": "https://clck.ru/3WiGxp",
        "description": "Охотник ранга E, считавшийся слабейшим в мире, получает уникальную систему, позволяющую ему повышать свой уровень без ограничений."
    },
    {
        "title": "Человек-бензопила (Chainsaw Man)",
        "year": 2018,
        "genre": "Экшен, Ужасы",
        "image_url": "https://clck.ru/3WiH2b",
        "description": "Дэндзи, бедный юноша, сливается со своим демоном-питомцем и становится Человеком-бензопилой, чтобы работать на государственную организацию."
    },
    {
        "title": "Истинная красота (True Beauty)",
        "year": 2018,
        "genre": "Романтика, Повседневность",
        "image_url": "https://clck.ru/3WiH5C",
        "description": "Старшеклассница осваивает искусство макияжа и превращается в школьную богиню, скрывая свое истинное лицо от одноклассников."
    },
    {
        "title": "Атака титанов (Attack on Titan)",
        "year": 2009,
        "genre": "Экшен, Драма",
        "image_url": "https://clck.ru/3WiH7k",
        "description": "Человечество живет за огромными стенами, защищающими их от гигантских людоедов-титанов. Юный Эрен клянется уничтожить их всех."
    },
    {
        "title": "Бастард (Bastard)",
        "year": 2014,
        "genre": "Триллер, Психология",
        "image_url": "https://clck.ru/3WiHAp",
        "description": "Тихий школьник узнает страшную тайну: его уважаемый отец является серийным убийцей, и теперь он должен решить, спасти жертву или покрыть отца."
    },
    {
        "title": "Волейбол!! (Haikyuu!!)",
        "year": 2012,
        "genre": "Спорт, Повседневность",
        "image_url": "https://clck.ru/3WiHDQ",
        "description": "Низкорослый, но невероятно прыгучий Хината поступает в старшую школу, чтобы стать звездой волейбольной команды и повторить путь 'Маленького гиганта'."
    }
]

# Функция для подключения к БД
def get_db():
    conn = sqlite3.connect('collection.db')
    conn.row_factory = sqlite3.Row  # Чтобы можно было обращаться по именам колонок
    return conn

# === ГЛАВНАЯ СТРАНИЦА ===
@app.route('/')
def index():
    # Задание: Получи все элементы из БД и передай в шаблон
    # conn = get_db()
    # cursor = conn.cursor()
    # cursor.execute("SELECT * FROM items")
    # items = cursor.fetchall()
    # return render_template('index.html', items=items)
    
    return render_template('index.html', items=test_items)

# === СТРАНИЦА ЭЛЕМЕНТА ===
@app.route('/item/<int:item_id>')
def item(item_id):
    # Задание: Получи один элемент по ID из БД
    # conn = get_db()
    # cursor = conn.cursor()
    # cursor.execute("SELECT * FROM items WHERE id = ?", (item_id,))
    # item = cursor.fetchone()
    # return render_template('item.html', item=item)
    
    return "Страница элемента (доделай!)"

# === ФОРМА ДОБАВЛЕНИЯ ===
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        # Задание: Получи данные из формы и сохрани в БД
        # title = request.form['title']
        # year = request.form['year']
        # genre = request.form['genre']
        # image_url = request.form['image_url']
        # description = request.form['description']
        
        # conn = get_db()
        # cursor = conn.cursor()
        # cursor.execute("""
        #     INSERT INTO items (title, year, genre, image_url, description)
        #     VALUES (?, ?, ?, ?, ?)
        # """, (title, year, genre, image_url, description))
        # conn.commit()
        
        return redirect(url_for('index'))
    
    return render_template('add.html')

# === СТРАНИЦА "О ПРОЕКТЕ" ===
@app.route('/about')
def about():
    return render_template('about.html')

# === API (для JS-фильтров) ===
@app.route('/api/items')
def api_items():
    # Задание: Верни все элементы в формате JSON
    # conn = get_db()
    # cursor = conn.cursor()
    # cursor.execute("SELECT * FROM items")
    # items = [dict(row) for row in cursor.fetchall()]
    # return jsonify(items)
    
    return "API (доделай!)"

if __name__ == '__main__':
    app.run(debug=True)