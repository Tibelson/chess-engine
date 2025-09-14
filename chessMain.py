# responsible for game state
import pygame as p
import chessEngine

p.init()
WIDTH = HEIGHT = 512

DIMENSION = 8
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
            elif e.type == p.MOUSEBUTTONDOWN:
                location = p.mouse.get_pos(x,y)
                x  = location[0] // SQ_SIZE
                y = location[1] // SQ_SIZE
                if square_selected == (x,y): #if i have clicked the same place twice clear the tuple and reset the click
                    square_selected = ()
                    playerClicks = []
                else:
                    square_selected = (x,y) #if not the same sqaure assign the new pos to (x,y) coordinates
                    playerClicks.append(square_selected) #update player click but this appends the current pos and the next pos to move
                if len(playerClicks) == 2: 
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

    
