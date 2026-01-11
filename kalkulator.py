import re
import math
from motywy import Motyw

walidacja_danych = lambda wyrazenie: bool(re.match(r"^[0-9\.\+\-\*\/\(\)\s\%A-Z]+$", wyrazenie))
procenty = lambda wyrazenie: wyrazenie.replace("%", "/100")
pierwiastkowanie = {"SQRT": math.sqrt}

def kalkulator():
    print(f"{Motyw.NAGLOWEK}===KALKULATOR PROSTY===")
    print(f"Dostępne funkcje: {Motyw.WYNIK}+, -, *, /, %, SQRT(x){Motyw.RESET}")
    print(f"{Motyw.WYNIK}MS{Motyw.RESET} - Zapisz wynik | {Motyw.WYNIK}MR{Motyw.RESET} - Uzyj pamieci | {Motyw.WYNIK}MC{Motyw.RESET} - Wyczyść pamięć")
    print(f"{Motyw.WYNIK}M+{Motyw.RESET} - Dodaj liczbę do pamięci | {Motyw.WYNIK}M-{Motyw.RESET} - Odejmij liczbę z pamięci")
    print(f"Aby wrócić do menu wpisz {Motyw.WYNIK}'Q'{Motyw.RESET}")

    ostatni_wynik = 0
    pamiec = 0.0

    while True:
        info_mem = f"[MEM: {pamiec:g}]" if pamiec != 0 else ""

        dzialanie = input(f"Podaj dzialanie {info_mem}: ").strip()

        komenda = dzialanie.upper()

        if komenda == "Q":
            print(f"{Motyw.INFO}Wychodzenie...\n")
            break

        if komenda == "MC":
            pamiec = 0.0
            print(f"{Motyw.INFO}Pamięć została wyczyszczona (MC).")
            continue

        if komenda == "MS":
            pamiec = ostatni_wynik
            print(f"{Motyw.INFO}Zapisano w pamięci: {pamiec:g} (MS).")
            continue

        if komenda == "M+":
            pamiec += ostatni_wynik
            print(f"{Motyw.INFO}Dodano {ostatni_wynik:g} do pamięci (M+).")
            continue

        if komenda == "M-":
            pamiec -= ostatni_wynik
            print(f"{Motyw.INFO}Odjęto {ostatni_wynik:g} od pamięci (M-).")
            continue

        obliczenia = dzialanie.strip().replace(",", ".").upper()

        if not walidacja_danych(obliczenia):
            print(f"{Motyw.BLAD}Wpisano niedozwolone znaki! Spróbuj ponownie.")
            continue

        try:
            obliczenia = obliczenia.replace("MR", str(pamiec))

            wyrazenie = procenty(obliczenia)
            wynik_koncowy = eval(wyrazenie, {"__builtins__": None}, pierwiastkowanie)

            print(f"Wynik: {Motyw.WYNIK}{wynik_koncowy:g}")
            ostatni_wynik = wynik_koncowy

        except ZeroDivisionError:
            print(f"{Motyw.BLAD}Niemozliwe jest dzielenie przez zero!")
        except Exception as e:
            print(f"{Motyw.BLAD}Wystąpił błąd: {e}")



if __name__ == "__main__":
    kalkulator()