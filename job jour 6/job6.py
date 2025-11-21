ma_liste = [1, 2, 3, 4, 5]

print(tuple(ma_liste))

ma_liste[0], ma_liste[-1] = ma_liste[-1], ma_liste[0]

print(tuple(ma_liste))
