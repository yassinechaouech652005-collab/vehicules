from vehicule import Vehicule

class Voiture(Vehicule):
    def __init__(self, marque, modele, couleur):
        Vehicule.__init__(self, marque, modele)
        self.couleur = couleur

    def klaxonner(self):
        print("Tuut tuut !")