from sklep import (
    PRZYCISK_KONTYNUUJ_ZAKUPY,
    dodaj_wszystkie_produkty,
    kliknij_produkt_w_katalogu,
    liczba_w_koszyku,
    otworz_koszyk,
    poczekaj_klikalny,
    poczekaj_na_katalog,
    produkty_w_koszyku,
    usun_z_koszyka,
)


def test_pusty_koszyk_po_zalogowaniu(zalogowany_driver):
    assert liczba_w_koszyku(zalogowany_driver) == 0
    otworz_koszyk(zalogowany_driver)
    assert produkty_w_koszyku(zalogowany_driver) == []


def test_dodanie_jednego_produktu(zalogowany_driver):
    kliknij_produkt_w_katalogu(zalogowany_driver, "Sauce Labs Backpack")
    assert liczba_w_koszyku(zalogowany_driver) == 1
    otworz_koszyk(zalogowany_driver)
    assert produkty_w_koszyku(zalogowany_driver) == ["Sauce Labs Backpack"]


def test_dodanie_wszystkich_produktow(zalogowany_driver):
    dodaj_wszystkie_produkty(zalogowany_driver)
    assert liczba_w_koszyku(zalogowany_driver) == 6
    otworz_koszyk(zalogowany_driver)
    assert len(produkty_w_koszyku(zalogowany_driver)) == 6


def test_usuwanie_produktow(zalogowany_driver):
    kliknij_produkt_w_katalogu(zalogowany_driver, "Sauce Labs Backpack")
    kliknij_produkt_w_katalogu(zalogowany_driver, "Sauce Labs Bike Light")
    assert liczba_w_koszyku(zalogowany_driver) == 2

    kliknij_produkt_w_katalogu(zalogowany_driver, "Sauce Labs Backpack")
    assert liczba_w_koszyku(zalogowany_driver) == 1

    otworz_koszyk(zalogowany_driver)
    usun_z_koszyka(zalogowany_driver, "Sauce Labs Bike Light")
    assert liczba_w_koszyku(zalogowany_driver) == 0
    assert produkty_w_koszyku(zalogowany_driver) == []


def test_powrot_do_zakupow_zachowuje_koszyk(zalogowany_driver):
    kliknij_produkt_w_katalogu(zalogowany_driver, "Sauce Labs Bike Light")
    otworz_koszyk(zalogowany_driver)
    poczekaj_klikalny(zalogowany_driver, PRZYCISK_KONTYNUUJ_ZAKUPY).click()
    poczekaj_na_katalog(zalogowany_driver)
    assert "/inventory.html" in zalogowany_driver.current_url
    assert liczba_w_koszyku(zalogowany_driver) == 1
