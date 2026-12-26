# Bussola digital — Micro:bit (Python)
from microbit import *

DIRECOES = ["N", "NE", "L", "SE", "S", "SO", "O", "NO"]
SETAS = [Image.ARROW_N, Image.ARROW_NE, Image.ARROW_E, Image.ARROW_SE,
         Image.ARROW_S, Image.ARROW_SW, Image.ARROW_W, Image.ARROW_NW]

def direcao(graus):
    return DIRECOES[round(graus / 45) % 8]

compass.calibrate()
while True:
    graus = compass.heading()          # 0 = norte
    indice = round(graus / 45) % 8
    display.show(SETAS[indice])
    if button_a.was_pressed():
        display.scroll("{} {} graus".format(direcao(graus), graus))
    sleep(200)
