# Raport o defekcie – DEF-1

| Pole | Wartość |
|---|---|
| **ID** | `DEF-1` |
| **Tytuł** | Kalkulator zamówienia: rabat wynosi 20% zamiast 15% przy karcie stałego klienta i kodzie STUDENT10 |
| **Data zgłoszenia** | `2026-12-05` |
| **Zgłaszający** | Adrian Skamarski |
| **Obiekt testów / wersja** | SklepTO 1.0, http://localhost/sklepto/kalkulator.php |
| **Środowisko** | Windows 11, Google Chrome 158.0.8127.108, rozdzielczość 1280x900, XAMPP localhost, Python 3.14.0, pytest 9.1.1, selenium 4.49.0 |
| **Powiązania** | Wymaganie R-1, reguły R1, R3 oraz M1, testy: `test_regula[R1]`, `test_regula[R3]`, `test_regula_zminimalizowana[M1]`, `test_regula_get[R1]`, `test_regula_get[R3]` |
| **Warunki wstępne** | Aplikacja SklepTO działa lokalnie w XAMPP, otwarta jest strona kalkulatora zamówienia. |
| **Kroki do odtworzenia** | 1. Otwórz stronę http://localhost/sklepto/kalkulator.php.<br>2. W polu Wartość koszyka wpisz `250.00` dla reguły R1. Ten sam błąd występuje także dla `100.00` z reguły R3 i `300.00` z reguły M1.<br>3. Zaznacz pole Mam kartę stałego klienta.<br>4. W polu Kod rabatowy wpisz `STUDENT10`.<br>5. Zostaw wybraną dostawę Kurier.<br>6. Kliknij przycisk Oblicz. |
| **Oczekiwany rezultat** | Zgodnie z wymaganiem R-1 karta stałego klienta razem z poprawnym kodem `STUDENT10` daje rabat `15%`, a rabaty się nie sumują. Według wymagania R-2 przy karcie dostawa wynosi `0.00 zł`.<br>Dla reguły R1 i kwoty `250.00`: rabat `15%`, koszt dostawy `0.00 zł`, do zapłaty `212.50 zł`.<br>Dla reguły R3 i kwoty `100.00`: rabat `15%`, koszt dostawy `0.00 zł`, do zapłaty `85.00 zł`.<br>Dla reguły M1 i kwoty `300.00`: rabat `15%`, koszt dostawy `0.00 zł`, do zapłaty `255.00 zł`. |
| **Rzeczywisty rezultat** | Aplikacja nalicza rabat `20%`.<br>Dla reguły R1: rabat `20%`, koszt dostawy `0.00 zł`, do zapłaty `200.00 zł`.<br>Dla reguły R3: rabat `20%`, koszt dostawy `0.00 zł`, do zapłaty `80.00 zł`.<br>Dla reguły M1: rabat `20%`, koszt dostawy `0.00 zł`, do zapłaty `240.00 zł`.<br>Wynik widać na zrzucie ekranu DEF-1.png. |
| **Powtarzalność** | Zawsze, błąd wystąpił w obu pełnych uruchomieniach testów i przy sprawdzeniu w przeglądarce. |
| **Ważność** | Wysoka – sklep traci 5% wartości na każdym zamówieniu z kartą stałego klienta i kodem STUDENT10. Przy koszyku za 250.00 zł strata wynosi 12.50 zł, a przy maksymalnej kwocie 10000.00 zł aż 500.00 zł. |
| **Priorytet** | Wysoki – błąd wpływa bezpośrednio na cenę zamówienia i powoduje straty finansowe. |
| **Status** | `Nowy` |
| **Załączniki** | DEF-1.png, raport.html |
| **Uwagi** | Hipoteza: aplikacja prawdopodobnie sumuje dwa rabaty po 10% za kartę i za kod zamiast ustawić 15% zgodnie z wymaganiem R-1.W szystkie 5 nieudanych testów dotyczy tego samego błędu. |


