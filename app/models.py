import sqlite3
import json
from datetime import datetime
from flask import g
from app import app

DATABASE = 'instance/subscriptions.db'

def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row
    return db

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

def init_db():
    with app.app_context():
        db = get_db()
        cursor = db.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS subscriptions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                cost REAL NOT NULL,
                currency TEXT NOT NULL,
                billing_date INTEGER NOT NULL,
                periodicity TEXT NOT NULL,
                category TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        db.commit()

def add_subscription(name, cost, currency, billing_date, periodicity, category):
    db = get_db()
    db.execute('''
        INSERT INTO subscriptions (name, cost, currency, billing_date, periodicity, category)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (name, cost, currency, billing_date, periodicity, category))
    db.commit()

def get_all_subscriptions():
    db = get_db()
    return db.execute('SELECT * FROM subscriptions ORDER BY billing_date').fetchall()

def get_subscription_by_id(sub_id):
    db = get_db()
    return db.execute('SELECT * FROM subscriptions WHERE id = ?', (sub_id,)).fetchone()

def update_subscription(sub_id, name, cost, currency, billing_date, periodicity, category):
    db = get_db()
    db.execute('''
        UPDATE subscriptions
        SET name=?, cost=?, currency=?, billing_date=?, periodicity=?, category=?
        WHERE id=?
    ''', (name, cost, currency, billing_date, periodicity, category, sub_id))
    db.commit()

def delete_subscription(sub_id):
    db = get_db()
    db.execute('DELETE FROM subscriptions WHERE id = ?', (sub_id,))
    db.commit()

def get_upcoming_this_month():
    today = datetime.now().day
    db = get_db()
    return db.execute('''
        SELECT * FROM subscriptions
        WHERE billing_date >= ? AND billing_date <= 31
        ORDER BY billing_date
    ''', (today,)).fetchall()

def get_total_costs():
    subs = get_all_subscriptions()
    monthly = 0
    yearly = 0
    for s in subs:
        cost = s['cost']
        if s['periodicity'] == 'monthly':
            monthly += cost
            yearly += cost * 12
        elif s['periodicity'] == 'yearly':
            monthly += cost / 12
            yearly += cost
        elif s['periodicity'] == 'weekly':
            monthly += cost * 4.33
            yearly += cost * 52
    return round(monthly, 2), round(yearly, 2)

def get_subscriptions_by_category(category=None):
    db = get_db()
    if category and category != 'all':
        return db.execute('SELECT * FROM subscriptions WHERE category = ?', (category,)).fetchall()
    return get_all_subscriptions()
