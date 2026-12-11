# Przypadki testowe, wyniki wykonania i macierz pokrycia

## 1. Techniki projektowania testów

### 1.1 Podział na klasy równoważności (EP)

#### `REQ-LOG-01` – Logowanie
| Pole / element | Klasy poprawne (reprezentant) | Klasy niepoprawne (reprezentant) |
|---|---|---|
| Login (`user-name`) | `EP-LOG-P1`: aktywny użytkownik (`standard_user`) | `EP-LOG-N1`: użytkownik zablokowany (`locked_out_user`)<br>`EP-LOG-N2`: nieistniejący login (`nieznany_user`)<br>`EP-LOG-N3`: pusty login (`""`) |
| Hasło (`password`) | `EP-LOG-P2`: poprawne hasło (`secret_sauce`) | `EP-LOG-N4`: błędne hasło (`zle_haslo`)<br>`EP-LOG-N5`: puste hasło (`""`) |

#### `REQ-SRT-01` – Sortowanie katalogu
| Pole / element | Klasy poprawne (reprezentant) | Klasy niepoprawne |
|---|---|---|
| Lista rozwijana (`product-sort-container`) | `EP-SRT-P1`: `az` (`Name (A to Z)`)<br>`EP-SRT-P2`: `za` (`Name (Z to A)`)<br>`EP-SRT-P3`: `lohi` (`Price (low to high)`)<br>`EP-SRT-P4`: `hilo` (`Price (high to low)`) | Brak możliwości wpisania wartości spoza listy `select` |

#### `REQ-ZAM-01` – Formularz danych zamówienia
| Pole | Klasy poprawne (reprezentant) | Klasy niepoprawne (reprezentant) |
|---|---|---|
| Imię (`first-name`) | `EP-ZAM-P1`: niepusty ciąg (`Jan`) | `EP-ZAM-N1`: puste pole (`""`) |
| Nazwisko (`last-name`) | `EP-ZAM-P2`: niepusty ciąg (`Kowalski`) | `EP-ZAM-N2`: puste pole (`""`) |
| Kod pocztowy (`postal-code`) | `EP-ZAM-P3`: niepusty ciąg (`10-001`) | `EP-ZAM-N3`: puste pole (`""`) |
| Wszystkie pola | — | `EP-ZAM-N4`: wszystkie pola puste (`""`, `""`, `""`) |

### 1.2 Analiza wartości brzegowych (AWB) – liczba produktów w koszyku

Dozwolona liczba pozycji w katalogu wynosi od `0` do `6`; poprawne zamówienie powinno wymagać co najmniej `1` produktu w koszyku (zakres `1..6`).

| Wartość brzegowa | Opis przypadku | Oczekiwane zachowanie | Powiązany test |
|---|---|---|---|
| `0` (poniżej minimum zakupu) | Pusty koszyk po zalogowaniu / próba przejścia do kasy | Licznik nie istnieje (`0`), przejście do checkoutu zablokowane | `TC-KOS-01`, `TC-ZAM-07` |
| `1` (minimum do zakupu) | Dodanie dokładnie jednego produktu | Licznik = `1`, zamówienie przechodzi poprawnie | `TC-KOS-02`, `TC-ZAM-01` |
| `2` (powyżej minimum) | Dwa produkty o różnych cenach w podsumowaniu | Licznik = `2`, poprawna suma netto, podatek 8% i suma całkowita | `TC-ZAM-02` |
| `6` (maksimum katalogu) | Dodanie wszystkich produktów z katalogu | Licznik = `6`, w koszyku znajduje się 6 produktów | `TC-KOS-03` |

---

## 2. Specyfikacja przypadków testowych (24 przypadki)

