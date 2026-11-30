
inventaire = {
    "stylos": 24,
    "cahiers": 15,
    "gommes": 10
}

print("Nombre de cahiers :", inventaire["cahiers"])

# Ajouter un produit
inventaire["marqueurs"] = 18

# Modifier une quantité
inventaire["stylos"] = 30

# Supprimer un produit
del inventaire["gommes"]

# Afficher les produits
for produit in inventaire:
    print(produit, ":", inventaire[produit])