import pygame

#Waking Dialogue
WakeDia1 = pygame.image.load('Images/Dialogue/Start/WakeDialogue1.png')
WakeDia2 = pygame.image.load('Images/Dialogue/Start/WakeDialogue2.png')
WakeDia3 = pygame.image.load('Images/Dialogue/Start/WakeDialogue3.png')
WakeDialogue = [WakeDia1, WakeDia2, WakeDia3]
for image in range(len(WakeDialogue)):
    WakeDialogue[image] = pygame.transform.scale(WakeDialogue[image], (600, 300))

#Vitelli Dialogue
VitelliDia1 = pygame.image.load('Images/Dialogue/Vitelli/VitelliDialogue1.png')
VitelliDia2 = pygame.image.load('Images/Dialogue/Vitelli/VitelliDialogue2.png')
VitelliDia3 = pygame.image.load('Images/Dialogue/Vitelli/VitelliDialogue3.png')
VitelliRight = pygame.image.load('Images/Dialogue/Vitelli/VitelliRight.png')
VitelliWrong = pygame.image.load('Images/Dialogue/Vitelli/VitelliWrong.png')

VitelliDialogue = [VitelliDia1, VitelliDia2, VitelliDia3, VitelliRight, VitelliWrong]
for image in range(len(VitelliDialogue)):
    VitelliDialogue[image] = pygame.transform.scale(VitelliDialogue[image], (600, 300))

#TiredKidDialogue

TiredKidDia1 = pygame.image.load('Images/Dialogue/TiredKid/TiredKidDia1.png')
TiredKidDia15 = pygame.image.load('Images/Dialogue/TiredKid/TiredKidDia1.5.png')
TiredKidDiaQ1 = pygame.image.load('Images/Dialogue/TiredKid/TiredKidDiaQ1.png')
TiredKidDia3 = pygame.image.load('Images/Dialogue/TiredKid/TiredKidDia3.png')
TiredKidDia4 = pygame.image.load('Images/Dialogue/TiredKid/TiredKidDia4.png')
TiredKidDia45 = pygame.image.load('Images/Dialogue/TiredKid/TiredKidDia4.5.png')
TiredKidDia5 = pygame.image.load('Images/Dialogue/TiredKid/TiredKidDia5.png')
TiredKidDiaQ2 = pygame.image.load('Images/Dialogue/TiredKid/TiredKidDiaQ2.png')
TiredKidDia6 = pygame.image.load('Images/Dialogue/TiredKid/TiredKidDia6.png')
TiredKidDia7 = pygame.image.load('Images/Dialogue/TiredKid/TiredKidDia7.png')
TiredKidDia8 = pygame.image.load('Images/Dialogue/TiredKid/TiredKidDia8.png')
#Pendar Dialogue!
PendarDia1 = pygame.image.load('Images/Dialogue/PeopleBlockingYou/PendarDialogue1.png')

TiredKidDialogue1 = [TiredKidDia1, TiredKidDia15, TiredKidDiaQ1, TiredKidDia3, TiredKidDia4, TiredKidDia45, TiredKidDia5, PendarDia1]
TiredKidDialogueAlt1 = []
for image in TiredKidDialogue1:
    scaled_image = pygame.transform.scale(image, (600, 300))
    TiredKidDialogueAlt1.append(scaled_image)

TiredKidDialogue2 = [TiredKidDiaQ2, TiredKidDia6, TiredKidDia7, TiredKidDia8]
TiredKidDialogueAlt2 = []
for image in TiredKidDialogue2:
    scaled_image = pygame.transform.scale(image, (600, 300))
    TiredKidDialogueAlt2.append(scaled_image)

#SketchyKid -H.W.
SketchyKid1 = pygame.image.load('Images/Dialogue/SketchyKid/9.png')
SketchyKid2 = pygame.image.load('Images/Dialogue/SketchyKid/10.png')
SketchyKid3 = pygame.image.load('Images/Dialogue/SketchyKid/11.png')
SketchyKid4 = pygame.image.load('Images/Dialogue/SketchyKid/12.png')
SketchyKid5 = pygame.image.load('Images/Dialogue/SketchyKid/13.png')
SketchyKid_Complete = pygame.image.load('Images/Dialogue/SketchyKid/17.png')


