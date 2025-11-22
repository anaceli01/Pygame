import pygame as pg
from rectangulo_pequeño import RectanguloPequeno
from rectangulo_grande import RectanguloGrande

pg.init()

ventana = pg.display.set_mode((800, 600))
pg.display.set_caption('Colisión Rectangular en Pygame')


background = (30, 30, 30)
color_colision = (234, 63, 63) #rojo

#Instancias de los rectángulos
rectangulo_pequeno = RectanguloPequeno(200, 200, 100, 50)
rectangulo_grande = RectanguloGrande(400, 300, 150, 100)

clock = pg.time.Clock()
running = True

while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    teclas = pg.key.get_pressed()

    #Almacena la posición actual de los rectángulos antes de moverlos
    pos_anterior_pequeno = rectangulo_pequeno.obtener_posicion()
    pos_anterior_grande = rectangulo_grande.obtener_posicion()

    #Movimiento de los rectángulos
    rectangulo_pequeno.mover(teclas)
    rectangulo_grande.mover(teclas)

    #Verificar colisión rectangular
    if rectangulo_pequeno.rect.colliderect(rectangulo_grande.rect):
        #Si existe colisión, se restablecen las posiciones anteriores
        rectangulo_pequeno.restablecer_posicion(*pos_anterior_pequeno)
        rectangulo_grande.restablecer_posicion(*pos_anterior_grande)
        rectangulo_pequeno.cambiar_color(color_colision)
        rectangulo_grande.cambiar_color(color_colision)

    else:
        #Restablecer colores normales
        rectangulo_pequeno.cambiar_color((63, 232, 234))
        rectangulo_grande.cambiar_color((53, 234, 76))
    
    ventana.fill(background)
    rectangulo_pequeno.dibujar(ventana)
    rectangulo_grande.dibujar(ventana)

    pg.display.update()
    clock.tick(60)

pg.quit()