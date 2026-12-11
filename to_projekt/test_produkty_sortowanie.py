import pytest

from sklep import (
    SZCZEGOLY_CENA,
    SZCZEGOLY_NAZWA,
    aktywna_opcja_sortowania,
    otworz_szczegoly_produktu,
    pobierz_ceny_produktow,
    pobierz_nazwy_produktow,
    poczekaj_widoczny,
    wczytaj_csv,
    wybierz_sortowanie,
)

DANE_SORTOWANIA = [
    pytest.param(
        w["wartosc"],
        w["etykieta"],
        w["kryterium"],
        w["odwrotnie"] == "tak",
        id=w["id"],
    )
    for w in wczytaj_csv("sortowanie.csv")
]


@pytest.mark.parametrize(
    "wartosc, etykieta, kryterium, odwrotnie",
    DANE_SORTOWANIA,
)
def test_sortowanie_produktow(
    zalogowany_driver,
    wartosc,
    etykieta,
    kryterium,
    odwrotnie,
):
    wybierz_sortowanie(zalogowany_driver, wartosc)
    assert aktywna_opcja_sortowania(zalogowany_driver) == etykieta
    if kryterium == "nazwa":
        wartosci = pobierz_nazwy_produktow(zalogowany_driver)
    else:
        wartosci = pobierz_ceny_produktow(zalogowany_driver)
    assert wartosci == sorted(wartosci, reverse=odwrotnie)


def test_szczegoly_produktu(zalogowany_driver):
    otworz_szczegoly_produktu(zalogowany_driver, "Sauce Labs Backpack")
    nazwa = poczekaj_widoczny(zalogowany_driver, SZCZEGOLY_NAZWA).text
    cena = poczekaj_widoczny(zalogowany_driver, SZCZEGOLY_CENA).text
    assert nazwa == "Sauce Labs Backpack"
    assert cena == "$29.99"
