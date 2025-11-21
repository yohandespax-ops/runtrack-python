# --- Simulation financière d'un investissement ---

# Étape 1 : Initialisation des variables
montant_initial = 20000       # Montant de départ en euros
taux_rendement = 5             # Taux annuel en pourcentage

# Étape 2 : Calcul du gain annuel
gain_annuel = montant_initial * (taux_rendement / 100)
print("Gain annuel initial :", gain_annuel, "€")

# Étape 3 : L’investisseur augmente son capital de 5000 €, le taux augmente de 2%
montant_initial += 5000
taux_rendement += 2

# Nouveau gain
gain_apres_augmentation = montant_initial * (taux_rendement / 100)
print("Gain après augmentation du capital :", gain_apres_augmentation, "€")

# Étape 4 : L’investisseur retire 10% du montant total, le rendement diminue de 1%
montant_initial *= 0.9     # Retrait de 10%
taux_rendement -= 1

# Nouveau gain après retrait
gain_final = montant_initial * (taux_rendement / 100)
print("Gain final après retrait :", gain_final, "€")

# Étape 5 : Affichage du montant final de l’investissement
print("Montant final de l’investissement :", montant_initial, "€")

