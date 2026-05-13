"""
Автоматическое создание веток для заданий 14-26 (Форма авторизации, работы, департаменты, категории).

Запуск: python setup_tasks2.py
"""

import subprocess
import os
import shutil

ROOT = r'c:\Users\falcga\Documents\lms\flaskweb'

TASKS = []

# ============================================================
# Task 14 — Модель LoginForm (flask-login)
# ============================================================
TASKS.append({
    'branch': 'task14-flask-login-model',
    'msg': 'Add LoginForm model and UserMixin for flask-login',
    'prev': 'main',
    'files': {
        'users.py': '''from sqlalchemy import Column, Integer, String, DateTime
import datetime
from sqlalchemy_serializer import SerializerMixin
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from db_session import SqlAlchemyBase

class User(SqlAlchemyBase, UserMixin, SerializerMixin):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, autoincrement=True)
    surname = Column(String, nullable=False)
    name = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
    position = Column(String, nullable=False)
    speciality = Column(String, nullable=False)
    address = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    modified_date = Column(DateTime, default=datetime.datetime.now)

    def set_password(self, password):
        self.hashed_password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.hashed_password, password)

    def __repr__(self):
        return f"<Colonist> {self.id} {self.surname} {self.name}"
''',
        'login_form.py': '''from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired

class LoginForm(FlaskForm):
    email = StringField("Почта", validators=[DataRequired()])
    password = PasswordField("Пароль", validators=[DataRequired()])
    remember_me = BooleanField("Запомнить меня")
    submit = SubmitField("Войти")
''',
    }
})

# ============================================================
# Task 15 — Шаблон формы авторизации + base.html
# ============================================================
TASKS.append({
    'branch': 'task15-login-template',
    'msg': 'Add login template and update base.html with user name display',
    'prev': 'task14-flask-login-model',
    'files': {
        'templates/login.html': '''{% extends "base.html" %}

{% block content %}
    <h1>Авторизация</h1>
    <form action="" method="post" novalidate>
        {{ form.hidden_tag() }}
        <p>
            {{ form.email.label }}<br>
            {{ form.email(class="form-control", type="email") }}<br>
            {% for error in form.email.errors %}
                <div class="alert alert-danger" role="alert">
                    {{ error }}
                </div>
            {% endfor %}
        </p>
        <p>
            {{ form.password.label }}<br>
            {{ form.password(class="form-control", type="password") }}<br>
            {% for error in form.password.errors %}
                <div class="alert alert-danger" role="alert">
                    {{ error }}
                </div>
            {% endfor %}
        </p>
        <p>{{ form.remember_me() }} {{ form.remember_me.label }}</p>
        <p>{{ form.submit(type="submit", class="btn btn-primary") }}</p>
        <div>{{ message }}</div>
    </form>
{% endblock %}
''',
        'templates/base.html': '''<!doctype html>
<html lang="ru">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{{ title }}</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
</head>
<body>
<header class="border-bottom mb-2">
    <div class="container-fluid py-2 d-flex justify-content-between align-items-center">
        <h1 class="m-0"><a class="text-decoration-none" href="/">Миссия Колонизация Марса</a></h1>
        <span class="fs-2">Mars One</span>
    </div>
    <nav class="navbar navbar-expand-lg bg-light">
        <div class="container-fluid">
            <div class="collapse navbar-collapse" id="navbarSupportedContent">
                <ul class="navbar-nav me-auto mb-2 mb-lg-0">
                    {% if current_user.is_authenticated %}
                        <li class="nav-item">
                            <a class="nav-link" href="/logout">{{ current_user.name }} {{ current_user.surname }}</a>
                        </li>
                    {% else %}
                        <li class="nav-item">
                            <a class="nav-link active" aria-current="page" href="/register">Зарегистрироваться</a>
                        </li>
                        <li class="nav-item">
                            <a class="nav-link active" aria-current="page" href="/login">Войти</a>
                        </li>
                    {% endif %}
                </ul>
            </div>
        </div>
    </nav>
</header>
<main class="container-fluid">
    <h4>И на Марсе будут яблони цвести!</h4>
    {% block content %}{% endblock %}
</main>
</body>
</html>
''',
    }
})

# ============================================================
# Task 16 — Обработчик /login в app.py
# ============================================================
TASKS.append({
    'branch': 'task16-login-handler',
    'msg': 'Add login and logout handlers in app.py',
    'prev': 'task15-login-template',
    'files': {
        'app.py': None,  # будет заменён целиком
        'users.py': None,  # остаётся
        'login_form.py': None,
        'templates/base.html': None,
        'templates/login.html': None,
    }
})

