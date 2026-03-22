#the code looks awful and spaghetti-like
#if you are watching this, i'm sorry
import pygame
import random
import sys
import os
import subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
#screen pos = world pos + map pos
import pygame.image
#starting menu
def start_menu():
    print("the Land of Devil 2")
    print("1 - new game")
    print("2 - load game")
    print("3 - quit")
    a = input()
    if a == "1":
        print("Enter username")
        username = input()
        with open(username + ".txt", "w", encoding="UTF-8") as new_game:
            new_game.write("10 100 0 0")
            new_game.close()
        return username
    if a == "2":
        print("Enter username")
        username = input()
        return username
    if a == "3":
        exit()
        return 0 
username = start_menu()
#graphical part
pygame.init()
def is_collision(rect, layout, layoutrect):
    WALL_COLOR = (1, 0, 2, 255)
    for x in range(rect.left, rect.right, 3):
        for y in [rect.top, rect.bottom - 1]:
            if layout.get_at((x - levelrect.left, y - levelrect.top)) == WALL_COLOR:
                return True

    for y in range(rect.top, rect.bottom, 3):
        for x in [rect.left, rect.right - 1]:
            if layout.get_at((x - levelrect.left, y - levelrect.top)) == WALL_COLOR:
                return True

    return False

def is_collision_for_ai(rect, layout, layoutrect):
    WALL_COLOR = (1, 0, 2, 255)
    for x in range(rect.left, rect.right, 3):
        for y in [rect.top, rect.bottom - 1]:
            pos = (x, y)
            if 0 <= pos[0] < layout.get_width() and 0 <= pos[1] < layout.get_height():
                if layout.get_at(pos) == WALL_COLOR:
                    return True
    for y in range(rect.top, rect.bottom, 3):
        for x in [rect.left, rect.right - 1]:
            pos = (x, y)
            if 0 <= pos[0] < layout.get_width() and 0 <= pos[1] < layout.get_height():
                if layout.get_at(pos) == WALL_COLOR:
                    return True
    return False
def character_moving_animation(entity, max_fps, total_frames, animation_frame1, animation_frame2):
    if total_frames % max_fps < max_fps/2:
        entity = animation_frame1
    if total_frames % max_fps >= max_fps/2:
        entity = animation_frame2
    return entity
def load_sprites(entity, direction, size):
    return pygame.transform.scale(pygame.image.load(entity + "-" + direction +  ".png").convert_alpha(), size)
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1
#def blit_sprites(entity, direction, screen, sprite, pos):
    #screen.blit(en)
SCREEN_WIDTH = 1366
SCREEN_HEIGHT = 768
MAX_FPS = 144
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
shape = pygame.Rect(1000, 1000, 200, 200)
levelrect = pygame.Rect(0, 0, 1, 1)
number_of_enemies =10
ai_rects = []
for i in range(number_of_enemies):
    #coordinates are determined only for 10 enemies, if there will be more enemies, their location is randomised
    ai_rects.append(pygame.Rect((random.randint(0, 3000), random.randint(0, 4000), 150, 150)))
if number_of_enemies == 10:
    ai_rects[0].topleft = (1182, 412)
    ai_rects[1].topleft = (2464, 986)
    ai_rects[2].topleft = (1348, 1078)
    ai_rects[3].topleft = (112, 1984)
    ai_rects[4].topleft = (618, 2738)
    ai_rects[5].topleft = (1230, 1620)
    ai_rects[6].topleft = (1864, 2440)
    ai_rects[7].topleft = (2360, 2912)
    ai_rects[8].topleft = (1186, 3458)
    ai_rects[9].topleft = (2208, 3452)
my_map = pygame.Rect(0, 0, 1, 1)
pygame.display.set_caption("Land of Devil 2")
total_frames = 0
clock = pygame.time.Clock() 
dead_enemy_png = pygame.transform.scale(pygame.image.load("dead_enemy.png").convert_alpha(), (150, 150))
enemy_png = pygame.transform.scale(pygame.image.load("peter_griffin.png").convert_alpha(), (150, 150))
the_level = pygame.transform.scale(pygame.image.load("level1.jpg"), (3000, 4000))
level_layout = pygame.transform.scale(pygame.image.load("layout1.png").convert_alpha(), (3000, 4000))
dead_player_png = pygame.transform.scale(pygame.image.load("dead_player.png").convert_alpha(), (200, 200))
mah_picture = pygame.image.load("player-forward-idle.png").convert_alpha()
directions = ["forward", "right", "left", "back"]
player_idle= []
player_sprites = {}
for i in range(len(directions)):
    temp_arr = []
    for j in range(2):
        temp_arr.append(load_sprites("player", directions[i] + str(j+1), (200, 200)))
    player_sprites[directions[i]] = temp_arr
for i in range(len(directions)):
    player_idle.append(load_sprites("player", directions[i] + "-idle", (200, 200)))
