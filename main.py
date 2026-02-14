from jogo import Jogo

if __name__ == "__main__":
    jogo = Jogo()

    print("Jogo de Xadrez - Lógica Básica")

    while True:
        print(f"\nTurno: {jogo.turno}")

        origem = input("Origem (linha,coluna): ")
        destino = input("Destino (linha,coluna): ")

        linha_o, col_o = map(int, origem.split(","))
        linha_d, col_d = map(int, destino.split(","))

        if jogo.jogar((linha_o, col_o), (linha_d, col_d)):
            print("Movimento realizado!")
        else:
            print("Movimento inválido!")
