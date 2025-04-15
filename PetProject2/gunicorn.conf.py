# gunicorn.conf.py

# Основные таймауты
timeout = 120          # Макс. время обработки запроса (сек)
graceful_timeout = 120  # Время на завершение работы после SIGTERM (сек)
keepalive = 5           # Время keep-alive (сек)

# Доп. настройки (опционально)
worker_class = "sync"  # или "gevent", "uvicorn.workers.UvicornWorker" и т. д.
workers = 4            # Кол-во воркеров
bind = "0.0.0.0:8000"  # Адрес и порт