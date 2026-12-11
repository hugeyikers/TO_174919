import csv
from pathlib import Path

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait

from konfiguracja import SAUCEDEMO_URL, TIMEOUT

DANE_DIR = Path(__file__).parent / "dane"

POLE_LOGIN = (By.ID, "user-name")
POLE_HASLO = (By.ID, "password")
PRZYCISK_LOGIN = (By.ID, "login-button")
BLAD_LOK = (By.CSS_SELECTOR, "[data-test='error']")

LISTA_PRODUKTOW = (By.CLASS_NAME, "inventory_list")
NAZWA_PRODUKTU = (By.CSS_SELECTOR, ".inventory_item_name")
CENA_PRODUKTU = (By.CSS_SELECTOR, ".inventory_item_price")
SELECT_SORTOWANIE = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
LINK_KOSZYK = (By.CSS_SELECTOR, ".shopping_cart_link")
LICZNIK_KOSZYKA = (By.CSS_SELECTOR, ".shopping_cart_badge")
POZYCJA_KOSZYKA = (By.CSS_SELECTOR, ".cart_item")

PRZYCISK_CHECKOUT = (By.ID, "checkout")
PRZYCISK_KONTYNUUJ_ZAKUPY = (By.ID, "continue-shopping")
MENU_PRZYCISK = (By.ID, "react-burger-menu-btn")
LINK_WYLOGUJ = (By.ID, "logout_sidebar_link")

POLE_IMIE = (By.ID, "first-name")
POLE_NAZWISKO = (By.ID, "last-name")
POLE_KOD = (By.ID, "postal-code")
PRZYCISK_DALEJ = (By.ID, "continue")
PRZYCISK_ZAKONCZ = (By.ID, "finish")

SUMA_NETTO = (By.CSS_SELECTOR, "[data-test='subtotal-label']")
PODATEK = (By.CSS_SELECTOR, "[data-test='tax-label']")
SUMA_CALKOWITA = (By.CSS_SELECTOR, "[data-test='total-label']")
NAGLOWEK_SUKCES = (By.CSS_SELECTOR, "[data-test='complete-header']")
SZCZEGOLY_NAZWA = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
SZCZEGOLY_CENA = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")


def wczytaj_csv(nazwa):
    with open(DANE_DIR / nazwa, encoding="utf-8-sig", newline="") as plik:
        return list(csv.DictReader(plik, delimiter=";"))


def poczekaj_widoczny(driver, lokator, timeout=TIMEOUT):
    return WebDriverWait(driver, timeout).until(
        EC.visibility_of_element_located(lokator)
    )


def poczekaj_klikalny(driver, lokator, timeout=TIMEOUT):
    return WebDriverWait(driver, timeout).until(
        EC.element_to_be_clickable(lokator)
    )


def otworz_logowanie(driver):
    driver.get(SAUCEDEMO_URL)
    return poczekaj_widoczny(driver, POLE_LOGIN)


def zaloguj(driver, login, haslo):
    pole_login = otworz_logowanie(driver)
    pole_login.clear()
    pole_login.send_keys(login)
    pole_haslo = driver.find_element(*POLE_HASLO)
    pole_haslo.clear()
    pole_haslo.send_keys(haslo)
    driver.find_element(*PRZYCISK_LOGIN).click()


def poczekaj_na_katalog(driver):
    return poczekaj_widoczny(driver, LISTA_PRODUKTOW)


def pobierz_blad(driver):
    return poczekaj_widoczny(driver, BLAD_LOK).text


def wyloguj(driver):
    poczekaj_klikalny(driver, MENU_PRZYCISK).click()
    poczekaj_klikalny(driver, LINK_WYLOGUJ).click()
    poczekaj_widoczny(driver, POLE_LOGIN)


def pobierz_nazwy_produktow(driver):
    elementy = driver.find_elements(*NAZWA_PRODUKTU)
    return [el.text for el in elementy]


def pobierz_ceny_produktow(driver):
    elementy = driver.find_elements(*CENA_PRODUKTU)
    return [float(el.text.replace("$", "")) for el in elementy]


def wybierz_sortowanie(driver, wartosc):
    select = Select(poczekaj_widoczny(driver, SELECT_SORTOWANIE))
    select.select_by_value(wartosc)


def aktywna_opcja_sortowania(driver):
    select = Select(poczekaj_widoczny(driver, SELECT_SORTOWANIE))
    return select.first_selected_option.text


def otworz_szczegoly_produktu(driver, nazwa):
    lokator = (
        By.XPATH,
        "//div[contains(@class, 'inventory_item_name') "
        f"and normalize-space()='{nazwa}']",
    )
    poczekaj_klikalny(driver, lokator).click()
    poczekaj_widoczny(driver, SZCZEGOLY_NAZWA)


def przycisk_produktu_w_katalogu(nazwa):
    return (
        By.XPATH,
        "//div[contains(@class, 'inventory_item')]"
        "[.//div[contains(@class, 'inventory_item_name') "
        f"and normalize-space()='{nazwa}']]//button",
    )


def przycisk_usun_w_koszyku(nazwa):
    return (
        By.XPATH,
        "//div[contains(@class, 'cart_item')]"
        "[.//div[contains(@class, 'inventory_item_name') "
        f"and normalize-space()='{nazwa}']]//button",
    )


def kliknij_produkt_w_katalogu(driver, nazwa):
    poczekaj_klikalny(driver, przycisk_produktu_w_katalogu(nazwa)).click()


def dodaj_wszystkie_produkty(driver):
    for nazwa in pobierz_nazwy_produktow(driver):
        kliknij_produkt_w_katalogu(driver, nazwa)


def liczba_w_koszyku(driver):
    elementy = driver.find_elements(*LICZNIK_KOSZYKA)
    if not elementy:
        return 0
    return int(elementy[0].text)


def otworz_koszyk(driver):
    poczekaj_klikalny(driver, LINK_KOSZYK).click()
    poczekaj_widoczny(driver, PRZYCISK_CHECKOUT)


def produkty_w_koszyku(driver):
    elementy = driver.find_elements(*NAZWA_PRODUKTU)
    return [el.text for el in elementy]


def usun_z_koszyka(driver, nazwa):
    poczekaj_klikalny(driver, przycisk_usun_w_koszyku(nazwa)).click()


def przejdz_do_zamowienia(driver):
    poczekaj_klikalny(driver, PRZYCISK_CHECKOUT).click()


def wypelnij_dane_zamowienia(driver, imie, nazwisko, kod):
    pole_imie = poczekaj_widoczny(driver, POLE_IMIE)
    pole_imie.clear()
    pole_imie.send_keys(imie)
    pole_nazwisko = driver.find_element(*POLE_NAZWISKO)
    pole_nazwisko.clear()
    pole_nazwisko.send_keys(nazwisko)
    pole_kod = driver.find_element(*POLE_KOD)
    pole_kod.clear()
    pole_kod.send_keys(kod)
    driver.find_element(*PRZYCISK_DALEJ).click()


def odczytaj_kwote(driver, lokator):
    tekst = poczekaj_widoczny(driver, lokator).text
    return float(tekst.split("$")[-1])


def zakoncz_zamowienie(driver):
    poczekaj_klikalny(driver, PRZYCISK_ZAKONCZ).click()
    return poczekaj_widoczny(driver, NAGLOWEK_SUKCES).text