#forming list of dialogue Images -H.W.
SketchyKidDialogue = [SketchyKid1, SketchyKid2, SketchyKid3, SketchyKid4, SketchyKid5, SketchyKid_Complete]
SketchyKidDialogueAlt = []
#Creating Alt dialogue, containing resized images -H.W.
for image in SketchyKidDialogue:
    scaled_image = pygame.transform.scale(image, (600, 300))
    SketchyKidDialogueAlt.append(scaled_image)

#Vending Machine Dialogue -H.W.
VendingMachine1 = pygame.image.load('Images/Dialogue/VendingMachine/VendingMachine_Money.png')
VendingMachine2 = pygame.image.load('Images/Dialogue/VendingMachine/VendingMachine_No_Money.png')
VendingMachine3 = pygame.image.load('Images/Dialogue/VendingMachine/VendingMachine_Used.png')

#Forming List -H.W.
VendingMachineDialogue = [VendingMachine1, VendingMachine2, VendingMachine3]
VendingMachineDialogueAlt = []
#Creating Alt dialogue, containing resized images -H.W.
for image in VendingMachineDialogue:
    scaled_image = pygame.transform.scale(image, (600, 300))
    VendingMachineDialogueAlt.append(scaled_image)

#Kamkar
Kamkar1 = pygame.image.load('Images/Dialogue/Kamkar/2.png')
Kamkar2 = pygame.image.load('Images/Dialogue/Kamkar/3.png')

#loading Kamkar Dialogue and questions, resizing them -H.W.

#Kamkar Questions
KamkarQ1 = pygame.image.load('Images/Dialogue/Kamkar/4.png')
KamkarQ2 = pygame.image.load('Images/Dialogue/Kamkar/5.png')
KamkarQ3 = pygame.image.load('Images/Dialogue/Kamkar/6.png')
KamkarQ4 = pygame.image.load('Images/Dialogue/Kamkar/7.png')

KamkarQuestions = [KamkarQ1, KamkarQ2, KamkarQ3, KamkarQ4]
KamkarQuestionsAlt = []
for image in KamkarQuestions:
    scaled_image = pygame.transform.scale(image, (600, 300))
    KamkarQuestionsAlt.append(scaled_image)

Kamkar3 = pygame.image.load('Images/Dialogue/Kamkar/8.png')
Kamkar4 = pygame.image.load('Images/Dialogue/Kamkar/19.png')

KamkarDialogue = [Kamkar1, Kamkar2, Kamkar3, Kamkar4]
KamkarDialogueAlt = []
for image in KamkarDialogue:
    scaled_image = pygame.transform.scale(image, (600, 300))
    KamkarDialogueAlt.append(scaled_image)

KamkarAllDialogue = {"dia":KamkarDialogueAlt,"ques": KamkarQuestionsAlt} #Combinging lists into one list to swap between questions or dialogue -H.W.

#AcidGirls dialogue -G.P.
#associate all images to a variable (to be able to call on it)
AcidGirlsDia05 = pygame.image.load('Images/Dialogue/AcidGirls/AcidGirlsDia0.5.png')
AcidGirlsDia1 = pygame.image.load('Images/Dialogue/AcidGirls/AcidGirlsDia1.png')
AcidGirlsDia20 = pygame.image.load('Images/Dialogue/AcidGirls/AcidGirlsDia2.0.png')
AcidGirlsDia21 = pygame.image.load('Images/Dialogue/AcidGirls/AcidGirlsDia2.1.png')
AcidGirlsDia22 = pygame.image.load('Images/Dialogue/AcidGirls/AcidGirlsDia2.2.png')
AcidGirlsDia221 = pygame.image.load('Images/Dialogue/AcidGirls/AcidGirlsDia2.21.png')
AcidGirlsDia3= pygame.image.load('Images/Dialogue/AcidGirls/AcidGirlsDia3.png')
AcidGirlsDia4= pygame.image.load('Images/Dialogue/AcidGirls/AcidGirlsDia4.png')

#Putting the acid girls images in a list, so D_Acid in MainFile can pick which one to show -G.P
AcidGirlsDialogue = [AcidGirlsDia05, AcidGirlsDia1, AcidGirlsDia20, AcidGirlsDia21, AcidGirlsDia22, AcidGirlsDia221, AcidGirlsDia3, AcidGirlsDia4]
AcidGirlsDialogueAlt = []
for image in AcidGirlsDialogue:
    scaled_image = pygame.transform.scale(image, (600, 300)) # Resizes each image to fit the dialogue box
    AcidGirlsDialogueAlt.append(scaled_image)

