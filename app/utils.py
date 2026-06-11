from datetime import datetime, timedelta

def calculate_next_billing_date(billing_day, current_date=None):
    """Рассчитывает следующую дату списания"""
    if current_date is None:
        current_date = datetime.now()
    
    # Пытаемся создать дату в текущем месяце
    try:
        next_date = datetime(current_date.year, current_date.month, billing_day)
        if next_date < current_date:
            # Переходим на следующий месяц
            if current_date.month == 12:
                next_date = datetime(current_date.year + 1, 1, billing_day)
            else:
                next_date = datetime(current_date.year, current_date.month + 1, billing_day)
    except ValueError:
        # Если дня нет (например, 31 февраля), берём последний день месяца
        if current_date.month == 12:
            next_date = datetime(current_date.year + 1, 1, 1) - timedelta(days=1)
        else:
            next_date = datetime(current_date.year, current_date.month + 1, 1) - timedelta(days=1)
    
    return next_date

def get_days_until_next_billing(billing_day):
    """Возвращает количество дней до следующего списания"""
    next_date = calculate_next_billing_date(billing_day)
    days_until = (next_date - datetime.now()).days
    return days_until

def format_currency(amount, currency):
    """Форматирует сумму с валютой"""
    symbols = {
        'RUB': '₽',
        'USD': '$',
        'EUR': '€'
    }
    return f"{amount:.2f} {symbols.get(currency, currency)}"