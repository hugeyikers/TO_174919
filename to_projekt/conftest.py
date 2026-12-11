import os
import re
from pathlib import Path

import pytest
from selenium import webdriver

pytest.register_assert_rewrite("sklep")

from konfiguracja import HASLO_POPRAWNE, UZYTKOWNIK_STANDARD
from sklep import poczekaj_na_katalog, zaloguj

SCREENSHOT_DIR = Path(__file__).parent / "screenshots"


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--incognito")
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )
    if os.getenv("HEADLESS") == "1":
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1280,900")
    drv = webdriver.Chrome(options=options)
    drv.implicitly_wait(0)
    yield drv
    drv.quit()


@pytest.fixture
def zalogowany_driver(driver):
    zaloguj(driver, UZYTKOWNIK_STANDARD, HASLO_POPRAWNE)
    poczekaj_na_katalog(driver)
    return driver


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    report = yield
    if report.when == "call" and report.failed:
        drv = (
            item.funcargs.get("driver")
            or item.funcargs.get("zalogowany_driver")
        )
        if drv is not None:
            SCREENSHOT_DIR.mkdir(exist_ok=True)
            name = re.sub(r"[^\w.-]", "_", item.name) + ".png"
            try:
                drv.save_screenshot(str(SCREENSHOT_DIR / name))
            except Exception:
                pass
    return report
