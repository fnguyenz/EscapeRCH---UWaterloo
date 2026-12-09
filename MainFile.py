import pygame, sys
from pygame.locals import *
from Loading import *
from Dialogue import *

pygame.init() #Initializes Pygame - HG
clock = pygame.time.Clock()

#Creating the Window
WINDOWWIDTH = 1250
WINDOWHEIGHT = 750

OldWW = 1250
OldWH = 750

gameSurface = pygame.display.set_mode((WINDOWWIDTH,WINDOWHEIGHT), pygame.RESIZABLE) #Creates a resizable window. The same one you interact with. -HG
windowSurface = pygame.Surface((1250, 750)) #Another window, this one is the original size of the window, and is used to blit all the images onto. This is then scaled to this game surface. - HG
pygame.display.set_caption('MainFile')

#Primary buttons
Green_right = pygame.Rect(1150,250,100,100) #pygame.rect makes a rectangle object, the first two numbers are the x and y coordinates of the top left corner, the second two numbers are the width and height of the rectangle. -HG
Green_left = pygame.Rect(0,250,100,100)
Green_down = pygame.Rect(575,650,100,100)
Green_up = pygame.Rect(575,0,100,100)

#Extra buttons
Green_left2 = pygame.Rect(0,500,100,100)
Green_leftcentre = pygame.Rect(0, 325,100,100)
Green_right2 = pygame.Rect(1150,500,100,100)
Green_rightcentre = pygame.Rect(1150, 325,100,100)

GreenButtons = [Green_right, Green_left, Green_down, Green_up, Green_left2, Green_leftcentre, Green_right2, Green_right2] # A list for easy access = HG

#Interaction Buttons
SketchyGuyButton = pygame.Rect(700, 225, 150, 400) #HW
VendingMachineButton = pygame.Rect(0, 200, 250, 550) #HW
UseVendingMachineButton = pygame.Rect(318, 100, 600, 600) #HW
LargeCentreRoomButton = pygame.Rect(450,220,350,280) #HG
Room101Button = pygame.Rect(504,275,64,120) #HW
MathProfsButton = pygame.Rect(270, 200, 540, 550) # The math profs standing in the hallway -G.P.
TiredKidButton = pygame.Rect(800, 400, 200, 100) #HG
IttisakButton = pygame.Rect(150, 275, 125, 400) #HG/FN
IttisakButton2 = pygame.Rect(925, 200, 250, 500) #HG
ElevatorButton = pygame.Rect(400, 50, 500, 650) #HG

SketchyGuyButton = pygame.Rect(700, 225, 150, 400)
VendingMachineButton = pygame.Rect(0, 200, 250, 550)
UseVendingMachineButton = pygame.Rect(318, 100, 600, 600)
Room101Button = pygame.Rect(504,275,64,120)
TiredKidButton = pygame.Rect(800, 400, 200, 100)
#Acid Girls buttons -G.P
AcidGirlsButton = pygame.Rect(400, 250, 450, 400)  # Where the girls are. Change the numbers to fit your background image. GP
AcidChoiceL = pygame.Rect(360, 590, 240, 90)       # Left choice ("You guys should've paid more attention...")
AcidChoiceR = pygame.Rect(705, 590, 185, 90)       # Right choice ("I can help!...")
AcidButton = pygame.Rect(325,450,400,150)
WaterButton = pygame.Rect(350,550,150,150)
HClButton = pygame.Rect(550,550,150,150)
NaOHButton = pygame.Rect(750,550,150,150)

# Ittisak Choice Buttons - F.N
IttisakChoiceL = pygame.Rect(360, 618, 246, 100)
IttisakChoiceR = pygame.Rect(644, 618, 246, 100)
IttisakQuestion = 0
MinigameCorrect = [0, 0, 0]

#Dialogue Buttons
DialogueBox = pygame.Rect(475, 450, 600, 300) #HG
DialogueBox.midtop = (625,450)
DiaL1 = pygame.Rect(425,550,200,100)
DiaR1 = pygame.Rect(700,550,200,100)
DiaCenter1 = pygame.Rect(540,560,175,80)

DialogueButtons = [DialogueBox, DiaL1, DiaR1]
DialogueButtonsAlt = [DialogueBox, DiaL1, DiaR1]

SketchyDialogueBox = pygame.Rect(0, 450, 600, 300) #Rect representing Button or dialogue box for Skethy Guy HW
SketchyDia_A = pygame.Rect(0,575,600,39)# Rect of Button for A in multiple Choice
SketchyDia_B = pygame.Rect(0,615,600,39)# Rect of Button for B in multiple Choice
SketchyDia_C = pygame.Rect(210,560,175,80)# Rect of Button for Getting Acid
SketchyDialogueButtons = [SketchyDialogueBox,SketchyDia_A,SketchyDia_B] # list compiled of Dialogue buttons

