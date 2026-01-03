"""Construción de una celda de prueba """
import flet as ft

class Celda:
    def __init__(self, tam, coordenada, estado=False, numero, mostrar):
        self.tam = tam
        self.coordenada = coordenada
        self.estado = estado
        self.marcada = False
        self.numero = numero
        self.mostrar = mostrar

        # UI base
        self.container = ft.Container(
            width=tam,
            height=tam,
            alignment=ft.alignment.center,
            border=ft.border.all(1, ft.Colors.BLACK),
            bgcolor=ft.Colors.WHITE,
        )

        # Envolver el container en un GestureDetector
        self.view = ft.GestureDetector(
            content=self.container,
            on_tap=self._left_click,
            on_secondary_tap=self._right_click,  # clic derecho (si está disponible en tu Flet)
        )

        self.actualizar()

    def actualizar(self):
        # ejemplo de pintado
        if self.marcada:
            self.container.bgcolor = ft.Colors.YELLOW
            self.container.content = ft.Text("🚩")
        else:
            self.container.bgcolor = ft.Colors.WHITE
            self.container.content = None

    def _left_click(self, e):
        # clic izquierdo: revelar / cambiar estado
        self.estado = not self.estado
        self.container.bgcolor = ft.Colors.GREEN if self.estado else ft.Colors.WHITE
        self.container.update()

        # si quieres también imprimir coordenada:
        # print("Left click en", self.coordenada)

    def _right_click(self, e):
        # clic derecho: marcar bandera
        self.marcada = not self.marcada
        self.actualizar()
        self.container.update()

        # print("Right click en", self.coordenada)


def main(page: ft.Page):
    c = Celda(80, (0, 0))
    page.add(c.view)

ft.app(target=main)
