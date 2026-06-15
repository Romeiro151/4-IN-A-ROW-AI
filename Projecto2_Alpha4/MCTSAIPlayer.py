import math
import random
from Player import Player

# Classe para o nó da árvore de MCTS
class MCTSNode:

    # Incializa o nó com o estado do tabuleiro, referência para o pai, movimento que levou a este estado, jogador atual, filhos, vitórias, visitas e movimentos não testados
    def __init__(self, board, parent=None, move = None, player_turn = 1):

        self.board = board
        self.parent = parent
        self.move = move
        self.player_turn = player_turn
        self.children = []
        self.wins = 0
        self.visits = 0
        self.untried_moves =board.get_valid_moves()

    
# Classe para implementação do MCTS (herda de Player)
class MCTSAIPlayer(Player):

    # Inicializa o jogador MCTS com a peça e o número máximo de iterações para o algoritmo
    def __init__(self, piece, max_iterations=1000):
        super().__init__(piece)
        self.max_iterations = max_iterations
    
    # Função principal para obter o melhor movimento usando MCTS (FUnção inicializada em Player)
    def get_move(self, board):

        # Criar a raiz da arvore
        root = MCTSNode(board.copy(), parent = None, move = None, player_turn = self.piece)
        
        # Iterações do MCTS
        for _ in range(self.max_iterations):

            node = root

            # Seleção (UCB1)
            while len(node.untried_moves) == 0 and len(node.children) > 0:
                node = self.select_child(node)
                
            # Expansão
            if len(node.untried_moves) > 0:
                move = random.choice(node.untried_moves)
                node.untried_moves.remove(move)
                new_board = node.board.copy()
                new_board.drop_piece(move, node.player_turn)

                next_player = 1 if node.player_turn == 2 else 2
                child_node = MCTSNode(new_board, parent = node, move = move, player_turn = next_player)

                node.children.append(child_node)
                node = child_node
            
            #Simulação
            winner = self.simulate(node.board, node.player_turn)

            #Retropropagação
            self.backpropagate(node, winner)
        
        #Escolhe o melhor movimento (filho com mais visitas)
        best_child = max(root.children, key=lambda c: c.visits)
        return best_child.move
    
# Funções auxiliares do MCTS

    # Seleção (UCB1)
    def select_child(self, node):

        return max(
            node.children,
            key=lambda child: self.ucb1(child)
        )

    # Expansão
    def ucb1(self, child, c=1.41):
        if child.visits == 0:
            return math.inf
        
        exploitation = child.wins / child.visits
        exploration = c * math.sqrt(math.log(child.parent.visits) / child.visits)
        return exploitation + exploration
    
    # Simmulação (jogo aleatório)
    def simulate(self, board, current_piece):

        current_board = board.copy()

        while True:
            valid_moves = current_board.get_valid_moves()

            if len(valid_moves) == 0:
                return 0
    
            move = random.choice(valid_moves)
            current_board.drop_piece(move, current_piece)

            if current_board.check_winner(current_piece):
                return current_piece
            
            current_piece = 1 if current_piece == 2 else 2

    # Retropropagação
    def backpropagate(self, node, winner):

        while node is not None:
            node.visits += 1 

            if winner == self.piece:
                node.wins += 1
            
            elif winner == 0:
                node.wins += 0.5
            
            node = node.parent