#Kamkar Dialogue Buttons
KamkarDialogueA = pygame.Rect(355,535,300,39) #HW
KamkarDialogueB = pygame.Rect(355,590,300,39)
KamkarDialogueC = pygame.Rect(355,645,300,39)

KeyButton = pygame.Rect(220,420, 100, 100)

InventoryButton = pygame.Rect(945,644,85,85) #HG
InventoryButton2 = pygame.Rect(1044,644,85,85)
InventoryButton3 = pygame.Rect(1143,644,85,85)

#Colours
BLACK = (0, 0, 0) #Initializes all the RBG values of each Colour. - HG
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

#General Fonts (Mainly just for title screen stuff right now) -HG
basicFont = pygame.font.SysFont(None, 48) #.font creates a font object. -HG
MapFont = pygame.font.SysFont(None, 24)
TitleFont = pygame.font.SysFont(None, 100)

Title_text = TitleFont.render('Escape RCH', True, RED, BLACK) #Rendering a certain text using the previouslt initialized font. The firts colour is the text colour and the second colour is the box colour. - HG
Title_rect = Title_text.get_rect(center=(WINDOWWIDTH/2,WINDOWHEIGHT/5)) #This changes the location of the text box that the text is going to be placed on. - HG

play_text = basicFont.render('Play', True, WHITE, BLACK) #creates text object -HG
play_textRect = play_text.get_rect(center=(WINDOWWIDTH/2,WINDOWHEIGHT/2))

Instruction_text = basicFont.render('How to Play', True, WHITE, BLACK)
Instruction_rect = Instruction_text.get_rect(center = (WINDOWWIDTH/2, (WINDOWHEIGHT/(5/3))))

# Music handling - F.N
# load all the audio and make variables for them. - F.N
mainaudio = pygame.mixer.music.load("audio/mainaudio.mp3")
wronganswer = pygame.mixer.Sound("audio/Robloxhorror.mp3")
vendingaudio = pygame.mixer.Sound("audio/moneydispense.wav")
bgnoise = pygame.mixer.Sound("audio/talkingbg.wav")
cheer = pygame.mixer.Sound("audio/cheering.wav")

# set up audios
pygame.mixer.music.set_volume(0.5)
vendingaudio.set_volume(1.0)
bgnoise.set_volume(0.8)
MusicStart = False
wrong = None

# function for the roblox horror audio to play whenever you get an answer wrong with kamkar
def horroraudio():
    global wrong
    wrong = wronganswer.play(maxtime=10000) # time is in milliseconds, so 5 seconds play in total
    pygame.mixer.music.pause()


#Several Variables which dictate the screen and the flow of the game. -HG
current_screen = 'Start_Screen'
map = None
Monster = False
Money = False
Keys = False

TiredKid = False
SketchyGuy = False
Blocked = True
Acid = True
Pendar = True

Water = False
HCl = False
NaOH = False

#Acid Girls variables -G.P.
AcidTalking = False     # True while the dialogue box is on screen
D_Acid = 0              # Which dialogue image to show (0 to 7)
AcidHelp = False        # True once the player picks "I can help!"
AcidHasBase = False     # True when the player is carrying a base 
AcidBaseRight = False   # True if that base is the correct one, False if it is the wrong one
AcidConfused = False    # True once the girls say they can't remember the base. This makes them look confused from then on.
ChoosingBase = False
AcidGirlsDone = False   # True once the girls have thanked the player (acid girls quest is finished) -G.P.
# Acid (already above) is True while the acid is still there. When the player neutralizes it, Acid becomes False and the girls are happy.
#Math Profs variables -G.P.
MathTalking = False     # True while the math profs dialogue box is on screen
D_Math = 0              # Which dialogue image to show (0 to 4)

# Ittisak Variables - F.N
IttisakQuiz = False # changes to true if you give him help
D_Ittisak = 0 # changes as the dialogue continues


