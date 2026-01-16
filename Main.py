# initialization stuffs
import ctypes
ctypes.windll.user32.SetProcessDPIAware()
import random
import pygame
import pygame.gfxdraw
import numpy
pygame.init()
screen = pygame.display.set_mode((1920, 1080))
clock = pygame.time.Clock()
run = True
state = "start"
pygame.font.init()
#screw you github
TitleFont = pygame.font.SysFont("Arial", 150)
ButtonFont = pygame.font.SysFont("Arial", 50)
QFont = pygame.font.SysFont("Arial", 30)
NormFont = pygame.font.SysFont("Arial", 50)
# Start Page
title = TitleFont.render("Maxwell's Physics Lab", True, "black")
buttonTxt = ButtonFont.render("Start Lab", True, "black")
startButton = pygame.rect.Rect(screen.get_width() // 5, 3 * screen.get_height() // 5, 3 * screen.get_width() // 5,
                               screen.get_height() // 5)
# base
partPos = (screen.get_width() // 10, screen.get_height() // 2)
q = round(random.uniform(1, 9), 2)
b = round(random.uniform(0.5, 1), 2)
v = round(random.uniform(4, 5), 2)
posNeg = random.choice([1, -1])
qr = q * 10 ** -19 * posNeg  # C
vr = v * 10 ** 6  # M/s
vx = vr  # M/s
vy = 0  # M/s
qTxt = NormFont.render("|Q| = " + str(numpy.abs(q)) + "*10^-19C", True, "black")
qPart = QFont.render("Q", True, "white")
bTxt = NormFont.render("|B| = " + str(b) + "T", True, "black")
xTxt = NormFont.render("x", True, "black")
vPartTxt = QFont.render("V", True, "black")
vTxt = NormFont.render("V= " + str(v) + "*10^6 m/s", True, "black")
runSimButton = pygame.rect.Rect(4 * screen.get_width() // 5 + 20, 4 * screen.get_height() // 5,
                                screen.get_width() // 5 - 40, screen.get_height() // 5 - 10)
runSimText = ButtonFont.render("Run", True, "black")
magField = []
for x in range(5):
    for y in range(9):
        magField.append(((.3 + (0.1 * x)) * screen.get_width(), (.1 + y / 10) * screen.get_height()))
# Running
r = round(random.uniform(1, 2), 2)
rr = r * 10 ** -2  # meters
rTxt = NormFont.render("R= " + str(r) + "*10^-2 m", True, "black")
chargeTxt = NormFont.render("Charge?", True, "black")
posButTxt = ButtonFont.render("+", True, "black")
negButTxt = ButtonFont.render("-", True, "black")
massTxt = NormFont.render("Mass? (u) ", True, "black")
answer = ""
boxClicked = False
massBox = pygame.rect.Rect(4 * screen.get_width() // 5 + 20, 750,
                           screen.get_width() // 5 - 40, screen.get_height() // 10 - 10)
posButton = pygame.rect.Rect(4 * screen.get_width() // 5 + 20, 550,
                             screen.get_width() // 10 - 40, screen.get_height() // 10)
negButton = pygame.rect.Rect(9 * screen.get_width() // 10 + 20, 550,
                             screen.get_width() // 10 - 40, screen.get_height() // 10)
checkButton = pygame.rect.Rect(4 * screen.get_width() // 5 + 20, 4 * screen.get_height() // 5,
                               screen.get_width() // 5 - 40, screen.get_height() // 5 - 10)
checkTxt = NormFont.render("Check?", True, "black")
c = 0
mass = numpy.abs(qr) * b * rr / vr  # C * T * M / M/s
print("B= ", b)
print("q= ", q)
print("qr= ", qr)
print("v= ", v)
print("vr= ", vr)
print("r= ", r)
print("rr= ", rr)
print("mass= ", mass)
debugTime = 0
simTime = 0
pastBoundary = 0
# 10 px = 1mm
# 1 second = 10^-7 sec
um = mass / (1.66 * 10 ** -27)
finalRes = TitleFont.render("Final Result", True, "black")
realMassU = NormFont.render("Real Mass: " + str(um) + "u", True, "black")
realMass = NormFont.render("Real Mass: " + str(numpy.format_float_scientific(mass, precision=6)) + "kg", True, "black")
chargeCheck = NormFont.render("Correct Charge: +" if posNeg == 1 else "Correct Charge: -", True, "black")
#
while run:
    # Event polling
    for event in pygame.event.get():
        # Quiting
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if state == "start" and startButton.collidepoint(pygame.mouse.get_pos()):
                state = "base"
            if state == "base" and runSimButton.collidepoint(pygame.mouse.get_pos()):
                state = "running"
            if state == "simDone":
                if posButton.collidepoint(pygame.mouse.get_pos()): c = 1
                if negButton.collidepoint(pygame.mouse.get_pos()): c = -1
                if massBox.collidepoint(pygame.mouse.get_pos()):
                    boxClicked = True
                else:
                    boxClicked = False
                if runSimButton.collidepoint(pygame.mouse.get_pos()):
                    state = "check"
        if event.type == pygame.KEYDOWN and boxClicked:
            if event.key == pygame.K_BACKSPACE:
                answer = answer[:-1]
            else:
                answer += event.unicode

            # Rendering
    screen.fill("white")
    if state == "start":
        screen.blit(title, title.get_rect(center=(screen.get_width() // 2, screen.get_height() // 5)))
        pygame.draw.rect(screen, "yellow" if startButton.collidepoint(pygame.mouse.get_pos()) else "green", startButton)
        screen.blit(buttonTxt, buttonTxt.get_rect(center=startButton.center))
    if state == "base" or state == "running" or state == "simDone":
        pygame.draw.line(screen, "black", (screen.get_width() // 5, 0), (screen.get_width() // 5, screen.get_height()),
                         10)
        pygame.draw.line(screen, "black", (4 * screen.get_width() // 5, 0),
                         (4 * screen.get_width() // 5, screen.get_height()), 10)
        pygame.draw.line(screen, "white", (screen.get_width() // 5, screen.get_height() // 2 - 40),
                         (screen.get_width() // 5, screen.get_height() // 2 + 40), 11)
        pygame.draw.circle(screen, "black", partPos, 20)

        screen.blit(qPart, qPart.get_rect(center=partPos))
        screen.blit(qTxt, qTxt.get_rect(center=(9 * screen.get_width() // 10, 100)))
        screen.blit(bTxt, bTxt.get_rect(center=(9 * screen.get_width() // 10, 200)))
        screen.blit(vTxt, vTxt.get_rect(center=(9 * screen.get_width() // 10, 300)))
        if state == "base":
            pygame.draw.line(screen, "blue", partPos, (screen.get_width() // 5, screen.get_height() // 2))
            pygame.draw.polygon(screen, "blue", [(screen.get_width() // 5 - 30, screen.get_height() // 2 - 10),
                                                 (screen.get_width() // 5, screen.get_height() // 2),
                                                 (screen.get_width() // 5 - 30, screen.get_height() // 2 + 10)])
            screen.blit(vPartTxt,
                        vPartTxt.get_rect(center=(3 * screen.get_width() // 20, screen.get_height() // 2 - 25)))
            pygame.draw.rect(screen, "yellow" if runSimButton.collidepoint(pygame.mouse.get_pos()) else "green",
                             runSimButton)
            screen.blit(runSimText, runSimText.get_rect(center=runSimButton.center))
        simTime = clock.get_time() * 10 ** -11
        if state == "running" and not pastBoundary:
            partPos = (partPos[0] + vr * simTime * 10000, partPos[1])
            # pos=pos+(v(m/s)⋅simTime(s))×1000(mm/m)×10(px/mm)
            if partPos[0] >= screen.get_width() // 5:
                pastBoundary = True
                partPos = (screen.get_width() // 5, screen.get_height() // 2)
        if state == "running" and pastBoundary:
            ax = qr * vy * b / mass
            ay = -qr * vx * b / mass
            vx = vx + ax * simTime
            vy = vy + ay * simTime
            partPos = (partPos[0] + (vx * simTime) * 10000, partPos[1] + (vy * simTime) * 10000)
            pygame.draw.line(screen, "blue", (screen.get_width() // 5, screen.get_height() // 2 - 100 * r * posNeg),
                             partPos)
        if (state == "running" or state == "simDone") and pastBoundary:
            if posNeg == 1:
                vectToStart = numpy.array([0, screen.get_height() // 2 - int(r * 100)])
                vectToPos = numpy.array(
                    [partPos[0] - screen.get_width() // 5, screen.get_height() // 2 - int(r * 100) - partPos[1]])
                angleFromStart = numpy.degrees(numpy.arccos((numpy.vecdot(vectToStart, vectToPos)) / (
                            numpy.linalg.norm(vectToStart) * numpy.linalg.norm(vectToPos))))
                pygame.gfxdraw.arc(screen, screen.get_width() // 5, screen.get_height() // 2 - int(r * 100),
                                   int(r * 100), -90 + int(angleFromStart), 90, (0, 0, 0))
            if posNeg == -1:
                vectToStart = numpy.array([0, screen.get_height() // 2 + int(r * 100)])
                vectToPos = numpy.array(
                    [partPos[0] - screen.get_width() // 5, screen.get_height() // 2 + int(r * 100) - partPos[1]])
                angleFromStart = numpy.degrees(numpy.arccos((numpy.vecdot(vectToStart, vectToPos)) / (
                        numpy.linalg.norm(vectToStart) * numpy.linalg.norm(vectToPos))))
                pygame.gfxdraw.arc(screen, screen.get_width() // 5, screen.get_height() // 2 + int(r * 100),
                                   int(r * 100), -90, -90 + int(angleFromStart), (0, 0, 0))

        if pastBoundary and partPos[0] <= screen.get_width() // 5:
            state = "simDone"
        if state == "simDone":
            screen.blit(rTxt, rTxt.get_rect(center=(9 * screen.get_width() // 10, 400)))
            screen.blit(chargeTxt, chargeTxt.get_rect(center=(9 * screen.get_width() // 10, 500)))
            pygame.draw.rect(screen, "yellow" if posButton.collidepoint(pygame.mouse.get_pos()) or c == 1 else "green",
                             posButton)
            pygame.draw.rect(screen, "yellow" if negButton.collidepoint(pygame.mouse.get_pos()) or c == -1 else "green",
                             negButton)
            screen.blit(posButTxt, posButTxt.get_rect(center=posButton.center))
            screen.blit(negButTxt, negButTxt.get_rect(center=negButton.center))
            screen.blit(massTxt, massTxt.get_rect(center=(9 * screen.get_width() // 10, 700)))
            pygame.draw.rect(screen, "black", massBox, 3)
            answerTxt = ButtonFont.render(answer, True, (0, 0, 0))
            screen.blit(answerTxt, answerTxt.get_rect(center=massBox.center))
            pygame.draw.rect(screen, "yellow" if runSimButton.collidepoint(pygame.mouse.get_pos()) else "green",
                             runSimButton)
            screen.blit(checkTxt, checkTxt.get_rect(center=runSimButton.center))
        for pos in magField:
            screen.blit(xTxt, pos)
    if state == "check":
        if c == posNeg and numpy.isclose(float(answer), um, rtol=.05):
            screen.fill("green")
        else:
            screen.fill("red")
        yourMassU = NormFont.render("Your Mass: " + answer + "u", True, "black")
        yourMass = NormFont.render(
            "Your Mass: " + str(numpy.format_float_scientific(float(answer) * 1.66 * 10 ** -27, precision=6)) + "kg",
            True, "black")
        yourCharge = NormFont.render("Your Charge: +" if c == 1 else "Your Charge: -", True, "black")
        screen.blit(finalRes, finalRes.get_rect(center=(screen.get_width() // 2, 75)))
        screen.blit(chargeCheck, chargeCheck.get_rect(center=(screen.get_width() // 2, 200)))
        screen.blit(yourCharge, yourCharge.get_rect(center=(screen.get_width() // 2, 300)))
        screen.blit(realMassU, realMassU.get_rect(center=(screen.get_width() // 2, 400)))
        screen.blit(realMass, realMass.get_rect(center=(screen.get_width() // 2, 500)))
        screen.blit(yourMassU, yourMassU.get_rect(center=(screen.get_width() // 2, 600)))
        screen.blit(yourMass, yourMass.get_rect(center=(screen.get_width() // 2, 700)))

    # done
    pygame.display.flip()
    clock.tick(60)
# end
pygame.quit()
