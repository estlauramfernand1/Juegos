import tkinter as tk
from PIL import Image, ImageTk
import requests
from io import BytesIO
import random

ventana = tk.Tk()
ventana.title("Juegote Pajarito")

canvas = tk.Canvas(ventana, width=400, height=600, bg="#c9eafd")#Jaaaa logre poner el color que queria
canvas.pack()
#Jodidas Variables Para No Amontonar Todo
loop_crear = None
loop_actualizar = None
bird = None
saltico = 0
gravedad = 1
columnas = []
jugando = False

#La fotico del pajarito
url = "https://i.pinimg.com/originals/da/93/d1/da93d1478861be2fa3e2567b435543af.png"

try:
    response = requests.get(url, timeout=5)
    img_data = BytesIO(response.content)
    imagen_pil = Image.open(img_data).resize((45, 45))
    bird_img = ImageTk.PhotoImage(imagen_pil)
except:
    # Si falla internet un cuadrado amarillo por el pollito amarillito
    imagen_pil = Image.new('RGB', (40, 40), color='yellow')
    bird_img = ImageTk.PhotoImage(imagen_pil)

def iniciar_juego():
    global bird, saltico, columnas, jugando, loop_crear, loop_actualizar
      
    # Limpiamos Para que no quede amontonado a ver si si funciona
    if loop_crear is not None:
        ventana.after_cancel(loop_crear)
    if loop_actualizar is not None:
        ventana.after_cancel(loop_actualizar)
    
    canvas.delete("all") 
    bird = canvas.create_image(60, 300, image=bird_img)
    saltico = 0
    columnas = []
    jugando = True
    crear_obstaculo()
    actualizar()

def crear_obstaculo():
    global loop_crear,columnas
    if not jugando: 
        return
    gap = 160
    altura = random.randint(100, 400)
    # Obstáculitos bb
    arriba = canvas.create_rectangle(400, 0, 450, altura, fill="#2ecc71", tags="colum")
    abajo = canvas.create_rectangle(400, altura+gap, 450, 600, fill="#2ecc71", tags="colum")
    columnas.append((arriba, abajo))
    # Crear siguiente obstáculo cada 1.5 segundos
    loop_crear = ventana.after(1500, crear_obstaculo) 

def ver_choque():
    # Obtener coordenadas del pájaro
    b_coords = canvas.bbox(bird) # buscamos [x1, y1, x2, y2]
    # Chocar con con los limites 
    if b_coords[1] <= 0 or b_coords[3] >= 600:
        return True
    # Chocar con Columnas
    items = canvas.find_overlapping(*b_coords)
    for item in items:
        if "colum" in canvas.gettags(item):
            return True
    return False

def actualizar():
    global loop_actualizar, saltico, jugando, columnas # <--- ¡AQUÍ ESTABA EL ERROR!
    if not jugando: 
        return
    saltico += 1
    canvas.move(bird, 0, saltico)
    # Mover tubos
    for top, bottom in columnas:
        canvas.move(top, -5, 0)
        canvas.move(bottom, -5, 0)

    # Verificar si perdimos
    if ver_choque():
        perder()
        return
    
    loop_actualizar = ventana.after(30, actualizar)

def perder():
    global jugando
    jugando = False
    canvas.create_text(200, 300, text="¡Nooooo El Pajaroooo!\nPresiona Espacio Para Intentar Otra vez", fill="red", justify="center")

def saltar(event):
    global saltico, jugando
    if jugando:
        saltico = -10
    else:
        iniciar_juego() # Reinicia si habías perdido
ventana.bind("<space>", saltar)
iniciar_juego()
ventana.mainloop()
