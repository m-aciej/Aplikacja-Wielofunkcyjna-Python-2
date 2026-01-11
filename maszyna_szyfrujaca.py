import os
from motywy import Motyw

def szyfruj(tekst, przesuniecie):
    wynik = ""
    for znak in tekst:
        if 'a' <= znak <= 'z':
            nowa_litera = chr((ord(znak) - ord('a') + przesuniecie) % 26 + ord('a'))
            wynik += nowa_litera
        elif 'A' <= znak <= 'Z':
            nowa_litera = chr((ord(znak) - ord('A') + przesuniecie) % 26 + ord('A'))
            wynik += nowa_litera
        else:
            wynik += znak
    return wynik

def deszyfruj(tekst, przesuniecie):
    return szyfruj(tekst, -przesuniecie)

def plik(tryb):
    print(f"{Motyw.INFO}{tryb.upper()} DO PLIKU")
    nazwa_pliku = input("Podaj nazwę do pliku: ").strip()

    if not os.path.exists(nazwa_pliku):
        print(f"{Motyw.BLAD}Plik nie istenieje!")
        return

    try:
        przesuniecie = int(input("Podaj liczbę przesunięcia: "))
    except ValueError:
        print(f"{Motyw.BLAD}Podaj liczbę!")
        return

    try:
        with open(nazwa_pliku, 'r', encoding='utf8') as plik_we:
            tresc = plik_we.read()

        if tryb == "SZYFROWANIE":
            wynik = szyfruj(tresc, przesuniecie)
            sufiks = "_szyfr"
        else:
            wynik = deszyfruj(tresc, przesuniecie)
            sufiks = "_odszyfrowany"

        nazwa, rozszerzenie = os.path.splitext(nazwa_pliku)
        nazwa_wyjsciowa = f"{nazwa}{sufiks}{rozszerzenie}"

        with open(nazwa_wyjsciowa, 'w', encoding='utf8') as plik_wy:
            plik_wy.write(wynik)

        print(f"Zapisano wynik w pliku: {Motyw.WYNIK}{nazwa_wyjsciowa}")
    except Exception as e:
        print(f"{Motyw.BLAD}Wystąpił błąd: {e}")

def maszyna_szyfrujaca():
    while True:
        print(f"{Motyw.NAGLOWEK}===MASZYNA SZYFRUJĄCA SZYFREM CEZARA===")
        print(f"{Motyw.WYNIK}1.{Motyw.RESET} Zaszyfruj tekst")
        print(f"{Motyw.WYNIK}2.{Motyw.RESET} Odszyfruj tekst")
        print(f"{Motyw.WYNIK}3.{Motyw.RESET} Zaszyfruj plik")
        print(f"{Motyw.WYNIK}4.{Motyw.RESET} Odszyfruj plik")
        print(f"{Motyw.WYNIK}Q.{Motyw.RESET} Wyjście")

        decyzja = input(f"Wybierz moduł: ").strip()

        if decyzja.upper() == 'Q':
            print(f"{Motyw.INFO}Wychodzenie...\n")
            break
        if decyzja in ['1', '2']:
            tekst = input("Wpisz tekst: ")
            try:
                przesuniecie = int(input("Przesunięcie: "))
                if decyzja == '1':
                    print(f"Wynik: {Motyw.WYNIK}{szyfruj(tekst, przesuniecie)}")
                else:
                    print(f"Wynik: {Motyw.WYNIK}{deszyfruj(tekst, przesuniecie)}")
            except ValueError:
                print(f"{Motyw.BLAD}Podaj liczbę!")
        elif decyzja == '3':
            plik("SZYFROWANIE")
        elif decyzja == '4':
            plik("DESZYFROWANIE")
        else:
            print(f"{Motyw.BLAD}Nieznana opcja.")

if __name__ == "__main__":
    maszyna_szyfrujaca()