from voiture import Voiture

ma_voiture = Voiture("Renault", "Clio", "Rouge")

ma_voiture.demarrer()
ma_voiture.klaxonner()

print(f"{ma_voiture.couleur} {ma_voiture.marque} {ma_voiture.modele}")