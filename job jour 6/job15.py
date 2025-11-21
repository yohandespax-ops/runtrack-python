L = [22.4, 4.0, 16.22, 9.10, 11.00, 12.22, 14.20, 5.20, 17.50]

def arrondir(nombre):
    partie_entiere = int(nombre)
    if nombre - partie_entiere >= 0.5:
        return partie_entiere + 1
    else:
        return partie_entiere

L_arrondie = []
for n in L:
    L_arrondie.append(arrondir(n))

for i in range(0, 9):          
    for j in range(0, 8):
        if L_arrondie[j] > L_arrondie[j + 1]:
            temp = L_arrondie[j]
            L_arrondie[j] = L_arrondie[j + 1]
            L_arrondie[j + 1] = temp

print(L_arrondie)
