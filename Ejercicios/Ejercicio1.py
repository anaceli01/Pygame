
#Inicializando Pygame
import pygame as pg

pg.init()

#Seteo de la ventana
window = pg.display.set_mode((800, 600))
pg.display.set_caption('Triángulo móvil')


#Colores de fondo
background = (51, 75, 128)
lila = (118, 71, 181)

speed = 3

running = True

while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
    window.fill(background)

    '''
    keys = pg.key.get_pressed()
    if keys[pg.K_RIGHT]:

    if keys[pg.K_LEFT]:
        
    if keys[pg.]
    
    '''



    #Creando el triángulo
    #Vértices dell triángulo
    vertices = [(400, 120), (350,200), (450,200)]
    pg.draw.polygon(window, lila, vertices)
    pg.display.update()




pg.quit

