L = [10, 20, 30, 20, 10, 50, 60, 40, 80, 50, 40]
nouvelle_liste = []

for element in L:
    deja_present = False
    for e in nouvelle_liste:
        if e == element:
            deja_present = True
            break
    if not deja_present:
        nouvelle_liste.append(element)

print(nouvelle_liste)