| Identyfikator | Cel | Warunki wstępne | Kroki | Dane testowe | Oczekiwany rezultat |
|---|---|---|---|---|---|
| `TC-LOG-01` | Weryfikacja poprawnego logowania standardowego użytkownika | Strona logowania otwarta (`saucedemo.com`) | 1. Wpisz login.<br>2. Wpisz hasło.<br>3. Kliknij `Login`. | login: `standard_user`<br>hasło: `secret_sauce` | Przekierowanie na `/inventory.html`, widoczna lista 6 produktów. |
| `TC-LOG-02` | Weryfikacja komunikatu błędu dla konta zablokowanego | Strona logowania otwarta | 1. Wpisz login zablokowanego konta.<br>2. Wpisz hasło.<br>3. Kliknij `Login`. | login: `locked_out_user`<br>hasło: `secret_sauce` | Pozostanie na stronie logowania, komunikat: `Epic sadface: Sorry, this user has been locked out.` |
| `TC-LOG-03` | Weryfikacja reakcji na błędne hasło | Strona logowania otwarta | 1. Wpisz poprawny login.<br>2. Wpisz błędne hasło.<br>3. Kliknij `Login`. | login: `standard_user`<br>hasło: `zle_haslo` | Komunikat: `Epic sadface: Username and password do not match any user in this service` |
| `TC-LOG-04` | Weryfikacja reakcji na nieistniejący login | Strona logowania otwarta | 1. Wpisz nieistniejący login.<br>2. Wpisz hasło.<br>3. Kliknij `Login`. | login: `nieznany_user`<br>hasło: `secret_sauce` | Komunikat: `Epic sadface: Username and password do not match any user in this service` |
| `TC-LOG-05` | Weryfikacja walidacji pustego pola login | Strona logowania otwarta | 1. Pozostaw login pusty.<br>2. Wpisz hasło.<br>3. Kliknij `Login`. | login: `""`<br>hasło: `secret_sauce` | Komunikat: `Epic sadface: Username is required` |
| `TC-LOG-06` | Weryfikacja walidacji pustego pola hasło | Strona logowania otwarta | 1. Wpisz login.<br>2. Pozostaw hasło puste.<br>3. Kliknij `Login`. | login: `standard_user`<br>hasło: `""` | Komunikat: `Epic sadface: Password is required` |
| `TC-LOG-07` | Weryfikacja wylogowania z aplikacji przez menu boczne | Użytkownik zalogowany w katalogu | 1. Kliknij ikonę menu bocznego.<br>2. Kliknij `Logout`. | Użytkownik: `standard_user` | Powrót na stronę logowania, widoczny przycisk `Login`. |
| `TC-SRT-01` | Weryfikacja sortowania nazw produktów rosnąco (A–Z) | Użytkownik zalogowany w katalogu | 1. Wybierz opcję `az` z listy rozwijanej sortowania.<br>2. Odczytaj nazwy produktów. | opcja: `Name (A to Z)` (`az`) | Wybrana etykieta `Name (A to Z)`, nazwy posortowane alfabetycznie rosnąco. |
| `TC-SRT-02` | Weryfikacja sortowania nazw produktów malejąco (Z–A) | Użytkownik zalogowany w katalogu | 1. Wybierz opcję `za` z listy rozwijanej sortowania.<br>2. Odczytaj nazwy produktów. | opcja: `Name (Z to A)` (`za`) | Wybrana etykieta `Name (Z to A)`, nazwy posortowane alfabetycznie malejąco. |
| `TC-SRT-03` | Weryfikacja sortowania cen produktów rosnąco | Użytkownik zalogowany w katalogu | 1. Wybierz opcję `lohi` z listy rozwijanej sortowania.<br>2. Odczytaj ceny produktów. | opcja: `Price (low to high)` (`lohi`) | Wybrana etykieta `Price (low to high)`, ceny posortowane niemalejąco. |
| `TC-SRT-04` | Weryfikacja sortowania cen produktów malejąco | Użytkownik zalogowany w katalogu | 1. Wybierz opcję `hilo` z listy rozwijanej sortowania.<br>2. Odczytaj ceny produktów. | opcja: `Price (high to low)` (`hilo`) | Wybrana etykieta `Price (high to low)`, ceny posortowane nierosnąco. |
| `TC-SRT-05` | Weryfikacja przejścia do szczegółów produktu | Użytkownik zalogowany w katalogu | 1. Kliknij nazwę wybranego produktu w katalogu. | produkt: `Sauce Labs Backpack` | Otwarty widok szczegółów z nazwą `Sauce Labs Backpack` i ceną `$29.99`. |
| `TC-KOS-01` | Weryfikacja początkowego pustego stanu koszyka | Użytkownik świeżo zalogowany | 1. Sprawdź licznik na ikonie koszyka.<br>2. Otwórz koszyk. | brak produktów (`0`) | Licznik koszyka wynosi `0`, lista pozycji w koszyku jest pusta. |
| `TC-KOS-02` | Weryfikacja dodania pojedynczego produktu do koszyka | Użytkownik zalogowany, koszyk pusty | 1. Kliknij `Add to cart` przy produkcie.<br>2. Sprawdź licznik.<br>3. Otwórz koszyk. | produkt: `Sauce Labs Backpack` | Licznik koszyka = `1`, w koszyku widoczny produkt `Sauce Labs Backpack`. |
| `TC-KOS-03` | Weryfikacja dodania wszystkich produktów z katalogu | Użytkownik zalogowany, koszyk pusty | 1. Dodaj kolejno wszystkie 6 produktów.<br>2. Sprawdź licznik.<br>3. Otwórz koszyk. | wszystkie 6 produktów katalogu | Licznik koszyka = `6`, w koszyku widocznych 6 pozycji. |
| `TC-KOS-04` | Weryfikacja usuwania produktów z katalogu oraz z koszyka | Użytkownik zalogowany, koszyk pusty | 1. Dodaj 2 produkty.<br>2. Usuń pierwszy z poziomu katalogu.<br>3. Otwórz koszyk i usuń drugi przyciskiem `Remove`. | `Sauce Labs Backpack`, `Sauce Labs Bike Light` | Po 1. usunięciu licznik = `1`, po 2. usunięciu licznik = `0`, lista w koszyku pusta. |
| `TC-KOS-05` | Weryfikacja zachowania zawartości koszyka po powrocie do zakupów | Użytkownik zalogowany, koszyk pusty | 1. Dodaj 1 produkt.<br>2. Otwórz koszyk.<br>3. Kliknij `Continue Shopping`. | produkt: `Sauce Labs Bike Light` | Powrót na `/inventory.html`, licznik koszyka nadal wynosi `1`. |
| `TC-ZAM-01` | Weryfikacja pełnego procesu zakupowego (E2E) | Użytkownik zalogowany, koszyk pusty | 1. Dodaj produkt i otwórz koszyk.<br>2. Kliknij `Checkout`.<br>3. Wypełnij dane i kliknij `Continue`.<br>4. Sprawdź kwotę netto i kliknij `Finish`. | `Sauce Labs Backpack`<br>imię: `Jan`, nazwisko: `Kowalski`, kod: `10-001` | Kwota netto `29.99`, komunikat `Thank you for your order!`, koszyk wyzerowany (`0`). |
| `TC-ZAM-02` | Weryfikacja wyliczania sumy netto, podatku i sumy całkowitej | Użytkownik zalogowany, koszyk pusty | 1. Dodaj 2 produkty.<br>2. Przejdź do podsumowania zamówienia. | `Sauce Labs Backpack` (`$29.99`), `Sauce Labs Bike Light` (`$9.99`)<br>`Anna`, `Nowak`, `00-001` | Suma netto = `39.98`, podatek = `3.20` (8%), suma całkowita = `43.18`. |
| `TC-ZAM-03` | Weryfikacja walidacji braku imienia w formularzu zamówienia | Produkt dodany, krok `Checkout: Your Information` | 1. Pozostaw puste imię.<br>2. Wpisz nazwisko i kod.<br>3. Kliknij `Continue`. | imię: `""`, nazwisko: `Kowalski`, kod: `10-001` | Błąd: `Error: First Name is required` |
| `TC-ZAM-04` | Weryfikacja walidacji braku nazwiska w formularzu zamówienia | Produkt dodany, krok `Checkout: Your Information` | 1. Wpisz imię.<br>2. Pozostaw puste nazwisko.<br>3. Wpisz kod i kliknij `Continue`. | imię: `Jan`, nazwisko: `""`, kod: `10-001` | Błąd: `Error: Last Name is required` |
| `TC-ZAM-05` | Weryfikacja walidacji braku kodu pocztowego w formularzu zamówienia | Produkt dodany, krok `Checkout: Your Information` | 1. Wpisz imię i nazwisko.<br>2. Pozostaw pusty kod i kliknij `Continue`. | imię: `Jan`, nazwisko: `Kowalski`, kod: `""` | Błąd: `Error: Postal Code is required` |
| `TC-ZAM-06` | Weryfikacja walidacji całkowicie pustego formularza zamówienia | Produkt dodany, krok `Checkout: Your Information` | 1. Pozostaw wszystkie pola puste.<br>2. Kliknij `Continue`. | imię: `""`, nazwisko: `""`, kod: `""` | Błąd: `Error: First Name is required` |
| `TC-ZAM-07` | Weryfikacja blokady złożenia zamówienia przy pustym koszyku | Użytkownik zalogowany, koszyk pusty (`0` produktów) | 1. Otwórz pusty koszyk.<br>2. Kliknij `Checkout`.<br>3. Wypełnij dane adresowe i kliknij `Continue`. | brak produktów (`0`)<br>imię: `Jan`, nazwisko: `Kowalski`, kod: `10-001` | Aplikacja nie powinna dopuszczać do podsumowania zamówienia z pustym koszykiem i kwotą `$0.00`. |

