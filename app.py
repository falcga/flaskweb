from flask import Flask, render_template
from flask import Flask, render_template, request
import os
app = Flask(__name__)


@app.route('/')
def mission_name():
    return 'Миссия Колонизация Марса'


@app.route('/index')
def mission_motto():
    return 'И на Марсе будут яблони цвести!'


@app.route('/promotion')
def promotion():
    lines = [
        'Человечество вырастает из детства.',
        'Человечеству мала одна планета.',
        'Мы сделаем обитаемыми безжизненные пока планеты.',
        'И начнем с Марса!',
        'Присоединяйся!'
    ]
    return '<br>'.join(lines)


@app.route('/image_mars')
def image_mars():
    return render_template('image_mars.html')


@app.route('/promotion_image')
def promotion_image():
    lines = [
        'Человечество вырастает из детства.',
        'Человечеству мала одна планета.',
        'Мы сделаем обитаемыми безжизненные пока планеты.',
        'И начнем с Марса!',
        'Присоединяйся!'
    ]
    return render_template('promotion_image.html', promotions=lines)


@app.route('/astronaut_selection')
def astronaut_selection():
    return render_template('astronaut_selection.html')


@app.route('/choice/<planet_name>')
def choice(planet_name):
    reasons = [
        'На этой планете есть вода',
        'Есть атмосфера',
        'Подходит температура',
        'Есть ресурсы для жизни',
        'Можно основать колонию'
    ]
    return render_template('choice.html', planet=planet_name, reasons=reasons)

@app.route('/results/<nickname>/<int:level>/<float:rating>')
def results(nickname, level, rating):
    return render_template(
        'results.html',
        nickname=nickname,
        level=level,
        rating=rating
    )

@app.route('/load_photo', methods=['GET', 'POST'])
def load_photo():
    photo = None
    if request.method == 'POST':
        file = request.files['photo']
        if file:
            path = os.path.join('static', 'img', file.filename)
            file.save(path)
            photo = file.filename
    return render_template('load_photo.html', photo=photo)

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8080)