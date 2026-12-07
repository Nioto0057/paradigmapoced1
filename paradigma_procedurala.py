"""Sarcina 1 - Paradigma procedurala: integrare numerica (regula compusa a trapezelor).

Aproximeaza integrala lui f(x) = x^2 + 1 pe [a, b].
Strict procedural: fara clase, fara variabile globale, date transmise prin parametri.
"""


def f(x):
    """f(x) = x^2 + 1"""
    return x ** 2 + 1


def citeste_date():
    """Citeste a, b, n de la tastatura; repeta pana cand a < b si n > 0.
    Returneaza (a, b, n)."""
    while True:
        try:
            a = float(input("a = ").replace(",", "."))
            b = float(input("b = ").replace(",", "."))
            n = int(input("n = "))
        except ValueError:
            print("Date invalide: a, b sunt numere, n este intreg. Reincercati.\n")
            continue
        if a >= b:
            print("Eroare: trebuie a < b. Reincercati.\n")
        elif n <= 0:
            print("Eroare: trebuie n > 0. Reincercati.\n")
        else:
            return a, b, n


def integrala_trapeze(a, b, n):
    """I_T = h/2 * [ f(x0) + 2*sum_{i=1}^{n-1} f(xi) + f(xn) ],  h = (b-a)/n"""
    h = (b - a) / n
    suma = 0.0
    for i in range(1, n):
        suma += f(a + i * h)
    return h / 2 * (f(a) + 2 * suma + f(b))


def valoare_exacta(a, b):
    """Primitiva x^3/3 + x -> valoare exacta, pentru comparatie."""
    return (b ** 3 - a ** 3) / 3 + (b - a)


def afiseaza_rezultat(n, aproximare, exact):
    """Afiseaza aproximarea pentru un n si eroarea fata de valoarea exacta."""
    print(f"n = {n:>6}   I_T = {aproximare:.8f}   eroare = {abs(aproximare - exact):.2e}")


def main():
    a, b, n = citeste_date()
    exact = valoare_exacta(a, b)

    print(f"\nIntegrala (x^2 + 1) pe [{a}, {b}]")
    print(f"Pentru n introdus ({n}):")
    afiseaza_rezultat(n, integrala_trapeze(a, b, n), exact)

    print("\nConvergenta:")
    for k in (10, 100, 1000):
        afiseaza_rezultat(k, integrala_trapeze(a, b, k), exact)
    print(f"\nValoare exacta = {exact:.8f}")


if __name__ == "__main__":
    main()