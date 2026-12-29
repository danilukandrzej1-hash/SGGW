import csv


class Cw3_ETL:
    def __init__(self, nazwa_pliku):
        self.nazwa_pliku = "dane_do_etl.csv"

    def wczytaj_wiersze(self):
        # Generator odczytujący plik wiersz po wierszu
        with open(self.nazwa_pliku, "r", newline="", encoding="utf-8") as plik:
            czytnik = csv.reader(plik)

            for wiersz in czytnik:
                if wiersz:  # pomijamy puste linie
                    yield wiersz

    def przetworz_wiersze(self):
        # Generator obliczający dane dla każdego wiersza
        for wiersz in self.wczytaj_wiersze():
            if len(wiersz) != 8:
                raise ValueError("Każdy wiersz powinien mieć 8 kolumn.")

            numer = wiersz[0]

            # Lista comprehension zapisująca indeksy kolumn z myślnikami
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

            if len(liczby) > 0:
                srednia = suma / len(liczby)
            else:
                srednia = ""

            yield numer, suma, srednia, brakujace

    def zapisz_wyniki(self):
        with open("values.csv", "w", newline="", encoding="utf-8") as plik_wyniki:
            with open("missing_values.csv", "w", newline="", encoding="utf-8") as plik_braki:
                zapis_wynikow = csv.writer(plik_wyniki)
                zapis_brakow = csv.writer(plik_braki)

                zapis_wynikow.writerow(["numer porządkowy", "suma", "średnia"])
                zapis_brakow.writerow([
                    "numer porządkowy",
                    "indeksy brakujących kolumn"
                ])

                for numer, suma, srednia, brakujace in self.przetworz_wiersze():
                    zapis_wynikow.writerow([numer, suma, srednia])

                    # Indeksy zapisujemy w jednej komórce, oddzielone przecinkami.
                    tekst_brakow = ", ".join(str(indeks) for indeks in brakujace)
                    zapis_brakow.writerow([numer, tekst_brakow])


etl = Cw3_ETL("dane.csv")
etl.zapisz_wyniki()
