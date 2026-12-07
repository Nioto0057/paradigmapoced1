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
    if not a < b:
            print("Eroare: trebuie sa avem a < b.")
        elif not n > 0:
            print("Eroare: trebuie sa avem n > 0.")
        else:
            return a, b, n


def integrala_trapeze(a, b, n):
    """Regula compusa a trapezelor:
    I = h/2 * [ f(x0) + 2*sum_{i=1}^{n-1} f(xi) + f(xn) ],  h = (b-a)/n.
    """
    h = (b - a) / n
    suma_interioara = 0.0
    for i in range(1, n):
        suma_interioara += f(a + i * h)
    return h / 2 * (f(a) + 2 * suma_interioara + f(b))


def afiseaza_rezultat(a, b, n, valoare):
    """Afiseaza aproximarea pentru un n dat."""
    print(f"n = {n:>5}  ->  I_T ~ {valoare:.8f}")


def main():
    a, b, _ = citeste_date()
    print(f"\nAproximari pentru integrala x^2 + 1 pe [{a}, {b}]:")
    for n in (10, 100, 1000):
        afiseaza_rezultat(a, b, n, integrala_trapeze(a, b, n))
    # Valoare exacta pentru comparatie: (b^3 - a^3)/3 + (b - a)
    exact = (b ** 3 - a ** 3) / 3 + (b - a)
    print(f"Valoare exacta        : {exact:.8f}")


if __name__ == "__main__":
    main()