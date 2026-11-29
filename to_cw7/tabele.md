<!--
B4.

1. Porównaj POPRAWNE i KOMUNIKATY ze specyfikacją:
Wartości w POPRAWNE należą do klas poprawnych ze specyfikacji (REQ-REJ-02..08), a teksty w KOMUNIKATY i SUKCES są dosłownie zgodne ze specyfikacją (REQ-REJ-02, 04–08, 10; jedynie komunikat o zajętym loginie z REQ-REJ-03 przekazuje się osobno przez parametr komunikat).

2. Dlaczego zarejestruj zmienia typ pola #wiek?
Przeglądarka blokuje wpisywanie liter w polu input type="number", a zmiana typu na "text" pozwala przetestować walidację po stronie serwera (REQ-UI-08).

3. Co robi dane.setdefault("login", unikalny_login())?
Wstawia wygenerowany unikalny login tylko wtedy, gdy test nie przekazał własnego loginu w argumentach **zmiany.

4. Dlaczego oczekuj_bledu wymaga jednego błędu?
Ponieważ w każdym teście negatywnym celowo podajemy tylko jedną niepoprawną wartość (reszta pochodzi z POPRAWNE), co wyklucza maskowanie błędów przez nieoczekiwane błędy innych pól.
-->
# Rejestracja SklepTO – klasy równoważności i wartości brzegowe (do uzupełnienia)

Specyfikacja: login 3–20 znaków `[a-z0-9_]`, unikalny; e-mail poprawny; wiek – liczba całkowita 18–99;
hasło 8–20 znaków, co najmniej jedna litera i jedna cyfra; hasła identyczne; regulamin zaznaczony.

## 1. Klasy równoważności (EP)

Każdej klasie nadaj identyfikator (P1, P2, … dla poprawnych; N1, N2, … dla niepoprawnych)
i wybierz reprezentanta.

| Pole | Klasy poprawne (reprezentant) | Klasy niepoprawne (reprezentant) |
|---|---|---|
| login | P1: 3–20 znaków `[a-z0-9_]`, unikalny (`nowy_user`) | N1: za krótki (`ab`); N2: za długi (`"a" * 21`); N3: wielkie litery (`Kowalski`); N4: myślnik (`nowy-user`); N5: spacja (`nowy user`); N6: polskie litery (`żółw_123`); N7: pusty (`""`); N8: zajęty (`jan`) |
| e-mail | P2: poprawny adres (`nowy@example.com`) | N9: bez `@` (`jan.example.com`); N10: bez domeny (`jan@`); N11: bez nazwy (`@example.com`); N12: dwie `@` (`jan@@example.com`); N13: pusty (`""`) |
| wiek | P3: liczba całkowita 18–99 (`30`) | N14: poniżej 18 (`10`); N15: powyżej 99 (`120`); N16: ułamek (`18.5`); N17: nie liczba (`abc`); N18: pusty (`""`) |
| hasło | P4: 8–20 znaków, litera i cyfra (`Haslo123`) | N19: za krótkie (`Hasl1`); N20: za długie (`"Haslo" + "1" * 20`); N21: bez cyfry (`HasloHaslo`); N22: bez litery (`12345678`); N23: puste (`""`) |
| haslo2 | P5: identyczne z hasłem (`Haslo123`) | N24: różne od hasła (`Haslo124`) |
| regulamin | P6: zaznaczony (`True`) | N25: niezaznaczony (`False`) |

Liczba przypadków testowych: 26 (1 poprawny dla P1–P6 + 25 niepoprawnych dla N1–N25)  Pokrycie EP: 31 / 31 = 100 %

## 2. AWB – wiek (klasa poprawna 18–99)

| Wariant | Wartości | Oczekiwany wynik |
|---|---|---|
| 2-punktowa | 17, 18, 99, 100 | 17: błąd, 18: OK, 99: OK, 100: błąd |
| 3-punktowa | 17, 18, 19, 98, 99, 100 | 17: błąd, 18: OK, 19: OK, 98: OK, 99: OK, 100: błąd |

## 3. AWB – długość loginu (3–20)

| Wariant | Długości | Oczekiwany wynik |
|---|---|---|
| 2-punktowa | 2, 3, 20, 21 | 2: błąd, 3: OK, 20: OK, 21: błąd |
| 3-punktowa | 2, 3, 4, 19, 20, 21 | 2: błąd, 3: OK, 4: OK, 19: OK, 20: OK, 21: błąd |

## 4. AWB – długość hasła (8–20)

| Wariant | Długości | Oczekiwany wynik |
|---|---|---|
| 2-punktowa | 7, 8, 20, 21 | 7: błąd, 8: OK, 20: OK, 21: błąd |
| 3-punktowa | 7, 8, 9, 19, 20, 21 | 7: błąd, 8: OK, 9: OK, 19: OK, 20: OK, 21: błąd |

