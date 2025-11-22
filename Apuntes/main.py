
#Inicializando Pygame
import pygame as pg

pg.init()

#Seteo de la ventana
window = pg.display.set_mode((800, 600))
pg.display.set_caption('Conceptos básicos')

#Color de fondo
background = (0, 0, 0) #Negro
pink = (255, 176, 176) #rosa
light_blue = (158, 255, 255) #celeste
light_green = (158, 255, 205) #verde
purple = (229, 158, 255) # morado

running = True
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
    window.fill(background)

    #Dibujando Figuras
                   #ventana, color, (posición), radio
    pg.draw.circle(window, pink, (400,300), 50)
                 #ventana, color, (posición, ancho, alto)
    pg.draw.rect(window, light_blue, (200, 400, 150, 50))
                #ventana, color, (posición inicial), (posición final), ancho
    pg.draw.line(window, light_green, (200, 100), (600, 100), 5)


    #Vertices
    vertices = [(400, 110), (350,200), (450,200)] #Declara las posiciones de los 3 puntos que une al triángulo

    pg.draw.polygon(window, purple, vertices)

    pg.display.update()
pg.quit()