---

## 3. Zestawienie wyników wykonania testów

Uruchomienie: `pytest -v --html=raport.html --self-contained-html`

| ID przypadku | Plik i funkcja testowa | Typ scenariusza | Wynik | Uwagi |
|---|---|---|---|---|
| `TC-LOG-01` | `test_logowanie.py::test_poprawne_logowanie` | Pozytywny | PASS | — |
| `TC-LOG-02` | `test_logowanie.py::test_logowanie_niepoprawne[TC-LOG-02-zablokowany]` | Negatywny (EP) | PASS | — |
| `TC-LOG-03` | `test_logowanie.py::test_logowanie_niepoprawne[TC-LOG-03-bledne-haslo]` | Negatywny (EP) | PASS | — |
| `TC-LOG-04` | `test_logowanie.py::test_logowanie_niepoprawne[TC-LOG-04-nieistniejacy-login]` | Negatywny (EP) | PASS | — |
| `TC-LOG-05` | `test_logowanie.py::test_logowanie_niepoprawne[TC-LOG-05-pusty-login]` | Negatywny (EP) | PASS | — |
| `TC-LOG-06` | `test_logowanie.py::test_logowanie_niepoprawne[TC-LOG-06-puste-haslo]` | Negatywny (EP) | PASS | — |
| `TC-LOG-07` | `test_logowanie.py::test_wylogowanie` | Pozytywny | PASS | — |
| `TC-SRT-01` | `test_produkty_sortowanie.py::test_sortowanie_produktow[TC-SRT-01-nazwa-az]` | Pozytywny (EP) | PASS | — |
| `TC-SRT-02` | `test_produkty_sortowanie.py::test_sortowanie_produktow[TC-SRT-02-nazwa-za]` | Pozytywny (EP) | PASS | — |
| `TC-SRT-03` | `test_produkty_sortowanie.py::test_sortowanie_produktow[TC-SRT-03-cena-rosnaco]` | Pozytywny (EP) | PASS | — |
| `TC-SRT-04` | `test_produkty_sortowanie.py::test_sortowanie_produktow[TC-SRT-04-cena-malejaco]` | Pozytywny (EP) | PASS | — |
| `TC-SRT-05` | `test_produkty_sortowanie.py::test_szczegoly_produktu` | Pozytywny | PASS | — |
| `TC-KOS-01` | `test_koszyk.py::test_pusty_koszyk_po_zalogowaniu` | Pozytywny (AWB: 0) | PASS | — |
| `TC-KOS-02` | `test_koszyk.py::test_dodanie_jednego_produktu` | Pozytywny (AWB: 1) | PASS | — |
| `TC-KOS-03` | `test_koszyk.py::test_dodanie_wszystkich_produktow` | Pozytywny (AWB: 6) | PASS | — |
| `TC-KOS-04` | `test_koszyk.py::test_usuwanie_produktow` | Pozytywny | PASS | — |
| `TC-KOS-05` | `test_koszyk.py::test_powrot_do_zakupow_zachowuje_koszyk` | Pozytywny | PASS | — |
| `TC-ZAM-01` | `test_zamowienie.py::test_pelny_proces_zakupu` | Pozytywny (E2E) | PASS | — |
| `TC-ZAM-02` | `test_zamowienie.py::test_podsumowanie_cen_wielu_produktow` | Pozytywny (AWB: 2) | PASS | — |
| `TC-ZAM-03` | `test_zamowienie.py::test_walidacja_formularza_zamowienia[TC-ZAM-03-brak-imienia]` | Negatywny (EP) | PASS | — |
| `TC-ZAM-04` | `test_zamowienie.py::test_walidacja_formularza_zamowienia[TC-ZAM-04-brak-nazwiska]` | Negatywny (EP) | PASS | — |
| `TC-ZAM-05` | `test_zamowienie.py::test_walidacja_formularza_zamowienia[TC-ZAM-05-brak-kodu]` | Negatywny (EP) | PASS | — |
| `TC-ZAM-06` | `test_zamowienie.py::test_walidacja_formularza_zamowienia[TC-ZAM-06-wszystkie-puste]` | Negatywny (EP) | PASS | — |
| `TC-ZAM-07` | `test_zamowienie.py::test_zamowienie_pusty_koszyk` | Negatywny (AWB: 0) | **FAIL** | Wykryto defekt `DEF-ZAM-01`, zapisano zrzut `screenshots/test_zamowienie_pusty_koszyk.png` |

