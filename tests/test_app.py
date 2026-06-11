import pytest
from app import app
from app.models import init_db, add_subscription, get_all_subscriptions, get_subscription_by_id

@pytest.fixture
def client():
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    with app.test_client() as client:
        with app.app_context():
            init_db()
        yield client

def test_main_page_status(client):
    rv = client.get('/')
    assert rv.status_code == 200

def test_add_subscription(client):
    add_subscription('Netflix', 10.99, 'USD', 15, 'monthly', 'entertainment')
    subs = get_all_subscriptions()
    assert len(subs) == 1
    assert subs[0]['name'] == 'Netflix'

def test_filter_by_category(client):
    add_subscription('Spotify', 5.0, 'EUR', 10, 'monthly', 'entertainment')
    add_subscription('Gym', 30.0, 'USD', 5, 'monthly', 'health')
    rv = client.get('/?category=health')
    assert b'Gym' in rv.data
    assert b'Spotify' not in rv.data

def test_404_for_nonexistent_id(client):
    rv = client.get('/detail/999')
    assert rv.status_code == 302  # редирект, т.к. flash и redirect

def test_validation_empty_field(client):
    from app.forms import SubscriptionForm
    form = SubscriptionForm(data={'name': '', 'cost': 10, 'currency': 'RUB', 'billing_date': 1, 'periodicity': 'monthly', 'category': 'work'})
    assert not form.validate()
    assert 'name' in form.errors