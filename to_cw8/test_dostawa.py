"""Tablica z wpisami rozszerzonymi: sposób dostawy (R-2, R-3)."""
import pytest

DOSTAWA = [
    # wartość  karta  dostawa      koszt       do zapłaty
    ("100.00", True,  "paczkomat", "0.00 zł",  "90.00 zł"),   # E1
    ("300.00", False, "odbior",    "0.00 zł",  "300.00 zł"),  # E2
    ("50.00",  False, "kurier",    "15.00 zł", "65.00 zł"),   # E3
    ("50.00",  False, "paczkomat", "10.00 zł", "60.00 zł"),   # E4
    ("50.00",  False, "odbior",    "0.00 zł",  "50.00 zł"),   # E5
]


@pytest.mark.parametrize(
    "wartosc, karta, dostawa, koszt, zaplata", DOSTAWA,
    ids=["E1", "E2", "E3", "E4", "E5"])
def test_dostawa(kalkulator, wartosc, karta, dostawa, koszt,zaplata):
    kalkulator.wypelnij(wartosc, karta, dostawa=dostawa).oblicz()
    assert kalkulator.tekst("koszt-dostawy") == koszt
    assert kalkulator.tekst("do-zaplaty") == zaplata

#W przypadku E1 rabat 10% jest zgodny z tablicą z części A, ponieważ klient z kartą przy zamówieniu za 100 zł płaci 90 zł i otrzymuje darmową dostawę.
# Dla pełnej tablicy z wpisami rozszerzonymi potrzeba 12 testów, ponieważ mamy 2 opcje wartości zamówienia, 2 opcje karty oraz 3 sposoby dostawy. Minimalizacja zmniejszyła tę liczbę do 5 testów, dzięki czemu zaoszczędziliśmy 7 przypadków testowych.
