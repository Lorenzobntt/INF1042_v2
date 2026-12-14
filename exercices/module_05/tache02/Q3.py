solde = 250.00

try:
    try:
        montant = float(input("Entrez le montant du retrait : "))
    except ValueError:
        raise ValueError("Erreur : le montant doit être un nombre.")

    if not montant > 0:
        raise ValueError("Erreur : le montant doit être positif.")

    if montant > solde:
        raise ValueError("Erreur : fonds insuffisants.")

except ValueError as erreur:
    print(erreur)
else:
    solde = solde - montant
    print("Nouveau solde :", solde)
finally:
    print("Fin de la transaction.")