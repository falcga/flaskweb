from flask import Flask, render_template, request
import os
app = Flask(__name__)


@app.route('/')
@app.route('/index')
def mission_page():
    page_title = request.args.get('title', 'Заготовка')
    return render_template('base.html', title=page_title)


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

@app.route('/carousel')
def carousel():
    images = [
        'https://mars.nasa.gov/system/resources/detail_files/25774_PIA23764-320.jpg',
        'https://mars.nasa.gov/system/resources/detail_files/25043_PIA23707-320.jpg',
        'https://mars.nasa.gov/system/resources/detail_files/25639_PIA24420-320.jpg'
    ]
    return render_template('carousel.html', images=images)

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8080)