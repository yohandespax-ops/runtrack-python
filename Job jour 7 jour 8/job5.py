def distance_toilettes(marches, hauteur_cm):
    """
    Calcule la distance parcourue par un gardien de phare pour aller aux toilettes en une semaine.
    
    marches : int : nombre de marches
    hauteur_cm : float : hauteur de chaque marche en centimètres
    """
    allers_retours_par_jour = 5 * 2  
    
    distance_jour_cm = marches * hauteur_cm * allers_retours_par_jour
    
    distance_semaine_cm = distance_jour_cm * 7 
    
    distance_semaine_m = distance_semaine_cm / 100
  
    print(f"Pour {marches} marches de {hauteur_cm} cm, le gardien parcourt {distance_semaine_m:.2f} m par semaine.")

distance_toilettes(20, 18)
