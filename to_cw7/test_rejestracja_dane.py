"""Testy sterowane danymi z plików CSV i JSON (katalog dane/)."""
import csv
from pathlib import Path

import pytest

from formularz import sprawdz_wynik, zarejestruj

import json

DANE = Path(__file__).parent / "dane"


def wczytaj_csv(nazwa, xfail=None):
    """Wiersze CSV (separator ;) jako pytest.param z id."""
    xfail = xfail or {}
    with open(DANE / nazwa, encoding="utf-8-sig", newline="") as f:
        wiersze = list(csv.DictReader(f, delimiter=";"))
    return [
        pytest.param(
            w["wartosc"], w["wynik"] == "OK", id=w["id"],
            marks=pytest.mark.xfail(reason=xfail[w["id"]], strict=True)
            if w["id"] in xfail else (),
        )
        for w in wiersze
    ]


@pytest.mark.parametrize("wiek, poprawna", wczytaj_csv("wiek.csv", {"AWB-100": "DEF-REJ-02"}))
def test_wiek_z_csv(driver, wiek, poprawna):
    zarejestruj(driver, wiek=wiek)
    sprawdz_wynik(driver, "wiek", poprawna)


@pytest.mark.parametrize("login, poprawna", wczytaj_csv("login.csv", {"EP-wielkie-litery": "DEF-REJ-01"}))
def test_login_z_csv(driver, login, poprawna):
    zarejestruj(driver, login=login)
    sprawdz_wynik(driver, "login", poprawna)


def wczytaj_json(nazwa):
    with open(DANE / nazwa, encoding="utf-8") as f:
        wiersze = json.load(f)
    return [pytest.param(w["wartosc"], w["wynik"] == "OK", id=w["id"]) for w in wiersze]


@pytest.mark.parametrize("email, poprawna", wczytaj_json("email.json"))
def test_email_z_json(driver, email, poprawna):
    zarejestruj(driver, email=email)
    sprawdz_wynik(driver, "email", poprawna)