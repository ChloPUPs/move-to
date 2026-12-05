# A program in which a square is drawn... How very revolutionary.

import pygame as pg

FRAMERATE = 60
BACKGROUND_COLOR = "orange"
SQUARE_COLOR = "blue"
PLAYER_SPEED = 4.0

pg.init()

screen = pg.display.set_mode((640, 480))
clock = pg.Clock()

running = True

my_humble_square = pg.FRect(200, 200, 32, 32)
current_square_target = my_humble_square.center

while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        elif event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
            current_square_target = pg.mouse.get_pos()

    dist = (pg.Vector2(my_humble_square.center) - pg.Vector2(current_square_target))

    if abs(dist.x) >= PLAYER_SPEED or abs(dist.y) >= PLAYER_SPEED:
        direction = dist * -1
        if direction != (0, 0):
            direction = direction.normalize()

        my_humble_square.center += direction * PLAYER_SPEED

    screen.fill(BACKGROUND_COLOR)
    pg.draw.rect(screen, SQUARE_COLOR, my_humble_square)

    clock.tick(FRAMERATE)
    pg.display.flip()

pg.quit()
