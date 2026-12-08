import math


class NumarComplex:
    """Număr complex z = a + bi, cu a și b stocate ca atribute private.

    Obiectele sunt tratate ca imutabile: operațiile returnează instanțe noi.
    """

    def __init__(self, a=0.0, b=0.0):
        self.__a = float(a)  # partea reală (privat)
        self.__b = float(b)  # partea imaginară (privat)

    # --- acces controlat la atribute (doar citire) ---
    @property
    def real(self):
        return self.__a

    @property
    def imag(self):
        return self.__b

    # --- metode matematice ---
    def modul(self):
        """|z| = sqrt(a^2 + b^2)."""
        return math.sqrt(self.__a * self.__a + self.__b * self.__b)

    def conjugat(self):
        """Returnează un nou obiect: conj(z) = a - bi."""
        return NumarComplex(self.__a, -self.__b)

    def aduna(self, alt):
        """(a+bi) + (c+di) = (a+c) + (b+d)i  -> obiect nou."""
        return NumarComplex(self.__a + alt.__a, self.__b + alt.__b)

    def inmulteste(self, alt):
        """(a+bi)(c+di) = (ac-bd) + (ad+bc)i  -> obiect nou."""
        return NumarComplex(
            self.__a * alt.__a - self.__b * alt.__b,
            self.__a * alt.__b + self.__b * alt.__a,
        )

    # --- supraîncărcarea operatorilor (opțional) ---
    def __add__(self, alt):
        return self.aduna(alt)

    def __mul__(self, alt):
        return self.inmulteste(alt)

    def __eq__(self, alt):
        if not isinstance(alt, NumarComplex):
            return NotImplemented
        return self.__a == alt.__a and self.__b == alt.__b

    def __hash__(self):
        return hash((self.__a, self.__b))

    # --- reprezentare ---
    @staticmethod
    def __format_numar(x):
        """Afișează 3.0 ca '3', iar 2.5 rămâne '2.5'."""
        return str(int(x)) if x == int(x) else str(x)

    def __str__(self):
        semn = "+" if self.__b >= 0 else "-"
        re = self.__format_numar(self.__a)
        im = self.__format_numar(abs(self.__b))
        return f"{re} {semn} {im}i"

    def __repr__(self):
        return f"NumarComplex({self.__a}, {self.__b})"