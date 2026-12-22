
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from core.config import Config
from business_logic.pages.login_page import LoginPage


def test_successful_login(driver, users_data):
    """TC-01: Successful login with valid credentials."""

    # 1. Отримання тестових даних із Data Provider.
    user = users_data["valid_users"][0]

    # 2. Створення об'єкта Page Object.
    # LoginPage інкапсулює локатори HTML-елементів
    # та методи взаємодії зі сторінкою авторизації.
    login_page = LoginPage(driver)

    # 3. Виклик методів Page Object:
    # open() відкриває сторінку,
    # login() вводить логін і пароль та натискає кнопку входу.
    # Тест не звертається безпосередньо до HTML-елементів.
    login_page.open(Config.BASE_URL)

    login_page.login(
        user["username"],
        user["password"]
    )

    # 4. Очікування переходу на сторінку особистого кабінету.
    WebDriverWait(
        driver,
        Config.EXPLICIT_WAIT
    ).until(
        EC.url_contains("/dashboard")
    )

    # 5. Перевірка результату успішної авторизації.
    assert "/dashboard" in driver.current_url


def test_invalid_login(driver, users_data):
    """TC-02: Login rejection with invalid credentials."""

    # Отримання тестових даних для некоректної авторизації.
    user = users_data["invalid_users"][0]

    # Створення Page Object для сторінки авторизації.
    login_page = LoginPage(driver)

    # Відкриття сторінки та виконання авторизації
    # через методи Page Object.
    login_page.open(Config.BASE_URL)

    login_page.login(
        user["username"],
        user["password"]
    )

    # Виклик методу Page Object для отримання повідомлення про помилку.
    # Сам локатор повідомлення знаходиться всередині LoginPage.
    actual_message = login_page.get_error_message()

    # Перевірка очікуваного повідомлення та відсутності авторизації.
    assert actual_message == user["expected_error"]
    assert "/dashboard" not in driver.current_url


def test_login_with_empty_username(driver, users_data):
    """TC-03: Login rejection with empty username."""

    # Отримання граничного набору тестових даних:
    # порожнє ім'я користувача.
    user = users_data["boundary_users"][0]

    # Створення об'єкта Page Object.
    login_page = LoginPage(driver)

    # Відкриття сторінки та спроба авторизації.
    # Взаємодія з полями та кнопкою виконується
    # методами класу LoginPage.
    login_page.open(Config.BASE_URL)

    login_page.login(
        user["username"],
        user["password"]
    )

    # Отримання повідомлення про помилку через Page Object.
    actual_message = login_page.get_error_message()

    # Перевірка очікуваної поведінки системи.
    assert actual_message == user["expected_error"]
    assert "/dashboard" not in driver.current_url