player_sprites["idle"] = player_idle
goblin_idle = []
goblin_sprites = {}
for i in range(len(directions)):
    temp_arr = []
    for j in range(2):
        temp_arr.append(load_sprites("goblin", directions[i] + str(j+1), (150, 150)))
    goblin_sprites[directions[i]] = temp_arr
for i in range(len(directions)):
    goblin_idle.append(load_sprites("goblin", directions[i] + "-idle", (150, 150)))
goblin_sprites["idle"] = goblin_idle
#player_move_forward_png = [0, 0]
#player_move_forward_png[0] = pygame.transform.scale(pygame.image.load("player-forward1.png").convert_alpha(), (200, 200))
#player_move_forward_png[1] = pygame.transform.scale(pygame.image.load("player-forward2.png").convert_alpha(), (200, 200))
#player_idle.append(pygame.transform.scale(pygame.image.load("player-forward-idle.png").convert_alpha(), (200, 200)))
#player_move_right_png = [0, 0]
#player_move_right_png[0] = pygame.transform.scale(pygame.image.load("player-right1.png").convert_alpha(), (200, 200))
#player_move_right_png[1] = pygame.transform.scale(pygame.image.load("player-right2.png").convert_alpha(), (200, 200))
#player_idle.append(pygame.transform.scale(pygame.image.load("player-right-idle.png").convert_alpha(), (200, 200)))
#player_move_left_png = [0, 0]
#player_move_left_png[0] = pygame.transform.scale(pygame.image.load("player-left1.png").convert_alpha(), (200, 200))
#player_move_left_png[1] = pygame.transform.scale(pygame.image.load("player-left2.png").convert_alpha(), (200, 200))
#player_idle.append(pygame.transform.scale(pygame.image.load("player-left-idle.png").convert_alpha(), (200, 200)))
#player_move_back_png = [0, 0]
#player_move_back_png[0] = pygame.transform.scale(pygame.image.load("player-back1.png").convert_alpha(), (200, 200))
#player_move_back_png[1] = pygame.transform.scale(pygame.image.load("player-back2.png").convert_alpha(), (200, 200))
#player_idle.append(pygame.transform.scale(pygame.image.load("player-back-idle.png").convert_alpha(), (200, 200)))
mah_scaled_picture = pygame.transform.scale(mah_picture, (200, 200))
direction_x = []
direction_y = []
#enemies
for x in range(number_of_enemies):
    direction_x.append(0)
    direction_y.append(0)
variants = [-1, 0, 1]
for x in range(number_of_enemies):
    direction_x[x] = random.choice(variants)
    direction_y[x] = random.choice(variants)
enemies_status = []
for x in range(number_of_enemies):
    enemies_status.append("Idle")     #Change THIS into "Dead" if you want them all dead
player_status = "Idle"
last_player_movement = 0
last_enemies_movements = []
for i in range(number_of_enemies):
    last_enemies_movements.append("forward")
