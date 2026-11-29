"""Klasy równoważności (EP) – formularz rejestracji SklepTO."""
import pytest
from selenium.webdriver.common.by import By

from formularz import (oczekuj_bledu, oczekuj_sukcesu,
                       unikalny_login, zarejestruj)
from konfiguracja import SKLEPTO_URL
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def test_poprawna_rejestracja(driver):
    login = unikalny_login()
    zarejestruj(driver, login=login, email="nowy@example.com", wiek="30")
    oczekuj_sukcesu(driver)
    driver.get(f"{SKLEPTO_URL}/admin.php")
    wiersz = driver.find_element(
        By.CSS_SELECTOR, f"#uzytkownicy tr[data-login='{login}']")
    assert "nowy@example.com" in wiersz.text
    assert wiersz.find_element(By.CLASS_NAME, "wiek").text == "30"


def test_logowanie_nowego_konta(driver):
    login = unikalny_login()
    zarejestruj(driver, login=login, haslo="Haslo123")
    oczekuj_sukcesu(driver)
    driver.get(f"{SKLEPTO_URL}/logowanie.php")
    driver.find_element(By.ID, "login").send_keys(login)
    driver.find_element(By.ID, "haslo").send_keys("Haslo123")
    driver.find_element(By.ID, "zaloguj").click()
    flash = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "flash"))
    )
    assert flash.text == f"Zalogowano jako {login}."


@pytest.mark.parametrize("login", [
    pytest.param("ab", id="za-krotki"),
    pytest.param("a" * 21, id="za-dlugi"),
    pytest.param("Kowalski", id="wielkie-litery",
                 marks=pytest.mark.xfail(reason="DEF-REJ-01", strict=True)),
    pytest.param("nowy-user", id="myslnik"),
    pytest.param("nowy user", id="spacja"),
    pytest.param("żółw_123", id="polskie-litery"),
    pytest.param("", id="pusty"),
])
def test_login_niepoprawny(driver, login):
    zarejestruj(driver, login=login)
    oczekuj_bledu(driver, "login")


def test_login_zajety(driver):
    """Login 'jan' istnieje w danych startowych."""
    zarejestruj(driver, login="jan")
    oczekuj_bledu(driver, "login", "Login jest już zajęty.")


def test_unikalnosc_loginu(driver, czysta_baza):
    """Ten sam nowy login dwa razy (użyj fixture czysta_baza)."""
    zarejestruj(driver, login="nowy_user")
    oczekuj_sukcesu(driver)
    zarejestruj(driver, login="nowy_user", email="inny@example.com")
    oczekuj_bledu(driver, "login", "Login jest już zajęty.")


@pytest.mark.parametrize("email", [
    pytest.param("jan.example.com", id="bez-malpy"),
    pytest.param("jan@", id="bez-domeny"),
    pytest.param("@example.com", id="bez-nazwy"),
    pytest.param("jan@@example.com", id="dwie-malpy"),
    pytest.param("", id="pusty"),
])
def test_email_niepoprawny(driver, email):
    zarejestruj(driver, email=email)
    oczekuj_bledu(driver, "email")


@pytest.mark.parametrize("wiek", [
    pytest.param("10", id="ponizej"),
    pytest.param("120", id="powyzej"),
    pytest.param("18.5", id="ulamek"),
    pytest.param("abc", id="tekst"),
    pytest.param("", id="pusty"),
])
def test_wiek_niepoprawny(driver, wiek):
    zarejestruj(driver, wiek=wiek)
    oczekuj_bledu(driver, "wiek")


@pytest.mark.parametrize("haslo", [
    pytest.param("Hasl1", id="za-krotkie"),
    pytest.param("Haslo" + "1" * 20, id="za-dlugie"),
    pytest.param("HasloHaslo", id="bez-cyfry"),
    pytest.param("12345678", id="bez-litery"),
    pytest.param("", id="puste"),
])
def test_haslo_niepoprawne(driver, haslo):
    zarejestruj(driver, haslo=haslo)
    oczekuj_bledu(driver, "haslo")


def test_hasla_rozne(driver):
    zarejestruj(driver, haslo="Haslo123", haslo2="Haslo124")
    oczekuj_bledu(driver, "haslo2")


def test_brak_regulaminu(driver):
    zarejestruj(driver, regulamin=False)
    oczekuj_bledu(driver, "regulamin")


def test_przegladarka_filtruje_litery_w_polu_wiek(driver):
    driver.get(f"{SKLEPTO_URL}/rejestracja.php")
    wiek = driver.find_element(By.ID, "wiek")
    assert wiek.get_attribute("type") == "number"
    wiek.send_keys("abc")
    assert wiek.get_property("value") == ""

def test_wiek_ze_spacjami(driver):
    zarejestruj(driver, wiek=" 30 ")
    oczekuj_sukcesu(driver)


# B6 pytania:
# 1. Dlaczego haslo2 ma tę samą wartość w test_haslo_niepoprawne?
# Ponieważ w każdym teście negatywnym testujemy tylko jedną klasę niepoprawną naraz;
# gdyby haslo2 miało domyślną wartość z POPRAWNE, formularz zwróciłby dodatkowy błąd dla haslo2
# ("Hasła nie są identyczne.").

# 2. Co zostałoby wysłane do serwera bez zmiany typu pola w zarejestruj?
# Przeglądarka odfiltrowałaby litery z pola type="number" i wysłałaby pusty ciąg znaków (""),
# więc test sprawdziłby klasę "pusty" zamiast "tekst".

# Zadanie 4: Wiek " 30 " (spacje) – jaka klasa?
# Test: Aplikacja przyjmuje wartość " 30 " jako klasę poprawną (P3),
# ponieważ serwer PHP usuwa białe znaki z początku i końca pola (trim) przed walidacją liczby całkowitej.
# Wniosek: spacje brzegowe są normalizowane po stronie serwera, więc jeśli specyfikacja (REQ-REJ-05) nie zabrania wprost białych znaków,
# warto tę regułę doprecyzować w wymaganiach.