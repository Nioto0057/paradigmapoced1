"""Sarcina 2 - OOP: clasa NumarComplex (definitia clasei, fara cod de testare)."""
import math


class NumarComplex:
    """Numar complex z = a + bi. Atributele a si b sunt private (incapsulare).
    Operatiile nu modifica obiectul curent; returneaza instante noi.
    """

    def __init__(self, a=0.0, b=0.0):
        self.__a = float(a)
        self.__b = float(b)

    # acces controlat la atribute
    @property
    def re(self):
        return self.__a

    @property
    def im(self):
        return self.__b

