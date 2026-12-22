
import pytest

from core.config import Config
from core.data_provider import DataProvider
from core.driver_factory import DriverFactory


@pytest.fixture
def driver(request):
    browser = DriverFactory.create_driver()

    yield browser

    try:
        if (
            Config.TAKE_SCREENSHOT_ON_FAILURE
            and hasattr(request.node, "rep_call")
            and request.node.rep_call.failed
        ):
            Config.SCREENSHOTS_DIR.mkdir(
                parents=True,
                exist_ok=True
            )

            screenshot_path = (
                Config.SCREENSHOTS_DIR
                / f"{request.node.name}.png"
            )

            browser.save_screenshot(str(screenshot_path))

    finally:
        if Config.CLOSE_BROWSER_AFTER_TEST:
            browser.quit()


@pytest.fixture
def users_data():
    return DataProvider.load_json(Config.USERS_FILE)


@pytest.fixture
def transactions_data():
    return DataProvider.load_json(Config.TRANSACTIONS_FILE)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    setattr(item, f"rep_{report.when}", report)
