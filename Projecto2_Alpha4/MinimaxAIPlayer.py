import math
import random
from Player import Player

# Classe para implemntação do Minimax (herda de Player)
class MinimaxAIPlayer(Player):

    # Inicialização do jogador Minimax, com a peça e a profundidade máxima para a busca
    def __init__(self, piece, max_depth=5):
        super().__init__(piece)
        self.max_depth = max_depth

    # Função principal para obter o melhor movimento usando Minimax (Função inicializada em Player)
    def get_move(self, board):
        valid_moves = board.get_valid_moves()

        # Se não houver movimentos válidos, retorna None (situação de empate ou tabuleiro cheio)
        if not valid_moves:
            return None

        best_score = -math.inf                  # Inicializa a melhor pontuação como negativa infinita para maximizar
        best_move = random.choice(valid_moves)  # Default para um movimento aleatório caso todos tenham a mesma pontuação

        # Itera sobre todos os movimentos válidos para encontrar o melhor usando Minimax
        for move in valid_moves:

            temporary_board = board.copy()
            temporary_board.drop_piece(move, self.piece)

            score = self.minimax(temporary_board, self.max_depth - 1, False, -math.inf, math.inf)
            if score > best_score:
                best_score = score
                best_move = move

        return best_move

    # Algoritmo Minimax 
    def minimax(self, board, depth, maximizing, alpha, beta):
        
        opponent = 1 if self.piece == 2 else 2
        
        # Verifica condições de término: vitória, derrota ou empate
        if board.check_winner(self.piece):
            return 100000

        if board.check_winner(opponent):
            return -100000
        
        if board.is_board_full():
            return 0
        
        if depth == 0:
            return self.evaluate_board(board, self.piece)
        
        valid_moves = board.get_valid_moves()

        # max Player
        if maximizing:

            value = -math.inf

            for move in valid_moves:

                temporary_board = board.copy()
                temporary_board.drop_piece(move, self.piece)

                score = self.minimax(temporary_board, depth -1, False, alpha, beta)

                value = max(value, score)
                alpha = max(alpha, value)

                if alpha >= beta:
                    break
            return value
        
        # min Player
        else:
            value = math.inf

            for move in valid_moves:
                temporary_board = board.copy()
                temporary_board.drop_piece(move, opponent)

                score = self.minimax(temporary_board, depth -1, True, alpha, beta)
                value = min(score, value)
                beta = min (beta, value)

                if alpha >= beta:
                    break
            return value            
        
    # Função auxiliar de avaliação heurística para o tabuleiro
    @staticmethod # Método estático porque não depende do estado do objeto, apenas dos parâmetros de entrada
    def evaluate_board_parts(board_parts, player, opponent, amount_of_pieces_to_win):

        score = 0
        piece_count = board_parts.count(player)
        empty_count = board_parts.count(0)
        opp_count = board_parts.count(opponent)

        # Valorizar estados vencedores e sequências de 2/3 peças do jogador
        if piece_count == amount_of_pieces_to_win:
            score += 100000  # Vitória (estado vencedor)
        elif piece_count == amount_of_pieces_to_win - 1 and empty_count == 1:
            score += 100     # Sequência de 3 peças
        elif piece_count == amount_of_pieces_to_win - 2 and empty_count == 2:
            score += 10      # Sequência de 2 peças

        # Penalizar estados perdedores e ameaças do adversário
        if opp_count == amount_of_pieces_to_win:
            score -= 100000  # Derrota (estado perdedor)
        elif opp_count == amount_of_pieces_to_win - 1 and empty_count == 1:
            score -= 80      # Ameaça grave do adversário (3 peças)
        elif opp_count == amount_of_pieces_to_win - 2 and empty_count == 2:
            score -= 10      # Ameaça leve do adversário (2 peças)

        return score

    # Função principal de heurística.
    @staticmethod
    def evaluate_board(board, player):
        
        score = 0
        amount_of_pieces_to_win = board.n_connect
        grid = board.grid
        
        # Define quem é o adversário (assume 1 e 2)
        opponent = 1 if player == 2 else 2

        # Considerar Posição no tabuleiro (Valorizar o centro)
        center_col = board.cols // 2
        center_array = [int(i) for i in list(grid[:, center_col])]
        score += center_array.count(player) * 6

        # Avaliação Horizontal
        for row in range(board.rows):
            row_array = [int(i) for i in list(grid[row,:])]
            for col in range(board.cols - 3):
                window = row_array[col:col+4]
                score += MinimaxAIPlayer.evaluate_board_parts(window, player, opponent, amount_of_pieces_to_win)

        # Avaliação Vertical
        for col in range(board.cols):
            col_array = [int(i) for i in list(grid[:,col])]
            for row in range(board.rows - 3):
                window = col_array[row:row+4]
                score += MinimaxAIPlayer.evaluate_board_parts(window, player, opponent, amount_of_pieces_to_win)

        # Avaliação Diagonal (Sentido \)
        for row in range(board.rows - 3):
            for col in range(board.cols - 3):
                window = [grid[row+i][col+i] for i in range(4)]
                score += MinimaxAIPlayer.evaluate_board_parts(window, player, opponent, amount_of_pieces_to_win)
        
        # Avaliação Diagonal (Sentido /)
        for row in range(3, board.rows):
            for col in range(board.cols - 3):
                window = [grid[row-i][col+i] for i in range(4)]
                score += MinimaxAIPlayer.evaluate_board_parts(window, player, opponent, amount_of_pieces_to_win)

        return score
