# storing. the info about the state and determining valid moves
class GameState():
    def __init__(self):
        self.board = [
            ["bR", "bN", "bB", "bQ", "bK", "bB", "bN", "bR"],
            ["bp", "bp", "bp", "bp", "bp", "bp", "bp", "bp"],
            ["--", "--", "--", "--", "--", "--", "--", "--"],
            ["--", "--", "--", "--", "--", "--", "--", "--"],
            ["--", "--", "--", "--", "--", "--", "--", "--"],
            ["--", "--", "--", "--", "--", "--", "--", "--"],
            ["wp", "wp", "wp", "wp", "wp", "wp", "wp", "wp"],
            ["wR", "wN", "wB", "wQ", "wK", "wB", "wN", "wR"]
        ]

        self.whiteToMove = True
        self.moveLog = []
    
    def makeMove(self, move):
        self.board[move.startRow][move.startCol] = "--"
        self.board[move.endRow][move.endCol] = move.pieceMoved
        self.moveLog.append(move)
        self.whiteToMove = not self.whiteToMove

    def undoMove(self):
        if len(self.moveLog) != 0:
            move = self.moveLog.pop()
            self.board[move.startRow][move.startCol] = move.pieceMoved
            self.board[move.endRow][move.endCol] = move.pieceCaptured
            self.whiteToMove = not self.whiteToMove

    def getAllPossibleMoves(self):
        moves = []
        for r in range(len(self.board)):
            for c in range(len(self.board[r])):
                turn = self.board[r][c][0]
                if turn == ("w" if self.whiteToMove else "b"):
                    piece = self.board[r][c][1]
                    if piece == "p":
                        self.getPawnMoves(r, c, moves)
                    elif piece == "r":
                        self.getRookMoves(r, c, moves)
                    elif piece == "n":
                        self.getKnightMoves(r, c, moves)
                    elif piece == "b":
                        self.getBishopMoves(r, c, moves)
                    elif piece == "q":
                        self.getQueenMoves(r, c, moves)
                    elif piece == "k":
                        self.getKingMoves(r, c, moves)
                else:
                    self.getPieceMoves(r, c, moves)
        return moves
    def getPawnMoves(self, r, c, moves):
        pass
    def getRookMoves(self, r, c, moves):
        pass
    def getKnightMoves(self, r, c, moves):
        pass
    def getBishopMoves(self, r, c, moves):
        pass
    
    def getQueenMoves(self, r, c, moves):
        pass
        
    class Move():   

        ranksToRows = {"1": 7, "2" :6, "3":5, "4":4, "5":3, "6":2, "7":1, "8": 0}

        rowsToRanks = {v : k for k,v in ranksToRows.items()}

        filesToCols = {"a":0, "b":1, "c":2, "d":3, "e":4, "f":5, "g":6, "h":7}

        colsToFiles = {v:k for k, v in filesToCols.items()}        
        def __init__(self, startSq, endSq, board):
            self.startRow = startSq[0]
            self.startCol = startSq[1]
            self.endRow = endSq[0]
            self.endCol = endSq[1]
            self.pieceMoved = board[self.startRow][self.startCol]
            self.pieceCaptured = board[self.endRow][self.endCol]

        def getchessNotation(self):
            return self.getRankFile(self.startRow, self.startCol) + self.getRankFile(self.endRow, self.endCol)
        
        def getRankFile(self, r, c):
            return self.colsToFiles[c] + self.rowsToRanks[r]

        def getPieceMoves(self, r, c, moves):
            piece = self.board[r][c]
            if piece == "--":
                return
