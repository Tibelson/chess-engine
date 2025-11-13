# responsible for game state
import pygame as p
import chessEngine

p.init()
WIDTH = HEIGHT = 512
DIMENSION = 8
gs = chessEngine.GameState()
validMoves = gs.getValidMoves()
SQ_SIZE = HEIGHT // DIMENSION
MAX_FPS = 15
IMAGES = {}

def loadImages():
    pieces = ["wp", "wR", "wN", "wB", "wK", "wQ", "bp", "bR", "bN", "bB", "bK", "bQ"]
    for piece in pieces:
        IMAGES[piece] = p.image.load("images/" + piece + ".png")
'''
Handles the inputs and sate of the board
'''
def main():
    p.init()
    screen = p.display.set_mode((WIDTH, HEIGHT))
    clock = p.time.Clock()
    screen.fill(p.Color("white"))
    gs = chessEngine.GameState()
    loadImages()
    # print(gs.board)
    running = True
    square_selected= ()
    playerClicks = []


    while running:
        for e in p.event.get():
            if e.type == p.QUIT:
                running = False
            elif e.type == p.KEYDOWN:
                if e.key == p.K_z:
                    gs.undoMove()
                # moveMade = True
            elif e.type == p.MOUSEBUTTONDOWN:
                location = p.mouse.get_pos()
                col = location[0] // SQ_SIZE
                row = location[1] // SQ_SIZE
                # use (row, col) ordering to match board[row][col]
                if square_selected == (row, col):  # clicked same square twice -> reset selection
                    square_selected = ()
                    playerClicks = []
                else:
                    square_selected = (row, col)  # (row, col)
                    playerClicks.append(square_selected)
                if len(playerClicks) == 2:
                    move = chessEngine.GameState.Move(playerClicks[0], playerClicks[1], gs.board)
                    print(move.getchessNotation())
                    gs.makeMove(move)
                    square_selected = ()
                    playerClicks = []

            elif e.type == p.KEYDOWN:
                pass



        drawGameState(screen, gs)
        clock.tick(MAX_FPS)
        p.display.flip()

'''
Responsible for the images and drawing of the board
'''
def drawGameState(screen, gs):
    drawBoard(screen) #draw sqaures on board
    drawPieces(screen, gs.board) #draw pieces on board

def drawBoard(screen):
    colors = [p.Color("grey"), p.Color("dark green")]
    for r in range(DIMENSION):
        for c in range(DIMENSION):
            if (r+c) % 2 == 0:
                color = colors[0]
            else:
                color = colors[1]
            # color = colors[((r+c) % 2)]
            p.draw.rect(screen, color, p.Rect(c*SQ_SIZE, r*SQ_SIZE, SQ_SIZE, SQ_SIZE))

def drawPieces(screen, board):
    for r in range(DIMENSION):
        for c in range(DIMENSION):
            piece = board[r][c]
            if piece != "--":
                screen.blit(IMAGES[piece], p.Rect(c*SQ_SIZE,r*SQ_SIZE, SQ_SIZE, SQ_SIZE))
    
if __name__ == "__main__":
    main()

    
