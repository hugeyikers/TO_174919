"""Testy z pełnej tablicy decyzyjnej: jedna reguła = jeden test."""
import pytest

from tablica import IDS, IDS_MIN, NAZWY, TABLICA, TABLICA_MIN


@pytest.mark.parametrize(NAZWY, TABLICA, ids=IDS)
def test_regula(kalkulator, wartosc, karta, kod, rabat, dostawa,
                zaplata):
    kalkulator.wypelnij(wartosc, karta, kod).oblicz()
    # wszystkie akcje reguły sprawdzamy jedną asercją na krotce
    oczekiwany = (rabat, f"{dostawa} zł", f"{zaplata} zł")
    assert kalkulator.wynik() == oczekiwany


@pytest.mark.parametrize(NAZWY, TABLICA_MIN, ids=IDS_MIN)
def test_regula_zminimalizowana(kalkulator, wartosc, karta, kod, rabat,
                                dostawa, zaplata):
    """Test zminimalizowanej tablicy M1-M6 z innymi wartościami za '-'."""
    kalkulator.wypelnij(wartosc, karta, kod).oblicz()
    oczekiwany = (rabat, f"{dostawa} zł", f"{zaplata} zł")
    assert kalkulator.wynik() == oczekiwany