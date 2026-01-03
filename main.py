from flet.core.responsive_row import ResponsiveRow
from numpy.random.mtrand import random
from socket import herror
from flet.core.border_radius import BorderRadius
from flet.core.padding import Padding
import flet as ft
import random
from creador_juego import buscaminas

colores = {
    "verde": {
        "claro": "#A8E6A3",
        "fuerte": "#2E7D32"
    },
    "rojo": {
        "claro": "#FFB3B3",
        "fuerte": "#C62828"
    },
    "naranja": {
        "claro": "#FFD1A3",
        "fuerte": "#F57C00"
    },
    "crema": {
        "claro": "#FFF4D6",
        "fuerte": "#E6D3A3"
    }
}



def main(page: ft.Page):
    page.padding = 0
    page.window.width = 690 + 60
    page.window.height = 520 + 60

    x = y = 16
    bsmn= buscaminas(16,16)

    #columna de los contenedores
    columna = ft.Column(spacing=0)

    def cambiar_color(color):
        print(color)
        claro = color["claro"]
        fuerte = color["fuerte"]
        for i in range(x):
            for j in range(y):
                # Accedemos al contenido del GestureDetector que es el contenedor
                contenedor = columna.controls[i].controls[j].content
                if i % 2 == 0:
                    if j % 2 == 1:
                        contenedor.bgcolor = fuerte
                    else:
                        contenedor.bgcolor = claro
                else:
                    if j % 2 == 1:
                        contenedor.bgcolor = claro
                    else:
                        contenedor.bgcolor = fuerte
        page.update()

    def actualizar_tablero(valores):
        """se van a recibir los valores de realizar jugada actulizando las casillas"""
        coordenadas, jugada = valores
        if jugada:
            for i in coordenadas:
                x,y,z = i
                if z == 0:
                    poner_espacio_vacio(x,y)
                else:
                    poner_numero(z,x,y)
        else:
            for i in coordenadas:
                x,y,z = i
                poner_mina(x,y)
                

        page.update()


    def click_contendor(e):
        # e.control es el GestureDetector
        gd = e.control
        fila = gd.parent
        x = columna.controls.index(fila)
        y = fila.controls.index(gd)
        print(f"Coordenadas: ({x}, {y})")
        valor = bsmn.realizar_jugada(x,y)
        actualizar_tablero(valor)

    def click_derecho_contenedor(e):
        # e.control es el GestureDetector
        gd = e.control
        fila = gd.parent
        x = columna.controls.index(fila)
        y = fila.controls.index(gd)
        print(f"Derecho en: ({x}, {y})")
        # Accedemos al contenedor dentro del GestureDetector
        columna.controls[x].controls[y].content.content = ft.Text("🚩", color="red", size=20)
        
        page.update()
    

    def crear_tablero(x,y):
        tamnox = 540 / x
        tamnoy = 540 / y

        for n in range(x):
            Fila = []
            for m in range(y):
                contenedor = ft.Container(
                    width=tamnox,
                    height=tamnoy,
                    padding=0,
                    margin=0,
                    alignment=ft.alignment.center
                )
                
                # Envolvemos el contenedor en un GestureDetector
                gd = ft.GestureDetector(
                    content=contenedor,
                    on_tap=lambda e: click_contendor(e),
                    on_secondary_tap=lambda e: click_derecho_contenedor(e)
                )
                Fila.append(gd)
            fila_row = ft.Row(controls=Fila, spacing=0)
            columna.controls.append(fila_row)
        cambiar_color(colores["verde"])

    def poner_numero(num,x,y):
        print(f"Cambiando el color a la casilla ({x},{y})")
        trash =ft.Text(
            value=num,
            color="#111111",
            weight=ft.FontWeight.W_900,
            size = 23
        )
        # Accedemos al content del GestureDetector (el Contenedor)
        contenedor = columna.controls[x].controls[y].content
        contenedor.content = trash
        contenedor.bgcolor = colores["crema"]["claro"]
    
    def poner_espacio_vacio(x,y):
        columna.controls[x].controls[y].content.bgcolor = colores["crema"]["fuerte"]

    def poner_mina(x,y):
        columna.controls[x].controls[y].content.bgcolor = colores["rojo"]["fuerte"]


    def show(e):
        for i in columna.controls[1].controls:
            print(i)

    

    crear_tablero(x,y)
    #botones de prueba
    boton2 = ft.ElevatedButton("cambiarcolor", on_click=lambda _ :cambiar_color(colores["rojo"]))
    boton1 = ft.ElevatedButton("ver matriz", on_click=show)
    boton3 = ft.ElevatedButton("poner un numero aleatorio", on_click=lambda _: poner_numero(num=random.randint(1,3), x=random.randint(0,x-1), y=random.randint(0,y-1)))
    boton4 = ft.ElevatedButton("espacio vacio", on_click=lambda _: poner_espacio_vacio(x=random.randint(0,x-1), y=random.randint(0,y-1)))


    heramientas = ft.Container(
        content=ft.Column([
            boton1,
            boton2,
            boton3,
            boton4
        ]
        )
    )
    page.add(ft.Row([columna,heramientas]))

ft.app(target=main)