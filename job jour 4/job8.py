def afficher_produits(type_produit, saison):
    """ Affiche une liste de fruits ou légumes en fonction du type et de la saison.

    :param type_produit: Le type de produit (String : 'fruits' ou 'légume').
    :param saison: La saison (String : 'hiver' ou 'été')."""

    type_produit = type_produit.lower()
    saison = saison.lower()

    if type_produit == "fruits" and saison == "hiver":
        print("orange, mandarine et kiwi")
    elif type_produit == "fruits" and saison == "été":
        print("Poire, fraise, cassis")
    elif type_produit == "légume" and saison == "hiver":
        print("carotte, topinambour, endive")
    elif type_produit == "légume" and saison == "été":
        print("artichaut, aubergine, navet")
    else:
        print(f"Combinaison non reconnue : type='{type_produit}' et saison='{saison}'.")