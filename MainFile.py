# import any necessary modules required to run the game.
import pygame, sys
from pygame.locals import *
from Loading import *
from Dialogue import *

# make sure pygame is initialized, otherwise the game will not function.
pygame.init()
clock = pygame.time.Clock()

#Creating the Window
#this sets the size and orientation of the window upon first opening.
WINDOWWIDTH = 1250
WINDOWHEIGHT = 750

OldWW = 1250
OldWH = 750

# set up the general game window
gameSurface = pygame.display.set_mode((WINDOWWIDTH,WINDOWHEIGHT), pygame.RESIZABLE)
windowSurface = pygame.Surface((1250, 750)) #the sizing of the window that opens
pygame.display.set_caption('Escape RCH') # the title of the game window


#Primary buttons used for movement along the game
Green_right = pygame.Rect(1150,250,100,100)
Green_left = pygame.Rect(0,250,100,100)
Green_down = pygame.Rect(575,650,100,100)
Green_up = pygame.Rect(575,0,100,100)

#Extra buttons incase there is more than one place you can enter on one side
Green_left2 = pygame.Rect(0,500,100,100)
Green_leftcentre = pygame.Rect(0, 325,100,100)
Green_right2 = pygame.Rect(1150,500,100,100)
Green_rightcentre = pygame.Rect(1150, 325,100,100)

# compile all the buttons in a list to ensure it can be scaled
GreenButtons = [Green_right, Green_left, Green_down, Green_up, Green_left2, Green_leftcentre, Green_right2, Green_right2]

#Interaction Buttons
# use these to interact with each npc by clicking
SketchyGuyButton = pygame.Rect(700, 225, 150, 400)
VendingMachineButton = pygame.Rect(0, 200, 250, 550)
UseVendingMachineButton = pygame.Rect(318, 100, 600, 600)
Room101Button = pygame.Rect(504,275,64,120)
TiredKidButton = pygame.Rect(800, 400, 200, 100)
IttisakButton = pygame.Rect(150, 275, 125, 400)

#Dialogue Buttons
DialogueBox = pygame.Rect(475, 450, 600, 300)
DialogueBox.midtop = (625,450)
DiaL1 = pygame.Rect(425,550,200,100)
DiaR1 = pygame.Rect(700,550,200,100)

# create lists to compile all the dialogue buttons together
DialogueButtons = [DialogueBox, DiaL1, DiaR1]
DialogueButtonsAlt = [DialogueBox, DiaL1, DiaR1]

SketchyDialogueBox = pygame.Rect(0, 450, 600, 300) #Rect representing Button or dialogue box for Skethy Guy
SketchyDia_A = pygame.Rect(0,575,600,39)# Rect of Button for A in multiple Choice
SketchyDia_B = pygame.Rect(0,615,600,39)# Rect of Button for B in multiple Choice
SketchyDialogueButtons = [SketchyDialogueBox,SketchyDia_A,SketchyDia_B] # list compiled of Dialogue buttons

#Kamkar Dialogue Buttons
KamkarDialogueA = pygame.Rect(355,535,300,39)
KamkarDialogueB = pygame.Rect(355,590,300,39)
KamkarDialogueC = pygame.Rect(355,645,300,39)

KeyButton = pygame.Rect(220,420, 100, 100)

#Colours
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

# Fonts (Mainly just for title screen stuff right now)
basicFont = pygame.font.SysFont(None, 48)
MapFont = pygame.font.SysFont(None, 24)
TitleFont = pygame.font.SysFont(None, 100)

Title_text = TitleFont.render('Escape RCH', True, RED, BLACK)
Title_rect = Title_text.get_rect(center=(WINDOWWIDTH/2,WINDOWHEIGHT/5))

play_text = basicFont.render('Play', True, WHITE, BLACK) #creates text object
play_textRect = play_text.get_rect(center=(WINDOWWIDTH/2,WINDOWHEIGHT/2))

Instruction_text = basicFont.render('How to Play', True, WHITE, BLACK)
Instruction_rect = Instruction_text.get_rect(center = (WINDOWWIDTH/2, (WINDOWHEIGHT/(5/3))))

