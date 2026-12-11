# Raport o defekcie

| Pole | Wartość |
|---|---|
| **ID** | `DEF-ZAM-01` |
| **Tytuł** | Koszyk / Zamówienie: aplikacja umożliwia przejście do kasy i złożenie zamówienia z pustym koszykiem |
| **Data zgłoszenia** | `2026-12-08` |
| **Zgłaszający** | Adrian Skamarski |
| **Obiekt testów / wersja** | Sauce Demo (`https://www.saucedemo.com`) |
| **Środowisko** | Windows 11, Google Chrome `158.0.8127.108`, Python `3.14.8`, Selenium `4.49.0`, pytest `9.1.1` |
| **Powiązania** | `TC-ZAM-07`, funkcja `test_zamowienie.py::test_zamowienie_pusty_koszyk`, wymaganie `REQ-ZAM-01` |
| **Warunki wstępne** | Użytkownik `standard_user` zalogowany do aplikacji; koszyk jest pusty (`0` produktów). |
| **Kroki do odtworzenia** | 1. Zaloguj się jako `standard_user`.<br>2. Nie dodając żadnego produktu, kliknij ikonę koszyka.<br>3. Na stronie `/cart.html` kliknij przycisk `Checkout`.<br>4. Wypełnij formularz danymi adresowymi (`Jan`, `Kowalski`, `10-001`) i kliknij `Continue`. |
| **Dane testowe** | login: `standard_user`, hasło: `secret_sauce`, liczba produktów w koszyku: `0`, dane: `Jan`, `Kowalski`, `10-001` |
| **Oczekiwany rezultat** | Przy pustym koszyku przejście do kasy powinno być zablokowane, a aplikacja nie powinna umożliwiać przejścia do podsumowania zamówienia o wartości `$0.00`. |
| **Rzeczywisty rezultat** | Aplikacja bez żadnego ostrzeżenia przechodzi do ekranu `/checkout-step-two.html` (`Checkout: Overview`) z pustą listą produktów, kwotami `Item total: $0`, `Tax: $0.00`, `Total: $0.00` oraz aktywnym przyciskiem `Finish`. |
| **Powtarzalność** | Zawsze (100% uruchomień) |
| **Ważność (severity)** | Średnia |
| **Priorytet** | Średni |
| **Status** | Nowy |
| **Załączniki** | [test_zamowienie_pusty_koszyk.png](screenshots/test_zamowienie_pusty_koszyk.png), [raport.html](raport.html) |
| **Uwagi** | Podczas testów przeglądarka Chrome potrafiła wyświetlać okienko z ostrzeżeniem o wycieku hasła dla konta standard_user. Żeby nie przeszkadzało to w testach, w conftest.py dodano tryb --incognito oraz wyłączono powiadomienia menedżera haseł. |
