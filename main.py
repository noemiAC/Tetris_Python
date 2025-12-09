import pygame
import random
contador =0
puntaje = 0
#piezas individuales : posicion,forma,color y rotación
class Piece(object):
    rows = 20  # y
    columns = 10  # x
    def __init__(self, column, row, shape):
        self.x = column #coordenadas
        self.y = row
        self.shape = shape #asigna forma
        self.color = shape_colors[shapes.index(shape)] #asigna color
        self.rotation = 0  # inicia rotación 0-3
#generar una presentacion visual de la cuadricula
#donde posiciones bloqueadas se muestran con colores diferentes
def create_grid(locked_positions={}): #define función grid
    grid = [[(0,0,0) for x in range(10)] for x in range(20)] #crea una matriz(cuadriculas de juego)
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if (j,i) in locked_positions:#verifica posición
                c = locked_positions[(j,i)] #actualiza color
                grid[i][j] = c
    return grid #devuelve cuadricula completa con posiciones bloquedas
#covertir forma de una pieza en formato de posiciones
def convert_shape_format(shape):
    positions = []
    format = shape.shape[shape.rotation % len(shape.shape)] #obtiene forma de la pieza
    for i, line in enumerate(format):
        row = list(line)
        for j, column in enumerate(row):
            if column == '0':
                positions.append((shape.x + j, shape.y + i))#agrega la posicion
    for i, pos in enumerate(positions): #ajusta las coordenadas
        positions[i] = (pos[0] - 2, pos[1] - 4)
    return positions
#para verficar si una pieza puede ser colocada en una posición especifica
def valid_space(shape, grid):
    accepted_positions = [[(j, i) for j in range(10) if grid[i][j] == (0,0,0)] for i in range(20)]#posiciones(0,0,0)
    accepted_positions = [j for sub in accepted_positions for j in sub]
    formatted = convert_shape_format(shape)
    for pos in formatted:
        if pos not in accepted_positions:
            if pos[1] > -1:
                return False
    return True
#verifica si alguna parte de la piezas en la cuadricula ha alcanzando la parte superior
#lo que resulta la finalización del juego
def check_lost(positions):
    for pos in positions:
        x, y = pos
        if y < 1:
            return True
    return False
#para obtener una nueva pieza(forma)
def get_shape():
    global shapes, shape_colors
    return Piece(5, 0, random.choice(shapes))
## mostrar texto centrado en la pantalla del juego
def draw_text_middle(text, size, color, surface): # texto,tamaño,color y superficie
    font = pygame.font.SysFont('Rockwell', size, bold=True)
    label = font.render(text, 1, color)
    surface.blit(label, (top_left_x + play_width/2 - (label.get_width() / 2), top_left_y + play_height/2 - label.get_height()/2))
## para dibujar una cuadrícula en una superficie del juego
def draw_grid(surface, row, col): #dividir visualmente el area del juego
    sx = top_left_x
    sy = top_left_y
    for i in range(row):
        pygame.draw.line(surface, (128,128,128), (sx, sy+ i*25), (sx + play_width, sy + i * 25))  # horizontal lines
        for j in range(col):
            pygame.draw.line(surface, (128,128,128), (sx + j * 25, sy), (sx + j * 25, sy + play_height))  # vertical lines
## se encarga de eliminar filas completas de la cudricula
def clear_rows(grid, locked):
    # need to see if row is clear the shift every other row above down one
    global puntaje
    inc = 0
    for i in range(len(grid)-1,-1,-1):
        row = grid[i]
        if (0, 0, 0) not in row:
            inc += 1
            # add positions to remove from locked
            ind = i
            for j in range(len(row)):
                try:
                    del locked[(j, i)]
                except:
                    continue
    if inc > 0:
        puntaje += 100
        for key in sorted(list(locked), key=lambda x: x[1])[::-1]:
            x, y = key
            if y < ind:
                newKey = (x, y + inc)
                locked[newKey] = locked.pop(key)
## se utiliza para visualizar en la interfaz la proxima forma que caerá
def draw_next_shape(shape, surface):
    global puntaje
    font = pygame.font.SysFont('Rockwell', 20)
    label = font.render('Next Shape', 1, (255,255,0))
    validar = font.render(" score: "+str(puntaje), 1, (255,255,0))
