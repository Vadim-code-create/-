"""
Единый файл настройки SQL для Django проекта
Поддерживает SQLite, PostgreSQL, MySQL
"""

import os
from pathlib import Path

# Базовые настройки
BASE_DIR = Path(__file__).resolve().parent

# ============================================
# 1. НАСТРОЙКИ ДЛЯ SQLite (по умолчанию, легкий)
# ============================================
SQLITE_CONFIG = {
    'ENGINE': 'django.db.backends.sqlite3',
    'NAME': BASE_DIR / 'db.sqlite3',
}

# ============================================
# 2. НАСТРОЙКИ ДЛЯ PostgreSQL (мощный, для продакшена)
# ============================================
POSTGRESQL_CONFIG = {
    'ENGINE': 'django.db.backends.postgresql',
    'NAME': 'mydatabase',      # Имя базы данных
    'USER': 'myuser',           # Имя пользователя
    'PASSWORD': 'mypassword',   # Пароль
    'HOST': 'localhost',        # Сервер (или IP)
    'PORT': '5432',             # Порт PostgreSQL
}

# ============================================
# 3. НАСТРОЙКИ ДЛЯ MySQL (популярный выбор)
# ============================================
MYSQL_CONFIG = {
    'ENGINE': 'django.db.backends.mysql',
    'NAME': 'mydatabase',
    'USER': 'myuser',
    'PASSWORD': 'mypassword',
    'HOST': 'localhost',
    'PORT': '3306',
}

# ============================================
# 4. НАСТРОЙКИ ДЛЯ SQL Server (Microsoft)
# ============================================
MSSQL_CONFIG = {
    'ENGINE': 'sql_server.pyodbc',
    'NAME': 'mydatabase',
    'USER': 'myuser',
    'PASSWORD': 'mypassword',
    'HOST': 'localhost',
    'PORT': '1433',
    'OPTIONS': {
        'driver': 'ODBC Driver 17 for SQL Server',
    },
}

# ============================================
# 5. НАСТРОЙКИ ДЛЯ Oracle (корпоративный)
# ============================================
ORACLE_CONFIG = {
    'ENGINE': 'django.db.backends.oracle',
    'NAME': 'xe',
    'USER': 'myuser',
    'PASSWORD': 'mypassword',
    'HOST': 'localhost',
    'PORT': '1521',
}

# ============================================
# 6. ВЫБОР БАЗЫ ДАННЫХ (ИЗМЕНИТЕ ЗДЕСЬ)
# ============================================
# Выберите одну из настроек:
# - 'sqlite'    (легкая, файловая БД)
# - 'postgresql' (мощная, для продакшена)
# - 'mysql'     (популярная)
# - 'mssql'     (Microsoft SQL Server)
# - 'oracle'    (Oracle Database)

DATABASE_CHOICE = 'sqlite'  # ← ИЗМЕНИТЕ ЗДЕСЬ

# ============================================
# 7. ПОЛУЧЕНИЕ КОНФИГУРАЦИИ
# ============================================
def get_database_config():
    """Возвращает конфигурацию выбранной БД"""
    
    if DATABASE_CHOICE == 'sqlite':
        return SQLITE_CONFIG
    elif DATABASE_CHOICE == 'postgresql':
        return POSTGRESQL_CONFIG
    elif DATABASE_CHOICE == 'mysql':
        return MYSQL_CONFIG
    elif DATABASE_CHOICE == 'mssql':
        return MSSQL_CONFIG
    elif DATABASE_CHOICE == 'oracle':
        return ORACLE_CONFIG
    else:
        return SQLITE_CONFIG  # По умолчанию SQLite

# ============================================
# 8. ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ
# ============================================
def test_connection():
    """Тест подключения к базе данных"""
    from django.db import connections
    from django.db.utils import OperationalError
    
    try:
        connections['default'].cursor()
        print(f"✅ Подключение к {DATABASE_CHOICE} успешно!")
        return True
    except OperationalError as e:
        print(f"❌ Ошибка подключения: {e}")
        return False

def get_db_info():
    """Информация о текущей БД"""
    info = {
        'type': DATABASE_CHOICE,
        'engine': get_database_config()['ENGINE'],
        'name': get_database_config()['NAME'],
    }
    return info

# ============================================
# 9. ГОТОВАЯ КОНФИГУРАЦИЯ ДЛЯ settings.py
# ============================================
# Вставьте эту переменную в settings.py:
# from database_config import DATABASES_CONFIG

DATABASES_CONFIG = {
    'default': get_database_config()
}

# ============================================
# 10. ПРИМЕР ИСПОЛЬЗОВАНИЯ
# ============================================
if __name__ == '__main__':
    print("=" * 50)
    print("Единый файл настройки SQL")
    print("=" * 50)
    print(f"Выбрана БД: {DATABASE_CHOICE}")
    print(f"Движок: {get_database_config()['ENGINE']}")
    print(f"Имя БД: {get_database_config()['NAME']}")
    print(f"Хост: {get_database_config().get('HOST', 'локальный')}")
    print("=" * 50)