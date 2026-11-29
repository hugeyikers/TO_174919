# Raport defektu – DEF-REJ-01

| Pole | Wartość |
|---|---|
| Identyfikator | DEF-REJ-01 |
| Tytuł | Rejestracja konta – formularz akceptuje login zawierający wielkie litery (`Kowalski`) |
| Data, autor | 2026-11-29, Adrian Skamarski 174919 |
| Środowisko | SklepTO 1.0 (XAMPP 8.2.12, PHP 8.2, MariaDB 10.4), Windows 11, Chrome 158.0.8127.37|
| Warunki wstępne | Baza przywrócona przez `http://localhost/sklepto/install.php?reset=1` |
| Kroki do odtworzenia | 1. Otwórz `http://localhost/sklepto/install.php?reset=1`. 2. Przejdź na `http://localhost/sklepto/rejestracja.php`. 3. Wpisz Login `Kowalski`, E-mail `nowy@example.com`, Wiek `30`, Hasło `Haslo123`, Powtórz hasło `Haslo123`, zaznacz regulamin i kliknij „Zarejestruj”. |
| Dane testowe | `login=Kowalski`, `email=nowy@example.com`, `wiek=30`, `haslo=Haslo123`, `haslo2=Haslo123`, `regulamin=tak` |
| Wynik oczekiwany | Zgodnie z REQ-REJ-02: „Login musi mieć od 3 do 20 znaków i składać się wyłącznie z małych liter łacińskich a–z, cyfr 0–9 i znaku podkreślenia `_`. W przeciwnym razie komunikat: »Login musi mieć od 3 do 20 znaków (małe litery, cyfry, _).«” Konto nie powinno zostać utworzone. |
| Wynik rzeczywisty | Konto zostało utworzone i wyświetlono komunikat „Konto zostało utworzone. Możesz się zalogować.” |
| Ważność / priorytet | poważna / wysoki |
| Test automatyczny | `test_rejestracja_ep.py::test_login_niepoprawny[wielkie-litery]` |
| Załączniki | zrzut ekranu (`def_rej_01.png`), `raport.html` |
| Status | Nowy |

---

# Raport defektu – DEF-REJ-02

| Pole | Wartość |
|---|---|
| Identyfikator | DEF-REJ-02 |
| Tytuł | Rejestracja konta – formularz akceptuje wiek `100` (powyżej górnej granicy `99`) |
| Data, autor | 2026-11-29, Adrian Skamarski 174919 |
| Środowisko | SklepTO 1.0 (XAMPP 8.2.12, PHP 8.2, MariaDB 10.4), Windows 11, Chrome 158.0.8127.37|
| Warunki wstępne | Baza przywrócona przez `http://localhost/sklepto/install.php?reset=1` |
| Kroki do odtworzenia | 1. Otwórz `http://localhost/sklepto/install.php?reset=1`. 2. Przejdź na `http://localhost/sklepto/rejestracja.php`. 3. Wpisz Login `wiek_100_test`, E-mail `nowy@example.com`, Wiek `100`, Hasło `Haslo123`, Powtórz hasło `Haslo123`, zaznacz regulamin i kliknij „Zarejestruj”. |
| Dane testowe | `login=nowy_user`, `email=nowy@example.com`, `wiek=100`, `haslo=Haslo123`, `haslo2=Haslo123`, `regulamin=tak` |
| Wynik oczekiwany | Zgodnie z REQ-REJ-05: „Wiek musi być liczbą całkowitą z zakresu 18–99 (włącznie). W przeciwnym razie komunikat: »Wiek musi być liczbą całkowitą z zakresu 18–99.«” Konto nie powinno zostać utworzone. |
| Wynik rzeczywisty | Konto zostało utworzone i wyświetlono komunikat „Konto zostało utworzone. Możesz się zalogować.” |
| Ważność / priorytet | średnia / średni |
| Test automatyczny | `test_rejestracja_awb.py::test_wiek_2p[100]` |
| Załączniki | zrzut ekranu (`def_rej_02.png`), `raport.html` |
| Status | Nowy |
