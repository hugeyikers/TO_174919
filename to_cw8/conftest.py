"""Fixture dla testów kalkulatora SklepTO."""
import pytest
from selenium import webdriver

from kalkulator import Kalkulator


@pytest.fixture
def driver():
    """Nowa przeglądarka Chrome dla każdego testu."""
    drv = webdriver.Chrome()   # sterownik: Selenium Manager
    drv.implicitly_wait(0)     # tylko jawne oczekiwania
    yield drv
    drv.quit()


@pytest.fixture
def kalkulator(driver):
    """Otwarta strona kalkulatora opakowana w klasę pomocniczą."""
    return Kalkulator(driver).otworz()