while True: #Activates the game loop. -HG
    for event in pygame.event.get(): #Detects all events that happen in the game, such as mouse clicks, key presses, etc. - HG
        if event.type == QUIT: #What to do if they quit the game - HG
            pygame.quit()
            sys.exit()
        if event.type == KEYUP: #Detects Key presses -HG
            if event.key == K_ESCAPE: #If the escape key is pressed, the game will quit. -HG
                pygame.quit()
                sys.exit()
            
        if event.type == MOUSEBUTTONUP: # Detects Mouse clicks -HG
            MouseX = event.pos[0] * (1250 / gameSurface.get_width()) #Rescales the mouse position to the original window size. -HG
            MouseY = event.pos[1] * (750 / gameSurface.get_height())

            #All the if statments check what the current screen variable is set too. Depending on what the current screen is, it will check if the mouse click collides with a certain button. -HG
            #If it does, it will change the current screen variable to a different screen, which will then be blitted onto the window surface. - HG
            if current_screen == 'Start_Screen':
                if play_textRect.collidepoint((MouseX, MouseY)): #.collidepoint checks if the mouse click collides with the rectangle of the button. -HG
                    current_screen = 'Thinking'
                    D = 0
                elif Instruction_rect.collidepoint((MouseX, MouseY)):
                    current_screen = 'InstructionsPage'
            
            elif current_screen == 'InstructionsPage':
                if backbutton.collidepoint((MouseX, MouseY)):
                    current_screen = 'Start_Screen'

            elif current_screen == 'Thinking':
                if event.type == MOUSEBUTTONUP and event.button == 1 and D!=2:
                    D +=1
                else:
                    current_screen = 'VitelliClass'
                    D = 0

            elif current_screen == 'VitelliClass':
                if event.type == MOUSEBUTTONUP and event.button == 1:
                    if D<2:
                        D +=1 #Dialogue list numbers for Vitelli Question Answering - HG
                    elif D == 2 and DialogueButtonsAlt[1].collidepoint((MouseX, MouseY)):
                        D = 3
                    elif D == 2 and DialogueButtonsAlt[2].collidepoint((MouseX, MouseY)):
                        D = 4
                    elif D == 3:
                        current_screen = 'Outside103105'
                        map = 0
                    elif D == 4:
                        current_screen = 'Start_Screen'

            elif current_screen == 'Outside103105':
                if Green_up.collidepoint((MouseX, MouseY)):
                    if Pendar == True: #Checks if the player has interacted with TiredKid. IF theyve completed his quest this will be false. -HG
                        current_screen = 'CentreRoomPendar'
                    else:
                        current_screen = 'CentreRoom'
                        if current_screen == 'CentreRoom':
                            bgnoise.play()
                    map = 4

                elif Green_left.collidepoint((MouseX, MouseY)):
                    current_screen = '105Hallway'
                    map = 3

                elif Green_right.collidepoint((MouseX, MouseY)):
                    current_screen = '103Hallway'
                    map = 2

                elif Green_left2.collidepoint((MouseX, MouseY)):
                    if Pendar == True:
                        current_screen = 'TiredKidClass'
                    else: 
                        current_screen = 'Empty103'
                    map = 1
            elif current_screen == 'Empty103':
                if Green_down.collidepoint((MouseX, MouseY)):
                    current_screen = 'Outside103105'
                    map = 0

            elif current_screen == 'TiredKidClass':
                if Green_down.collidepoint((MouseX, MouseY)):
                    current_screen = 'Outside103105'
                    map = 0
                elif TiredKidButton.collidepoint((MouseX, MouseY)):
                    current_screen = 'TiredKidSad'
                    D = 0 # Represents Index of dialogue for Tired Kid that is blitted onto the screen -HG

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
                        if D == 6: #this detects if they click outside of the dialogue box. If they do it end the dialogue. - HG
                            TiredKid = True
                        current_screen = 'TiredKidClass'
                else:
                    if DialogueButtonsAlt[1].collidepoint((MouseX, MouseY)) and D == 0 and Monster == True:
                        D = 1
                        current_screen = 'TiredKidHappy'
                        Pendar = False
                        Monster = False #removes monster from inventory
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
                    if SketchyGuy == False: #Checks if the player has already interacted with Sketchy Guy -H.W.
                        D_Sketchy = 0 # Represents Index of dialogue for Sketchy Guy that is blitted onto the screen
                    elif SketchyGuy == True: #If the player has already interacted with Sketchy Guy -H.W.
                        D_Sketchy = 5 # Represents Index of dialogue for Sketchy Guy that is blitted onto the screen
                        D = 0
                elif VendingMachineButton.collidepoint((MouseX, MouseY)):
                    current_screen = 'VendingMachine'
                    D_Vending = 'No_D' # Variable is used to set dialogue when interacting with vending machine, when vending machine is clicked, will become number to index the vending machine dialogue list, when string signals not to blit dialogue -H.W.
        
            elif current_screen == 'VendingMachine':
                if UseVendingMachineButton.collidepoint((MouseX, MouseY)) and Money == False and D_Vending == 'No_D' and Monster == False: #Checks if the player has money, if they do not have money and the dialogue is not on screen, it will set the dialogue to the first dialogue -H.W.
                    D_Vending = 1 
                elif UseVendingMachineButton.collidepoint((MouseX, MouseY)) and Money == False  and D_Vending == 1 and Monster == False:
                    D_Vending = "No_D" 
                elif UseVendingMachineButton.collidepoint((MouseX, MouseY)) and Money == True and D_Vending == 'No_D' and Monster == False:
                    D_Vending = 0 
                    Monster = True
                    Money = False
                    vendingaudio.play()
                elif UseVendingMachineButton.collidepoint((MouseX, MouseY)) and Money == True and D_Vending == 0 and Monster == False:
                    D_Vending = "No_D" 
                elif UseVendingMachineButton.collidepoint((MouseX, MouseY)) and Monster == True and D_Vending == 'No_D':
                    D_Vending = 2
                elif UseVendingMachineButton.collidepoint((MouseX, MouseY)) and Monster == True and D_Vending == 2:
                    D_Vending = "No_D"
                
                elif Green_leftcentre.collidepoint((MouseX, MouseY)):
                    current_screen = '103Hallway'
                    map = 2

            elif current_screen == 'Elevator':
                if Green_leftcentre.collidepoint((MouseX, MouseY)):
                    current_screen = '103Hallway'
                    map = 2
                elif ElevatorButton.collidepoint((MouseX,MouseY)) and Keys == True:
                    current_screen = 'OpenElevator'

            elif current_screen == 'OpenElevator':
                if ElevatorButton.collidepoint((MouseX,MouseY)):
                    current_screen = 'Ending'

            elif current_screen == 'Ending':
                if event.type == MOUSEBUTTONUP and event.button == 1:
                    current_screen = 'Start_Screen'

            elif current_screen == 'SketchyGuy':
                if SketchyGuy == False: #Checks if the player has already interacted with Sketchy Guy -H.W.
                    if SketchyDialogueButtons[0].collidepoint((MouseX, MouseY)) and D_Sketchy == 0: #The Main dialogue button collides with the mouse and it is the first dialogue of Sketchy Guy -H.W.
                        D_Sketchy = 1 
                    elif SketchyDialogueButtons[1].collidepoint((MouseX, MouseY)) and D_Sketchy == 1: 
                       D_Sketchy = 2 
                    elif SketchyDialogueButtons[2].collidepoint((MouseX, MouseY)) and D_Sketchy == 1: 
                        D_Sketchy = 3 
                    elif SketchyDialogueButtons[0].collidepoint((MouseX, MouseY)) and D_Sketchy == 2: 
                        D_Sketchy = 4 
                    elif SketchyDialogueButtons[0].collidepoint((MouseX, MouseY)) and D_Sketchy == 3: 
                        D_Sketchy = 1 
                    elif SketchyDialogueButtons[0].collidepoint((MouseX, MouseY)) and D_Sketchy == 4: 
                        current_screen = '103Hallway' 
                        Money = True #Player has money now -H.W.
                        SketchyGuy = True #Player has interacted with Sketchy Guy -H.W.
                elif SketchyGuy == True and AcidHelp == True and HCl == False: #If the player has already interacted with Sketchy Guy and is helping the Acid Girls -H.W/HG
                    if SketchyDia_C.collidepoint((MouseX, MouseY)) and D == 0:
                        D = 1
                        HCl = True

                    elif event.type == MOUSEBUTTONUP and event.button == 1:
                        current_screen = '103Hallway'
                        map = 2
                elif event.type == MOUSEBUTTONUP and event.button == 1: # statement is inside the larger if statement and also outside, because if it is only outside the player isn't able to leave if Sketchy_Guy == False- H.W.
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
                    AcidTalking = False
                    
                elif Green_rightcentre.collidepoint((MouseX, MouseY)):
                    current_screen = 'Centre1012'
                    map = 6
                    AcidTalking = False

                elif AcidTalking == True:
                    if DiaCenter1.collidepoint((MouseX,MouseY)):
                        D = 3
                        NaOH = True
                    elif event.type == MOUSEBUTTONUP and event.button == 1 and NaOH == True:
                        AcidTalking = False

                elif LargeCentreRoomButton.collidepoint((MouseX,MouseY)) and AcidHelp == True and Acid == True: #Only works after theyve spoken to AcidGirls - HG
                    D = 0
                    AcidTalking = True
                    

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
                    if Blocked == True and Acid == True: #Checking if the hallway is blocked and if there is acid in the hallway. -HG, FN, GP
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
                    if Blocked == True and Acid == True: #Different hallway background based on certain properties - HG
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
                    if Acid == False: # The acid is gone, so the girls are happy - GP
                        current_screen = 'Classroom112Happy'
                    elif AcidConfused == True: # They already said they can't remember the base
                        current_screen = 'Classroom112Confused'
                    else: # Default, they just spilled it
                        current_screen = 'Classroom112Shocked'
                    AcidTalking = False # No dialogue when the player walks in
                    map = 8

            elif current_screen == 'Classroom110' or current_screen == 'Classroom110Ittisak':
                # Dialogue has not begun yet
                    if Green_down.collidepoint((MouseX, MouseY)):
                        current_screen = 'Outside110112'
                        map = 9
                    elif IttisakButton.collidepoint((MouseX, MouseY)) and Blocked == True:
                        # Begin the dialogue
                        current_screen = 'Ittisak'
                        D_Ittisak = 0 # begins dialogue from the very beginning
                    # If all other cases arent true, the user is currently in a dialogue event with Ittisak. - F.N    
            elif current_screen == 'Ittisak':
                if IttisakQuiz == False:
                    if D_Ittisak == 0:
                        if IttisakChoiceL.collidepoint((MouseX, MouseY)):
                            D_Ittisak = 1 # "come back when you're not busy then!"
                        elif IttisakChoiceR.collidepoint((MouseX, MouseY)):
                            D_Ittisak = 2 # "perfect! help me out"
                    elif DialogueButtonsAlt[0].collidepoint((MouseX, MouseY)):
                        if D_Ittisak == 1: # You tell Ittisak you're busy so it exits back to before dialogue
                            current_screen = 'Classroom110Ittisak'
                        elif D_Ittisak == 2: 
                            IttisakQuiz = True
                            IttisakQuestion = 0
                        elif D_Ittisak == 3:
                            IttisakQuiz = False # User chose the wrong answer and now has to restart
                            current_screen = 'Classroom110Ittisak'
                        elif D_Ittisak == 4:
                            # User finished the quiz and Ittisak will move the people blocking the acid
                            Blocked = False
                            current_screen = 'Classroom110' # Room without Ittisak, he is outside now.
                            map = 7
                else:
                    choice = None # Right off the bat, there is no current choice - F.N
                    if IttisakChoiceL.collidepoint((MouseX, MouseY)):
                        choice = 0 # Left choice is 0
                    elif IttisakChoiceR.collidepoint((MouseX, MouseY)):
                        choice = 1 # Right choice is 1
                    if choice != None:
                        if choice == MinigameCorrect[IttisakQuestion]: # Checks if the choice is the right selection (determined by list above)
                            IttisakQuestion += 1 # User moves onto the next question - F.N
                            if IttisakQuestion == 3:
                                IttisakQuiz = False
                                D_Ittisak = 4
                        else:
                            IttisakQuiz = False
                            D_Ittisak = 3

                                
            elif current_screen == 'Classroom112Shocked' or current_screen == 'Classroom112Confused' or current_screen == 'Classroom112Happy':
                if AcidTalking == False: # No dialogue is on screen, so the player is just looking around - GP
                    if Green_down.collidepoint((MouseX, MouseY)): # Back arrow
                        current_screen = 'Outside110112'
                        map = 9
                    elif AcidGirlsButton.collidepoint((MouseX, MouseY)) and AcidGirlsDone == False: # Clicked the girls and they haven't thanked the player yet
                        AcidTalking = True # Start the dialogue
                        if AcidHasBase == True and AcidBaseRight == True: # Brought the right base
                            D_Acid = 7
                        elif AcidHasBase == True and AcidBaseRight == False: # Brought the wrong base
                            D_Acid = 6
                        elif AcidHelp == True: # Already said they'd help, but has no base yet
                            D_Acid = 5
                        else: # First time talking to them
                            D_Acid = 0

                else: # Dialogue is on screen, so the clicks move the conversation along - GP
                    if D_Acid == 2: # The choice screen (checked first because the buttons are inside the dialogue box)
                        if AcidChoiceL.collidepoint((MouseX, MouseY)):
                            D_Acid = 3 # Rude choice
                        elif AcidChoiceR.collidepoint((MouseX, MouseY)):
                            D_Acid = 4 # Help choice

                    elif DialogueButtonsAlt[0].collidepoint((MouseX, MouseY)): # Player clicked the dialogue box
                        if D_Acid == 0:
                            D_Acid = 1
                        elif D_Acid == 1:
                            D_Acid = 2 # Go to the choice screen, where they say they don't know the base
                            AcidConfused = True # From now on the girls are confused
                            current_screen = 'Classroom112Confused' # Switch the background right away
                        elif D_Acid == 3:
                            D_Acid = 2 # After the rude reply, go back to the choice
                        elif D_Acid == 4:
                            D_Acid = 5
                        elif D_Acid == 5: # End of "go find a base"
                            AcidHelp = True # Remember they said yes
                            AcidTalking = False # Close the dialogue
                        elif D_Acid == 6: # Wrong base
                            AcidHasBase = False # Player has to go find another base
                            AcidTalking = False
                        elif D_Acid == 7: # Right base, so the acid is neutralized
                            Acid = False
                            AcidGirlsDone = True # The girls have thanked the player, so the quest is finished
                            AcidTalking = False
                            current_screen = 'Classroom112Happy'


            elif current_screen == 'Hallway110':
                if Green_leftcentre.collidepoint((MouseX, MouseY)):
                    current_screen = 'Outside110112'
                    map = 9
            
            elif current_screen == 'Hallway112' or current_screen == 'Hallway112BlockedAcid' or current_screen == 'Hallway112Acid':
                if MathTalking == True: # The math profs are talking, so clicks move their dialogue along - GP
                    if DialogueButtonsAlt[0].collidepoint((MouseX, MouseY)):
                        if D_Math < 4:
                            D_Math += 1 # Next dialogue image
                        elif D_Math == 4:
                            MathTalking = False # Last image, so close the dialogue (the player is still blocked) - GP
                            current_screen = 'Outside110112'
                            map = 9

                elif AcidButton.collidepoint((MouseX, MouseY)) and AcidHelp == True and AcidTalking == False:
                    D = 4
                    ChoosingBase = True

                elif AcidTalking == True: # If they clicked on Ittisak after learning people have bases fromt the Acid Girls - HG
                    if DiaCenter1.collidepoint((MouseX, MouseY)):
                        D = 2
                        Water = True
                    elif Water == True and event.type == MOUSEBUTTONUP and event.button == 1:
                        AcidTalking = False

                elif ChoosingBase == True: #If they clicked on the acid after learning about the acid from the acid girls - HG
                    if Water == True and WaterButton.collidepoint((MouseX, MouseY)):
                        D = 5 #Tells the player to go back to the acid girls and inform them of what 'base' theyve used. - HG
                        Water = False 
                        AcidHasBase = True
                    elif HCl == True and HClButton.collidepoint((MouseX, MouseY)):
                        D = 5
                        HCl = False
                        AcidHasBase = True
                    elif NaOH == True and NaOHButton.collidepoint((MouseX, MouseY)):
                        D = 5
                        NaOH = False
                        AcidHasBase = True
                        AcidBaseRight = True
                        Acid = False
                        current_screen = 'Hallway112' #Only NaOH solves the acid problem - HG

                if Green_rightcentre.collidepoint((MouseX, MouseY)):
                    current_screen = 'Outside110112'
                    map = 9
                    AcidTalking = False
                    ChoosingBase = False
                    D = 0

                elif IttisakButton2.collidepoint((MouseX, MouseY)) and Blocked == False and Acid == True and AcidHelp == True and Water == False: #Makes it so they can only ask ittisak after thyev spoken to the acid girls and if they dotn already have water. Additonally they acid cannot be present.
                    AcidTalking = True
                    ChoosingBase = False
                    D = 0

                elif MathProfsButton.collidepoint((MouseX, MouseY)) and current_screen == 'Hallway112BlockedAcid' and MathTalking == False: # Clicked the math profs, who only appear on the blocked + acid hallway picture
                    MathTalking = True
                    D_Math = 0

                elif current_screen == 'Hallway112' and Green_up.collidepoint((MouseX, MouseY)):
                    current_screen = 'Room101'
                    if Keys == False: #Checks if the player has the Keys -H.W.
                        KamkarIndex = "Kamkar101"
                        KamkarBGIndex = 0
                        KamkarDia = 0
                    elif Keys == True:
                        KamkarIndex = "Kamkar101"
                        KamkarBGIndex = 2
                        KamkarDia = 3
                    KamkarMode = "dia"
                    Correct = 0
                    map = 12

            elif current_screen == 'Room101': #Screen is in room 101 - H.W.
                if KamkarMode == 'dia' and KamkarDia == 0 and DialogueButtonsAlt[0].collidepoint((MouseX, MouseY)): #Changes Kamkars dialogue when clicked -H.W.
                    KamkarDia = 1 
                elif KamkarMode == 'dia' and KamkarDia == 1 and DialogueButtonsAlt[0].collidepoint((MouseX, MouseY)): #changes from dialogue to questions -H.W.
                    KamkarMode = 'ques'
                    KamkarDia = 0

                if Correct <=4 and KamkarMode == 'ques': #Checks player is in quiz mode -H.W.
                    if KamkarDia == 0: 
                        if KamkarDialogueA.collidepoint((MouseX, MouseY)): #Player selects option A -H.W.
                            KamkarIndex = "KamkarWrong" #Changes background to wrong answer -H.W.
                            KamkarBGIndex = Correct # Changes background to the shadowed Kamkar at thr right position
                            KamkarDia = 1 
                            horroraudio()
                        elif KamkarDialogueB.collidepoint((MouseX, MouseY)): #Player selects option B -H.W.
                            KamkarIndex = "KamkarRight" 
                            KamkarBGIndex = Correct 
                            KamkarDia = 1
                            Correct += 1 
                        elif KamkarDialogueC.collidepoint((MouseX, MouseY)): 
                            KamkarIndex = "KamkarWrong" 
                            KamkarBGIndex = Correct 
                            KamkarDia = 1 
                            horroraudio()

                    elif KamkarDia == 1: #Player at second question -H.W.
                        if KamkarDialogueA.collidepoint((MouseX, MouseY)): 
                            KamkarIndex = "KamkarRight" 
                            KamkarBGIndex = Correct 
                            KamkarDia = 2 
                            Correct += 1
                        elif KamkarDialogueB.collidepoint((MouseX, MouseY)): #Player selects option B -H.W.
                            KamkarIndex = "KamkarWrong" 
                            KamkarBGIndex = Correct 
                            KamkarDia = 2 
                            horroraudio()
                        elif KamkarDialogueC.collidepoint((MouseX, MouseY)): #Player selects option C -H.W.
                            KamkarIndex = "KamkarWrong" 
                            KamkarBGIndex = Correct 
                            KamkarDia = 2 
                            horroraudio()

                    elif KamkarDia == 2: #Player at third question -H.W.
                        if KamkarDialogueA.collidepoint((MouseX, MouseY)): 
                            KamkarIndex = "KamkarRight" 
                            KamkarBGIndex = Correct 
                            KamkarDia = 3 
                            Correct += 1
                        elif KamkarDialogueB.collidepoint((MouseX, MouseY)): 
                            KamkarIndex = "KamkarWrong" 
                            KamkarBGIndex = Correct 
                            KamkarDia = 3
                            horroraudio()
                        elif KamkarDialogueC.collidepoint((MouseX, MouseY)): 
                            KamkarIndex = "KamkarWrong" 
                            KamkarBGIndex = Correct 
                            KamkarDia = 3 
                            horroraudio()
                    elif KamkarDia == 3: 
                        if KamkarDialogueA.collidepoint((MouseX, MouseY)): 
                            KamkarIndex = "KamkarWrong" 
                            KamkarBGIndex = Correct 
                            KamkarDia = 0 
                            horroraudio()
                        elif KamkarDialogueB.collidepoint((MouseX, MouseY)): 
                            KamkarIndex = "KamkarWrong" 
                            KamkarBGIndex = Correct 
                            KamkarDia = 0 
                            horroraudio()
                        elif KamkarDialogueC.collidepoint((MouseX, MouseY)): 
                            KamkarIndex = "KamkarRight" 
                            KamkarBGIndex = Correct 
                            KamkarDia = 0 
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
                #elif KamkarMode == 'dia' and KamkarDia ==3

                if Green_rightcentre.collidepoint((MouseX, MouseY)):
                    current_screen = 'Hallway112'
                    map = 11

    # audio purposes, unpause the main game audio once the horror music ends.
    if wrong != None and wrong.get_busy() == False:
        pygame.mixer.music.unpause()
        wrong = None

    # separate if check to turn off music when user is on the home screen - F.N
    if current_screen == 'Outside103105' and MusicStart == False:
        pygame.mixer.music.play(-1)
        MusicStart = True
    if current_screen == 'Ending' and MusicStart == True:
        pygame.mixer.music.stop()
        MusicStart = False
     # cheering sound effect plays once you reach the end
        cheer.play()

    #This checks what the current screen variable is set too.
    #Depending on what the current screen is, it will blit the corresponding background and buttons onto the window surface. - HG
    if current_screen == 'Start_Screen':
        windowSurface.fill(BLACK)
        windowSurface.blit(Title_text, Title_rect)
        windowSurface.blit(play_text, play_textRect)
        windowSurface.blit(Instruction_text, Instruction_rect)

    elif current_screen == 'InstructionsPage':
        windowSurface.blit(BackgroundList[current_screen], (0,0))

    elif current_screen == 'Thinking':
        windowSurface.fill(BLACK)
        windowSurface.blit(WakeDialogue[D], DialogueButtons[0])

    elif current_screen == 'VitelliClass':
        windowSurface.blit(BackgroundList[current_screen], (0,0))
        windowSurface.blit(VitelliDialogue[D], DialogueButtons[0])
    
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

    elif current_screen == 'Empty103':
        windowSurface.blit(BackgroundList[current_screen], (0,0))
        windowSurface.blit(Arrows[2], Green_down)

    elif current_screen == '103Hallway':
        windowSurface.blit(BackgroundList[current_screen], (0,0))
        windowSurface.blit(Arrows[1], Green_leftcentre)
        windowSurface.blit(Arrows[0], Green_rightcentre)

    elif current_screen == 'Elevator':
        windowSurface.blit(BackgroundList[current_screen], (0,0))
        windowSurface.blit(Arrows[1], Green_leftcentre)

    elif current_screen == 'OpenElevator':
        windowSurface.blit(BackgroundList[current_screen], (0,0))
        windowSurface.blit(Arrows[1], Green_leftcentre)

    elif current_screen == 'SketchyGuy':
        windowSurface.blit(BackgroundList[current_screen], (0,0))
        windowSurface.blit(Arrows[1], Green_leftcentre)
        if AcidHelp == False:
            windowSurface.blit(SketchyKidDialogueAlt[D_Sketchy], SketchyDialogueButtons[0])
        else:
            windowSurface.blit(WhichAcidDia[D], SketchyDialogueButtons[0])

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
        if AcidTalking == True:
            windowSurface.blit(WhichAcidDia[D], DialogueButtons[0])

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
        if IttisakQuiz:
            windowSurface.blit(IMinigameDAlt[IttisakQuestion], DialogueButtonsAlt[0])
        else:
            windowSurface.blit(IttisakDialogueAlt[D_Ittisak], DialogueButtonsAlt[0])


    elif current_screen == 'Classroom112Shocked' or current_screen == 'Classroom112Confused' or current_screen == 'Classroom112Happy':
        windowSurface.blit(BackgroundList[current_screen], (0,0)) # Draws whichever of the three backgrounds current_screen is -G.P.
        windowSurface.blit(Arrows[2], Green_down) # Back arrow
        if AcidTalking == True: # Only draw the dialogue box while the girls are talking
            windowSurface.blit(AcidGirlsDialogueAlt[D_Acid], DialogueButtonsAlt[0]) # D_Acid picks which dialogue image (0 to 7)

    elif current_screen == 'Hallway110':
        windowSurface.blit(BackgroundList[current_screen], (0,0))
        windowSurface.blit(Arrows[1], Green_leftcentre)
        
    elif current_screen == 'Hallway112' or current_screen == 'Hallway112BlockedAcid' or current_screen == 'Hallway112Acid':
        windowSurface.blit(BackgroundList[current_screen], (0,0))
        windowSurface.blit(Arrows[0], Green_rightcentre)
        if MathTalking == True: # Only draw the dialogue while the math profs are talking -G.P.
            windowSurface.blit(MathBlockDialogueAlt[D_Math], DialogueButtonsAlt[0])
        elif AcidTalking == True: 
            windowSurface.blit(WhichAcidDia[D], DialogueButtonsAlt[0])
        elif ChoosingBase == True:
            windowSurface.blit(WhichAcidDia[D], DialogueButtonsAlt[0])
            if Water == True and D == 4:
                windowSurface.blit(ChoiceItems[1], WaterButton)
            if HCl == True and D == 4:
                windowSurface.blit(ChoiceItems[0], HClButton)
            if NaOH == True and D == 4:
                windowSurface.blit(ChoiceItems[2], NaOHButton)
            
        if current_screen == 'Hallway112':
            windowSurface.blit(Arrows[3], Green_up)

    elif current_screen == 'Room101':
        windowSurface.blit(KamkarBGroundList[KamkarIndex][KamkarBGIndex], (0,0))
        windowSurface.blit(Arrows[0], Green_rightcentre)
        windowSurface.blit(KamkarAllDialogue[KamkarMode][KamkarDia], DialogueButtonsAlt[0])

    elif current_screen == 'Ending':
        windowSurface.blit(BackgroundList[current_screen], (0,0))

    #This is here because there is no map for the start screen, instructions page, or Vitelli's class. -HG
    if current_screen != 'Start_Screen' and current_screen != 'InstructionsPage' and current_screen != 'VitelliClass' and current_screen != 'Thinking' and current_screen != 'Ending':
        windowSurface.blit(MapList[current_screen], (0, 0))
        MapText = MapFont.render(MapNames[map], True, WHITE)
        MapTextRect = MapText.get_rect(topleft=(0,(WINDOWHEIGHT/3.75)+10))
        windowSurface.blit(MapText, MapTextRect)
        windowSurface.blit(Inventory, (934,632))
        if Monster == True: #Checks which items the player currently posses.
            windowSurface.blit(ItemsOriginal[0], InventoryButton)
        if Money == True:
            windowSurface.blit(ItemsOriginal[2], (947,665))
        if Water == True:
            windowSurface.blit(ItemsOriginal[4], InventoryButton3)
        if HCl == True:
            windowSurface.blit(ItemsOriginal[3], InventoryButton2)
        if NaOH == True:
            windowSurface.blit(ItemsOriginal[5], InventoryButton)
        if Keys == True:
            windowSurface.blit(ItemsOriginal[1], InventoryButton)

    scaledSurface = pygame.transform.scale(windowSurface, gameSurface.get_size()) #This scales the window surface to the size of the game surface, which is the resizable window. - HG
    gameSurface.blit(scaledSurface, (0, 0))
    pygame.display.update()
    clock.tick(60)
