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


