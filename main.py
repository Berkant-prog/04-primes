"""Module pour vérifier si un nombre est premier."""
from math import sqrt

#### Fonction secondaire
def isprime(n):
    """Retourne True si n est un nombre premier, False sinon.
    Args:
        n (int): Le nombre à tester.
        Returns:
            bool: True si n est un nombre premier, False sinon."""
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True
#### Fonction principale
def main():
    """fonction principale"""
    for n in range(100):
        if isprime(n):
            print(n, end=", ")
    print()
    print(isprime(0))
    print(isprime(1))
    print(isprime(2))
    print(isprime(7))

if __name__ == "__main__":
    main()
