import pytest

from konfiguracja import HASLO_POPRAWNE, UZYTKOWNIK_STANDARD
from sklep import (
    PRZYCISK_LOGIN,
    pobierz_blad,
    pobierz_nazwy_produktow,
    poczekaj_na_katalog,
    poczekaj_widoczny,
    wczytaj_csv,
    wyloguj,
    zaloguj,
)

DANE_LOGOWANIA = [
    pytest.param(
        w["login"],
        w["haslo"],
        w["oczekiwany_blad"],
        id=w["id"],
    )
    for w in wczytaj_csv("logowanie.csv")
]


def test_poprawne_logowanie(driver):
    zaloguj(driver, UZYTKOWNIK_STANDARD, HASLO_POPRAWNE)
    poczekaj_na_katalog(driver)
    assert "/inventory.html" in driver.current_url
    assert len(pobierz_nazwy_produktow(driver)) == 6


@pytest.mark.parametrize("login, haslo, oczekiwany_blad", DANE_LOGOWANIA)
def test_logowanie_niepoprawne(driver, login, haslo, oczekiwany_blad):
    zaloguj(driver, login, haslo)
    assert pobierz_blad(driver) == oczekiwany_blad


def test_wylogowanie(zalogowany_driver):
    wyloguj(zalogowany_driver)
    assert "/inventory.html" not in zalogowany_driver.current_url
    assert poczekaj_widoczny(zalogowany_driver, PRZYCISK_LOGIN).is_displayed()
