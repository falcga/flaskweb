from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, BooleanField, SubmitField
from wtforms.validators import DataRequired

class JobForm(FlaskForm):
    job_title = StringField("Название работы", validators=[DataRequired()])
    team_leader_id = IntegerField("ID руководителя команды", validators=[DataRequired()])
    work_size = IntegerField("Объем работы (в часах)", validators=[DataRequired()])
    collaborators = StringField("Список участников (через запятую)", validators=[DataRequired()])
    is_finished = BooleanField("Работа завершена?")
    submit = SubmitField("Добавить работу")
