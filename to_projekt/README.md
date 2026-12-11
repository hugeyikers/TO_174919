# Projekt – Testy procesu zakupowego w aplikacji webowej Sauce Demo, Adrian Skamarski 174919

Automatyczny zestaw testów funkcjonalnych procesu zakupowego w aplikacji Sauce Demo (`https://www.saucedemo.com`), zrealizowany w języku Python z użyciem Selenium WebDriver i frameworka pytest.

## Zakres testowanej aplikacji

Projekt realizuje temat „Testy procesu zakupowego w sklepie internetowym: koszyk, zamówienie, podsumowanie” i sprawdza 4 główne funkcje sklepu:
1. **Logowanie i wylogowanie**
2. **Katalog produktów i sortowanie** (lista rozwijana `Select` i szczegóły produktu)
3. **Koszyk** (dodawanie, usuwanie i zachowanie zawartości)
4. **Zamówienie i podsumowanie** (przepływ zakupu E2E, wyliczanie kwot i walidacja formularza)

Szczegółowy zakres, ryzyka i kryteria testów znajdują się w [plan_testow.md](plan_testow.md).

## Struktura projektu

| Plik / katalog | Zawartość |
|---|---|
| `konfiguracja.py` | Adres aplikacji (`SAUCEDEMO_URL`), timeout i dane użytkowników testowych |
| `conftest.py` | Fixtury `driver` i `zalogowany_driver` oraz automatyczny zapis zrzutów ekranu po błędzie |
| `sklep.py` | Lokatory elementów (`By.ID`, `By.CSS_SELECTOR`, `By.XPATH`) i funkcje pomocnicze z `WebDriverWait` |
| `test_logowanie.py` | 7 przypadków testowych dla logowania i wylogowania |
| `test_produkty_sortowanie.py` | 5 przypadków testowych dla sortowania i szczegółów produktu |
| `test_koszyk.py` | 5 przypadków testowych dla operacji na koszyku |
| `test_zamowienie.py` | 7 przypadków testowych dla procesu zamówienia i podsumowania |
| `dane/*.csv` | Zewnętrzne dane testowe (separator `;`, UTF-8) dla testów sparametryzowanych |
| `requirements.txt` | Zależności wymagane do odtworzenia środowiska |
| `pytest.ini` | Konfiguracja odkrywania testów przez pytest |
| `plan_testow.md` | Skrócony plan testów |
| `przypadki_testowe.md` | Tabele EP/AWB, 24 przypadki testowe, wyniki wykonania i macierz pokrycia |
| `raport_defektu.md` | Raport wykrytego defektu `DEF-ZAM-01` |
| `raport.html` | Wygenerowany raport HTML z ostatniego uruchomienia |
| `screenshots/` | Zrzuty ekranuu zapisane dla testów zakończonych niepowodzeniem |

## Wymagania i uruchomienie

1. Instalacja bibliotek potrzebynch do uruchomienia (z zainstalowaną przeglądarką Google Chrome):
   ```
   pip install -r requirements.txt
   ```
2. Polecenia do uruchomienia testów:
   - pliki testowe:
     ```
     pytest -v test_logowanie.py
     pytest -v test_produkty_sortowanie.py
     pytest -v test_koszyk.py
     pytest -v test_zamowienie.py
     ```
   - wszystkie testy bez raportu HTML:
     ```
     pytest -v
     ```
   - wszystkie testy wraz z wygenerowaniem raportu HTML:
     ```
     pytest -v --html=raport.html --self-contained-html
     ```

## Wyniki ostatniego uruchomienia

- **Wykonane testy:** `24` (`23 PASSED`, `1 FAILED`, czas: `90.29s`)
- **Wykryty defekt:** `DEF-ZAM-01` w teście `test_zamowienie.py::test_zamowienie_pusty_koszyk` (aplikacja pozwala przejść do kasy przy pustym koszyku)
- **Szczegóły i dowody:** [przypadki_testowe.md](przypadki_testowe.md), [raport_defektu.md](raport_defektu.md), [raport.html](raport.html), [screenshots/test_zamowienie_pusty_koszyk.png](screenshots/test_zamowienie_pusty_koszyk.png)
