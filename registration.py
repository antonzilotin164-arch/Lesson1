"""Функции регистрации пользователя"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from fileOperations import save_email, email_factory
from validation import validate_email
from globalVariables import password, base_url
from authorization import authorization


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

    # Процесс регистрации
    email = email_factory()
    if not email:
        print("Ошибка генерации email")
        driver.quit()
        return False

    driver.get(base_url)

    button_entrance_locator = (By.XPATH, "//a[@data-cy=\"global-nav-sign-in-link\"]")
    button_entrance = WebDriverWait(driver, 10).until(EC.presence_of_element_located(button_entrance_locator))
    button_entrance.click()

    button_create_locator = (By.XPATH, "//a[@class=\"create-account-button\"]")
    button_create = WebDriverWait(driver, 10).until(EC.presence_of_element_located(button_create_locator))
    button_create.click()

    # Ввод данных пользователя
    if validate_email(email):
        button_email_locator = (By.XPATH, "//input[@id=\"register_email\"]")
        button_email = WebDriverWait(driver, 10).until(EC.presence_of_element_located(button_email_locator))
        button_email.send_keys(email)
    else:
        print("Ошибка валидации")
        driver.quit()
        return False

    button_password_locator = (By.XPATH, "//input[@id=\"register_password\"]")
    button_password = WebDriverWait(driver, 10).until(EC.presence_of_element_located(button_password_locator))
    button_password.send_keys(password)

    button_confirmation_locator = (By.XPATH, "//input[@id=\"register_password_confirmation\"]")
    button_confirmation = WebDriverWait(driver, 10).until(EC.presence_of_element_located(button_confirmation_locator))
    button_confirmation.send_keys(password)

    button_regist_locator = (By.XPATH, "//button[@id=\"register-button\"]")
    button_regist = WebDriverWait(driver, 10).until(EC.presence_of_element_located(button_regist_locator))
    button_regist.click()

    # Проверка на исключение регистрации существующего пользователя
    try:
        # Ищем сообщение о существующем пользователе
        error_locator = (By.XPATH, "//*[contains(text(), 'адрес электронной почты уже существует')]")
        error_message = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(error_locator)
        )

        print("Пользователь уже существует!")
        driver.quit()

        # Пытаемся авторизоваться
        if authorization(email, password):
            save_email(email)
            return True
        else:
            print("Ошибка авторизации существующего пользователя")
            return False

    except TimeoutException:
        print("Сообщения о существующем пользователе нет - продолжаем регистрацию")

    # Проверка на успешную регистрацию нового пользователя?
    button_accountIcon_locator = (By.XPATH, "//button[@data-testid=\"AccountIcon\"]")
    try:
        button_accountIcon = WebDriverWait(driver, 15).until(
            EC.visibility_of_element_located(button_accountIcon_locator)
        )
        print("Регистрация успешна!")
        save_email(email)
        driver.quit()
        print(f"Пользователь {email} зарегистрирован!")
        return True

    except TimeoutException:
        print("Сбой регистрации - элемент не найден")
        driver.quit()
        return False

registration()