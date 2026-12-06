import pygame
from pygame.locals import *

#BackgroundLoading
InstructionsPage = pygame.image.load('Images/Backgrounds/InstructionsPage2.png')
InstructionsPageAlt = pygame.transform.scale(InstructionsPage, (1250,750)) #1
backbutton = pygame.Rect(0,0,200,100)

VitelliClass = pygame.image.load('Images/Backgrounds/VitelliClass.jpg')
VitelliClassAlt = pygame.transform.scale(VitelliClass, (1250,750))         #2

Outside103105 = pygame.image.load('Images/Backgrounds/Outside103105.jpg')
Outside103105Alt = pygame.transform.scale(Outside103105, (1250,750))      #3

TiredKidClass = pygame.image.load('Images/Backgrounds/TiredKidClass.jpg')
TiredKidClassAlt = pygame.transform.scale(TiredKidClass, (1250,750))     #4

Empty103 = pygame.image.load('Images/Backgrounds/Empty103.png')
Empty103Alt = pygame.transform.scale(Empty103, (1250,750))

Hallway103 = pygame.image.load('Images/Backgrounds/103Hallway.jpg')
Hallway103Alt = pygame.transform.scale(Hallway103, (1250,750))           #5

Hallway105 = pygame.image.load('Images/Backgrounds/105Hallway.jpg')
Hallway105Alt = pygame.transform.scale(Hallway105, (1250,750))           #6

CentreRoom = pygame.image.load('Images/Backgrounds/CentreRoom.png')
CentreRoomAlt = pygame.transform.scale(CentreRoom, (1250,750))          #7

CentreRoomPendar = pygame.image.load('Images/Backgrounds/CentreRoom-Pendar.png')
CentreRoomPendarAlt = pygame.transform.scale(CentreRoomPendar, (1250,750))  

Centre1012 = pygame.image.load('Images/Backgrounds/Centre1012.jpg')
Centre1012Alt = pygame.transform.scale(Centre1012, (1250,750))          #8

Centre1315 = pygame.image.load('Images/Backgrounds/Centre1315.jpg')
Centre1315Alt = pygame.transform.scale(Centre1315, (1250,750))          #9

Outside110112 = pygame.image.load('Images/Backgrounds/Outside-110-112.jpg')
Outside110112Alt = pygame.transform.scale(Outside110112, (1250,750))

Classroom110_Ittisak = pygame.image.load('Images/Backgrounds/Classroom110_Ittisak.png')
Classroom110_IttisakAlt = pygame.transform.scale(Classroom110_Ittisak, (1250,750))

Classroom110 = pygame.image.load('Images/Backgrounds/Classroom110.jpg')
Classroom110Alt = pygame.transform.scale(Classroom110, (1250,750))

Classroom112_shocked = pygame.image.load('Images/Backgrounds/Acid-Girls_Shocked.png')
Classroom112_shockedAlt = pygame.transform.scale(Classroom112_shocked, (1250,750))

Classroom112_confused = pygame.image.load('Images/Backgrounds/Acid-Girls_Confused.png')
Classroom112_confusedAlt = pygame.transform.scale(Classroom112_confused, (1250,750))

Classroom112_happy = pygame.image.load('Images/Backgrounds/Acid-Girls_Happy.png')
Classroom112_happyAlt = pygame.transform.scale(Classroom112_happy, (1250,750))

Hallway110 = pygame.image.load('Images/Backgrounds/110Hallway.jpg')
Hallway110Alt = pygame.transform.scale(Hallway110, (1250,750))

Hallway112 = pygame.image.load('Images/Backgrounds/112Hallway.png')
Hallway112Alt = pygame.transform.scale(Hallway112, (1250,750))

Hallway112_BlockedAcid = pygame.image.load('Images/Backgrounds/112Hallway_Blocked_Acid.png')
Hallway112_BlockedAcidAlt = pygame.transform.scale(Hallway112_BlockedAcid, (1250,750))

Hallway112_Acid = pygame.image.load('Images/Backgrounds/112Hallway_Acid.png')
Hallway112_AcidAlt = pygame.transform.scale(Hallway112_Acid, (1250,750))

Elevator = pygame.image.load('Images/Backgrounds/Elevator.jpg')
ElevatorAlt = pygame.transform.scale(Elevator, (1250,750))

SketchyGuy = pygame.image.load('Images/Backgrounds/SktechyGuy-Closeup.jpg')
SketchyGuyAlt = pygame.transform.scale(SketchyGuy, (1250,750))

TiredKidSad = pygame.image.load('Images/Backgrounds/TiredKid-Tired.jpg')
TiredKidSadAlt = pygame.transform.scale(TiredKidSad, (1250,750))

