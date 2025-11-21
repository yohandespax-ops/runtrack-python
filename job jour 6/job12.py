def tri_croissant(L):
    i = 0

    n = 0
    for _ in L:
        n += 1

    while i < n - 1:
        j = 0
        while j < n - i - 1:
            if L[j] > L[j + 1]:
                temp = L[j]
                L[j] = L[j + 1]
                L[j + 1] = temp
            j += 1
        i += 1

    return L

L = [8, 2, 5, 1, 9]
print(tri_croissant(L)) 
