"""Sarcina 1 - Paradigma procedurala: integrare numerica (regula compusa a trapezelor).

Calculeaza aproximativ integrala lui f(x) = x^2 + 1 pe [a, b].
Fara clase, fara variabile globale: datele circula doar prin parametri.
"""


def f(x):
    """Functia de integrat: f(x) = x^2 + 1."""
    return x * x + 1


def citeste_date():
    """Citeste a, b, n de la tastatura si valideaza a < b si n > 0.

    Returneaza tuplul (a, b, n).
    """
    while True:
        try:
            a = float(input("a = "))
            b = float(input("b = "))
            n = int(input("n = "))
        except ValueError:
            print("Date invalide: introduceti numere (n trebuie sa fie intreg).")
            continue
