"""Sarcina 3 - Paradigma functionala: filter / map / reduce si recursivitate.
Fara for/while in logica de calcul, fara variabile globale, lista initiala nu se modifica.
"""
from functools import reduce
from math import isqrt


def este_patrat_perfect(x):
    """Functie pura: True daca sqrt(x) este numar natural."""
    return isqrt(x) ** 2 == x


def inversul(x):
    """Functie pura: 1/x."""
    return 1 / x


def aduna(s, x):
    return s + x


def suma_inverselor_patrate(numere):
    """S(N) = suma lui 1/x pentru x patrat perfect din lista."""
    patrate = filter(este_patrat_perfect, numere)
    inverse = map(inversul, patrate)
    return reduce(aduna, inverse, 0.0)


def putere(x, n):
    """x^n pentru n natural, recursiv:  x^0 = 1,  x^n = x * x^(n-1)."""
    if n == 0:
        return 1
    return x * putere(x, n - 1)


def main():
    N = 30
    lista = tuple(range(1, N + 1))               # imutabila
    print(f"Lista: 1..{N}")
    print("Patrate perfecte:", list(filter(este_patrat_perfect, lista)))
    s = suma_inverselor_patrate(lista)
    print(f"S({N}) = {s:.10f}")
    # verificare: 1 + 1/4 + 1/9 + 1/16 + 1/25
    assert abs(s - (1 + 1/4 + 1/9 + 1/16 + 1/25)) < 1e-12

    print("putere(2, 10) =", putere(2, 10))
    print("putere(3, 0)  =", putere(3, 0))
    print("putere(1.5, 3) =", putere(1.5, 3))
    assert putere(2, 10) == 1024 and putere(3, 0) == 1 and putere(5, 3) == 125
    print("Toate testele au trecut.")


if __name__ == "__main__":
    main()