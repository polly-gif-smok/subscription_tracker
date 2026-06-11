from flask import render_template, request, redirect, url_for, flash, jsonify
from app import app
from app.models import *
from app.forms import SubscriptionForm
from datetime import datetime, timedelta

@app.route('/')
def index():
    category = request.args.get('category', 'all')
    subs = get_subscriptions_by_category(category)
    monthly, yearly = get_total_costs()
    return render_template('index.html', subscriptions=subs, monthly=monthly, yearly=yearly, selected=category)

@app.route('/add', methods=['GET', 'POST'])
def add():
    form = SubscriptionForm()
    if form.validate_on_submit():
        add_subscription(
            form.name.data,
            form.cost.data,
            form.currency.data,
            form.billing_date.data,
            form.periodicity.data,
            form.category.data
        )
        flash('Подписка добавлена', 'success')
        return redirect(url_for('index'))
    return render_template('add.html', form=form)

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    sub = get_subscription_by_id(id)
    if not sub:
        flash('Подписка не найдена', 'danger')
        return redirect(url_for('index'))
    
    form = SubscriptionForm(obj=sub)
    if form.validate_on_submit():
        update_subscription(id, form.name.data, form.cost.data, form.currency.data,
                           form.billing_date.data, form.periodicity.data, form.category.data)
        flash('Подписка обновлена', 'success')
        return redirect(url_for('index'))
    return render_template('edit.html', form=form, sub_id=id)

@app.route('/delete/<int:id>')
def delete(id):
    delete_subscription(id)
    flash('Подписка удалена', 'warning')
    return redirect(url_for('index'))

@app.route('/detail/<int:id>')
def detail(id):
    sub = get_subscription_by_id(id)
    if not sub:
        flash('Подписка не найдена', 'danger')
        return redirect(url_for('index'))
    return render_template('detail.html', sub=sub)

@app.route('/calendar-data')
def calendar_data():
    subs = get_all_subscriptions()
    today = datetime.now()
    events = []
    for sub in subs:
        # Следующая дата списания в этом месяце
        billing_day = sub['billing_date']
        try:
            next_date = datetime(today.year, today.month, billing_day)
            if next_date < today:
                next_date = datetime(today.year, today.month + 1, billing_day) if today.month < 12 else datetime(today.year + 1, 1, billing_day)
            events.append({
                'title': f"{sub['name']} - {sub['cost']} {sub['currency']}",
                'date': next_date.strftime('%Y-%m-%d'),
                'category': sub['category']
            })
        except:
            pass
    return jsonify(events)

@app.route('/calendar')
def calendar():
    return render_template('calendar.html')

@app.route('/upcoming-notification')
def upcoming_notification():
    tomorrow = (datetime.now() + timedelta(days=1)).day
    db = get_db()
    subs = db.execute('SELECT * FROM subscriptions WHERE billing_date = ?', (tomorrow,)).fetchall()
    if subs:
        msg = "Завтра спишут: " + ", ".join([f"{s['name']} {s['cost']} {s['currency']}" for s in subs])
    else:
        msg = "Завтра списаний нет"
    return jsonify({'notification': msg})