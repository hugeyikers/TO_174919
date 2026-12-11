import pytest

from sklep import (
    PODATEK,
    SUMA_CALKOWITA,
    SUMA_NETTO,
    kliknij_produkt_w_katalogu,
    liczba_w_koszyku,
    odczytaj_kwote,
    otworz_koszyk,
    pobierz_blad,
    przejdz_do_zamowienia,
    wczytaj_csv,
    wypelnij_dane_zamowienia,
    zakoncz_zamowienie,
)

DANE_ZAMOWIENIA = [
    pytest.param(
        w["imie"],
        w["nazwisko"],
        w["kod"],
        w["oczekiwany_blad"],
        id=w["id"],
    )
    for w in wczytaj_csv("zamowienie.csv")
]


def test_pelny_proces_zakupu(zalogowany_driver):
    kliknij_produkt_w_katalogu(zalogowany_driver, "Sauce Labs Backpack")
    otworz_koszyk(zalogowany_driver)
    przejdz_do_zamowienia(zalogowany_driver)
    wypelnij_dane_zamowienia(zalogowany_driver, "Jan", "Kowalski", "10-001")
    netto = odczytaj_kwote(zalogowany_driver, SUMA_NETTO)
    assert netto == 29.99
    komunikat = zakoncz_zamowienie(zalogowany_driver)
    assert komunikat == "Thank you for your order!"
    assert liczba_w_koszyku(zalogowany_driver) == 0


def test_podsumowanie_cen_wielu_produktow(zalogowany_driver):
    kliknij_produkt_w_katalogu(zalogowany_driver, "Sauce Labs Backpack")
    kliknij_produkt_w_katalogu(zalogowany_driver, "Sauce Labs Bike Light")
    otworz_koszyk(zalogowany_driver)
    przejdz_do_zamowienia(zalogowany_driver)
    wypelnij_dane_zamowienia(zalogowany_driver, "Anna", "Nowak", "00-001")

    netto = odczytaj_kwote(zalogowany_driver, SUMA_NETTO)
    podatek = odczytaj_kwote(zalogowany_driver, PODATEK)
    calkowita = odczytaj_kwote(zalogowany_driver, SUMA_CALKOWITA)

    assert netto == 39.98
    assert podatek == round(netto * 0.08, 2)
    assert calkowita == round(netto + podatek, 2)


@pytest.mark.parametrize(
    "imie, nazwisko, kod, oczekiwany_blad",
    DANE_ZAMOWIENIA,
)
def test_walidacja_formularza_zamowienia(
    zalogowany_driver,
    imie,
    nazwisko,
    kod,
    oczekiwany_blad,
):
    kliknij_produkt_w_katalogu(zalogowany_driver, "Sauce Labs Backpack")
    otworz_koszyk(zalogowany_driver)
    przejdz_do_zamowienia(zalogowany_driver)
    wypelnij_dane_zamowienia(zalogowany_driver, imie, nazwisko, kod)
    assert pobierz_blad(zalogowany_driver) == oczekiwany_blad


def test_zamowienie_pusty_koszyk(zalogowany_driver):
    otworz_koszyk(zalogowany_driver)
    przejdz_do_zamowienia(zalogowany_driver)
    wypelnij_dane_zamowienia(zalogowany_driver, "Jan", "Kowalski", "10-001")
    netto = odczytaj_kwote(zalogowany_driver, SUMA_NETTO)
    assert netto > 0