#para determinar la posicion y el formato de la proxima forma que se mostrará
    sx = top_left_x + play_width + 50
    sy = top_left_y + play_height/2 - 100
    format = shape.shape[shape.rotation % len(shape.shape)]
#dibujar l presentacion grafica de la proxima forma de pieza
    for i, line in enumerate(format):
        row = list(line)
        for j, column in enumerate(row):
            if column == '0':
                pygame.draw.rect(surface, shape.color, (sx + j*25, sy + i*25, 25, 25), 0)
    surface.blit(label, (sx + 10, sy- 25))
    surface.blit(validar, (sx + 0, sy- 80))
## se encarga de dibujar la ventana del juego ,fondo,titulo,cuadricula,celdas con piezas y un borde alrededor del area
def draw_window(surface):
    # Cargar la imagen de fondo
    background_image = pygame.image.load("C:/Users/HP/Downloads/imagen9.jpg")  # Reemplaza con la ruta de tu imagen
    background_image = pygame.transform.scale(background_image,
                                              (screen_width, screen_height))  # Ajustar tamaño a la pantalla
    # Dibujar la imagen de fondo en la pantalla
    screen.blit(background_image, (0, 0))  # dibuja la imagen desde la esquina superior izquierda
    # Tetris Title
    font = pygame.font.SysFont('Rockwell', 45)
    label = font.render('TETRIS', 1, (255, 255, 255)) #color de la letra
    surface.blit(label, (top_left_x + play_width / 2 - (label.get_width() / 2), 15))
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            pygame.draw.rect(surface, grid[i][j], (top_left_x + j* 25, top_left_y + i * 25, 25, 25), 0)
    # draw grid and border
    draw_grid(surface, 20, 10)
    pygame.draw.rect(surface, (255, 255, 255), (top_left_x, top_left_y, play_width, play_height), 3)
    # pygame.display.update()
## (main) establece las variables iniciales como:la cuadricula,piezas actuales y proximas, el control del tiempo y otras variables
def main():
    global grid
    locked_positions = {}  # (x,y):(255,0,0)
    grid = create_grid(locked_positions)
    change_piece = False
    run = True
    current_piece = get_shape()
    next_piece = get_shape()
    clock = pygame.time.Clock()
    fall_time = 0
    level_time = 0
    fall_speed = 0.27
    score = 0
    # controla el tiempo de caida de las piezas
    while run:
        grid = create_grid(locked_positions)
        fall_time += clock.get_rawtime()
        level_time += clock.get_rawtime()
        clock.tick()
        if level_time/1000 > 4:
            level_time = 0
            if fall_speed > 0.15:
                fall_speed -= 0.005
        # PIECE FALLING CODE
        if fall_time/1000 >= fall_speed:
            fall_time = 0
            current_piece.y += 1
            if not (valid_space(current_piece, grid)) and current_piece.y > 0:
                current_piece.y -= 1
                change_piece = True
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.display.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    current_piece.x -= 1
                    if not valid_space(current_piece, grid):
                        current_piece.x += 1
                elif event.key == pygame.K_RIGHT:
                    current_piece.x += 1
                    if not valid_space(current_piece, grid):
                        current_piece.x -= 1
                elif event.key == pygame.K_UP:
                    # rotate shape
                    current_piece.rotation = current_piece.rotation + 1 % len(current_piece.shape)
                    if not valid_space(current_piece, grid):
                        current_piece.rotation = current_piece.rotation - 1 % len(current_piece.shape)
                if event.key == pygame.K_DOWN:
                    # move shape down
                    current_piece.y += 1
                    if not valid_space(current_piece, grid):
                        current_piece.y -= 1
        shape_pos = convert_shape_format(current_piece)
        # añadir pieza a la rejilla para dibujar
        for i in range(len(shape_pos)):
            x, y = shape_pos[i]
            if y > -1:
                grid[y][x] = current_piece.color
        # SI LA PIEZA GOLPEA EL SUELO
        if change_piece:
            for pos in shape_pos:
                p = (pos[0], pos[1])
                locked_positions[p] = current_piece.color
            current_piece = next_piece
            next_piece = get_shape()
            change_piece = False
            # llamar cuatro veces para comprobar si hay varias filas limpias
            if clear_rows(grid, locked_positions):
                score += 10
        draw_window(win)
        draw_next_shape(next_piece, win)
        pygame.display.update()
        # Comprueba si el usuario ha perdido
        if check_lost(locked_positions):
            run = False
    global contador
    contador +=1
    draw_text_middle(str(contador), 40, (255,255,255), win)
    pygame.display.update()
    pygame.time.delay(2000)
