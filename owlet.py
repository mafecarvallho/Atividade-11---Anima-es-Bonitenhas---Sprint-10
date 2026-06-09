from pygame import *
import sys

init()

windo = display.set_mode((800, 600))
display.set_caption("Owlet Monster")

clock = time.Clock()

idle_spritesheet = image.load("Owlet_Monster_Idle_4.png")
andar_spritesheet = image.load("Owlet_Monster_Walk_6.png")
pular_spritesheet = image.load("Owlet_Monster_Jump_8.png")

curr_frame = 0
anim_time = 0

curr_frame_andar = 0
anim_time_andar = 0

run_animation = False
curr_frame_pular = 0
anim_time_pular = 0

andar_direita = False
andar_esquerda = False
direita = True

x = 100
y = 428

velocidade = 0
gravidade = 0.8
forca_pulo = -7

while True:
    for evento in event.get():
        if evento.type == QUIT:
            quit()
            sys.exit()

        if evento.type == KEYDOWN:
            if evento.key == K_SPACE and run_animation == False:
                run_animation = True
                curr_frame_pular = 0
                anim_time_pular = 0
                velocidade = forca_pulo

            if evento.key == K_d:
                andar_direita = True
                direita = True

            if evento.key == K_a:
                andar_esquerda = True
                direita = False

        if evento.type == KEYUP:
            if evento.key == K_d:
                andar_direita = False

            if evento.key == K_a:
                andar_esquerda = False

    clock.tick(60)
    dt = clock.get_time()

    anim_time = anim_time + dt
    anim_time_sec = anim_time / 1000

    if anim_time_sec > 0.15:
        curr_frame = curr_frame + 1

        if curr_frame > 3:
            curr_frame = 0

        anim_time = 0

    if andar_direita or andar_esquerda:
        anim_time_andar = anim_time_andar + dt
        anim_time_andar_sec = anim_time_andar / 1000

        if anim_time_andar_sec > 0.1:
            curr_frame_andar = curr_frame_andar + 1

            if curr_frame_andar > 5:
                curr_frame_andar = 0

            anim_time_andar = 0

    if andar_direita:
        x = x + 3

    if andar_esquerda:
        x = x - 3

    if run_animation:
        y = y + velocidade
        velocidade = velocidade + gravidade

        anim_time_pular = anim_time_pular + dt
        anim_time_pular_sec = anim_time_pular / 1000

        if anim_time_pular_sec > 0.08:
            curr_frame_pular = curr_frame_pular + 1

            if curr_frame_pular > 7:
                curr_frame_pular = 7

            anim_time_pular = 0

        if y >= 428:
            y = 428
            velocidade = 0
            curr_frame_pular = 0
            run_animation = False

    windo.fill((135, 206, 235))

    draw.rect(windo, (34, 139, 34), (0, 460, 800, 140))

    if run_animation:
        frame = pular_spritesheet.subsurface((32 * curr_frame_pular, 0, 32, 32))

    elif andar_direita or andar_esquerda:
        frame = andar_spritesheet.subsurface((32 * curr_frame_andar, 0, 32, 32))

    else:
        frame = idle_spritesheet.subsurface((32 * curr_frame, 0, 32, 32))

    if direita == False:
        frame = transform.flip(frame, True, False)

    windo.blit(frame, (x, y))

    display.update()