from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from core.config import Config


class DriverFactory:

    @staticmethod
    def create_driver():
        browser = Config.BROWSER.lower()

        if browser == "chrome":
            options = Options()

            if Config.HEADLESS:
                options.add_argument("--headless=new")
                options.add_argument("--no-sandbox")
                options.add_argument("--disable-dev-shm-usage")
                options.add_argument("--window-size=1920,1080")
            else:
                options.add_argument("--start-maximized")

            driver = webdriver.Chrome(options=options)

        else:
            raise ValueError(
                f"Unsupported browser: {browser}"
            )

        driver.implicitly_wait(Config.IMPLICIT_WAIT)

        return driver