# muestra un mensaje en la ventana del juego y espera a que el usuario precione una tecla para iniciar el juego
def main_menu():
    run = True
    while run:
        win.fill((0,0,0))
        draw_text_middle('Presiona una tecla para comenzar', 40, (255, 255, 255), win)
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            if event.type == pygame.KEYDOWN:
                main()
    pygame.quit()
"""
10 x 20 square grid                                                          #cuadricula de 10 x 20
shapes: S, Z, I, O, J, L, T                                                  #formas
represented in order by 0 - 6                                                #orden  de 0 _ 6
"""
pygame.font.init()
#controla tamalo,posición del area en la ventana del juego. pra dibujar y posicionar elementos en la interfaz del juego
pygame.init()
# GLOBALS VARS
s_width = 750
s_height = 680
play_width = 250  # meaning 300 // 10 = 30 width per block
play_height = 500  # meaning 600 // 20 = 20 height per blo ck
block_size = 25
top_left_x = (s_width - play_width) // 2
top_left_y = (s_height - play_height)//2
# Configuración de la pantalla(tamaño)
screen_width = 750
screen_height = 680
screen = pygame.display.set_mode((screen_width, screen_height))  # tamaño de la pantalla
# FORMATOS DE FORMA
S = [['.....',
      '.....',
      '..00.',
      '.00..',
      '.....'],
     ['.....',
      '..0..',
      '..00.',
      '...0.',
      '.....']]
Z = [['.....',
      '.....',
      '.00..',
      '..00.',
      '.....'],
     ['.....',
      '..0..',
      '.00..',
      '.0...',
      '.....']]
I = [['..0..',
      '..0..',
      '..0..',
      '..0..',
      '.....'],
     ['.....',
      '0000.',
      '.....',
      '.....',
      '.....']]
O = [['.....',
      '.....',
      '.00..',
      '.00..',
      '.....']]
J = [['.....',
      '.0...',
      '.000.',
      '.....',
      '.....'],
     ['.....',
      '..00.',
      '..0..',
      '..0..',
      '.....'],
     ['.....',
      '.....',
      '.000.',
      '...0.',
      '.....'],
     ['.....',
      '..0..',
      '..0..',
      '.00..',
      '.....']]
L = [['.....',
      '...0.',
      '.000.',
      '.....',
      '.....'],
     ['.....',
      '..0..',
      '..0..',
      '..00.',
      '.....'],
     ['.....',
      '.....',
      '.000.',
      '.0...',
      '.....'],
     ['.....',
      '.00..',
      '..0..',
      '..0..',
      '.....']]
T = [['.....',
      '..0..',
      '.000.',
      '.....',
      '.....'],
     ['.....',
      '..0..',
      '..00.',
      '..0..',
      '.....'],
     ['.....',
      '.....',
      '.000.',
      '..0..',
      '.....'],
     ['.....',
      '..0..',
      '.00..',
      '..0..',
      '.....']]
# bloques
shapes = [S, Z, I, O, J, L, T]
shape_colors = [(0, 255, 0), (255, 0, 0), (0, 255, 255), (255, 255, 0), (255, 165, 0), (0, 0, 255), (255, 0, 244)]
# index 0 - 6 represent shape
# Bucle principal del juego
running = True
while running:  # crea un bucle mientras running sea true
    for event in pygame.event.get():  # cerrar ventana
        if event.type == pygame.QUIT:
            puntaje = 0
            running = False
    win = pygame.display.set_mode((s_width, s_height))
    pygame.display.set_caption('Tetris')
    main_menu()  # start game
    pygame.display.update()  # actualiza la ventana para mostrar cambios
if contador ==1:
    pygame.quit()
    