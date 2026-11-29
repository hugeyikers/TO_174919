import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from konfiguracja import SKLEPTO_URL

POPRAWNY_KONTAKT = {
    "imie": "Jan",
    "email": "jan@example.com",
    "wiadomosc": "Testowa treść wiadomości.",
}


def wyslij_kontakt(driver, **zmiany):
    dane = {**POPRAWNY_KONTAKT, **zmiany}
    driver.get(f"{SKLEPTO_URL}/kontakt.php")
    for pole in ("imie", "email", "wiadomosc"):
        el = driver.find_element(By.ID, pole)
        el.clear()
        el.send_keys(dane[pole])
    driver.find_element(By.ID, "wyslij").click()
    WebDriverWait(driver, 10).until(
        EC.any_of(
            EC.presence_of_element_located((By.ID, "sukces")),
            EC.presence_of_element_located((By.ID, "bledy")),
        )
    )


def test_kontakt_poprawny(driver):
    wyslij_kontakt(driver)
    assert driver.find_element(By.ID, "sukces").text == "Dziękujemy za wiadomość."


@pytest.mark.parametrize("pole, wartosc, komunikat", [
    pytest.param("imie", "", "Podaj imię.", id="puste-imie"),
    pytest.param("email", "jan.example.com", "Niepoprawny adres e-mail.", id="email-bez-malpy"),
    pytest.param("email", "", "Niepoprawny adres e-mail.", id="pusty-email"),
    pytest.param("wiadomosc", "", "Wpisz treść wiadomości.", id="pusta-wiadomosc"),
])
def test_kontakt_niepoprawny(driver, pole, wartosc, komunikat):
    wyslij_kontakt(driver, **{pole: wartosc})
    assert komunikat in driver.find_element(By.ID, "bledy").text