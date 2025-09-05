import re
from globalVariables import users, domain, pattern, base_email


def load_all_emails():
    """Загружаем всю почту из файла"""
    try:
        with open('list_email.txt', 'r') as file:
            return file.read().splitlines()
    except FileNotFoundError:
        return []


def email_load():
    """Генерируем новую почту на основе последней записи в файле"""
    emails = load_all_emails()

    if emails:
        # Берем последний email из файла
        last_email = emails[-1]
        match = re.search(pattern, last_email)
        if match:
            last_count = int(match.group(1))
            return f"{users}{last_count + 1}{domain}"

    # Если файл пустой, начинаем с базовой почты
    return base_email


def save_email(email):
    """Сохраняем почту в файл"""
    with open('list_email.txt', 'a') as f:
        f.write(email + '\n')



