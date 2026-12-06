import pygame
from pygame.locals import *

#BackgroundLoading
InstructionsPage = pygame.image.load('Images/Backgrounds/InstructionsPage.png')
backbutton = pygame.Rect(0,0,200,100)

VitelliClass = pygame.image.load('Images/Backgrounds/VitelliClass.jpg')

Outside103105 = pygame.image.load('Images/Backgrounds/Outside103105.jpg')

TiredKidClass = pygame.image.load('Images/Backgrounds/TiredKidClass.jpg')

Empty103 = pygame.image.load('Images/Backgrounds/Empty103.png')

Hallway103 = pygame.image.load('Images/Backgrounds/103Hallway.jpg')

Hallway105 = pygame.image.load('Images/Backgrounds/105Hallway.jpg')

CentreRoom = pygame.image.load('Images/Backgrounds/CentreRoom.png')

CentreRoomPendar = pygame.image.load('Images/Backgrounds/CentreRoom-Pendar.png')

Centre1012 = pygame.image.load('Images/Backgrounds/Centre1012.jpg')

Centre1315 = pygame.image.load('Images/Backgrounds/Centre1315.jpg')

Outside110112 = pygame.image.load('Images/Backgrounds/Outside-110-112.jpg')

Classroom110_Ittisak = pygame.image.load('Images/Backgrounds/Classroom110_Ittisak.png')

Classroom110 = pygame.image.load('Images/Backgrounds/Classroom110.jpg')

Classroom112_shocked = pygame.image.load('Images/Backgrounds/Acid-Girls_Shocked.png')

Classroom112_confused = pygame.image.load('Images/Backgrounds/Acid-Girls_Confused.png')

Classroom112_happy = pygame.image.load('Images/Backgrounds/Acid-Girls_Happy.png')

Hallway110 = pygame.image.load('Images/Backgrounds/110Hallway.jpg')

Hallway112 = pygame.image.load('Images/Backgrounds/112Hallway.png')

Hallway112_BlockedAcid = pygame.image.load('Images/Backgrounds/112Hallway_Blocked_Acid.png')

Hallway112_Acid = pygame.image.load('Images/Backgrounds/112Hallway_Acid.png')

Elevator = pygame.image.load('Images/Backgrounds/Elevator.jpg')

SketchyGuy = pygame.image.load('Images/Backgrounds/SktechyGuy-Closeup.jpg')

TiredKidSad = pygame.image.load('Images/Backgrounds/TiredKid-Tired.jpg')

TiredKidHappy = pygame.image.load('Images/Backgrounds/TiredKid-Happy.jpg')

VendingMachine = pygame.image.load('Images/Backgrounds/VendingMachine.jpg')

Ittisak = pygame.image.load('Images/Backgrounds/IttisakCloseUp.png')

OpenElevator = pygame.image.load('Images/Backgrounds/OpenElevator.jpg')

Ending = pygame.image.load('Images/Backgrounds/Ending.png')

def CroppingImages(image): #gets rid of invisible pixels in image and scales it to the background -H.W.
    visible_bounds = image.get_bounding_rect() # Finds only visible pixels of image -H.W.
    return pygame.transform.scale(image.subsurface(visible_bounds), (1250,750)) # Returns a the visible parts of the image resized

Kamkar101 = pygame.image.load('Images/Backgrounds/101Kamkar/Kamkar_0.png')
Kamkar101Alt = CroppingImages(Kamkar101)
Kamkar_1 = pygame.image.load('Images/Backgrounds/101Kamkar/Kamkar_1.png')
Kamkar_2 = pygame.image.load('Images/Backgrounds/101Kamkar/Kamkar_2.png')
Kamkar_3 = pygame.image.load('Images/Backgrounds/101Kamkar/Kamkar_3.png')
Kamkar_4 = pygame.image.load('Images/Backgrounds/101Kamkar/Kamkar_4.png')

Kamkar_Right = [Kamkar_1, Kamkar_2, Kamkar_3, Kamkar_4,]
Kamrkar_RightAlt = [] 
for image in Kamkar_Right:
    scaled_image = CroppingImages(image)
    Kamrkar_RightAlt.append(scaled_image)  

Kamkar_Wrong_0 = pygame.image.load('Images/Backgrounds/101Kamkar/Kamkar_0_Wrong.png')
Kamkar_Wrong_1 = pygame.image.load('Images/Backgrounds/101Kamkar/Kamkar_Wrong_1.png')
Kamkar_Wrong_2 = pygame.image.load('Images/Backgrounds/101Kamkar/Kamkar_Wrong_2.png')
Kamkar_Wrong_3 = pygame.image.load('Images/Backgrounds/101Kamkar/Kamkar_Wrong_3.png')

