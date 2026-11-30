
liste_a = ["Batterie", "Basse", "Piano", "Basse", "Guitare", "Batterie"]
liste_b = ["Piano", "Voix", "Guitare", "Synthé", "Piano"]

# Supprimer les doublons
ensemble_a = set(liste_a)
ensemble_b = set(liste_b)

print("Instruments de A :", ensemble_a)
print("Instruments de B :", ensemble_b)

print("Instruments en commun :", ensemble_a & ensemble_b)

print("Instruments non communs :", ensemble_a ^ ensemble_b)

print("Tous les instruments :", ensemble_a | ensemble_b)