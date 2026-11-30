
eleves = [
    {
        "nom": "Ava",
        "niveau": 12,
        "activites": ["programmation", "robotique", "mathématiques"]
    },
    {
        "nom": "Liam",
        "niveau": 11,
        "activites": ["robotique", "sport"]
    },
    {
        "nom": "Emma",
        "niveau": 12,
        "activites": ["musique", "programmation"]
    },
    {
        "nom": "Noah",
        "niveau": 10,
        "activites": ["sport"]
    }
]

# Afficher les noms
for eleve in eleves:
    print(eleve["nom"])

# Afficher les élèves de 12e année
print("Élèves de 12e année :")

for eleve in eleves:
    if eleve["niveau"] == 12:
        print(eleve["nom"])

# Trouver les activités uniques
activites = set()

for eleve in eleves:
    for activite in eleve["activites"]:
        activites.add(activite)

print("Activités uniques :", activites)

# Trouver l'élève le plus actif
maximum = 0
nom_max = ""

for eleve in eleves:
    nombre = len(eleve["activites"])

    if nombre > maximum:
        maximum = nombre
        nom_max = eleve["nom"]

print("Élève le plus actif :", nom_max)
print("Nombre d'activités :", maximum)

# Compter les élèves en robotique
compteur = 0

for eleve in eleves:
    if "robotique" in eleve["activites"]:
        compteur = compteur + 1

print("Nombre d'élèves en robotique :", compteur)