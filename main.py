from motywy import Motyw
import kalkulator
import narzedzia_pomiaru_czasu
import przewidywanie_czasu_czytania
import analiza_csv
import maszyna_szyfrujaca
while True:
    print(f"{Motyw.NAGLOWEK}===APLIKACJA WIELOFUNKCYJNA===")
    print("by: Maciej Szczepanik")
    print("Wybierz spośród następujących modułów:")
    print(f"{Motyw.WYNIK}1.{Motyw.RESET} Kalkulator")
    print(f"{Motyw.WYNIK}2.{Motyw.RESET} Narzędzia pomiaru czasu")
    print(f"{Motyw.WYNIK}3.{Motyw.RESET} Przewidywanie czasu czytania")
    print(f"{Motyw.WYNIK}4.{Motyw.RESET} Analiza plików CSV")
    print(f"{Motyw.WYNIK}5.{Motyw.RESET} Maszyna szyfrująca szyfrem Cezara")
    print(f"{Motyw.WYNIK}Q.{Motyw.RESET} Wyjście")


    wybor = input("Wybierz moduł, z którego chcesz skorzystać: ")
    print("\n")
    if wybor == "1":
        kalkulator.kalkulator()
    elif wybor == "2":
        narzedzia_pomiaru_czasu.narzedzia_pomiaru_czasu()
    elif wybor == "3":
        przewidywanie_czasu_czytania.przewydwanie_czasu_czytania()
    elif wybor == "4":
        analiza_csv.analiza_csv()
    elif wybor == "5":
        maszyna_szyfrujaca.maszyna_szyfrujaca()
    elif wybor.upper() == "Q":
        break
    else:
        print(f"{Motyw.BLAD}Niepoprawna opcja.")



