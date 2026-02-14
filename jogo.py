from tabuleiro import Tabuleiro

class Jogo:
    def __init__(self):
        self.tabuleiro = Tabuleiro()
        self.turno = "branco"

    def alternar_turno(self):
        self.turno = "preto" if self.turno == "branco" else "branco"

    def jogar(self, origem, destino):
        sucesso = self.tabuleiro.mover(origem, destino)

        if sucesso:
            self.alternar_turno()
            return True

        return False
