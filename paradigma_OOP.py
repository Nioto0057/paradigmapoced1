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

    def modul(self):
        """|z| = sqrt(a^2 + b^2)."""
        return math.sqrt(self.__a ** 2 + self.__b ** 2)

    def conjugat(self):
        """Returneaza un nou obiect: a - bi."""
        return NumarComplex(self.__a, -self.__b)

    def aduna(self, alt):
        """(a+bi) + (c+di) = (a+c) + (b+d)i"""
        return NumarComplex(self.__a + alt.__a, self.__b + alt.__b)

    def inmulteste(self, alt):
        """(a+bi)(c+di) = (ac-bd) + (ad+bc)i"""
        return NumarComplex(
            self.__a * alt.__a - self.__b * alt.__b,
            self.__a * alt.__b + self.__b * alt.__a,
        )

    # supraincarcarea operatorilor (optional)
    def __add__(self, alt):
        return self.aduna(alt)

    def __mul__(self, alt):
        return self.inmulteste(alt)

    def __eq__(self, alt):
        return isinstance(alt, NumarComplex) and self.__a == alt.__a and self.__b == alt.__b

    def __str__(self):
        semn = "+" if self.__b >= 0 else "-"
        return f"{self.__a:g} {semn} {abs(self.__b):g}i"

    def __repr__(self):
        return f"NumarComplex({self.__a:g}, {self.__b:g})"


def main():
    z1 = NumarComplex(3, 4)
    z2 = NumarComplex(1, -2)

    print("z1 =", z1)
    print("z2 =", z2)
    print("|z1| =", z1.modul())
    print("conj(z1) =", z1.conjugat())
    print("z1 + z2 =", z1.aduna(z2), "| cu operator:", z1 + z2)
    print("z1 * z2 =", z1.inmulteste(z2), "| cu operator:", z1 * z2)

    # operatiile nu modifica obiectele initiale
    assert str(z1) == "3 + 4i" and str(z2) == "1 - 2i"
    assert z1.modul() == 5.0
    assert z1.conjugat() == NumarComplex(3, -4)
    assert z1 + z2 == NumarComplex(4, 2)
    assert z1 * z2 == NumarComplex(11, -2)  # (3+4i)(1-2i) = 3-6i+4i+8 = 11-2i
    print("Toate testele au trecut.")


if __name__ == "__main__":
    main()