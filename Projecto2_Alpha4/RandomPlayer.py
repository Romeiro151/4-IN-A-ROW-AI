import random
from Player import Player

# Classe para implementação de um jogador que escolhe movimentos aleatórios (herda de Player)
class RandomAIPlayer(Player):

    def get_move(self, board):
        return random.choice(board.get_valid_moves()) 

