try:
    try:
        note1 = float(input("Entrez la première note : "))
        note2 = float(input("Entrez la deuxième note : "))
    except ValueError:
        raise ValueError("Erreur : les notes doivent être des nombres.")

    if not 0 <= note1 <= 100 or not 0 <= note2 <= 100:
        raise ValueError("Erreur : la note doit être entre 0 et 100.")

except ValueError as erreur:
    print(erreur)
else:
    moyenne = (note1 + note2) / 2
    print("Moyenne :", moyenne)
finally:
    print("Fin du programme.")