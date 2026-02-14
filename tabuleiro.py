class Tabuleiro:
    def __init__(self):
        self.tabuleiro = [[None for _ in range(8)] for _ in range(8)]

    def mover(self, origem, destino):
        linha_o, col_o = origem
        linha_d, col_d = destino

        peca = self.tabuleiro[linha_o][col_o]

        if peca is None:
            return False

        self.tabuleiro[linha_d][col_d] = peca
        self.tabuleiro[linha_o][col_o] = None

        return True

    def dentro_limite(self, linha, coluna):
        return 0 <= linha < 8 and 0 <= coluna < 8
