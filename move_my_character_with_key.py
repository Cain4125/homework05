#Drill 05
from pico2d import *

open_canvas()

character = load_image('animation_sheet.png')
ground = load_image('TUK_GROUND.png')
running = True
x = 800 // 2
frame = 0
dir_x = 0
y = 600 // 2
dir_y = 0
RL = 300
last_dir = 'right'

def handle_events():
    global running, dir_x, dir_y
    global RL, frame, last_dir
    global x,y

    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_RIGHT:
                RL = 100
                dir_x += 1
                last_dir = 'right'
            elif event.key == SDLK_LEFT:
                RL = 0
                dir_x += -1
                last_dir = 'left'
            elif event.key == SDLK_UP:
                dir_y += 1
                RL = 100 if last_dir == 'right' else 0
            elif event.key == SDLK_DOWN:
                dir_y += -1
                RL = 100 if last_dir == 'right' else 0
            elif event.key == SDLK_ESCAPE:
                running = False
        elif event.type == SDL_KEYUP:
            if event.key == SDLK_RIGHT:
                dir_x -= 1
                if dir_x == 0 and dir_y == 0:  # 모든 이동이 멈췄을 때만
                    RL = 300
            elif event.key == SDLK_LEFT:
                dir_x += 1
                if dir_x == 0 and dir_y == 0:
                    RL = 200
            elif event.key == SDLK_UP:
                dir_y -= 1
                if dir_x == 0 and dir_y == 0:  # 모든 이동이 멈췄을 때만
                    RL = 300 if last_dir == 'right' else 200
            elif event.key == SDLK_DOWN:
                dir_y += 1
                if dir_x == 0 and dir_y == 0:  # 모든 이동이 멈췄을 때만
                    RL = 300 if last_dir == 'right' else 200

while running:
    clear_canvas()
    ground.draw(400,300,800,600)
    character.clip_draw(frame*100,RL,100,100,x,y)
    update_canvas()
    handle_events()
    if 15 < x + dir_x * 5 < 780:
        x += dir_x * 5
    if 30 < y + dir_y * 5 < 570:
        y += dir_y * 5
    if dir_x != 0 or dir_y != 0:
        frame = (frame + 1) % 8
    delay(0.05)



close_canvas()