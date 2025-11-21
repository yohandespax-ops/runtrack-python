def ajouter_fruit():
    
    fruits = ["pomme", "cerise", "orange", "melon"]
    print(f"Liste initiale : {fruits}")

 
    fruits.insert(2, "mangue")

    print(f"Liste après insertion : {fruits}")
    
    return fruits

ajouter_fruit()