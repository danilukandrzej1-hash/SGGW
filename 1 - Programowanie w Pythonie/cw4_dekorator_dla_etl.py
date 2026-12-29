import csv
import time
from datetime import datetime


def mierz_czas(funkcja):
    def opakowanie(*args, **kwargs):
        poczatek = time.perf_counter()
        print("Rozpoczęcie:", datetime.now().strftime("%H:%M:%S"))

        try:
            return funkcja(*args, **kwargs)
        finally:
            koniec = time.perf_counter()
            print("Zakończenie:", datetime.now().strftime("%H:%M:%S"))
            print("Czas działania:", round(koniec - poczatek, 2), "sekundy")

    return opakowanie


class ProstyETL:
    def __init__(self, nazwa_pliku):
        self.nazwa_pliku = nazwa_pliku

    def wczytaj_wiersze(self):
        # Generator wczytuje plik po jednym wierszu.
        with open(self.nazwa_pliku, "r", newline="", encoding="utf-8") as plik:
            czytnik = csv.reader(plik)

            for wiersz in czytnik:
                if wiersz:
                    yield wiersz

    def przetworz_wiersze(self):
        # Generator oblicza wyniki dla każdego wiersza.
        for wiersz in self.wczytaj_wiersze():
            if len(wiersz) != 8:
                raise ValueError("Każdy wiersz powinien mieć 8 kolumn.")

            numer = wiersz[0]

            # Lista comprehension znajduje indeksy wartości oznaczonych myślnikiem.
            brakujace = [
                indeks
                for indeks, wartosc in enumerate(wiersz)
                if wartosc.strip() == "-"
            ]

            # Kolumna 0 to numer porządkowy, więc liczymy kolumny 1–7.
            liczby = [
                float(wartosc)
                for wartosc in wiersz[1:]
                if wartosc.strip() != "-"
            ]

            suma = sum(liczby)

            if liczby:
                srednia = suma / len(liczby)
            else:
                srednia = ""

            yield numer, suma, srednia, brakujace

    @mierz_czas
    def przetworz_plik(self):
        with open("values.csv", "w", newline="", encoding="utf-8") as plik_wyniki:
            with open(
                "missing_values.csv", "w", newline="", encoding="utf-8"
            ) as plik_braki:

                zapis_wynikow = csv.writer(plik_wyniki)
                zapis_brakow = csv.writer(plik_braki)

                zapis_wynikow.writerow(["numer porządkowy", "suma", "średnia"])
                zapis_brakow.writerow([
                    "numer porządkowy",
                    "indeksy brakujących kolumn"
                ])

                # Pętla pobiera po kolei wyniki z generatora.
                for numer, suma, srednia, brakujace in self.przetworz_wiersze():
                    zapis_wynikow.writerow([numer, suma, srednia])

                    tekst_brakow = ", ".join(
                        str(indeks) for indeks in brakujace
                    )
                    zapis_brakow.writerow([numer, tekst_brakow])


etl = ProstyETL("dane.csv")
etl.przetworz_plik()