# Dial for when speaking to different people about acid - GP/HG
AcidQuestion = pygame.image.load('Images/Dialogue/ExtraAcidDialogue/Acid Question.png')
HClBase = pygame.image.load('Images/Dialogue/ExtraAcidDialogue/HClBase.png')
WaterBase = pygame.image.load('Images/Dialogue/ExtraAcidDialogue/WaterBase.png')
RightBase = pygame.image.load('Images/Dialogue/ExtraAcidDialogue/RightBase.png')
AcidPourQ = pygame.image.load('Images/Dialogue/ExtraAcidDialogue/AcidPourQ.png')
GoBack = pygame.image.load('Images/Dialogue/ExtraAcidDialogue/GoBack.png')

WhichAcidDia = [AcidQuestion, HClBase, WaterBase, RightBase, AcidPourQ, GoBack]
for image in range(len(WhichAcidDia)):
    WhichAcidDia[image] = pygame.transform.scale(WhichAcidDia[image], (600, 300))

#MathProfs dialogue -G.P.
MathBlockDia1 = pygame.image.load('Images/Dialogue/PeopleBlockingYou/MathBlock_1.png')
MathBlockDia2 = pygame.image.load('Images/Dialogue/PeopleBlockingYou/MathBlock_2.png')
MathBlockDia3 = pygame.image.load('Images/Dialogue/PeopleBlockingYou/MathBlock3.png')
MathBlockDia4 = pygame.image.load('Images/Dialogue/PeopleBlockingYou/MathBlock4.png')
MathBlockDia5 = pygame.image.load('Images/Dialogue/PeopleBlockingYou/MathBlock5.png')
#Putting the math profs images in a list, so D_Math in MainFile can pick which one to show -G.P.
MathBlockDialogue = [MathBlockDia1, MathBlockDia2, MathBlockDia3, MathBlockDia4, MathBlockDia5]
MathBlockDialogueAlt = []
for image in MathBlockDialogue:
    scaled_image = pygame.transform.scale(image, (600, 300)) # Resizes each image to fit the dialogue box
    MathBlockDialogueAlt.append(scaled_image)
    
# Ittisak dialogue
# coded by fae!!! 

# actual dialogue boxes for ittisaks first interaction - F.N
ittisakdia1 = pygame.image.load('Images/Dialogue/Ittisak/IttisakDialogue1.png')
ittisakdiaA1 = pygame.image.load('Images/Dialogue/Ittisak/IttisakDialogue1.1.png')
ittisakdiaA2 = pygame.image.load('Images/Dialogue/Ittisak/IttisakDialogue1.2.png')
ittisakdia2 = pygame.image.load('Images/Dialogue/Ittisak/IttisakDialogue2.png')
ittisakdia3 = pygame.image.load('Images/Dialogue/Ittisak/IttisakDialogue3.png')
ittisakdia4 = pygame.image.load('Images/Dialogue/Ittisak/IttisakDialogueDone.png')
ittisakdone = pygame.image.load('Images/Dialogue/Ittisak/IttisakDialogueDone.png')

# the minigame/ questions needed to solve for ittisaks help - F.N
ittisakq1 = pygame.image.load('Images/Dialogue/Ittisak/IttisakMinigame1.png')
ittisakq2 = pygame.image.load('Images/Dialogue/Ittisak/IttisakMinigame2.png')
ittisakq3 = pygame.image.load('Images/Dialogue/Ittisak/IttisakMinigame3.png')


# for each image, resize them to match the screen when dialogue appears - F.N
IttisakDialogue = [ittisakdia1, ittisakdiaA1, ittisakdiaA2, ittisakdia2, ittisakdia3, ittisakdia4, ittisakdone]
ScaledIttisakD = []

# create a list with each dialogue option inside -F.N
# in this list, create a for loop to scale each object inside the list. - F.N
for image in IttisakDialogue:
    scaled = pygame.transform.scale(image, (600, 300))
    ScaledIttisakD.append(scaled)

# scale the dialogue for the minigame dialogue as well! - F.N
IMinigameD = [ittisakq1, ittisakq2, ittisakq3]
ScaledIMinigame = []

for image in IMinigameD:
    scaled = pygame.transform.scale(image, (600, 300))
    ScaledIMinigame.append(scaled)