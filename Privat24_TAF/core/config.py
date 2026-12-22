import json
import os
from pathlib import Path

from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")


CONFIG_FILE = BASE_DIR / "test_data" / "config.json"

with CONFIG_FILE.open("r", encoding="utf-8") as file:
    SETTINGS = json.load(file)


class Config:
    PROJECT_NAME = SETTINGS.get("application", "Privat24 TAF")

    BASE_URL = os.getenv(
        "BASE_URL",
        "http://127.0.0.1:8000"
    )

    BROWSER = os.getenv(
        "BROWSER",
        SETTINGS.get("browser", "chrome")
    ).lower()

    HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"

    IMPLICIT_WAIT = int(
        os.getenv(
            "IMPLICIT_WAIT",
            SETTINGS.get("timeouts", {}).get("implicit", 5)
        )
    )

    EXPLICIT_WAIT = int(
        os.getenv(
            "EXPLICIT_WAIT",
            SETTINGS.get("timeouts", {}).get("explicit", 10)
        )
    )

    SCREENSHOTS_DIR = BASE_DIR / "screenshots"
    REPORTS_DIR = BASE_DIR / "reports"
    TEST_DATA_DIR = BASE_DIR / "test_data"

    USERS_FILE = TEST_DATA_DIR / "users.json"
    TRANSACTIONS_FILE = TEST_DATA_DIR / "transactions.json"

    TAKE_SCREENSHOT_ON_FAILURE = SETTINGS.get(
        "test_settings", {}
    ).get("take_screenshot_on_failure", True)

    CLOSE_BROWSER_AFTER_TEST = SETTINGS.get(
        "test_settings", {}
    ).get("close_browser_after_test", True)
