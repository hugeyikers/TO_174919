import os

SAUCEDEMO_URL = os.getenv(
    "SAUCEDEMO_URL",
    "https://www.saucedemo.com",
).rstrip("/")
TIMEOUT = 10
UZYTKOWNIK_STANDARD = "standard_user"
UZYTKOWNIK_ZABLOKOWANY = "locked_out_user"
HASLO_POPRAWNE = "secret_sauce"
