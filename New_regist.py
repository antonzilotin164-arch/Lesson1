from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
import time

"""Вспомогательные функции для работы данного проекта"""

#Функция загрузки счетчика почты из файла
def email_count_load():
    try:
        with open('new_email_count.txt', 'r') as f:
            return int(f.read().strip())
    except:
        return 20  # Старт с 20, если отсутствует запись

# Функция сохранения счетчика почты в файл
def save_email_counter(counter):
    with open('new_email_count.txt', 'w') as f:
        f.write(str(counter))

#Глобальные переменные
password = "a270820011430A"
date_birth = "27082001"
email_count = email_count_load()
flag = True

#Функция генерации новой почты и ее счетчика
def email_generate():
    global email_count
    email_count = email_count + 1
    save_email_counter(email_count)
    return f"zilotin164+{email_count}@gmail.com"

"""Функция регистрации нового пользователя"""
def registration():
    # Настройки Chrome
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--incognito")
    options.add_experimental_option("detach", True)

    # Создание нового драйвера
    driver = webdriver.Chrome(
        service=ChromeService(ChromeDriverManager().install()),
        options=options
    )

    #Процесс регистрации
    email = email_generate()
    base_url = 'https://www.istockphoto.com/ru/'
    driver.get(base_url)
    time.sleep(2)
    button_entrance = driver.find_element(By.XPATH, "//a[@data-cy=\"global-nav-sign-in-link\"]")
    button_entrance.click()
    time.sleep(2)

    button_create = driver.find_element(By.XPATH, "//a[@class=\"create-account-button\"]")
    button_create.click()
    time.sleep(3)

    # Ввод данных пользователя
    button_email = driver.find_element(By.XPATH, "//input[@id=\"register_email\"]")
    button_email.send_keys(email)

    button_password = driver.find_element(By.XPATH, "//input[@id=\"register_password\"]")
    button_password.send_keys(password)

    button_confirmation = driver.find_element(By.XPATH, "//input[@id=\"register_password_confirmation\"]")
    button_confirmation.send_keys(password)
    time.sleep(1)

    button_regist = driver.find_element(By.XPATH, "//button[@id=\"register-button\"]")
    button_regist.click()

    # Ждем завершения регистрации
    time.sleep(5)

    print(f"Пользователь {email} зарегистрирован!")

    # Закрываем браузер после регистрации
    driver.quit()


def main_logic():
    global flag
    while flag:
        respons = input("Вы хотите зарегистрировать нового пользователя? Введите Да/Нет ")
        if respons.lower() in ["да", "yes", "д", "y"]:
            registration()
        elif respons.lower() in ["нет", "no", "н", "n"]:
            flag = False
            print("Спасибо,что воспользовались нашим сервисом, надеюсь вы довольны результатом")
        else:
            print("Уважаемый пользователь, прочтите инструкцию к ответу, вы ввели некорректное значение")

main_logic()


