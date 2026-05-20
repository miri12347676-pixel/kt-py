from flask import Flask, render_template, abort

app = Flask(__name__)

# Конфигурация страниц (заголовок и иконка)
PAGE_DATA = {
    1: {'title': 'Главная', 'icon': '🚀'},
    2: {'title': 'Категории', 'icon': '📁'},
    3: {'title': 'Корзина', 'icon': '🛒'},
    4: {'title': 'Личный кабинет', 'icon': '👤'},
    5: {'title': 'Избранное', 'icon': '❤️'},
    6: {'title': 'Настройки', 'icon': '⚙️'},
    7: {'title': 'Аналитика', 'icon': '📊'},
    8: {'title': 'Контакты', 'icon': '📞'},
    9: {'title': 'Блог', 'icon': '📰'},
    10: {'title': 'Акции', 'icon': '🎯'},
}

@app.route('/')
def home():
    # Передаем список страниц на главную для генерации сетки
    return render_template('index.html', pages=PAGE_DATA)

@app.route('/page/<int:page_num>')
def page(page_num):
    # Проверка существования страницы
    if page_num not in PAGE_DATA:
        abort(404)
    
    data = PAGE_DATA[page_num]
    return render_template('page.html', 
                           page_num=page_num, 
                           title=data['title'], 
                           icon=data['icon'])

if __name__ == '__main__':
    app.run(debug=True)