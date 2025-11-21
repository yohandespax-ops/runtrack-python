chaine = "abcdefghijklmnopqrstuvwxyz" * 10

index = 0

for i in range(1, len(chaine) + 1):
   if index + i > len(chaine):
       break
   print(chaine[index:index + i])
   index += i   