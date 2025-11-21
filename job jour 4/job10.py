def verifier_nombre(nombre):
    if not isinstance(nombre, int):
        print(f"{nombre} n'est pas un entier.")
        return
    
    if nombre < 0:
        print(f"{nombre} n'est pas un nombre positif.")
        return
    
    if nombre % 2 == 0:
        print(f"{nombre} est pair.")
    else:
        print(f"{nombre} est impair.")


verifier_nombre(4)
verifier_nombre(7)
verifier_nombre(-3)
verifier_nombre(0)
verifier_nombre(2.5)
