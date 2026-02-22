import random #For genereating random numbers
import sys #we'll use sys.exit to exit the game
import pygame
from pygame.locals import *    #Basic pygame imports
import os

def resource_path(relative_path):
    """Get absolute path to resource — works in dev and when bundled with PyInstaller."""
    base = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, relative_path)

#Global variables for the game
os.environ['SDL_VIDEO_CENTERED'] = '1'


#Global variables for the game
FPS = 32
GAME_WIDTH = 289
GAME_HEIGHT = 511
GROUNDY = int(GAME_HEIGHT * 0.8)
GAME_SPRITES = {}
GAME_SOUNDS = {} 

PLAYER = resource_path('gallery/sprites/bird.png')
BACKGROUND = resource_path('gallery/sprites/background.png')
PIPE = resource_path('gallery/sprites/pipe.png')

def welcomeScreen():
    """
    Shows welcome image on the screen
    """


    playerx =  int(GAME_WIDTH/5)
    playery = int((GAME_HEIGHT - GAME_SPRITES['player'].get_height())/2)
    messagex = int((GAME_WIDTH - GAME_SPRITES['message'].get_width())/2)
    messagey = int((GAME_HEIGHT - GAME_SPRITES['message'].get_height())/2)
    basex=0

    while True:
        for event in pygame.event.get():
            #if user clicks on cross button, close the game
            if event.type == QUIT or (event.type == KEYDOWN and event.key == K_ESCAPE):
                pygame.quit()
                sys.exit()

            #if the user presses space or up key, start the game for them
            elif event.type == KEYDOWN and (event.key == K_SPACE or event.key == K_UP):
                return 

        SCREEN.blit(GAME_SPRITES['background'], (0,0))
        SCREEN.blit(GAME_SPRITES['player'], (playerx, playery))
        SCREEN.blit(GAME_SPRITES['message'], (messagex, messagey))
        SCREEN.blit(GAME_SPRITES['base'], (basex, GROUNDY))
        pygame.display.update()
        FPSCLOCK.tick(FPS)
            

