print ("olá mundo")

class mundo:


    def __init__(self, agua, terra, ceu):
        self.ceu = ceu
        self.terra = terra
        self.agua = agua

    def ceu_cor(self):
        print(f"A cor do céu do seu mundo é {self.ceu}!")

    def status_agua(self):
        print(f"A água do mundo {self.agua}")

    def status_terra(self):
        print(f"A terra é {self.terra}")

m1 = mundo("potável", "boa para plantio", "azul")

m1.status_agua()
m1.status_terra()
m1.ceu_cor()
