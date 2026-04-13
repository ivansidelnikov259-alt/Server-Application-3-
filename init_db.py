"""Скрипт для инициализации базы данных"""
from database import init_db

if __name__ == "__main__":
    init_db()
    print("Database initialized successfully!")