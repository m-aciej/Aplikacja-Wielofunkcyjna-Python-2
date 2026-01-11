import os
import sys
import pandas as pd
import matplotlib.pyplot as plt
from motywy import Motyw

def analiza_csv():
    print("\n")
    print(f"{Motyw.NAGLOWEK}==ANALIZA PLIKÓW CSV==")
    print(f"W celu wyjścia z programu naciśnij {Motyw.WYNIK}Q{Motyw.RESET}.")
    while True:
        plik = input("Podaj nazwę pliku: ")
        if plik.upper() == "Q":
            print(f"{Motyw.INFO}Wychodzenie...\n")
            break

        if not os.path.exists(plik):
            print(f"{Motyw.BLAD}Nie znaleziono pliku!")
            continue

        try:
            df = pd.read_csv(plik, sep=None, engine="python")
            print(f"{Motyw.NAGLOWEK}===ANALIZA PLIKU: {Motyw.RESET}{Motyw.WYNIK}{plik}{Motyw.RESET}{Motyw.NAGLOWEK}===")
            print(df.head())

            print(f"{Motyw.INFO}PODSUMOWANIE:")
            print(f"Rozmiar: {Motyw.WYNIK}{df.shape[0]} wierszy, {df.shape[1]} kolumn.")

            braki_danych = df.isnull().sum()
            if braki_danych.sum() == 0:
                print(f"{Motyw.WYNIK}Brak pustych komórek.")
            else:
                print(f"Liczba pustych komórek: \n{Motyw.WYNIK}{braki_danych[braki_danych > 0]}")

            print(f"{Motyw.INFO}STATYSTYKI:")
            print(df.describe().round(2))

            kolumny_liczbowe = df.select_dtypes(include='number').columns.tolist()
            if plt and kolumny_liczbowe:
                print(f"{Motyw.INFO}WIZUALIZACJA")
                print(f"Znaleziono kolumny liczbowe: {Motyw.WYNIK}{', '.join(kolumny_liczbowe)}")

                decyzja = input(f"Czy chcesz wygenerować histogram? {Motyw.WYNIK}(t/n)?: ").lower().strip()

                if decyzja == "t":
                    col_name = input("Podaj nazwę kolumny do wykresu: ").strip()

                    if col_name in kolumny_liczbowe:
                        plt.figure(figsize=(10, 6))
                        plt.hist(df[col_name].dropna(), bins=10, color='skyblue', edgecolor='black')
                        plt.title(f"Rozklad danych: {col_name}")
                        plt.xlabel(col_name)
                        plt.ylabel("Ilosc wystapien")
                        plt.grid(axis='y', alpha=0.75)
                        plt.show()
                    else:
                        print(f"{Motyw.BLAD}Podana kolumna nie istenieje.")
            elif not kolumny_liczbowe:
                print(f"{Motyw.INFO}Brak kolumn liczbowych do wizualizacji.")

        except Exception as e:
            print(f"{Motyw.BLAD}Błąd: {e}")

        print('-' * 40)
        if input(f"Kolejny plik? {Motyw.WYNIK}(t/n): ").lower().strip() != "t":
            break

if __name__ == "__main__":
    analiza_csv()

