class Arma:

    def __init__(self, id_arma, nome, dano, durabilidade):
        self.id = id_arma
        self.nome = nome
        self.dano = dano
        self.durabilidade = durabilidade


class Classe:

    def __init__(self, id_classe, nome, vida, velocidade, dano):
        self.id = id_classe
        self.nome = nome
        self.vida = vida
        self.velocidade = velocidade
        self.dano = dano


class Personagem:

    def __init__(self, nome, classe, arma):
        self.nome = nome
        self.classe = classe
        self.arma = arma

        self.vida_maxima = classe.vida
        self.vida = classe.vida

        self.velocidade = classe.velocidade
        self.dano = classe.dano

        self.durabilidade_atual = float(arma.durabilidade)

    def restaurar(self):
        self.vida = self.vida_maxima
        self.durabilidade_atual = float(self.arma.durabilidade)