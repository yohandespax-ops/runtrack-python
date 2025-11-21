def print_tapis(n, diag_char='\\', both_diagonals=False, fill_char='.'):
    """
    Affiche un tapis de (n+1) lignes et (n+1) colonnes.
    - n : entier >= 0 (la taille donnée; le tapis aura n+1 de côté)
    - diag_char : caractère utilisé pour tracer la/les diagonale(s) (par défaut '\\')
    - both_diagonals : si True, trace aussi la diagonale secondaire (donne un X)
    - fill_char : caractère de remplissage pour les autres cases (par défaut '.')
    """
    if not isinstance(n, int) or n < 0:
        raise ValueError("n doit être un entier >= 0")
    size = n + 1
    for i in range(size):
        row = []
        for j in range(size):
            if i == j or (both_diagonals and i + j == size - 1):
                row.append(diag_char)
            else:
                row.append(fill_char)
        print(' '.join(row))

print("Exemple n = 4 (diagonale principale) :")
print_tapis(4)

print("\nExemple n = 4 (les deux diagonales, caractère '*') :")
print_tapis(4, diag_char='*', both_diagonals=True, fill_char=' ')
