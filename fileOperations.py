"""Функции для работы с файлами"""
def email_count_load():
    try:
        with open('new_email_count.txt', 'r') as f:
            return int(f.read().strip())
    except:
        return 20  # Старт с 20, если отсутствует запись

def save_email_counter(counter):
    with open('new_email_count.txt', 'w') as f:
        f.write(str(counter))

def save_email(email):
    with open('list_email.txt', 'a') as f:
        f.write(email + '\n')

def load_existing_emails():
    try:
        with open('list_email.txt', 'r') as file:
            return file.read().splitlines()
    except FileNotFoundError:
        return []