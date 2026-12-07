"""Te same reguły bez formularza: adres z parametrami GET."""
import time
from urllib.parse import urlencode

import pytest

from kalkulator import Kalkulator
from konfiguracja import SKLEPTO_URL
from tablica import IDS, NAZWY, TABLICA


def adres(wartosc, karta=False, kod="", dostawa="kurier"):
    parametry = {"wartosc": wartosc, "kod": kod,
                 "dostawa": dostawa, "oblicz": "1"}
    if karta:
        parametry["karta"] = "1"
    return f"{SKLEPTO_URL}/kalkulator.php?{urlencode(parametry)}"

@pytest.mark.parametrize(NAZWY, TABLICA, ids=IDS)
def test_regula_get(driver, wartosc, karta, kod, rabat, dostawa,
                    zaplata):
    driver.get(adres(wartosc, karta, kod))
    oczekiwany = (rabat, f"{dostawa} zł", f"{zaplata} zł")
    assert Kalkulator(driver).wynik() == oczekiwany


# test_regula_get FAILED,PASSED,FAILED,PASSED,PASSED,PASSED,PASSED,PASSED
# test_regula FAILED,PASSED,FAILED,PASSED,PASSED,PASSED,PASSED,PASSED

def test_porownanie_czasu(driver):
    kalk = Kalkulator(driver)
    start = time.perf_counter()
    przez_ui = []
    for wartosc, karta, kod, *_ in TABLICA:
        kalk.otworz().wypelnij(wartosc, karta, kod).oblicz()
        przez_ui.append(kalk.wynik())
    czas_ui = time.perf_counter() - start

    start = time.perf_counter()
    przez_get = []
    for wartosc, karta, kod, *_ in TABLICA:
        driver.get(adres(wartosc, karta, kod))
        przez_get.append(kalk.wynik())
    czas_get = time.perf_counter() - start
    print(f"\nUI: {czas_ui:.2f} s, GET: {czas_get:.2f} s")
    assert przez_ui == przez_get   # obie drogi dają ten sam wynik

# UI: 2.34 s, GET: 0.35 s
# Test przez adres nie sprawdza samego interfejsu formularza, czyli jego etykiet, działania kontrolek oraz skryptów JavaScript w przeglądarce.
# W UI warto zostawić tylko 1–2 podstawowe testy sprawdzające samo wypełnienie formularza i wyświetlenie błędu, a całą resztę przenieść niżej do szybszych testów przez GET.
