import pygame 
import random 
import sys

pygame.init()

# varibles
WIDTH, HEIGHT = 600, 600
BABY_BLUE = (137,207,240)
BLACK = (0,0,0)
LIGHT_GREY = (211,211,211)
CARD_COLORS = [
    (255,100,100),  
    (100,255,100),
    (100,100,255),
    (255,255,100),
    (255,150,255),
    (150,255,255),
    (255,180,120),
    (180,120,255)
]

# create screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Python Memory Game")
FONT = pygame.font.Font(None,30)
SMALL_FONT = pygame.font.Font(None,30)

clock = pygame.time.Clock()

# functions
def draw_button (text,x,y,w,h): # button and over it text
    pygame.draw.rect(screen,LIGHT_GREY,(x,y,w,h))
    pygame.draw.rect(screen,BLACK,(x,y,w,h), 3)
    label = FONT.render(text, True, BLACK)
    screen.blit(label, (x + w/2 - label.get_width()//2,
                        y + h//2 - label.get_height()//2))
        
def choose_difficulty(): # Difficulty chose screen
    while True:
        screen.fill(BABY_BLUE)
        title = FONT.render("Choose your difficulty", True , BLACK)
        screen.blit(title, (WIDTH//2 - title.get_width()//2, 80))
        
        draw_button("Easy --> 2x2", 180, 170, 240, 60)
        draw_button("Medium --> 3x4", 180, 260, 240, 60)
        draw_button("Hard --> 4x4", 180, 350, 240 , 60)
        pygame.display.update()
        
        for event in pygame.event.get(): #cursor functionality
            if event.type == pygame.QUIT:
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = pygame.mouse.get_pos()
                if 180 <= x <= 420:
                    if 170 <= y <= 230:
                        return 2, 2
                    if 260 <= y <= 320:
                        return 3, 4
                    if 350 <= y <= 410:
                        return 4, 4 
                    
def create_board (rows, cols): #Create the game field            
        pairs = (rows * cols) // 2
        available_colors = CARD_COLORS[:pairs]
        values = available_colors * 2
        random.shuffle(values)
        board = []
        index = 0
        for r in range (rows): # add rows and columns
            row = []
            for c in range (cols):
                row.append(values[index])
                index += 1
            board.append (row)
        return board

def draw_board (board, revealed, rows, cols, score, lives, timer): # board and elements
    screen.fill(BABY_BLUE)
    hud = SMALL_FONT.render(f"Score {score}    Remaining Lives {lives}    Time {int(timer)}s", True, BLACK)
    screen.blit(hud, (20, 10))
    draw_button("Restart", 450, 5, 120, 40)
    # cards itself
    card_width = WIDTH // cols
    card_height = (HEIGHT - 60) // rows
    for r in range (rows):
        for c in range (cols):
            x = c * card_width
            y = r * card_height + 60
            if revealed [r][c]:
                pygame.draw.rect(screen, board[r][c], (x,y,card_width,card_height))
            else:
                pygame.draw.rect(screen,LIGHT_GREY,(x, y, card_width, card_height))
            pygame.draw.rect(screen,BLACK,(x,y,card_width,card_height),3)
    pygame.display.update()

def post_game_menu (win,score): # after game over
    while True:
        screen.fill(BABY_BLUE)
        if win:
            msg = FONT.render(f"You Win! Your Score is {score}", True, BLACK)
        else:
            msg = FONT.render("Lost! Wanna try again?", True, BLACK)
        screen.blit(msg, (WIDTH //2 - msg.get_width()//2 , 150))
        
        draw_button("Try Again", 180, 300, 240, 60)
        draw_button("Change Difficulty", 180, 400, 240, 60)
        pygame.display.update()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                x,y = pygame.mouse.get_pos()
                if 180 <= x <= 420:
                    if 300 <= y <= 360:
                        return "again"
                    if 400 <= y <= 460:
                        return "difficulty"

def main(): # main game
     while True:
        rows, cols = choose_difficulty()
        while True:
            board = create_board(rows,cols)
            revealed = [[False] * cols for i in range (rows)] # all cards flipped down
            first = None # user chosen card
            second_choice = None # Second user chosen card
            
            score = 0 
            lives = 5
            start_time = pygame.time.get_ticks()
            waiting = False
            wait_start = 0
            running = True
            win = False
            restart = False 
            while running : 
                timer = (pygame.time.get_ticks() - start_time) / 1000
                draw_board(board, revealed, rows, cols, score, lives, timer)
                if waiting:
                    if pygame.time.get_ticks() - wait_start > 1000:
                        r1 , c1 = first
                        r2 , c2 = second_choice
                        # if cards doesnt match
                        if board[r1][c1] != board[r2][c2]: # --> match 
                            revealed[r1][c1] = False
                            revealed[r2][c2] = False
                            lives -= 1
                        else:
                            score += 1
                        first = None
                        second_choice = None
                        waiting = False
                        draw_board(board, revealed, rows, cols, score, lives, timer)
                        pygame.display.update()
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()
                        
                    if waiting:
                        continue
                    
                    if event.type == pygame.MOUSEBUTTONDOWN: # return us to beginning (restart)
                        x,y = pygame.mouse.get_pos()
                        if 450 <= x <= 570 and 5 <= y <= 45:
                            restart = True
                            running = False
                            break
                        if y > 60:
                            card_width = WIDTH // cols
                            card_height = (HEIGHT - 60) // rows
                            
                            col = x // card_width
                            row = (y - 60) // card_height
                            
                            if not revealed[row][col]:
                                # prevent clicking the same card twice
                                if first is not None and (row, col) == first:
                                    continue
                                revealed[row][col] = True
                                if first is None:
                                    first = (row,col)
                                else:
                                    second_choice = (row,col)
                                    waiting = True
                                    wait_start = pygame.time.get_ticks()
                                    
                if not waiting and all(all(x for x in row) for row in revealed): # check if all are matched
                    win = True
                    running = False
                if lives <= 0:
                    win = False
                    running = False
            if restart:
                break
            choice = post_game_menu(win, score)
            if choice == "again":
                continue
            elif choice == "difficulty":
                break
main()
