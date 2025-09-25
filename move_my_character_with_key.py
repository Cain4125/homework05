from pico2d import *

open_canvas()

character = load_image('animation_sheet.png')
ground = load_image('TUK_GROUND.png')
running = True
x = 0
frame = 0
dir = 0

def handle_events():
    global running, dir

    global x

    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_RIGHT:
                dir += 1
            elif event.key == SDLK_LEFT:
                dir += -1
            elif event.key == SDLK_ESCAPE:
                running = False
        elif event.type == SDL_KEYUP:
            if event.key == SDLK_RIGHT:
                dir -= 1
            elif event.key == SDLK_LEFT:
                dir += 1

while running:
    clear_canvas()
    ground.draw(400,300,800,600)
    character.clip_draw(frame*100,100,100,100,x,90)
    update_canvas()
    handle_events()
    frame = (frame + 1) % 8
    x += dir * 5
    delay(0.05)



close_canvas()