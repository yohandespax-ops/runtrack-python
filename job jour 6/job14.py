def my_long_word(n, sentence):
    mot = ""
    resultat = ""
    compteur = 0
    for caractere in sentence:
        if caractere != " ": 
            mot += caractere
        else:
            compteur = 0
            for c in mot:
                compteur += 1

            if compteur > n:
                resultat += mot + " "
            mot = "" 

    compteur = 0
    for c in mot:
        compteur += 1
    if compteur > n:
        resultat += mot

    return resultat


phrase = "La peur est le chemin vers le côté obscur, la peur mène à la colère, la colère mène à la haine, la haine mène à la souffrance"
print(my_long_word(3, phrase))
