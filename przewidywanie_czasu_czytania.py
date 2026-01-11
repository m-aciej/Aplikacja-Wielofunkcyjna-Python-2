import os
from motywy import Motyw
from narzedzia_pomiaru_czasu import stoper_pomocniczy as stoper

TEKST = """
    Historia pisma to fascynująca podróż przez wieki, która zaczęła się od prostych 
    rysunków naskalnych. Z czasem ludzkość opracowała skomplikowane systemy znaków, 
    takie jak hieroglify czy alfabet łaciński. Dzięki umiejętności utrwalania myśli, 
    wiedza mogła być przekazywana z pokolenia na pokolenie, co stało się fundamentem 
    rozwoju naszej cywilizacji.
"""
def przewydwanie_czasu_czytania():
    print("\n")
    print(f"{Motyw.NAGLOWEK}===PRZEWIDYWANIE CZASU CZYTANIA PLIKU===")
    print(f"W celu wyjścia z programu naciśnij {Motyw.WYNIK}Q{Motyw.RESET}.")

    while True:
        nazwa_pliku = input("Podaj nazwę pliku tekstowego: ").strip()

        if nazwa_pliku.upper() == "Q":
            print(f"{Motyw.INFO}Wychodzenie...\n")
            break

        if not os.path.exists(nazwa_pliku):
            print(f"{Motyw.BLAD}Nie znaleziono pliku!")
            return

        try:
            with open(nazwa_pliku, "r", encoding='utf-8') as plik:
                tresc = plik.read()

            liczba_slow = len(tresc.split())
            if liczba_slow == 0:
                print(f"{Motyw.BLAD}Plik jest pusty!")
                return

            print(f"Wczytano plik: {liczba_slow} słów")
            print("W celu oszacowania czasu czytania tego pliku musisz zmierzyć swoje tempo czytania.")

            print("-" * 60)
            print(f"{TEKST}")
            print("-" * 60)

            czas = stoper()
            if czas == -1.0:
                print(f"{Motyw.INFO}Anulowano pomiar.")
                return
            if czas < 0.5:
                print(f"{Motyw.BLAD}Błędny pomiar, zbyt krótki czas.")
                return

            slowa_tekstu = len(TEKST.split())
            predkosc_czytania = slowa_tekstu / czas

            czas_uzytkownika = liczba_slow / predkosc_czytania
            minuty, sekundy = divmod(czas_uzytkownika, 60)

            print(f"{Motyw.NAGLOWEK}===WYNIKI ANALIZY===")
            print(f"Twoja prędkość czytania: {Motyw.WYNIK}{predkosc_czytania:.2f}{Motyw.RESET} słów na sekundę.")
            print(f"Przewidywany czas czytania pliku '{Motyw.WYNIK}{nazwa_pliku}{Motyw.RESET}' z {Motyw.WYNIK}{liczba_slow}{Motyw.RESET} słowami:")
            print(f"{Motyw.WYNIK}{int(minuty)} minuty {int(sekundy)} sekundy")

        except Exception as e:
            print(e)

        decyzja = input(f"Czy chcesz dokonać analizy innego pliku? {Motyw.WYNIK}(t/n){Motyw.RESET}: ").strip().lower()
        if decyzja != "t":
            break
if __name__ == "__main__":
    przewydwanie_czasu_czytania()