current_screen = 'Start_Screen'
map = None
Monster = False
Money = False
Keys = False

TiredKid = False

Blocked = True
Acid = True
Pendar = True

# a loop that continues while the window is open
while True:
    for event in pygame.event.get():
        # function for quitting the game
        if event.type == QUIT:
            pygame.quit()
            sys.exit() 
        if event.type == KEYUP:
            if event.key == K_ESCAPE:
                pygame.quit()
                sys.exit()
            
        if event.type == MOUSEBUTTONUP:
            MouseX = event.pos[0] * (1250 / gameSurface.get_width())
            MouseY = event.pos[1] * (750 / gameSurface.get_height())

            if current_screen == 'Start_Screen':
                if play_textRect.collidepoint((MouseX, MouseY)):
                    current_screen = 'VitelliClass'
                    
                elif Instruction_rect.collidepoint((MouseX, MouseY)):
                    current_screen = 'InstructionsPage'
            
            elif current_screen == 'InstructionsPage':
                if backbutton.collidepoint((MouseX, MouseY)):
                    current_screen = 'Start_Screen'
            
            elif current_screen == 'VitelliClass':
                if Green_down.collidepoint((MouseX, MouseY)):
                    current_screen = 'Outside103105'
                    map = 0
            
            elif current_screen == 'Outside103105':
                if Green_up.collidepoint((MouseX, MouseY)):
                    if Pendar == True:
                        current_screen = 'CentreRoomPendar'
                    else:
                        current_screen = 'CentreRoom'
                    map = 4

                elif Green_left.collidepoint((MouseX, MouseY)):
                    current_screen = '105Hallway'
                    map = 3

                elif Green_right.collidepoint((MouseX, MouseY)):
                    current_screen = '103Hallway'
                    map = 2

                elif Green_left2.collidepoint((MouseX, MouseY)):
                    current_screen = 'TiredKidClass'
                    map = 1
                
            elif current_screen == 'TiredKidClass':
                if Green_down.collidepoint((MouseX, MouseY)):
                    current_screen = 'Outside103105'
                    map = 0
                elif TiredKidButton.collidepoint((MouseX, MouseY)):
                    current_screen = 'TiredKidSad'
                    D = 0

            elif current_screen == 'TiredKidSad':
                if TiredKid == False:
                    if DialogueButtonsAlt[1].collidepoint((MouseX, MouseY)) and D == 2:
                        D = 3
                    elif DialogueButtonsAlt[0].collidepoint((MouseX, MouseY)) and D == 3:
                            D = 2
                    elif DialogueButtonsAlt[2].collidepoint((MouseX, MouseY)) and D == 2:
                        D = 4

                    elif DialogueButtonsAlt[0].collidepoint((MouseX, MouseY)) and D != 2 and D != 3 and D!=6:
                        D +=1

                    elif (not DialogueButtonsAlt[0].collidepoint((MouseX, MouseY)) and event.button == 1) or (DialogueButtonsAlt[0].collidepoint((MouseX, MouseY)) and D == 6):
                        if D == 6:
                            TiredKid = True
                        current_screen = 'TiredKidClass'
                else:
                    if DialogueButtonsAlt[1].collidepoint((MouseX, MouseY)) and D == 0 and Monster == True:
                        D = 1
                        current_screen = 'TiredKidHappy'
                        Pendar = False
                    elif DialogueButtonsAlt[1].collidepoint((MouseX, MouseY)) and D == 0 and Monster == False:
                        D = 3
                    elif DialogueButtonsAlt[2].collidepoint((MouseX, MouseY)) and D == 0:
                        D = 2
                    elif (not DialogueButtonsAlt[0].collidepoint((MouseX, MouseY))) or (DialogueButtonsAlt[0].collidepoint((MouseX, MouseY)) and D!=0):
                        current_screen = 'TiredKidClass'

            elif current_screen == 'TiredKidHappy':
                if (not DialogueButtonsAlt[0].collidepoint((MouseX, MouseY))) or (DialogueButtonsAlt[0].collidepoint((MouseX, MouseY)) and D!=0):
                    current_screen = 'TiredKidClass'

            elif current_screen == '103Hallway':
                if Green_leftcentre.collidepoint((MouseX, MouseY)):
                    current_screen = 'Outside103105'
                    map = 0

                elif Green_rightcentre.collidepoint((MouseX, MouseY)):
                    current_screen = 'Elevator'

                elif SketchyGuyButton.collidepoint((MouseX, MouseY)):
                    current_screen = 'SketchyGuy'
                    D_Sketchy = 0 # Represents Index of dialogue for Sketchy Guy that is blitted onto the screen

                elif VendingMachineButton.collidepoint((MouseX, MouseY)):
                    current_screen = 'VendingMachine'
                    D_Vending = 'No_D' # Variable is used to set dialogue when interacting with vending machine, when vending machine is clicked, will become number to index the vending machine dialogue list, when string signals not to blit dialogue -H.W.
        
            elif current_screen == 'VendingMachine':
                if UseVendingMachineButton.collidepoint((MouseX, MouseY)) and Money == False and D_Vending == 'No_D':
                    D_Vending = 1 #tells player they need money -H.W.
                elif UseVendingMachineButton.collidepoint((MouseX, MouseY)) and Money == False  and D_Vending == 1:
                    D_Vending = "No_D" # Returns player to vending machine -H.W.
                elif UseVendingMachineButton.collidepoint((MouseX, MouseY)) and Money == True and D_Vending == 'No_D':
                    D_Vending = 0 #tells player got the monster -H.W.
                    Monster = True
                elif UseVendingMachineButton.collidepoint((MouseX, MouseY)) and Money == True and D_Vending == 0:
                    D_Vending = "No_D" # Returns player to vending machine -H.W.
                
                elif Green_leftcentre.collidepoint((MouseX, MouseY)):
                    current_screen = '103Hallway'
                    map = 2

            elif current_screen == 'Elevator':
                if Green_leftcentre.collidepoint((MouseX, MouseY)):
                    current_screen = '103Hallway'
                    map = 2

            elif current_screen == 'SketchyGuy':
                if SketchyDialogueButtons[0].collidepoint((MouseX, MouseY)) and D_Sketchy == 0: #The Main dialogue button collides with the mouse and it is the first dialogue of Sketchy Guy -H.W.
                    D_Sketchy = 1 # The Index is changed so the second dialogue option is blitted -H.W.
                elif SketchyDialogueButtons[1].collidepoint((MouseX, MouseY)) and D_Sketchy == 1: #Option A is clicked, at the second dialogue image -H.W.
                    D_Sketchy = 2 #Moves to the next dialogue -H.W.
                elif SketchyDialogueButtons[2].collidepoint((MouseX, MouseY)) and D_Sketchy == 1: #Option B is clicked, at the second dialogue image -H.W.
                    D_Sketchy = 3 #Moves to the next dialogue -H.W.
                elif SketchyDialogueButtons[0].collidepoint((MouseX, MouseY)) and D_Sketchy == 2: #continues with option A dialogue -H.W.
                    D_Sketchy = 4 #Moves to the next dialogue -H.W.
                elif SketchyDialogueButtons[0].collidepoint((MouseX, MouseY)) and D_Sketchy == 3: #Continues with option B dialogue -H.W.
                    D_Sketchy = 1 #Returns to question -H.W.
                elif SketchyDialogueButtons[0].collidepoint((MouseX, MouseY)) and D_Sketchy == 4: #Continues with Dialogue, Player takes money -H.W.
                    current_screen = '103Hallway' #Returns to the hallway -H.W.
                    Money = True #Player has money now -H.W.
                
                elif event.type == MOUSEBUTTONUP and event.button == 1:
                    current_screen = '103Hallway'
                    map = 2

            elif current_screen == '105Hallway':
                if Green_rightcentre.collidepoint((MouseX, MouseY)):
                    current_screen = 'Outside103105'
                    map = 0
            
            elif current_screen == 'CentreRoom':
                if Green_leftcentre.collidepoint((MouseX, MouseY)):
                    current_screen = 'Centre1315'
                    map = 5
                    
                elif Green_rightcentre.collidepoint((MouseX, MouseY)):
                    current_screen = 'Centre1012'
                    map = 6

            elif current_screen == 'CentreRoomPendar':
                if event.type == MOUSEBUTTONUP and event.button == 1:
                    current_screen = 'Outside103105'

            elif current_screen == 'Centre1315':
                if Green_up.collidepoint((MouseX, MouseY)):
                    current_screen = 'Outside103105'
                    map = 0
                    
                elif Green_leftcentre.collidepoint((MouseX, MouseY)):
                    current_screen = '103Hallway'
                    map = 2

                elif Green_rightcentre.collidepoint((MouseX, MouseY)):
                    current_screen = '105Hallway'
                    map = 3

                elif Green_down.collidepoint((MouseX, MouseY)):
                    current_screen = 'CentreRoom'
                    map = 4
                
            elif current_screen == 'Centre1012': 
                if Green_leftcentre.collidepoint((MouseX, MouseY)): 
                    current_screen = 'Hallway110' 
                    map = 10
                    
                elif Green_rightcentre.collidepoint((MouseX, MouseY)): 
                    if Blocked == True and Acid == True:
                        current_screen = 'Hallway112BlockedAcid'
                    elif Acid == True:
                        current_screen = 'Hallway112Acid'
                    else:
                        current_screen = 'Hallway112' 
                    map = 11

                elif Green_up.collidepoint((MouseX, MouseY)): 
                    current_screen = 'Outside110112' 
                    map = 9
                    
                elif Green_down.collidepoint((MouseX, MouseY)): 
                    current_screen = 'CentreRoom'
                    map = 4
                    
            elif current_screen == 'Outside110112':
                if Green_right.collidepoint((MouseX, MouseY)):
                    current_screen = 'Hallway110'
                    map = 10
                
                elif Green_left.collidepoint((MouseX, MouseY)): 
                    if Blocked == True and Acid == True:
                        current_screen = 'Hallway112BlockedAcid'
                    elif Acid == True:
                        current_screen = 'Hallway112Acid'
                    else:
                        current_screen = 'Hallway112' 
                    map = 11
                    
                elif Green_up.collidepoint((MouseX, MouseY)):
                    current_screen = 'CentreRoom'
                    map = 4
                    
                elif Green_right2.collidepoint((MouseX, MouseY)):
                    if Blocked == True:
                        current_screen = 'Classroom110Ittisak'
                    else:
                        current_screen = 'Classroom110'
                    map = 7
                
                elif Green_left2.collidepoint((MouseX, MouseY)): 
                    current_screen = 'Classroom112'
                    map = 8

            elif current_screen == 'Classroom110' or current_screen == 'Classroom110Ittisak':
                if Green_down.collidepoint((MouseX, MouseY)):
                    current_screen = 'Outside110112'
                    map = 9
                elif IttisakButton.collidepoint((MouseX, MouseY)) and Blocked == True:
                    current_screen = 'Ittisak'

            elif current_screen == 'Ittisak':
                if event.type == MOUSEBUTTONUP and event.button == 1:
                    current_screen = 'Classroom110Ittisak'
                    map = 7
                    
            elif current_screen == 'Classroom112':
                if Green_down.collidepoint((MouseX, MouseY)):
                    current_screen = 'Outside110112'
                    map = 9

            elif current_screen == 'Hallway110':
                if Green_leftcentre.collidepoint((MouseX, MouseY)):
                    current_screen = 'Outside110112'
                    map = 9
            
            elif current_screen == 'Hallway112' or current_screen == 'Hallway112BlockedAcid' or current_screen == 'Hallway112Acid':
                if Green_rightcentre.collidepoint((MouseX, MouseY)):
                    current_screen = 'Outside110112'
                    map = 9
                elif current_screen == 'Hallway112' and Room101Button.collidepoint((MouseX, MouseY)):
                    current_screen = 'Room101'
                    KamkarIndex = "Kamkar101"
                    KamkarBGIndex = 0
                    KamkarMode = "dia"
                    KamkarDia = 0
                    Correct = 0
                    map = 12

            elif current_screen == 'Room101': #Screen is in room 101 - H.W.
                if KamkarMode == 'dia' and KamkarDia == 0 and DialogueButtonsAlt[0].collidepoint((MouseX, MouseY)): #Changes Kamkars dialogue when clicked -H.W.
                    KamkarDia = 1 #changes to the second kamkar dialogue -H.W.
                elif KamkarMode == 'dia' and KamkarDia == 1 and DialogueButtonsAlt[0].collidepoint((MouseX, MouseY)): #changes from dialogue to questions -H.W.
                    KamkarMode = 'ques'
                    KamkarDia = 0

                if Correct <=4 and KamkarMode == 'ques': #Checks player is in quiz mode -H.W.
                    if KamkarDia == 0: #Player at first question -H.W.
                        if KamkarDialogueA.collidepoint((MouseX, MouseY)): #Player selects option A -H.W.
                            KamkarIndex = "KamkarWrong" #Changes background to wrong answer -H.W.
                            KamkarBGIndex = Correct # Changes background to the shadowed Kamkar at thr right position
                            KamkarDia = 1 #Moves to the next question -H.W.
                        elif KamkarDialogueB.collidepoint((MouseX, MouseY)): #Player selects option B -H.W.
                            KamkarIndex = "KamkarRight" #Changes background to right answer -H.W.
                            KamkarBGIndex = Correct # Changes background to the shadowed Kamkar at thr right position
                            KamkarDia = 1 #Moves to the next question -H.W.
                            Correct += 1 #Increases correct answers -H.W.
                        elif KamkarDialogueC.collidepoint((MouseX, MouseY)): #Player selects option C -H.W.
                            KamkarIndex = "KamkarWrong" #Changes background to wrong answer -H.W.
                            KamkarBGIndex = Correct # Changes background to the shadowed Kamkar at thr right position
                            KamkarDia = 1 #Moves to the next question -H.W.

                    elif KamkarDia == 1: #Player at second question -H.W.
                        if KamkarDialogueA.collidepoint((MouseX, MouseY)): #Player selects option A -H.W.
                            KamkarIndex = "KamkarRight" #Changes background to wrong answer -H.W.
                            KamkarBGIndex = Correct # Changes background to the shadowed Kamkar at thr right position
                            KamkarDia = 2 #Moves to the next question -H.W.
                            Correct += 1
                        elif KamkarDialogueB.collidepoint((MouseX, MouseY)): #Player selects option B -H.W.
                            KamkarIndex = "KamkarWrong" #Changes background to right answer -H.W.
                            KamkarBGIndex = Correct # Changes background to the shadowed Kamkar at thr right position
                            KamkarDia = 2 #Moves to the next question -H.W.
                        elif KamkarDialogueC.collidepoint((MouseX, MouseY)): #Player selects option C -H.W.
                            KamkarIndex = "KamkarWrong" #Changes background to wrong answer -H.W.
                            KamkarBGIndex = Correct # Changes background to the shadowed Kamkar at thr right position
                            KamkarDia = 2 #Moves to the next question -H.W.    

                    elif KamkarDia == 2: #Player at third question -H.W.
                        if KamkarDialogueA.collidepoint((MouseX, MouseY)): #Player selects option A -H.W.
                            KamkarIndex = "KamkarRight" #Changes background to wrong answer -H.W.
                            KamkarBGIndex = Correct # Changes background to the shadowed Kamkar at thr right position
                            KamkarDia = 3 #Moves to the next question -H.W.
                            Correct += 1
                        elif KamkarDialogueB.collidepoint((MouseX, MouseY)): #Player selects option B -H.W.
                            KamkarIndex = "KamkarWrong" #Changes background to right answer -H.W.
                            KamkarBGIndex = Correct # Changes background to the shadowed Kamkar at thr right position
                            KamkarDia = 3 #Moves to the next question -H.W.
                        elif KamkarDialogueC.collidepoint((MouseX, MouseY)): #Player selects option C -H.W.
                            KamkarIndex = "KamkarWrong" #Changes background to wrong answer -H.W.
                            KamkarBGIndex = Correct # Changes background to the shadowed Kamkar at thr right position
                            KamkarDia = 3 #Moves to the next question -H.W. 
                    elif KamkarDia == 3: #Player at fourth question -H.W.
                        if KamkarDialogueA.collidepoint((MouseX, MouseY)): #Player selects option A -H.W.
                            KamkarIndex = "KamkarWrong" #Changes background to wrong answer -H.W.
                            KamkarBGIndex = Correct # Changes background to the shadowed Kamkar at thr right position
                            KamkarDia = 0 #Moves to the next question -H.W.    
                        elif KamkarDialogueB.collidepoint((MouseX, MouseY)): #Player selects option B -H.W.
                            KamkarIndex = "KamkarWrong" #Changes background to right answer -H.W.
                            KamkarBGIndex = Correct # Changes background to the shadowed Kamkar at thr right position
                            KamkarDia = 0 #Moves to the next question -H.W.
                        elif KamkarDialogueC.collidepoint((MouseX, MouseY)): #Player selects option C -H.W.
                            KamkarIndex = "KamkarRight" #Changes background to wrong answer -H.W.
                            KamkarBGIndex = Correct # Changes background to the shadowed Kamkar at thr right position
                            KamkarDia = 0 #Moves to the next question -H.W.    
                            Correct += 1         
                    if Correct == 4:
                        KamkarMode = "dia"
                        KamkarIndex = "KamkarRight" 
                        KamkarBGIndex = 3
                        KamkarDia = 2
                if KamkarMode == "dia" and KamkarDia == 2 and KeyButton.collidepoint((MouseX, MouseY)):
                    KamkarIndex = "Kamkar101" #Changes background to the original Kamkar -H.W.
                    KamkarBGIndex = 1
                    Keys = True #Player has the keys now -H.W.
                    print("Key clicked")

                if Green_rightcentre.collidepoint((MouseX, MouseY)):
                    current_screen = 'Hallway112'
                    map = 11

    
    if current_screen == 'Start_Screen':
        windowSurface.fill(BLACK)
        windowSurface.blit(Title_text, Title_rect)
        windowSurface.blit(play_text, play_textRect)
        windowSurface.blit(Instruction_text, Instruction_rect)
        
    elif current_screen == 'InstructionsPage':
        windowSurface.blit(BackgroundList[current_screen], (0,0))
    
    elif current_screen == 'VitelliClass':
        windowSurface.blit(BackgroundList[current_screen], (0,0))
        windowSurface.blit(Arrows[2], Green_down)
    
    elif current_screen == 'Outside103105':
        windowSurface.blit(BackgroundList[current_screen], (0,0))
        windowSurface.blit(Arrows[1], Green_left)
        windowSurface.blit(Arrows[0], Green_right)
        windowSurface.blit(Arrows[3], Green_up)
        windowSurface.blit(Arrows[1], Green_left2)
        
    elif current_screen == 'TiredKidClass':
        windowSurface.blit(BackgroundList[current_screen], (0,0))
        windowSurface.blit(Arrows[2], Green_down)

    elif current_screen == 'TiredKidSad':
        windowSurface.blit(BackgroundList[current_screen], (0,0))
        if TiredKid == False:
            windowSurface.blit(TiredKidDialogueAlt1[D], DialogueButtonsAlt[0])
        else:
            windowSurface.blit(TiredKidDialogueAlt2[D], DialogueButtonsAlt[0])

    elif current_screen == 'TiredKidHappy':
        windowSurface.blit(BackgroundList[current_screen], (0,0))
        windowSurface.blit(TiredKidDialogueAlt2[D], DialogueButtonsAlt[0])

    elif current_screen == '103Hallway':
        windowSurface.blit(BackgroundList[current_screen], (0,0))
        windowSurface.blit(Arrows[1], Green_leftcentre)
        windowSurface.blit(Arrows[0], Green_rightcentre)

    elif current_screen == 'Elevator':
        windowSurface.blit(BackgroundList[current_screen], (0,0))
        windowSurface.blit(Arrows[1], Green_leftcentre)

    elif current_screen == 'SketchyGuy':
        windowSurface.blit(BackgroundList[current_screen], (0,0))
        windowSurface.blit(Arrows[1], Green_leftcentre)
        windowSurface.blit(SketchyKidDialogueAlt[D_Sketchy], SketchyDialogueButtons[0])

    elif current_screen == 'VendingMachine':
        windowSurface.blit(BackgroundList[current_screen], (0,0))
        windowSurface.blit(Arrows[1], Green_leftcentre)
        if D_Vending != 'No_D':
            windowSurface.blit(VendingMachineDialogueAlt[D_Vending], DialogueButtons[0])

    elif current_screen == '105Hallway':
        windowSurface.blit(BackgroundList[current_screen], (0,0))
        windowSurface.blit(Arrows[0], Green_rightcentre)

    elif current_screen == 'CentreRoom':
        windowSurface.blit(BackgroundList[current_screen], (0,0))
        windowSurface.blit(Arrows[1], Green_leftcentre)
        windowSurface.blit(Arrows[0], Green_rightcentre)

    elif current_screen == 'CentreRoomPendar':
        windowSurface.blit(BackgroundList[current_screen], (0,0))
        windowSurface.blit(TiredKidDialogueAlt1[-1], DialogueButtonsAlt[0])

    elif current_screen == 'Centre1315':
        windowSurface.blit(BackgroundList[current_screen], (0,0))
        windowSurface.blit(Arrows[1], Green_leftcentre)
        windowSurface.blit(Arrows[0], Green_rightcentre)
        windowSurface.blit(Arrows[3], Green_up)
        windowSurface.blit(Arrows[2], Green_down)
        
    elif current_screen == 'Centre1012':
        windowSurface.blit(BackgroundList[current_screen], (0,0))
        windowSurface.blit(Arrows[1], Green_leftcentre)
        windowSurface.blit(Arrows[0], Green_rightcentre)
        windowSurface.blit(Arrows[3], Green_up)
        windowSurface.blit(Arrows[2], Green_down)
        
    elif current_screen == 'Outside110112':
        windowSurface.blit(BackgroundList[current_screen], (0,0))
        windowSurface.blit(Arrows[1], Green_left)
        windowSurface.blit(Arrows[0], Green_right)
        windowSurface.blit(Arrows[3], Green_up)
        windowSurface.blit(Arrows[1], Green_left2)
        windowSurface.blit(Arrows[0], Green_right2)
        
    elif current_screen == 'Classroom110' or current_screen == 'Classroom110Ittisak':
        windowSurface.blit(BackgroundList[current_screen], (0,0))
        windowSurface.blit(Arrows[2], Green_down)

    elif current_screen == 'Ittisak':
        windowSurface.blit(BackgroundList[current_screen], (0,0))

    elif current_screen == 'Classroom112':
        windowSurface.blit(BackgroundList[current_screen], (0,0))
        windowSurface.blit(Arrows[2], Green_down)

    elif current_screen == 'Hallway110':
        windowSurface.blit(BackgroundList[current_screen], (0,0))
        windowSurface.blit(Arrows[1], Green_leftcentre)
        
    elif current_screen == 'Hallway112' or current_screen == 'Hallway112BlockedAcid' or current_screen == 'Hallway112Acid':
        windowSurface.blit(BackgroundList[current_screen], (0,0))
        windowSurface.blit(Arrows[0], Green_rightcentre)

    elif current_screen == 'Room101':
        windowSurface.blit(KamkarBGroundList[KamkarIndex][KamkarBGIndex], (0,0))
        windowSurface.blit(Arrows[0], Green_rightcentre)
        windowSurface.blit(KamkarAllDialogue[KamkarMode][KamkarDia], DialogueButtonsAlt[0])
    
    
    if current_screen != 'Start_Screen' and current_screen != 'InstructionsPage' and current_screen != 'VitelliClass':
        windowSurface.blit(MapList[current_screen], (0, 0))
        MapText = MapFont.render(MapNames[map], True, WHITE)
        MapTextRect = MapText.get_rect(topleft=(0,(WINDOWHEIGHT/3.75)+10))
        windowSurface.blit(MapText, MapTextRect)

    scaledSurface = pygame.transform.scale(windowSurface, gameSurface.get_size())
    gameSurface.blit(scaledSurface, (0, 0))
    pygame.display.update()
    clock.tick(60)
