from numpy.linalg import pinv
from numpy._core.defchararray import count
from numpy import matrix
from pydantic_core.core_schema import none_schema
import random
from collections import deque

class celda:
    def __init__(self, celda=(0,0) , mina = False, revelada = False, bandera = False, numero = 0):
        self.coordenada = celda
        self.mina = mina
        self.revelada = revelada
        self.bandera = bandera
        self.numero = numero

    def mostrar_coordenada(self):
        print(self.coordenada, end="")

class buscaminas:
    def __init__(self, n,m):
        self.n = n
        self.m = m
        self.matriz = []
        self. minas = []
        self.jugadas = 0
    
    def cuantas_minas(self, tam):
        if tam == 9:
            return(10)
        elif tam == 16:
            return(40)
        elif tam == 30:
            return(99)
    
    def generar_tablero(self):
        for n in range(self.n):
            fila = []
            for m in range(self.m):
                #print(f"Generando celda ({n},{m})")
                celdita = celda(celda = (n,m), mina = False, revelada= False, bandera = False, numero = 0)
                fila.append(celdita)
            self.matriz.append(fila)
        
    def mostrar_tablero(self):
        for i in self.matriz:
            for j in i:
                j.mostrar_coordenada()
            print()
    
    def mostrar_minas(self):
        cont = 0
        for i in self.matriz:
            for j in i:
                if j.mina == True:
                    cont += 1
                    print(f"{j.coordenada} - 🔴", end=" | ")
                else:
                    print(f"{j.coordenada} - ⚪", end=" | ")
            print()
        print(f"minas: {cont}")

    def mostrar_minas_numeros(self):
        cont = 0
        for i in self.matriz:
            for j in i:
                if j.mina == True:
                    cont += 1
                    print(f"🔴", end=" | ")
                else:
                    print(f" {j.numero}", end=" | ")
            print()
        print(f"minas: {cont}")

    def mostrar_bloques(self):
        for i in self.matriz:
            for j in i:
                if j.bandera:
                    print("🚩", end=" | ")
                elif j.revelada:
                    if j.mina:
                        print("🔴", end=" | ")
                    else:
                        print(f" {j.numero}", end=" | ")
                else:
                    print("🟦", end=" | ")
            print()

    def generar_minas(self):
        print(self.m)
        minas = self.cuantas_minas(self.m)
        minas_colocadas = 0

        while minas_colocadas < minas:
            x = random.randint(0, self.n - 1)
            y = random.randint(0, self.m - 1)

            if not self.matriz[x][y].mina:
                self.matriz[x][y].mina = True
                minas_colocadas += 1 
                self.minas.append([x,y])

    #función util
    def calcular_celdas_circundantes(self, x,y):
        lista = []
        for i in range(x-1, x+2):
            for j in range(y-1, y+2):
                lista.append([i,j])
                #print(f"({i}, {j})", end="")
            #print()
        return lista
    #funcion util
    def generar_minas_seguras(self, x,y):
        """crearemos un generador evitando crear minas sobre el primer click"""
        #localizar celdas circundantes para evitarlas
        
        caca = self.calcular_celdas_circundantes(x,y)
        minas = self.cuantas_minas(self.m)
        minas_colocadas = 0

        while minas_colocadas < minas:
            rx = random.randint(0, self.n - 1)
            ry = random.randint(0, self.m - 1)
            if not [rx, ry] in caca:
                if not self.matriz[rx][ry].mina:
                    self.matriz[rx][ry].mina = True
                    minas_colocadas += 1
                    self.minas.append([rx, ry])
        print("Se han creado minas alejadas del primer click")
    
    def valores_celda(self):
        for i in self.matriz:
            for j in i:
                x,y = j.coordenada
                if not self.matriz[x][y].mina:
                    alrededor = self.calcular_celdas_circundantes(x,y)
                    minas = 0
                    for p,q in alrededor:
                        # print(p <= self.n)
                        # print(p >= 0)
                        # print(q <=self.m)
                        # print(q >= 0)
                        # print(p <= self.n and p >= 0 and q <=self.m and q >= 0)
                        if (p < self.n and p >= 0 and q < self.m and q >= 0):
                            if self.matriz[p][q].mina == True:
                                minas += 1
                    self.matriz[x][y].numero = minas
                print(f"({self.matriz[x][y].coordenada}) - {self.matriz[x][y].numero}", end= " ")
            print()
    
    def mostrar_celdas(self, x, y):
        # Si es mina: devuelves minas (pierde)
        if self.matriz[x][y].mina:
            return self.minas

        # Si es número: solo esa celda
        if self.matriz[x][y].numero > 0:
            return [(x, y)]

        # Si es 0: expandir zona
        revelar = set()
        vistos = set()
        q = deque()
        q.append((x, y))
        vistos.add((x, y))

        while q:
            cx, cy = q.popleft()
            revelar.add((cx, cy))

            vecinos = self.calcular_celdas_circundantes(cx, cy)
            for nx, ny in vecinos:
                # Validar que las coordenadas esten dentro del tablero
                if not (0 <= nx < self.n and 0 <= ny < self.m):
                    continue

                if (nx, ny) in vistos:
                    continue
                vistos.add((nx, ny))

                # Nunca reveles minas durante expansión (por seguridad)
                if self.matriz[nx][ny].mina:
                    continue

                # Revela el vecino siempre (sea 0 o número)
                revelar.add((nx, ny))

                # Si el vecino es 0, también se expande
                if self.matriz[nx][ny].numero == 0:
                    q.append((nx, ny))

        return list(revelar)

    def realizar_jugada(self, x, y):
        """
        Realiza una jugada en la posición (x, y).
        Retorna: (lista_de_tripletas_reveladas, continua_jugando)
        Donde cada tripleta es (x, y, valor)
        """
        if self.jugadas == 0:
            print(f"Primera jugada en ({x}, {y}). Generando tablero seguro...")
            self.generar_tablero() # Crea la estructura de celdas vacias
            self.generar_minas_seguras(x, y) # Pone las minas
            self.valores_celda() # Calcula los numeros circundantes
        
        # Impedir jugar en celdas reveladas o con bandera
        if self.matriz[x][y].revelada or self.matriz[x][y].bandera:
            return [], True

        coordenadas_revelar = self.mostrar_celdas(x, y)
        resultados = []
        
        # Procesar y marcar todas las celdas como reveladas
        for rx, ry in coordenadas_revelar:
            self.matriz[rx][ry].revelada = True
            valor = "M" if self.matriz[rx][ry].mina else self.matriz[rx][ry].numero
            resultados.append((rx, ry, valor))
        
        # Verificar si perdió (pisó una mina)
        if self.matriz[x][y].mina:
            print("\n💣 ¡BOOM! Has perdido el juego.")
            return resultados, False
            
        self.jugadas += 1
        
        # Verificar si ganó (todas las celdas seguras reveladas)
        reveladas = sum(1 for fila in self.matriz for c in fila if c.revelada)
        total_celdas = self.n * self.m
        total_minas = len(self.minas)
        
        if reveladas == (total_celdas - total_minas):
            print("\n🏆 ¡FELICIDADES! Has ganado el juego.")
            return resultados, False
            
        return resultados, True

        





if __name__ == "__main__":
    # creando la case del buscamisas
    test = buscaminas(16,16)
    # muesta el tablero
    print("Tablero")
    test.generar_tablero()


    # Realizar jugadas de prueba
    print("\n--- Jugada 1 ---")
    res, continua = test.realizar_jugada(5, 6)
    test.mostrar_bloques()
    
    if continua:
        print("\n--- Jugada 2 ---")
        # Forzar una jugada en una mina para probar el fin del juego
        # Como no sabemos dónde están, buscamos una en test.minas
        if test.minas:
            mx, my = test.minas[0]
            res, continua = test.realizar_jugada(mx, my)
            test.mostrar_bloques()

    print("\nEstado final de las minas:")
    test.mostrar_minas_numeros()


    # print("Valores celdas")
    # test.valores_celda()


    # print("mostrar minas")
    # test.mostrar_minas_numeros()

    # print("prueba de creacion de zonas")
    # test.mostrar_bloques()
    
