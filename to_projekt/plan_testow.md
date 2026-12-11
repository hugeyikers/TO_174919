# Plan testów – Sauce Demo - proces zakupowy

| | |
|---|---|
| Identyfikator planu | `PT-SAUCEDEMO-01` |
| Wersja / data | `1.0 / 2026-12-08` |
| Autor | Adrian Skamarski |
| Status | Zatwierdzony |

## 1. Przedmiot i zakres testów

Testom podlega aplikacja webowa **Sauce Demo** (`https://www.saucedemo.com`) dla standardowego użytkownika (`standard_user`), zgodnie z wymaganiami z pliku `projekt.pdf` (Temat nr 2).

- **W zakresie:**
  - `REQ-LOG-01` – Logowanie i wylogowanie użytkownika (uwierzytelnianie, konto zablokowane, walidacja błędnych i pustych danych, wylogowanie z menu bocznego).
  - `REQ-SRT-01` – Przeglądanie katalogu produktów i sortowanie (lista rozwijana `select`, kolejność alfabetyczna i cenowa, widok szczegółów produktu).
  - `REQ-KOS-01` – Zarządzanie koszykiem (dodawanie i usuwanie produktów z poziomu katalogu oraz koszyka, zachowanie zawartości po powrocie do zakupów).
  - `REQ-ZAM-01` – Proces zamówienia i podsumowanie (przejście do kasy, walidacja formularza danych adresowych, wyliczenie sumy netto, podatku 8% i sumy całkowitej, finalizacja zakupu, próba zamówienia z pustym koszykiem).
- **Poza zakresem:**
  - Testy wydajnościowe, obciążeniowe i bezpieczeństwa.
  - Testy w innych przeglądarkach niż Google Chrome.
  - Zachowanie kont specjalnych takich jak `problem_user` czy `performance_glitch_user`.

## 2. Strategia, techniki i środowisko

- **Poziom i typ testów:** automatyczne testy funkcjonalne UI (czarnoskrzynkowe) w języku Python z użyciem Selenium WebDriver i frameworka `pytest`.
- **Założenia techniczne:** każdy test uruchamia niezależną sesję Chrome w trybie `--incognito`, synchronizacja opiera się wyłącznie na jawnych oczekiwaniach (`WebDriverWait`, bez `time.sleep()`), a dane testowe są oddzielone od logiki testów w plikach `dane/*.csv`.
- **Techniki projektowania:** podział na klasy równoważności (EP), analiza wartości brzegowych (AWB) oraz testy sterowane danymi (DDT) – szczegółowe tabele i 24 przypadki testowe zawarto w [przypadki_testowe.md](przypadki_testowe.md).
- **Środowisko:** Windows 11, Python `3.14.8`, Google Chrome `158.0.8127.108` oraz biblioteki z `requirements.txt` (`selenium==4.49.0`, `pytest==9.1.1`, `pytest-html==4.2.0`).

## 3. Rejestr ryzyk

| ID | Ryzyko | Prawdopodobieństwo (1–3) | Wpływ (1–3) | Poziom (P×W) | Działanie ograniczające |
|---|---|---|---|---|---|
| R1 | Niestabilność lub brak dostępu do zewnętrznego serwisu `saucedemo.com` | 1 | 3 | 3 | Jawne oczekiwania `WebDriverWait` i możliwość ponownego uruchomienia testów. |
| R2 | Okna modalne menedżera haseł Chrome zasłaniające stronę po zalogowaniu | 2 | 2 | 4 | Uruchamianie Chrome z flagą `--incognito` i wyłączonym wykrywaniem wycieków haseł w `conftest.py`. |
| R3 | Zmiana selektorów UI lub komunikatów w aplikacji demonstracyjnej | 1 | 3 | 3 | Stabilne lokalizatory (`By.ID`, `data-test`, relatywne `By.XPATH`) zebrane w jednym pliku `sklep.py`. |
| R4 | Złożenie zamówienia z pustym koszykiem (defekt biznesowy aplikacji) | 3 | 2 | 6 | Dedykowany przypadek testowy `TC-ZAM-07` weryfikujący blokadę zamówienia przy 0 produktach. |

## 4. Kryteria i metryki

- **Kryteria wejścia:** dostęp do internetu, działająca strona `https://www.saucedemo.com`, zainstalowane biblioteki z `requirements.txt` oraz przeglądarka Google Chrome.
- **Kryteria wyjścia:** wykonanie wszystkich 24 przypadków pokrywających wymagania `REQ-LOG-01`–`REQ-ZAM-01` (scenariusze pozytywne i negatywne), wygenerowanie raportu `raport.html` oraz opisanie wykrytych defektów.
- **Kryteria zawieszenia i wznowienia:** zawieszenie przy niedostępności serwisu lub błędzie HTTP 5xx; wznowienie po przywróceniu działania strony.
- **Retesty i regresja:** po ewentualnej naprawie defektu `DEF-ZAM-01` należy powtórzyć moduł `test_zamowienie.py`, a następnie pełny zestaw testów.
- **Mierzone metryki:** odsetek wykonanych i zaliczonych przypadków, pokrycie wymagań `REQ-LOG-01`–`REQ-ZAM-01` oraz liczba wykrytych defektów – wyniki wykonania i macierz pokrycia znajdują się w [przypadki_testowe.md](przypadki_testowe.md), a zgłoszenie błędu w [raport_defektu.md](raport_defektu.md).

## 5. Harmonogram prac

| Etap | Termin | Zakres prac |
|---|---|---|
| Iteracja I | 3 dni po ostatnich ćwiczeniach | Analiza aplikacji, plan testów i projekt przypadków testowych |
| Iteracja II | do 31.12.2026 | Implementacja testów automatycznych, konfiguracji i danych CSV |
| Iteracja III | do 15.01.2027 | Wykonanie testów, raport HTML, zrzuty ekranu, raport defektu i dokumentacja |