# ============================================================
# Task 17 — Форма для добавления работы (job_form.py)
# ============================================================
TASKS.append({
    'branch': 'task17-add-job-form-model',
    'msg': 'Add JobForm model for adding jobs',
    'prev': 'task16-login-handler',
    'files': {
        'job_form.py': '''from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, BooleanField, SubmitField
from wtforms.validators import DataRequired

class JobForm(FlaskForm):
    job_title = StringField("Название работы", validators=[DataRequired()])
    team_leader_id = IntegerField("ID руководителя команды", validators=[DataRequired()])
    work_size = IntegerField("Объем работы (в часах)", validators=[DataRequired()])
    collaborators = StringField("Список участников (через запятую)", validators=[DataRequired()])
    is_finished = BooleanField("Работа завершена?")
    submit = SubmitField("Добавить работу")
''',
    }
})

# ============================================================
# Task 18 — Шаблон для добавления работы (templates/add_job.html)
# ============================================================
TASKS.append({
    'branch': 'task18-add-job-template',
    'msg': 'Add job form template (add_job.html)',
    'prev': 'task17-add-job-form-model',
    'files': {
        'templates/add_job.html': '''{% extends "base.html" %}

{% block content %}
    <h1>Добавление работы</h1>
    <form action="" method="post" novalidate>
        {{ form.hidden_tag() }}
        <p>
            {{ form.job_title.label }}<br>
            {{ form.job_title(class="form-control") }}<br>
            {% for error in form.job_title.errors %}
                <div class="alert alert-danger" role="alert">
                    {{ error }}
                </div>
            {% endfor %}
        </p>
        <p>
            {{ form.team_leader_id.label }}<br>
            {{ form.team_leader_id(class="form-control", type="number") }}<br>
            {% for error in form.team_leader_id.errors %}
                <div class="alert alert-danger" role="alert">
                    {{ error }}
                </div>
            {% endfor %}
        </p>
        <p>
            {{ form.work_size.label }}<br>
            {{ form.work_size(class="form-control", type="number") }}<br>
            {% for error in form.work_size.errors %}
                <div class="alert alert-danger" role="alert">
                    {{ error }}
                </div>
            {% endfor %}
        </p>
        <p>
            {{ form.collaborators.label }}<br>
            {{ form.collaborators(class="form-control") }}<br>
            {% for error in form.collaborators.errors %}
                <div class="alert alert-danger" role="alert">
                    {{ error }}
                </div>
            {% endfor %}
        </p>
        <p>
            {{ form.is_finished() }} {{ form.is_finished.label }}
        </p>
        <p>{{ form.submit(type="submit", class="btn btn-primary") }}</p>
    </form>
{% endblock %}
''',
    }
})

# ============================================================
# Task 19 — Обработчик добавления работы в app.py
# ============================================================
TASKS.append({
    'branch': 'task19-add-job-handler',
    'msg': 'Add /add_job route handler in app.py',
    'prev': 'task18-add-job-template',
    'files': {'placeholder.txt': ''}  # будет заполнено отдельно
})

# ============================================================
# Task 20 — Полностью работающее приложение (интеграция)
# ============================================================
TASKS.append({
    'branch': 'task20-full-app',
    'msg': 'Full application with register, login, jobs log, add job',
    'prev': 'task19-add-job-handler',
    'files': {}
})

# --- Создаём ветки ---
for task in TASKS:
    branch = task['branch']
    msg = task['msg']
    print(f"\n{'='*50}")
    print(f"Creating branch: {branch}")
    print(f"Message: {msg}")
    
    # Проверяем, существует ли уже ветка
    r = subprocess.run(['git', 'branch', '--list', branch], cwd=ROOT, capture_output=True, text=True)
    if branch in r.stdout:
        print(f"  -> Branch {branch} already exists, skipping")
        continue
    
    # Переключаемся на предыдущую ветку
    subprocess.run(['git', 'checkout', task['prev']], cwd=ROOT, capture_output=True)
    
    # Создаём новую ветку
    subprocess.run(['git', 'checkout', '-b', branch], cwd=ROOT, capture_output=True)
    
    # Записываем файлы
    for fname, content in task['files'].items():
        if content is None:
            continue
        fpath = os.path.join(ROOT, fname)
        os.makedirs(os.path.dirname(fpath), exist_ok=True)
        with open(fpath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"  -> Wrote {fname}")
    
    # Коммитим
    subprocess.run(['git', 'add', '-A'], cwd=ROOT, capture_output=True)
    r = subprocess.run(['git', 'commit', '-m', msg], cwd=ROOT, capture_output=True, text=True)
    if r.returncode == 0:
        print(f"  -> Committed: {r.stdout.strip()}")
    else:
        print(f"  -> FAILED: {r.stderr.strip()}")

print(f"\n{'='*50}")
print("Done! Created branches:")
for t in TASKS:
    print(f"  {t['branch']}")
print(f"\nNext: manually fill app.py changes in each branch if needed.")