Kamkar_Wrong = [Kamkar_Wrong_0, Kamkar_Wrong_1, Kamkar_Wrong_2, Kamkar_Wrong_3]
Kamkar_WrongAlt = []
for image in Kamkar_Wrong:
    scaled_image = CroppingImages(image)
    Kamkar_WrongAlt.append(scaled_image)

Kamkar_No_Key = pygame.image.load('Images/Backgrounds/101Kamkar/Kamkar_No_Key.png')
Kamkar_No_KeyAlt = CroppingImages(Kamkar_No_Key)

Kamkar_Leave = pygame.image.load('Images/Backgrounds/101Kamkar/Kamkar_Leave.png')
Kamkar_LeaveAlt = CroppingImages(Kamkar_Leave)

KamkarMain = [Kamkar101,Kamkar_No_Key, Kamkar_Leave]
KamkarMainAlt = [Kamkar101Alt, Kamkar_No_KeyAlt, Kamkar_LeaveAlt]

OriginalKamkarBGroundList = {'Kamkar101': KamkarMain, 'KamkarRight':Kamkar_Right, 'KamkarWrong': Kamkar_Wrong}
KamkarBGroundList = {'Kamkar101': KamkarMainAlt, 'KamkarRight': Kamrkar_RightAlt, 'KamkarWrong': Kamkar_WrongAlt}

OriginalBackgroundList = {'Ending': Ending, 'InstructionsPage': InstructionsPage, 'VitelliClass': VitelliClass, 'Outside103105': Outside103105, 'TiredKidClass': TiredKidClass, 'Empty103': Empty103, '103Hallway': Hallway103, '105Hallway': Hallway105, 'CentreRoom': CentreRoom, 'CentreRoomPendar': CentreRoomPendar, 'Centre1012': Centre1012, 'Centre1315': Centre1315, 'Outside110112': Outside110112, 'Classroom110Ittisak': Classroom110_Ittisak, 'Classroom110': Classroom110, 'Classroom112Shocked': Classroom112_shocked, 'Classroom112Happy': Classroom112_happy, 'Classroom112Confused': Classroom112_confused, 'Hallway110': Hallway110, 'Hallway112': Hallway112, 'Hallway112BlockedAcid': Hallway112_BlockedAcid, 'Hallway112Acid': Hallway112_Acid, 'Elevator': Elevator, 'SketchyGuy': SketchyGuy, 'TiredKidSad': TiredKidSad, 'TiredKidHappy': TiredKidHappy, 'VendingMachine': VendingMachine, 'Ittisak': Ittisak, 'OpenElevator': OpenElevator}
BackgroundList = {}
for key in OriginalBackgroundList:
    BackgroundList[key] = pygame.transform.scale(OriginalBackgroundList[key], (1250,750))
#BackgroundList = {'InstructionsPage': InstructionsPageAlt, 'VitelliClass': VitelliClassAlt, 'Outside103105': Outside103105Alt, 'TiredKidClass': TiredKidClassAlt, 'Empty103': Empty103Alt, '103Hallway': Hallway103Alt, '105Hallway': Hallway105Alt, 'CentreRoom': CentreRoomAlt, 'CentreRoomPendar': CentreRoomPendarAlt, 'Centre1012': Centre1012Alt, 'Centre1315': Centre1315Alt, 'Outside110112': Outside110112Alt, 'Classroom110Ittisak': Classroom110_IttisakAlt, 'Classroom110': Classroom110Alt, 'Classroom112Shocked': Classroom112_shockedAlt, 'Classroom112Happy': Classroom112_happyAlt, 'Classroom112Confused': Classroom112_confusedAlt, 'Hallway110': Hallway110Alt, 'Hallway112': Hallway112Alt, 'Hallway112BlockedAcid': Hallway112_BlockedAcidAlt, 'Hallway112Acid': Hallway112_AcidAlt, 'Elevator': ElevatorAlt, 'SketchyGuy': SketchyGuyAlt, 'TiredKidSad': TiredKidSadAlt, 'TiredKidHappy': TiredKidHappyAlt, 'VendingMachine': VendingMachineAlt, 'Ittisak': IttisakAlt}






#MapLoading
MapLength = 250
MapWidth = 200

Outside103105Map = pygame.image.load('Images/maps/outside103and105map.png')             #0

TiredKidClassMap = pygame.image.load('Images/maps/105map.png')                          #1

Hallway103Map = pygame.image.load('Images/maps/103hallwaymap.png')                      #2

Hallway105Map = pygame.image.load('Images/maps/105hallwaymap.png')                      #3

CentreMap = pygame.image.load('Images/maps/centremap.png')                               #4

