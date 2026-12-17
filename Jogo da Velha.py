def imprimir_tabuleiro(game):

    print("\n")
    
    print(f" {game[0]} | {game[1]} | {game[2]} ")
    print("---+---+---")
    print(f" {game[3]} | {game[4]} | {game[5]} ")
    print("---+---+---")
    print(f" {game[6]} | {game[7]} | {game[8]} ")
    print("\n")

def verificar_vitoria(game, jogador):
   caminhos_vitoria = [
       [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Linhas
       [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Colunas
       [0, 4, 8], [2, 4, 6]              # Diagonais
   ]
   for caminho in caminhos_vitoria:
       if all(game[i] == jogador for i in caminho):
           return True
   return False

def jogar():
   game = [' ' for _ in range(9)]
   jogador_atual = 'X'
   while True:
       imprimir_tabuleiro(game)
       try:
           escolha = int(input(f"Jogador {jogador_atual}, escolha uma posição (1-9): ")) - 1
           if game[escolha] == ' ':
               game[escolha] = jogador_atual
               if verificar_vitoria(game, jogador_atual):
                   imprimir_tabuleiro(game)
                   print(f"Parabéns! Jogador {jogador_atual} venceu!")
                   break
               jogador_atual = 'O' if jogador_atual == 'X' else 'X'
           else:
               print("Posição já ocupada. Tente novamente.")
       except (ValueError, IndexError):
           print("Entrada inválida. Digite um número entre 1 e 9.")


if __name__ == "__main__":
    jogar() 