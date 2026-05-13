from flask import Flask, render_template, request, redirect
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from db_session import global_init, create_session
from users import User
from login_form import LoginForm
from jobs import Jobs
from datetime import datetime
import os

app = Flask(__name__)
app.config["SECRET_KEY"] = "yandex_secret_key"

login_manager = LoginManager()
login_manager.init_app(app)


@login_manager.user_loader
def load_user(user_id):
    session = create_session()
    return session.query(User).get(user_id)


@app.route('/')
@app.route('/index')
def mission_page():
    page_title = request.args.get('title', 'Заготовка')
    return render_template('base.html', title=page_title)


@app.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        session = create_session()
        user = session.query(User).filter(User.email == form.email.data).first()
        if user and user.check_password(form.password.data):
            login_user(user, remember=form.remember_me.data)
            return redirect('/')
        return render_template('login.html', message="Неправильный логин или пароль", form=form)
    return render_template('login.html', title='Авторизация', form=form)


@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect('/')


@app.route('/', methods=['GET', 'POST'])
@login_required
def add_job():
    from job_form import JobForm
    form = JobForm()
    if form.validate_on_submit():
        session = create_session()
        job = Jobs(
            team_leader=form.team_leader_id.data,
            job=form.job_title.data,
            work_size=form.work_size.data,
            collaborators=form.collaborators.data,
            start_date=datetime.now(),
            is_finished=form.is_finished.data
        )
        session.add(job)
        session.commit()
        return redirect('/')
    return render_template('add_job.html', title='Добавление работы', form=form)


@app.route('/jobs_log')
def jobs_log():
    session = create_session()
    jobs = session.query(Jobs).all()
    return render_template('jobs_log.html', title='Журнал работ', jobs=jobs)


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


@app.route('/training/<prof>')
def training(prof):
    normalized_prof = prof.lower()
    is_engineer = 'инженер' in normalized_prof or 'строитель' in normalized_prof
    if is_engineer:
        training_title = 'Инженерные тренажеры'
        training_image = 'img/engineering.png'
    else:
        training_title = 'Научные симуляторы'
        training_image = 'img/science.png'
    return render_template(
        'training.html',
        title='Тренировки',
        training_title=training_title,
        training_image=training_image
    )


@app.route('/list_prof/<list_type>')
def list_prof(list_type):
    professions = [
        'инженер-исследователь', 'пилот', 'строитель', 'экзобиолог',
        'врач', 'инженер по терраформированию', 'климатолог',
        'специалист по радиационной защите', 'астрогеолог', 'гляциолог',
        'инженер жизнеобеспечения', 'метеоролог', 'оператор марсохода',
        'киберинженер', 'штурман', 'пилот дронов'
    ]
    return render_template(
        'list_prof.html',
        title='Список профессий',
        list_type=list_type,
        professions=professions
    )


@app.route('/answer')
@app.route('/auto_answer')
def auto_answer():
    form_data = {
        'title': 'Анкета',
        'surname': 'Watny', 'name': 'Mark',
        'education': 'выше среднего', 'profession': 'штурман марсохода',
        'sex': 'male', 'motivation': 'Всегда мечтал застрять на Марсе!',
        'ready': True
    }
    return render_template('auto_answer.html', **form_data)


@app.route('/distribution')
def distribution():
    astronauts = [
        'Ридли Скотт', 'Энди Уир', 'Марк Уотни',
        'Венката Капур', 'Тедди Сандерс', 'Шон Бин'
    ]
    return render_template(
        'distribution.html', title='Размещение', astronauts=astronauts
    )


@app.route('/table/<sex>/<int:age>')
def table(sex, age):
    if sex == 'female':
        wall_color = '#ffb6c1' if age < 21 else '#f4a460'
    else:
        wall_color = '#c6d6eb' if age < 21 else '#1e90ff'
    alien_image = 'img/science.png' if age < 21 else 'img/engineering.png'
    return render_template(
        'table.html', title='Оформление каюты',
        wall_color=wall_color, alien_image=alien_image
    )


if __name__ == '__main__':
    global_init('mars_explorer.db')
    app.run(host='127.0.0.1', port=8080)