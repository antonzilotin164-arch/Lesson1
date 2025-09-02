"""Импортируем необходимые функции для генерации новой почты"""
from fileOperations import email_count_load, save_email_counter, save_email
from validation import validate_email

def email_generate():
    email_count = email_count_load()
    email = f"zilotin164+{email_count}@gmail.com"
    email_count = email_count + 1
    save_email_counter(email_count)
    if validate_email(email):
        save_email(email)
        return email
    else:
        print("Невалидное значение почты")
        return None