## 5. Wyniki testów

| Test (id) | Wynik na Twoim SklepTO (PASS/FAIL) | Uwagi |
|---|---|---|
| `test_rejestracja_ep.py::test_poprawna_rejestracja` | PASS | |
| `test_rejestracja_ep.py::test_login_niepoprawny[za-krotki]` | PASS | |
| `test_rejestracja_ep.py::test_login_niepoprawny[za-dlugi]` | PASS | |
| `test_rejestracja_ep.py::test_login_niepoprawny[wielkie-litery]` | FAIL | Defekt: aplikacja akceptuje wielkie litery w loginie (`Kowalski`) – niezgodne z REQ-REJ-02 |
| `test_rejestracja_ep.py::test_login_niepoprawny[myslnik]` | PASS | |
| `test_rejestracja_ep.py::test_login_niepoprawny[spacja]` | PASS | |
| `test_rejestracja_ep.py::test_login_niepoprawny[polskie-litery]` | PASS | |
| `test_rejestracja_ep.py::test_login_niepoprawny[pusty]` | PASS | |
| `test_rejestracja_ep.py::test_login_zajety` | PASS | |
| `test_rejestracja_ep.py::test_unikalnosc_loginu` | PASS | |
| `test_rejestracja_ep.py::test_email_niepoprawny[*]` (5 testów) | PASS | |
| `test_rejestracja_ep.py::test_wiek_niepoprawny[*]` (5 testów) | PASS | |
| `test_rejestracja_ep.py::test_haslo_niepoprawne[*]` (5 testów) | PASS | |
| `test_rejestracja_ep.py::test_hasla_rozne` | PASS | |
| `test_rejestracja_ep.py::test_brak_regulaminu` | PASS | |
| `test_rejestracja_ep.py::test_przegladarka_filtruje_litery_w_polu_wiek` | PASS | |
| `test_rejestracja_awb.py::test_wiek_2p[17, 18, 99]` | PASS | |
| `test_rejestracja_awb.py::test_wiek_2p[100]` | FAIL | Defekt: aplikacja akceptuje wiek `100` zamiast odrzucać powyżej `99` (REQ-REJ-05) |
| `test_rejestracja_awb.py::test_wiek_3p[17, 18, 19, 98, 99]` | PASS | |
| `test_rejestracja_awb.py::test_wiek_3p[100]` | FAIL | Ten sam defekt co w 2p (wiek `100` akceptowany) |
| `test_rejestracja_awb.py::test_login_dlugosc_2p[*]` (4 testy) | PASS | |
| `test_rejestracja_awb.py::test_login_dlugosc_3p[*]` (6 testów) | PASS | |
| `test_rejestracja_awb.py::test_haslo_dlugosc_2p[*]` (4 testy) | PASS | |
| `test_rejestracja_awb.py::test_haslo_dlugosc_3p[*]` (6 testów) | PASS | |

<!--
B9.

1. Które awarie wykryły testy EP, a które tylko AWB?
Testy EP wykryły akceptowanie wielkich liter w loginie (test_login_niepoprawny[wielkie-litery]). Testy AWB wykryły akceptowanie wieku 100 (test_wiek_2p[100], test_wiek_3p[100]) – testy EP sprawdzały dla wieku powyżej zakresu wartość 120, która była poprawnie odrzucana, więc błąd graniczny (<= 100 zamiast <= 99) wykryła dopiero AWB.

2. Czy AWB 3p wykryła coś, czego nie wykryła 2p? Dlaczego?
Nie – oba warianty wykryły dokładnie ten sam defekt (wiek 100), ponieważ błąd polegał na przesunięciu górnej granicy o 1 (<= 100 zamiast <= 99), co wystarcza wykryć w wariancie 2-punktowym. Wariant 3p dodaje jedynie punkty wewnętrzne (np. 19, 98), które wykryłyby np. pominięcie pojedynczej wartości lub błędny operator == zamiast <=.

3. Ile testów ma zestaw 2p, a ile 3p?
Zestaw 2p ma 12 testów (po 4 dla wieku, długości loginu i długości hasła), a zestaw 3p ma 18 testów (po 6 dla każdego z tych pól).

4. Czy testy z CSV potwierdziły wyniki testów z list?
Tak – testy z plików CSV wykryły dokładnie te same dwie awarie (test_wiek_z_csv[AWB-100] oraz test_login_z_csv[EP-wielkie-litery]), a pozostałe przypadki przeszły.

5. Który test jest najmniejszym dowodem każdej awarii?
Dla wielkich liter w loginie: test_rejestracja_ep.py::test_login_niepoprawny[wielkie-litery] (login "Kowalski"). Dla wieku powyżej 99: test_rejestracja_awb.py::test_wiek_2p[100] (wiek "100").
-->