def mainGame():
    score=0
    playerx=int(GAME_WIDTH/5)
    playery=int(GAME_HEIGHT/2)
    basex = 0

    #create two pipes for blitting on screen
    newPipe1 = getRandomPipe()
    newPipe2 = getRandomPipe()

    #my list of upper pipes
    upperPipes = [
        {'x': GAME_WIDTH+200, 'y':newPipe1[0]['y']},            
        {'x': GAME_WIDTH+200+(GAME_WIDTH//2), 'y':newPipe2[0]['y']},
        
    ]

    #my list of lower pipes
    lowerPipes = [
        {'x': GAME_WIDTH+200, 'y':newPipe1[1]['y']},            
        {'x': GAME_WIDTH+200+(GAME_WIDTH//2), 'y':newPipe2[1]['y']},
        
    ]

    pipeVelX = -4

    playerVelY=-9
    playerMaxVelY=10
    playerMinVelY=-8
    playerAccY=1

    playerFlapAccv=-8 #velocity while flapping
    playerFlapped=False #it is true only when the bird is flapping

    while True:
        for event in pygame.event.get():
            if event.type == QUIT or (event.type == KEYDOWN and event.key == K_ESCAPE):
                pygame.quit()
                sys.exit()
            if event.type == KEYDOWN and (event.key == K_SPACE or event.key == K_UP):
                if playery>0:
                    playerVelY=playerFlapAccv
                    playerFlapped=True
                    GAME_SOUNDS['wing'].play()

        crashTest = isCollide(playerx, playery, upperPipes, lowerPipes) #this function will return true if the player is crashed
        if crashTest:
            return
        
        #check for score
        playerMidPos = playerx + GAME_SPRITES['player'].get_width()/2
        for pipe in upperPipes:
            pipeMidPos = pipe['x'] + GAME_SPRITES['pipe'][0].get_width()/2
            if pipeMidPos<= playerMidPos < pipeMidPos +4:
                score +=1
                print(f"Your score is {score}")
                GAME_SOUNDS['point'].play()


        if playerVelY < playerMaxVelY and not playerFlapped:
            playerVelY += playerAccY

        if playerFlapped:
            playerFlapped = False
        playerHeight = GAME_SPRITES['player'].get_height()
        playery = playery + min(playerVelY, GROUNDY - playery - playerHeight) 

        #move pipes to the left
        for upperPipe, lowerPipe in zip(upperPipes, lowerPipes):
            upperPipe['x'] += pipeVelX
            lowerPipe['x'] += pipeVelX

        #add a new pipe when the first is about to cross the leftmost part of the screen
        if 0<upperPipes[0]['x']<5:
            newpipe = getRandomPipe()
            upperPipes.append(newpipe[0])
            lowerPipes.append(newpipe[1])

        #if the pipe is out of the screen, remove it
        if upperPipes[0]['x'] < -GAME_SPRITES['pipe'][0].get_width():
            upperPipes.pop(0)
            lowerPipes.pop(0)

        #lets blit our sprites now
        SCREEN.blit(GAME_SPRITES['background'],(0,0))
        for upperPipe, lowerPipe in zip(upperPipes, lowerPipes):
            SCREEN.blit(GAME_SPRITES['pipe'][0], (upperPipe['x'], upperPipe['y']))
            SCREEN.blit(GAME_SPRITES['pipe'][1], (lowerPipe['x'], lowerPipe['y']))
        SCREEN.blit(GAME_SPRITES['base'], (basex, GROUNDY))
        SCREEN.blit(GAME_SPRITES['player'], (playerx, playery))
        myDigits = [int(x) for x in list(str(score))]
        width = 0
        for digit in myDigits:
            width += GAME_SPRITES['numbers'][digit].get_width()
        Xoffset = int((GAME_WIDTH - width)/2)

        for digit in myDigits:
            SCREEN.blit(GAME_SPRITES['numbers'][digit], (Xoffset, GAME_HEIGHT*0.12))
            Xoffset += GAME_SPRITES['numbers'][digit].get_width()
        pygame.display.update()
        FPSCLOCK.tick(FPS)

def isCollide(playerx, playery, upperPipes, lowerPipes):
    playerHeight = GAME_SPRITES['player'].get_height()
    if playery + playerHeight >= GROUNDY or playery < 0:
        GAME_SOUNDS['hit'].play()
        return True

    for pipe in upperPipes:
        pipeHeight = GAME_SPRITES['pipe'][0].get_height()
        if(playery < pipeHeight + pipe['y'] and abs(playerx - pipe['x']) < GAME_SPRITES['pipe'][0].get_width()):
            GAME_SOUNDS['hit'].play()
            return True

    for pipe in lowerPipes:
        if (playery + GAME_SPRITES['player'].get_height() > pipe['y']) and abs(playerx - pipe['x']) < GAME_SPRITES['pipe'][0].get_width():
            GAME_SOUNDS['hit'].play()
            return True
    return False

def getRandomPipe():
    pipeHeight = GAME_SPRITES['pipe'][0].get_height()

    gap = 150   # vertical gap the bird flies through

    # gap_top = Y coordinate where the gap opening begins (= bottom edge of upper pipe)
    # Must leave room: upper pipe needs some visible portion (gap_top > 60)
    # Lower pipe top = gap_top + gap, bottom = gap_top + gap + pipeHeight (must be > GROUNDY)
    min_gap_top = 80
    max_gap_top = GROUNDY - gap - 40

    gap_top = random.randint(min_gap_top, max_gap_top)

    pipeX = GAME_WIDTH + 10

    upper_y = gap_top - pipeHeight   # negative: pipe hangs from ceiling, only bottom is visible
    lower_y = gap_top + gap          # lower pipe top; bottom = lower_y + pipeHeight (past GROUNDY)

    return [
        {'x': pipeX, 'y': upper_y},   # upper pipe (hangs from top)
        {'x': pipeX, 'y': lower_y}    # lower pipe (rises from ground)
    ]

if __name__ == "__main__":
    # This will be the main point from whre our game will start

    pygame.init() #initializes all pygame modules
    pygame.mixer.init()
    SCREEN = pygame.display.set_mode((GAME_WIDTH, GAME_HEIGHT))
    FPSCLOCK = pygame.time.Clock()
    pygame.display.set_caption('Flappy Bird by Ekank')
    NUM_W, NUM_H = 36, 50
    GAME_SPRITES['numbers'] = tuple(
        pygame.transform.scale(
            pygame.image.load(resource_path(f'gallery/sprites/{i}.png')).convert_alpha(),
            (NUM_W, NUM_H)
        )
        for i in range(10)
    )

    msg_raw = pygame.image.load(resource_path('gallery/sprites/message.png')).convert_alpha()
    # Scale message to ~75% of game width, keep aspect ratio
    msg_w = int(GAME_WIDTH * 0.75)
    msg_h = int(msg_raw.get_height() * msg_w / msg_raw.get_width())
    GAME_SPRITES['message'] = pygame.transform.scale(msg_raw, (msg_w, msg_h))
    base = pygame.image.load(resource_path('gallery/sprites/base.png')).convert_alpha()
    GAME_SPRITES['base'] = pygame.transform.scale(base, (GAME_WIDTH, int(GAME_HEIGHT*0.2)))
    pipe_img = pygame.image.load(PIPE).convert_alpha()
    pipe_img = pygame.transform.scale(pipe_img, (52, GAME_HEIGHT//2))

    GAME_SPRITES['pipe'] = (
    pygame.transform.rotate(pipe_img, 180),
    pipe_img
    )

    #Game sounds
    try:
     GAME_SOUNDS['die']=pygame.mixer.Sound(resource_path('gallery/audio/die.mp3'))
     GAME_SOUNDS['hit']=pygame.mixer.Sound(resource_path('gallery/audio/hit.mp3'))
     GAME_SOUNDS['point']=pygame.mixer.Sound(resource_path('gallery/audio/point.mp3'))
     GAME_SOUNDS['swoosh']=pygame.mixer.Sound(resource_path('gallery/audio/swoosh.mp3'))
     GAME_SOUNDS['wing']=pygame.mixer.Sound(resource_path('gallery/audio/wing.mp3'))
    except:
     print("Audio not working. Running without sound.")
     GAME_SOUNDS = {}

    bg = pygame.image.load(BACKGROUND).convert()
    GAME_SPRITES['background'] = pygame.transform.scale(bg, (GAME_WIDTH, GAME_HEIGHT))
    bird = pygame.image.load(PLAYER).convert_alpha()
    GAME_SPRITES['player'] = pygame.transform.scale(bird, (60, 45))

    while True:
        welcomeScreen() #shows welcome screen to the user until he presses the button
        mainGame() #this is the main game function