TiredKidHappy = pygame.image.load('Images/Backgrounds/TiredKid-Happy.jpg')
TiredKidHappyAlt = pygame.transform.scale(TiredKidHappy, (1250,750))

VendingMachine = pygame.image.load('Images/Backgrounds/VendingMachine.jpg')
VendingMachineAlt = pygame.transform.scale(VendingMachine, (1250,750))

Ittisak = pygame.image.load('Images/Backgrounds/IttisakCloseUp.png')
IttisakAlt = pygame.transform.scale(Ittisak, (1250,750))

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

OriginalBackgroundList = {'InstructionsPage': InstructionsPage, 'VitelliClass': VitelliClass, 'Outside103105': Outside103105, 'TiredKidClass': TiredKidClass, 'Empty103': Empty103, '103Hallway': Hallway103, '105Hallway': Hallway105, 'CentreRoom': CentreRoom, 'CentreRoomPendar': CentreRoomPendar, 'Centre1012': Centre1012, 'Centre1315': Centre1315, 'Outside110112': Outside110112, 'Classroom110Ittisak': Classroom110_Ittisak, 'Classroom110': Classroom110, 'Classroom112Shocked': Classroom112_shocked, 'Classroom112Happy': Classroom112_happy, 'Classroom112Confused': Classroom112_confused, 'Hallway110': Hallway110, 'Hallway112': Hallway112, 'Hallway112BlockedAcid': Hallway112_BlockedAcid, 'Hallway112Acid': Hallway112_Acid, 'Elevator': Elevator, 'SketchyGuy': SketchyGuy, 'TiredKidSad': TiredKidSad, 'TiredKidHappy': TiredKidHappy, 'VendingMachine': VendingMachine, 'Ittisak': Ittisak}
BackgroundList = {'InstructionsPage': InstructionsPageAlt, 'VitelliClass': VitelliClassAlt, 'Outside103105': Outside103105Alt, 'TiredKidClass': TiredKidClassAlt, 'Empty103': Empty103Alt, '103Hallway': Hallway103Alt, '105Hallway': Hallway105Alt, 'CentreRoom': CentreRoomAlt, 'CentreRoomPendar': CentreRoomPendarAlt, 'Centre1012': Centre1012Alt, 'Centre1315': Centre1315Alt, 'Outside110112': Outside110112Alt, 'Classroom110Ittisak': Classroom110_IttisakAlt, 'Classroom110': Classroom110Alt, 'Classroom112Shocked': Classroom112_shockedAlt, 'Classroom112Happy': Classroom112_happyAlt, 'Classroom112Confused': Classroom112_confusedAlt, 'Hallway110': Hallway110Alt, 'Hallway112': Hallway112Alt, 'Hallway112BlockedAcid': Hallway112_BlockedAcidAlt, 'Hallway１１２Acid': Hallway１１２_AcidAlt, 'Elevator': ElevatorAlt, 'SketchyGuy': SketchyGuyAlt, 'TiredKidSad': TiredKidSadAlt, 'TiredKidHappy': TiredKidHappyAlt, 'VendingMachine': VendingMachineAlt, 'Ittisak': IttisakAlt}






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

MapListOriginal = {'Outside103105': Outside103105Map, 'TiredKidClass': TiredKidClassMap, 'Empty103': TiredKidClassMap, '103Hallway': Hallway103Map, '105Hallway': Hallway105Map, 'CentreRoom': CentreMap, 'CentreRoomPendar': CentreMap, 'Centre1012': CentreMapUp, 'Centre1315': CentreMapDown, 'Classroom110': Classroom110Map, 'Classroom110Ittisak': Classroom110Map, 'Ittisak': Classroom110Map, 'Classroom112Shocked': Classroom112Map, 'Classroom112Happy': Classroom112Map, 'Classroom112Confused': Classroom112Map, 'Outside110112': Outside110112Map, 'Hallway110': Hallway110Map, 'Hallway112': Hallway112Map, 'Hallway112BlockedAcid': Hallway112Map, 'Hallway112Acid': Hallway112Map, 'Elevator': Hallway103Map, 'SketchyGuy': Hallway103Map, 'VendingMachine': Hallway103Map, 'TiredKidSad': TiredKidClassMap, 'TiredKidHappy': TiredKidClassMap,'Room101': Room101Map}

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

#ItemLoading
MonCan = pygame.image.load('Images/Sprites/MonCan.png')
Money = pygame.image.load('Images/Sprites/5dollars.png')
Money = pygame.transform.scale(Money, (200,100))
Keys = pygame.image.load('Images/Sprites/Keys.webp')
ItemsOriginal = [MonCan, Keys]
for i in range(len(ItemsOriginal)):
    ItemsOriginal[i] = pygame.transform.scale(ItemsOriginal[i], (100,100))
ItemsOriginal.append(Money)