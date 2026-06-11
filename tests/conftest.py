import pytest
from app import app
from app.models import init_db

@pytest.fixture
def client():
    """Фикстура для тестового клиента"""
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    app.config['WTF_CSRF_ENABLED'] = False  # Отключаем CSRF для тестов
    
    with app.test_client() as client:
        with app.app_context():
            init_db()  # Инициализируем БД в контексте
            yield client
    
    # Очистка после тестов
    with app.app_context():
        from app.models import get_db
        db = get_db()
        db.execute('DROP TABLE IF EXISTS subscriptions')
        db.commit()
