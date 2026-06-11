from flask_wtf import FlaskForm
from wtforms import StringField, FloatField, SelectField, IntegerField, SubmitField
from wtforms.validators import DataRequired, NumberRange

class SubscriptionForm(FlaskForm):
    name = StringField('Название', validators=[DataRequired()])
    cost = FloatField('Стоимость', validators=[DataRequired(), NumberRange(min=0.01)])
    currency = SelectField('Валюта', choices=[('RUB', 'RUB'), ('USD', 'USD'), ('EUR', 'EUR')])
    billing_date = IntegerField('День списания (1-31)', validators=[DataRequired(), NumberRange(min=1, max=31)])
    periodicity = SelectField('Периодичность', choices=[('monthly', 'Ежемесячно'), ('yearly', 'Ежегодно'), ('weekly', 'Еженедельно')])
    category = SelectField('Категория', choices=[('entertainment', 'Развлечения'), ('work', 'Работа'), ('health', 'Здоровье')])
    submit = SubmitField('Сохранить')