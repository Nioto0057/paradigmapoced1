"""Sarcina 2 - OOP: cod de testare (separat de definiția clasei)."""

from paradigma_OOP import NumarComplex


def main():
    z = NumarComplex(3, 4)
    w = NumarComplex(1, -2)

    print("z      =", z)
    print("w      =", w)
    print("|z|    =", z.modul())
    print("conj(z)=", z.conjugat())
    print("z + w  =", z.aduna(w))
    print("z * w  =", z.inmulteste(w))
    print("z + w (operator +) =", z + w)
    print("z * w (operator *) =", z * w)

    # Verificări automate
    assert z.modul() == 5.0
    assert str(z.conjugat()) == "3 - 4i"
    assert str(z + w) == "4 + 2i"          # (3+1) + (4-2)i
    assert str(z * w) == "11 - 2i"         # (3*1 - 4*(-2)) + (3*(-2) + 4*1)i = 11 - 2i
    assert str(NumarComplex(0, 0)) == "0 + 0i"

    # Operațiile nu modifică obiectul curent
    z.aduna(w)
    z.inmulteste(w)
    z.conjugat()
    assert str(z) == "3 + 4i" and str(w) == "1 - 2i"

    # Încapsulare: atributele private nu sunt accesibile direct
    try:
        z.__a
        raise SystemExit("Încapsularea a eșuat")
    except AttributeError:
        pass

    print("\nToate testele au trecut.")


if __name__ == "__main__":
    main()