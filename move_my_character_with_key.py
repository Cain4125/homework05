from pico2d import *

open_canvas()

character = load_image('animation_sheet.png')
ground = load_image('TUK_GROUND.png')
running = True
x = 0
frame = 0

while running:
    clear_canvas()
    ground.draw(400,300,800,600)
    character.clip_draw(frame*100,100,100,100,400,90)
    update_canvas()

def handle_events():
    pass




close_canvas()