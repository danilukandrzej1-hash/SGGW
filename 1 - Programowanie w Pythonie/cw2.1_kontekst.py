class Logger:
    def __enter__(self):
        print("Start sekcji logowania")
        return self

    def __exit__(self, typ_bledu, blad, traceback):
        print("Koniec sekcji logowania")
        # Brak zwracanej wartości oznacza, że wyjątek nie jest tłumiony.


class FileWriter:
    def __init__(self, sciezka):
        self.sciezka = sciezka
        self.plik = None

    def __enter__(self):
        self.plik = open(self.sciezka, "w", encoding="utf-8")
        return self.plik

    def __exit__(self, typ_bledu, blad, traceback):
        if typ_bledu is not None:
            print("Błąd podczas zapisu:", blad)

        # Plik zamykamy zarówno przy sukcesie, jak i przy wyjątku.
        self.plik.close()

        # False oznacza, że wyjątek nie zostanie stłumiony.
        return False


class SafeDivision:
    def __enter__(self):
        return self

    def divide(self, a, b):
        return a / b

    def __exit__(self, typ_bledu, blad, traceback):
        if typ_bledu is ZeroDivisionError:
            print("Nie można dzielić przez zero")
            return True  # Tłumimy tylko ZeroDivisionError

        return False


# 1. Użycie klasy Logger
with Logger():
    print("Jestem wewnątrz bloku logowania")


# 2. Zapis tekstu do pliku
with FileWriter("wynik.txt") as plik:
    plik.write("To jest przykładowy tekst.\n")


# 3. Sprawdzenie, że FileWriter zgłasza komunikat,
#    ale nie tłumi wyjątku.
try:
    with FileWriter("test_bledu.txt") as plik:
        plik.write("Tekst przed błędem.\n")
        raise ValueError("Przykładowy błąd")
except ValueError as blad:
    print("Wyjątek dotarł poza blok with:", blad)


# 4. Użycie klasy SafeDivision
with SafeDivision() as dzielenie:
    print("10 / 2 =", dzielenie.divide(10, 2))
    dzielenie.divide(10, 0)
    print("Ta linia wykona się po stłumieniu ZeroDivisionError")
