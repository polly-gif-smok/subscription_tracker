document.addEventListener('DOMContentLoaded', function() {
    // Загрузка данных о списаниях
    fetch('/calendar-data')
        .then(response => response.json())
        .then(events => {
            // Подсчёт по категориям
            let counts = {
                entertainment: 0,
                work: 0,
                health: 0
            };
            
            events.forEach(event => {
                if (event.category === 'entertainment') counts.entertainment++;
                else if (event.category === 'work') counts.work++;
                else if (event.category === 'health') counts.health++;
            });
            
            // Обновление счётчиков
            document.getElementById('entertainment-count').textContent = counts.entertainment;
            document.getElementById('work-count').textContent = counts.work;
            document.getElementById('health-count').textContent = counts.health;
            
            // Инициализация FullCalendar
            var calendarEl = document.getElementById('calendar');
            if (calendarEl) {
                var calendar = new FullCalendar.Calendar(calendarEl, {
                    initialView: 'dayGridMonth',
                    locale: 'ru',
                    headerToolbar: {
                        left: 'prev,next today',
                        center: 'title',
                        right: 'dayGridMonth,dayGridWeek'
                    },
                    events: events.map(event => ({
                        title: event.title,
                        date: event.date,
                        color: event.category === 'entertainment' ? '#0dcaf0' : 
                               (event.category === 'work' ? '#198754' : '#dc3545'),
                        textColor: 'white'
                    })),
                    eventClick: function(info) {
                        alert(`Списание: ${info.event.title}`);
                    },
                    dayMaxEvents: true,
                    weekends: true,
                    height: 'auto',
                    buttonText: {
                        today: 'Сегодня',
                        month: 'Месяц',
                        week: 'Неделя'
                    }
                });
                calendar.render();
            }
        })
        .catch(error => console.error('Ошибка загрузки календаря:', error));
});