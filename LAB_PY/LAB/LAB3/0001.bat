cd F:\LAB_PY\LAB\LAB3\my_project_django

# Удалите старую базу данных
del db.sqlite3

# Удалите папку миграций
rmdir /s /q blog\migrations

# Создайте папку миграций заново
mkdir blog\migrations
echo. > blog\migrations\__init__.py

# Создайте миграции
python manage.py makemigrations blog

# Примените миграции
python manage.py migrate

# Создайте суперпользователя
python manage.py createsuperuser

# Запустите сервер
python manage.py runserver 8103