CentreMapDown = pygame.image.load('Images/maps/centredownmap.png')                       #5

CentreMapUp = pygame.image.load('Images/maps/centreupnmap.png')                           #6

Classroom110Map = pygame.image.load('Images/maps/110map.png')                          #7

Classroom112Map = pygame.image.load('Images/maps/112map.png')                          #8

Outside110112Map = pygame.image.load('Images/maps/outside110and112map.png')            #9

Hallway110Map = pygame.image.load('Images/maps/110hallwaymap.png')                     #10

Hallway112Map = pygame.image.load('Images/maps/112hallwaymap.png')                     #11

Room101Map = pygame.image.load('Images/maps/101Map.png')

MapListOriginal = {'Outside103105': Outside103105Map, 'TiredKidClass': TiredKidClassMap, 'Empty103': TiredKidClassMap, '103Hallway': Hallway103Map, '105Hallway': Hallway105Map, 'CentreRoom': CentreMap, 'CentreRoomPendar': CentreMap, 'Centre1012': CentreMapUp, 'Centre1315': CentreMapDown, 'Classroom110': Classroom110Map, 'Classroom110Ittisak': Classroom110Map, 'Ittisak': Classroom110Map, 'Classroom112Shocked': Classroom112Map, 'Classroom112Happy': Classroom112Map, 'Classroom112Confused': Classroom112Map, 'Outside110112': Outside110112Map, 'Hallway110': Hallway110Map, 'Hallway112': Hallway112Map, 'Hallway112BlockedAcid': Hallway112Map, 'Hallway112Acid': Hallway112Map, 'Elevator': Hallway103Map, 'OpenElevator': Hallway103Map, 'SketchyGuy': Hallway103Map, 'VendingMachine': Hallway103Map, 'TiredKidSad': TiredKidClassMap, 'TiredKidHappy': TiredKidClassMap,'Room101': Room101Map}

MapList = {}
for screen in MapListOriginal:
    MapList[screen] = pygame.transform.scale(MapListOriginal[screen], (MapLength, MapWidth))

MapNames= ['Outside 103 and 105', 'Classroom 105', 'Hallway 103', 'Hallway 105', 'Centre', 'Centre, 103 and 105', 'Centre, 110 and 112', 'Classroom 110', 'Classrooom 112', 'Outside 110 and 112', 'Hallway 110', 'Hallway 112', 'Elevator','Room 101']





#Arrow Loading
GreenRightPic = pygame.image.load('Images/Sprites/GreenRightPic.png')  #0
GreenLeftPic = pygame.image.load('Images/Sprites/GreenLeftPic.png')    #1
GreenDownPic = pygame.image.load('Images/Sprites/GreenDownPic.png')     #2
GreenUpPic = pygame.image.load('Images/Sprites/GreenUpPic.png')         #3

ArrowsOriginal = [GreenRightPic, GreenLeftPic, GreenDownPic, GreenUpPic]
Arrows = [GreenRightPic, GreenLeftPic, GreenDownPic, GreenUpPic]
for arrow in range(len(ArrowsOriginal)):
    Arrows[arrow] = pygame.transform.scale(ArrowsOriginal[arrow], (100,100))

#Inventory - HG
Inventory = pygame.image.load('Images/Sprites/Inventory.png')
Inventory = pygame.transform.scale(Inventory, (306,108))

#ItemLoading - HG
MonCan = pygame.image.load('Images/Sprites/MonCan.png')
Money = pygame.image.load('Images/Sprites/5dollars.png')
Keys = pygame.image.load('Images/Sprites/Keys.webp')
HCl = pygame.image.load('Images/Sprites/HCl.png')
WaterBottle = pygame.image.load('Images/Sprites/WaterBottle.png')
NaOH = pygame.image.load('Images/Sprites/NaOH.png')

ItemsOriginal = [MonCan, Keys, Money, HCl, WaterBottle, NaOH]
for i in range(len(ItemsOriginal)):
    if i == 2:
        ItemsOriginal[i] = pygame.transform.scale(ItemsOriginal[i], (83, 43))
    else:
        ItemsOriginal[i] = pygame.transform.scale(ItemsOriginal[i], (85,85))

#BaseChoosing
HClChoice = pygame.image.load('Images/Sprites/HCl.png')
WaterChoice = pygame.image.load('Images/Sprites/WaterBottle.png')
NaOHChoice = pygame.image.load('Images/Sprites/NaOH.png')
ChoiceItems = [HClChoice, WaterChoice, NaOHChoice]
for i in range(len(ChoiceItems)):
    ChoiceItems[i] = pygame.transform.scale(ChoiceItems[i], (150, 150))