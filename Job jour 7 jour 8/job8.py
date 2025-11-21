def my_sort(lst):
    """
    Trie une liste en n'utilisant que des échanges entre éléments adjacents.
    Retourne la liste triée (nouvelle liste) et affiche le nombre total d'échanges.
    
    Paramètre:
        lst (list): liste d'éléments comparables (ex: nombres).
    
    Retour:
        list: une nouvelle liste triée dans l'ordre croissant.
    
    Comportement:
        - N'utilise pas de fonctions système de tri.
        - Effectue uniquement des swaps entre éléments adjacents.
        - Affiche le nombre total de swaps (coups) nécessaires pour trier la liste.
    """

    arr = lst.copy()
    
    n = len(arr)                 
    total_swaps = 0             
    if n < 2:
        print(f"Nombre total de coups : {total_swaps}")
        return arr

    for i in range(n):
        swapped = False

        for j in range(0, n - 1 - i):
            
            if arr[j] > arr[j + 1]:
               
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                total_swaps += 1   
                swapped = True    

        if not swapped:
            break  
    print(f"Nombre total de coups : {total_swaps}")

    return arr


if __name__ == "__main__":
    exemple = [22.4, 4.0, 16.22, 9.10, 11.00, 12.22, 14.20, 5.20, 17.50]
    print("Avant :", exemple)
    sorted_exemple = my_sort(exemple)
    print("Après  :", sorted_exemple)
