from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
import time


# Функция для загрузки счетчика из файла
def load_counter():
    try:
        with open('email_counter.txt', 'r') as f:
            return int(f.read().strip())
    except:
        return 10  # Начинаем с 10, если файла нет


# Функция для сохранения счетчика в файл
def save_counter(counter):
    with open('email_counter.txt', 'w') as f:
        f.write(str(counter))


# Загружаем счетчик
email_counter = load_counter()
password = "a270820011430A"
date_birth = "27082001"


# Функция генерации новой почты
def generate_email():
    global email_counter
    email_counter += 1
    save_counter(email_counter)  # Сохраняем после каждого увеличения
    return f"zilotin164+{email_counter}@gmail.com"


def main_logic():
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

    # Генерируем email
    email = generate_email()
    print(f"Регистрируем: {email}")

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
    return True


# Основной цикл программы
print(f"Текущий счетчик email: {email_counter}")

while True:
    flag = input("Вы хотите зарегистрировать нового пользователя? Да/Нет: ")

    if flag.lower() in ['да', 'д', 'yes', 'y']:
        main_logic()  # Запускаем процесс регистрации (создает и закрывает браузер)
        print(f"Текущий счетчик email: {email_counter}")
    elif flag.lower() in ['нет', 'н', 'no', 'n']:
        print(f"Программа завершена.")
        print(f"Последний использованный email: zilotin164+{email_counter}@gmail.com")
        break
    else:
        print("Пожалуйста, введите 'Да' или 'Нет'")