**Podsumowanie:** 24 wykonane, 23 zaliczone (`95.8%`), 1 niezaliczony (`4.2%` – wykryty defekt funkcjonalny).

---

## 4. Macierz pokrycia funkcjonalności testami

| ID | Funkcjonalność | Liczba testów | Scenariusze pozytywne | Scenariusze negatywne | Zastosowane techniki | Pokrycie |
|---|---|---|---|---|---|---|
| `REQ-LOG-01` | Logowanie i wylogowanie | 7 | `TC-LOG-01`, `TC-LOG-07` | `TC-LOG-02`..`TC-LOG-06` | EP, DDT (CSV) | 100% |
| `REQ-SRT-01` | Katalog produktów i sortowanie | 5 | `TC-SRT-01`..`TC-SRT-05` | — | EP, DDT (CSV) | 100% |
| `REQ-KOS-01` | Zarządzanie koszykiem | 5 | `TC-KOS-01`..`TC-KOS-05` | — | AWB (`0`, `1`, `6`) | 100% |
| `REQ-ZAM-01` | Proces zamówienia i podsumowanie | 7 | `TC-ZAM-01`, `TC-ZAM-02` | `TC-ZAM-03`..`TC-ZAM-07` | EP, AWB (`0`, `2`), DDT (CSV) | 100% |
| **Razem** | **4 funkcjonalności** | **24** | **14** | **10** | **EP, AWB, DDT** | **100%** |
