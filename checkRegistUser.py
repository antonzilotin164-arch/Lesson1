from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

import random
from fileOperations import  load_all_emails
from globalVariables import password, base_url


def check_regist_user():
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

    email = random.choice(load_all_emails())

    driver.get(base_url)

    button_entrance_locator = (By.XPATH, "//a[@data-cy=\"global-nav-sign-in-link\"]")
    button_entrance = WebDriverWait(driver, 10).until(EC.presence_of_element_located(button_entrance_locator))
    button_entrance.click()

    button_create_locator = (By.XPATH, "//a[@class=\"create-account-button\"]")
    button_create = WebDriverWait(driver, 10).until(EC.presence_of_element_located(button_create_locator))
    button_create.click()

    # Ввод данных пользователя
    button_email_locator = (By.XPATH, "//input[@id=\"register_email\"]")
    button_email = WebDriverWait(driver, 10).until(EC.presence_of_element_located(button_email_locator))
    button_email.send_keys(email)
    print(email)

    button_password_locator = (By.XPATH, "//input[@id=\"register_password\"]")
    button_password = WebDriverWait(driver, 10).until(EC.presence_of_element_located(button_password_locator))
    button_password.send_keys(password)

    button_confirmation_locator = (By.XPATH, "//input[@id=\"register_password_confirmation\"]")
    button_confirmation = WebDriverWait(driver, 10).until(EC.presence_of_element_located(button_confirmation_locator))
    button_confirmation.send_keys(password)

    button_regist_locator = (By.XPATH, "//button[@id=\"register-button\"]")
    button_regist = WebDriverWait(driver, 10).until(EC.presence_of_element_located(button_regist_locator))
    button_regist.click()

    # Проверка на равильность работы системы: допускает ли дубликации пользователей
    try:
        # Ищем сообщение о существующем пользователе
        error_locator = (By.XPATH, "//*[contains(text(), 'адрес электронной почты уже существует')]")
        error_message = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(error_locator)
        )

        print("Пользователь уже существует, система исправна")
        driver.quit()

    except TimeoutException:
        print("Сообщения о существующем пользователе нет, система неисправна")
        driver.quit()

check_regist_user()
