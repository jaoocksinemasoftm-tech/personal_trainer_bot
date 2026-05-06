# Используем легкую версию Python
FROM python:3.12-slim

# Указываем рабочую папку внутри контейнера
WORKDIR /app

# Копируем файл зависимостей
COPY requirements.txt .

# Устанавливаем библиотеки (внутри контейнера venv не нужен)
RUN pip install --no-cache-dir -r requirements.txt

# Копируем весь наш код в контейнер
COPY . .

# Команда для запуска бота
CMD ["python", "bot.py"]