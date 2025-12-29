from flet.core.padding import Padding
import flet as ft

def main(page: ft.Page):
    page.padding = 0
    page.window.width = 690
    page.window.height = 520

    def funcion_color(n, m):
        if n % 2 == 0:
            if m % 2 == 1:
                return("#7ED957")
            else:
                return("#1F7A1F")
        else:
            if m % 2 == 1:
                return("#1F7A1F")
            else:
                return("#7ED957")

    def change_color(e):
        if e.control.bgcolor == "#7ED957":
            e.control.bgcolor = "#1F7A1F"
        else:
            e.control.bgcolor = "#7ED957"
        page.update()


    #Construción de la zonas 
    columna = ft.Column(spacing=0)
    for n in range(8):
        print(f"Debuggin {n}")
        Fila = []
        for m in range(8):
            color = funcion_color(n,m)
            m = ft.Container(
            width=60,
            height=60,
            bgcolor=color,
            padding=0,
            margin=0,
            on_click= lambda e: change_color(e)
            )
            Fila.append(m)
        n = ft.Row(controls=Fila, spacing=0)
        columna.controls.append(n)
    
    page.add(columna)

ft.app(target=main)