while True:
    #basic shit
    old_pos = shape.topleft
    total_frames += 1
    screen.fill((0, 0, 255))
    key = pygame.key.get_pressed()
    #if total_frames % (MAX_FPS/2) == 0:
        #print("X: ", shape.left - levelrect.left, "Y: ", shape.top - levelrect.top)
    #blitting
    
    screen.blit(the_level, levelrect.topleft)

    for i in range(number_of_enemies): #blitting enemies
        for x in range(len(directions)):
            for y in range(2):
                if enemies_status[i] == "Moving " + directions[x] + " " + str(y + 1):
                    temp_rect = ai_rects[i].copy()
                    temp_rect.x += levelrect.x
                    temp_rect.y += levelrect.y
                    screen.blit(goblin_sprites[directions[x]][y], temp_rect.topleft)
        if enemies_status[i] == "Idle":
            temp = linear_search(directions, last_enemies_movements[i])
            screen.blit(goblin_sprites["idle"][temp], (ai_rects[i].x + levelrect.x, ai_rects[i].y + levelrect.y))
        elif enemies_status[i] == "Dead":
            screen.blit(dead_enemy_png, (ai_rects[i].x + levelrect.x, ai_rects[i].y + levelrect.y))

    for i in range(len(directions)): #blitting player
        for j in range(2):
            if player_status == "Moving " + directions[i] + " " + str(j+1):
                screen.blit(player_sprites[directions[i]][j], shape.topleft)
    #screen.blit(level_layout, levelrect.topleft)
    if player_status == "Idle":
        screen.blit(player_sprites["idle"][last_player_movement], shape.topleft)
    elif player_status == "Dead":
        screen.blit(dead_player_png, shape.topleft)
    #elif player_status == "Moving forward 1":
        #screen.blit(player_move_forward_png[0], shape.topleft)
    #elif player_status == "Moving forward 2":
        #screen.blit(player_move_forward_png[1], shape.topleft)
    #elif player_status == "Moving right 1":
        #screen.blit(player_move_right_png[0], shape.topleft)
    #elif player_status == "Moving right 2":
        #screen.blit(player_move_right_png[1], shape.topleft)
    #elif player_status == "Moving left 1":
        #screen.blit(player_move_left_png[0], shape.topleft)
    #elif player_status == "Moving left 2":
        #screen.blit(player_move_left_png[1], shape.topleft)
    #elif player_status == "Moving backwards 1":
        #screen.blit(player_move_back_png[0], shape.topleft)
    #elif player_status == "Moving backwards 2":
        #screen.blit(player_move_back_png[1], shape.topleft)


    #moving player shape
    if key[pygame.K_w] == True and player_status != "Dead":
        player_status = character_moving_animation(player_status, MAX_FPS, total_frames, "Moving back 1", "Moving back 2")
        last_player_movement = 3
        shape.move_ip(0, -2)
    if key[pygame.K_s] == True and player_status != "Dead":
        player_status = character_moving_animation(player_status, MAX_FPS, total_frames, "Moving forward 1", "Moving forward 2")
        last_player_movement = 0
        shape.move_ip(0, 2)
    if key[pygame.K_a] == True and player_status != "Dead":
        player_status = character_moving_animation(player_status, MAX_FPS, total_frames, "Moving left 1", "Moving left 2")
        last_player_movement = 2
        shape.move_ip(-2, 0)
    if key[pygame.K_d] == True and player_status != "Dead":
        player_status = character_moving_animation(player_status, MAX_FPS, total_frames, "Moving right 1", "Moving right 2")
        last_player_movement = 1
        shape.move_ip(2, 0)

    if key[pygame.K_w] == False and player_status != "Dead" and key[pygame.K_a] == False and key[pygame.K_s] == False and key[pygame.K_d] == False:
        player_status = "Idle"
        
    if is_collision(shape, level_layout, levelrect):
        shape.topleft = old_pos
    if key[pygame.K_q] == True:
        quit()
    if key[pygame.K_e] == True:
        subprocess.run([sys.executable, "shop.py"])

    #ai moving randomly
    if total_frames % (MAX_FPS * 2) == 0:
        for i in range(number_of_enemies):
            direction_x[i] = random.choice(variants)
            direction_y[i] = random.choice(variants)
    for i in range(number_of_enemies):
        if enemies_status[i] != "Dead":
            dx = direction_x[i]
            dy = direction_y[i]
            if dx == 0 and dy == 0: enemies_status[i] = "Idle"
            else:
                if dx > 0: 
                    enemies_status[i] = character_moving_animation(enemies_status[i], MAX_FPS, total_frames, "Moving right 1", "Moving right 2")
                    last_enemies_movements[i] = "right"
                elif dx < 0: 
                    enemies_status[i] = character_moving_animation(enemies_status[i], MAX_FPS, total_frames, "Moving left 1", "Moving left 2")
                    last_enemies_movements[i] = "left"
                elif dy > 0: 
                    enemies_status[i] = character_moving_animation(enemies_status[i], MAX_FPS, total_frames, "Moving forward 1", "Moving forward 2")
                    last_enemies_movements[i] = "forward"
                elif dy < 0: 
                    enemies_status[i] = character_moving_animation(enemies_status[i], MAX_FPS, total_frames, "Moving back 1", "Moving back 2")
                    last_enemies_movements[i] = "back"
            
            old_pos_ai = ai_rects[i].topleft
            ai_rects[i].move_ip(direction_x[i], direction_y[i])
            if is_collision_for_ai(ai_rects[i], level_layout, levelrect):
                ai_rects[i].topleft = old_pos_ai
    #enganing battle
    for i in range(number_of_enemies):
        temp_ai_rect = ai_rects[i].copy()
        temp_ai_rect.x += levelrect.x
        temp_ai_rect.y += levelrect.y
        if shape.colliderect(temp_ai_rect) and player_status != "Dead" and enemies_status[i] != "Dead":
            print("Battle engaged")
            with open("temp.txt", "w") as temp:
                temp.write(username)
                temp.close()
            battle_result = subprocess.run([sys.executable, "battlescript.py"])
            if battle_result.returncode == 0:
                enemies_status[i] = "Dead"
            elif battle_result.returncode == 1:
                player_status = "Dead"
            elif battle_result.returncode == 2:
                temp_ai_rect.topleft = (temp_ai_rect.left + 50, temp_ai_rect.top + 50)
                ai_rects[i].topleft = (ai_rects[i].left + 50, ai_rects[i].top + 50)
            
    #not letting shapes escape
    if shape.centerx < 350:     
        shape.centerx = 350
        levelrect.move_ip(2, 0)
    if shape.centerx > SCREEN_WIDTH - 350:
        shape.centerx = SCREEN_WIDTH - 350
        levelrect.move_ip(-2, 0)
    if shape.centery < 300:
        shape.centery = 300
        levelrect.move_ip(0, 2)
    if shape.centery > SCREEN_HEIGHT - 300:
        shape.centery = SCREEN_HEIGHT - 300
        levelrect.move_ip(0, -2)
    #event tracker
    for event in pygame.event.get():
        #print(event)
        if event.type == pygame.QUIT:
            quit()
    pygame.display.update()
    clock.tick(MAX_FPS) 
        