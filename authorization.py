# authorization.py
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from globalVariables import base_url
from fileOperations import email_factory


def authorization(email, password):
    email = email_factory()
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

    # Попытка авторизации
    driver.get(base_url)

    button_entrance_locator = (By.XPATH, "//a[@data-cy=\"global-nav-sign-in-link\"]")
    button_entrance = WebDriverWait(driver, 10).until(EC.presence_of_element_located(button_entrance_locator))
    button_entrance.click()

    # Ввод почты
    email_locator = (By.XPATH, "//input[@id=\"new_session_username\"]")
    input_email = WebDriverWait(driver, 10).until(EC.presence_of_element_located(email_locator))
    input_email.send_keys(email)

    # Ввод пароля
    password_locator = (By.XPATH, "//input[@id=\"new_session_password\"]")
    input_password = WebDriverWait(driver, 10).until(EC.presence_of_element_located(password_locator))
    input_password.send_keys(password)

    # Нажатие кнопки войти
    entrance_locator = (By.XPATH, "//button[@id=\"sign_in\"]")
    button_entrance = WebDriverWait(driver, 10).until(EC.presence_of_element_located(entrance_locator))
    button_entrance.click()

    # Проверка на успешную авторизацию пользователя
    button_accountIcon_locator = (By.XPATH, "//button[@data-testid=\"AccountIcon\"]")
    try:
        button_accountIcon = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(button_accountIcon_locator)
        )
        print(f"Пользователь {email} успешно авторизован")
        driver.quit()
        return True

    except TimeoutException:
        print("Сбой авторизации - пользователь не найден")
        driver.quit()
        return False