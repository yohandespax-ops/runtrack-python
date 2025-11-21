def time_to_text(minutes):
    if not isinstance(minutes, int) or minutes < 0:
        print("Veuillez entrer un nombre entier positif.")
        return
    
    heures = minutes // 60       
    reste_minutes = minutes % 60 

    print(f"{heures} heures et {reste_minutes} minutes")


time_to_text(75)   # Affiche : 1 heures et 15 minutes
time_to_text(120)  # Affiche : 2 heures et 0 minutes
time_to_text(43)   # Affiche : 0 heures et 43 minutes
