import time
import sys
from motywy import Motyw

def narzedzia_pomiaru_czasu():
    while True:
        print(f"{Motyw.NAGLOWEK}===NARZĘDZIA POMIARU CZASU===")
        print(f"{Motyw.WYNIK}1.{Motyw.RESET} Minutnik")
        print(f"{Motyw.WYNIK}2.{Motyw.RESET} Stoper")
        print(f"{Motyw.WYNIK}Q{Motyw.RESET}. Powrót do strony głównej.")

        wybor = input("Twój wybór: ").upper().strip()

        if wybor == "1":
            minutnik()
        elif wybor == "2":
            stoper()
        elif wybor == "Q":
            print(f"{Motyw.INFO}Wychodzenie...\n")
            break
        else:
            print(f"{Motyw.BLAD}Nieznana opcja, spróbuj ponownie.")

def minutnik():
        print(f"{Motyw.NAGLOWEK}===MINUTNIK===")
        print(f"W celu wyjścia z programu naciśnij {Motyw.WYNIK}Q{Motyw.RESET}.")
        while True:
            print(f"Wpisz czas w sekundach (np. {Motyw.WYNIK}60{Motyw.RESET}) lub minutach i sekundach (np. {Motyw.WYNIK}1:30{Motyw.RESET})")

            czas = input(f"Podaj czas: ").strip()
            if czas.upper() == "Q":
                break

            try:
                if ":" in czas:
                    minuty, sekundy = czas.split(":")
                    czas_sekundy = int(minuty) * 60 + int(sekundy)
                else:
                    czas_sekundy = int(czas)

                print(f"{Motyw.INFO}Start odliczania!{Motyw.RESET} (Naciśnij Ctrl+C aby przerwać)")

                while czas_sekundy >= 0:
                    m, s = divmod(czas_sekundy, 60)
                    czas_format = "{:02d}:{:02d}".format(m, s)

                    sys.stdout.write(f"\r{Motyw.WYNIK}Pozostało: {czas_format}{Motyw.RESET}")
                    sys.stdout.flush()
                    time.sleep(1)
                    czas_sekundy -= 1

                print(f"\n{Motyw.INFO}Czas minął!{Motyw.RESET}")

            except ValueError:
                print(f"\n{Motyw.BLAD}Błąd: Podałeś czas w niepoprawnym formacie! Spróbuj ponownie.")
            except KeyboardInterrupt:
                print(f"{Motyw.BLAD}Przerwano odliczanie.")

            decyzja = input(f"Czy chcesz ustawić minutnik ponownie? {Motyw.WYNIK}(t/n){Motyw.RESET}: ").strip().lower()
            if decyzja != "t":
                break

def stoper_pomocniczy():
    decyzja = input(f"Naciśnij {Motyw.WYNIK}ENTER{Motyw.RESET}, aby rozpocząć pomiar (lub {Motyw.WYNIK}Q{Motyw.RESET}, aby wyjśc z programu).").strip().upper()
    if decyzja == 'Q':
        return -1.0

    start = time.time()
    print(f"{Motyw.INFO}Rozpoczęcie pomiaru.")
    input(f"(Naciśinj {Motyw.WYNIK}ENTER{Motyw.RESET}, aby zakończyć pomiar.)")

    koniec = time.time()
    wynik = koniec - start

    return wynik

def stoper():
    print(f"{Motyw.NAGLOWEK}===STOPER===")
    while True:
        wynik = stoper_pomocniczy()
        if wynik == -1.0:
            break
        print(f"Twój czas: {Motyw.WYNIK}{wynik:.2f}{Motyw.RESET}")
        decyzja_ponowna = input(f"\nZmierzyć czas ponownie? {Motyw.WYNIK}(t/n){Motyw.RESET}: ").strip().lower()
        if decyzja_ponowna != "t":
            break
if __name__ == "__main__":
    narzedzia_pomiaru_czasu()