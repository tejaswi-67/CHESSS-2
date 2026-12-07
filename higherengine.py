import chess
#computer is black and human is white
#black is negative and white is positive

PIECE_VALUES = {
    chess.PAWN: -100,
    chess.KNIGHT: -300,
    chess.BISHOP: -300,
    chess.ROOK: -500,
    chess.QUEEN: -900,
    chess.KING: -99999
}

piece_square_tables = {
    chess.PAWN:[
        0,0,0,0,0,0,0,0, #cant exist 
        -5,-10,-10,20,20,-10,-10,-5, #opening
        -5,-10,-10,0,0,-10,-10,-5, #moving foward
        0,0,0,-20,-20,0,0,0, #center control
        -5,-5,-10,-25,-25,-10,-5,-5, #enemy territory
        -10,-10,-20,-30,-30,-20,-10,-10, #enemy plus score boost 
        -50,-50,-50,-50,-50,-50,-50,-50, #promotion almost
        0,0,0,0,0,0,0,0 #promoted 
    ],
    chess.KNIGHT:[
       50,40,20,20,20,20,40,50,
       50,30,10,10,10,10,30,50,
       50,30,10,10,10,10,30,50,
       50,10,-15,-15,-15,-15,10,50,
       50,10,-15,-20,-20,-15,10,50,
       50,-5,-20,-25,-25,-20,-5,50,
       50,-10,-20,-30,-30,-20,-10,50,
       50,50,50,50,50,50,50,50
    ],
    chess.BISHOP:[
        20,20,20,20,20,20,20,20,
        10,-15,-10,-10,-10,-10,-15,10,
        10,-15,-10,-10,-10,-10,-15,10,
        10,-15,-10,-10,-10,-10,-15,10,
        10,5,5,5,5,5,5,10,
        10,10,10,10,10,10,10,10,
        10,10,10,10,10,10,10,10,
        20,20,20,20,20,20,20,20
    ],
    chess.ROOK:[
        10,-5,0,0,0,0,-5,10,
        10,-5,-5,-5,-5,-5,-5,10,
        10,5,5,5,5,5,5,10,
        10,5,5,5,5,5,5,10,
        10,5,5,5,5,5,5,10,
        10,5,5,5,5,5,5,10,
        10,-10,-10,-10,-10,-10,-10,10,
        10,-5,0,0,0,0,-5,10
    ],
    chess.QUEEN: [
        20, 10, 10,  5,  5, 10, 10, 20,
        10,  0, -5, -5, -5, -5,  0, 10,
        10,  0, -5, -5, -5, -5,  0, 10,
         5,  0, -5, -5, -5, -5,  0,  5,
         5,  5,  5,  5,  5,  5,  5,  5,
        10, 10, 10, 10, 10, 10, 10, 10,
        10, 10, 10, 10, 10, 10, 10, 10,
        20, 20, 20, 20, 20, 20, 20, 20
    ],
    chess.KING: [
        -20, -30, -10,  0,  0, -10, -30, -20,
         20,  20,  10, 10, 10,  10,  20,  20,
         20,  30,  30, 30, 30,  30,  30,  20,
         30,  40,  40, 50, 50,  40,  40,  30,
         40,  50,  50, 50, 50,  50,  50,  40,
         40,  50,  50, 50, 50,  50,  50,  40,
         40,  50,  50, 50, 50,  50,  50,  40,
         40,  50,  50, 50, 50,  50,  50,  40]
}
class EVALUATION:
    def __init__(self, board):
        self.board = board

    def terminal_state(self):
        if self.board.is_checkmate():
            if self.board.turn == chess.WHITE:
                return -99999  # Black wins
            else:
                return 99999   # White wins
        elif self.board.is_stalemate() or self.board.is_insufficient_material() or self.board.can_claim_draw():
            return 0  # Draw
        else:
            return None  # Not a terminal state

    def evaluate(self):
        score = 0
        for square in chess.SQUARES:
            piece = self.board.piece_at(square)
            if piece is not None and piece.color == chess.BLACK:  
                score += PIECE_VALUES[piece.piece_type]+ piece_square_tables[piece.piece_type][square] 
            elif piece is not None and piece.color == chess.WHITE:
                score -= PIECE_VALUES[piece.piece_type]+ piece_square_tables[piece.piece_type][square]
        return score

class search:
    def __init__(self,board):
        self.board = board
        self.evaluate(board)

    def 