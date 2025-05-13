from Clases import *
import random
import os 


class GenerarMatrizTxt():
    def __init__(self):
        self.rangoRotacion=(0,0)
        self.rangoTraslacion=(0,0)
        self.rangoExpansion=(0,0)
        self.rangoShearing=(0,0)
        self.cantidad=0
    def configurarRangoTraslacion(self,inicio:float,fin:float)->None:
        self.rangoTraslacion=(inicio,fin)
    def configurarRangoShearing(self,inicio:float,fin:float)->None:
        self.rangoShearing=(inicio,fin)
    def configurarRangoRotacion(self,inicio:float,fin:float)->None:
        self.rangoRotacion=(inicio,fin)
    def configurarRangoExpansion(self,inicio:float,fin:float)->None:
        self.rangoExpansion=(inicio,fin)
    def configurarCantidad(self,cantidad:int)->None:
        self.cantidad=cantidad
    def ejecutar(self,nombre:str)->None:
        if os.path.exists(nombre):
            with open(nombre,"w") as archivo:
                archivo.write("")
        
        for i in range(self.cantidad):
            matriz=Matriz()
            traslacionX=random.uniform(self.rangoTraslacion[0],self.rangoTraslacion[1])
            traslacionY=random.uniform(self.rangoTraslacion[0],self.rangoTraslacion[1])
            rotacion=random.uniform(self.rangoRotacion[0],self.rangoRotacion[1])
            # expansionX=random.uniform(self.rangoExpansion[0],self.rangoExpansion[1])
            # expansionY=random.uniform(self.rangoExpansion[0],self.rangoExpansion[1])
            # shearingX=random.uniform(self.rangoShearing[0],self.rangoShearing[1])
            # shearingY=random.uniform(self.rangoShearing[0],self.rangoShearing[1])
            matriz.configurarTraslacion(traslacionX,traslacionY)
            matriz.configurarRotacion(rotacion)
            # matriz.configurarExpansion(expansionX,expansionY)
            # matriz.configurarShearing(shearingX,shearingY)
            with open(nombre,"a") as archivo:
                archivo.write(f"{matriz.matriz[0,0]},{matriz.matriz[0,1]},{matriz.matriz[0,2]},{matriz.matriz[1,0]},{matriz.matriz[1,1]},{matriz.matriz[1,2]}\n")
        # for i in range(5):
        #     matriz=Matriz()
        #     traslacionX=random.uniform(self.rangoTraslacion[0],self.rangoTraslacion[1])
        #     traslacionY=random.uniform(self.rangoTraslacion[0],self.rangoTraslacion[1])
        #     rotacion=random.uniform(self.rangoRotacion[0],self.rangoRotacion[1])
        #     expansionX=random.uniform(self.rangoExpansion[0],self.rangoExpansion[1])
        #     expansionY=random.uniform(self.rangoExpansion[0],self.rangoExpansion[1])
        #     matriz.configurarTraslacion(traslacionX,traslacionY)
        #     matriz.configurarRotacion(rotacion)
        #     matriz.configurarExpansion(expansionX,expansionY)
        #     with open(nombre,"a") as archivo:
        #         archivo.write(f"{matriz.matriz[0,0]},{matriz.matriz[0,1]},{matriz.matriz[0,2]},{matriz.matriz[1,0]},{matriz.matriz[1,1]},{matriz.matriz[1,2]}\n")
        # for i in range(self.cantidad):  
        #     matriz=Matriz()
        #     shearingX=random.uniform(-1,0)
        #     shearingY=random.uniform(-1,0) 
        #     traslacionX=random.randint(-10,10)
        #     traslacionY=random.randint(-10,10)
        #     expansionX=random.randint(-1.3,1.3)
        #     expansionY=random.randint(-1.3,1.3)
        #     funciones = [
        #         (matriz.configurarTraslacion, traslacionX, traslacionY),
        #         (matriz.configurarRotacion, rotacion),
        #         (matriz.configurarExpansion, expansionX, expansionY),
        #         (matriz.configurarShearing, shearingX, shearingY)
        #     ]
        #     random.shuffle(funciones)

        #     for funcion, *args in funciones:
        #         funcion(*args)
        #     aleatorio=random.randint(1,4)
        #     if aleatorio==1:
        #         traslacionX=random.uniform(self.rangoTraslacion[0],self.rangoTraslacion[1])
        #         traslacionY=random.uniform(self.rangoTraslacion[0],self.rangoTraslacion[1])
        #         matriz.configurarTraslacion(traslacionX,traslacionY)
        #     elif aleatorio==2:
        #         rotacion=random.uniform(self.rangoRotacion[0],self.rangoRotacion[1])
        #         matriz.configurarRotacion(rotacion)
        #     elif aleatorio==3:
        #         expansionX=random.uniform(self.rangoExpansion[0],self.rangoExpansion[1])
        #         expansionY=random.uniform(self.rangoExpansion[0],self.rangoExpansion[1])
        #         matriz.configurarExpansion(expansionX,expansionY)
        #     elif aleatorio==4:
        #         shearingX=random.uniform(self.rangoShearing[0],self.rangoShearing[1])
        #         shearingY=random.uniform(self.rangoShearing[0],self.rangoShearing[1])
        #         matriz.configurarShearing(shearingX,shearingY)
                
        #     with open(nombre,"a") as archivo:
        #         archivo.write(f"{matriz.matriz[0,0]},{matriz.matriz[0,1]},{matriz.matriz[0,2]},{matriz.matriz[1,0]},{matriz.matriz[1,1]},{matriz.matriz[1,2]}\n")
          
    
                
test=GenerarMatrizTxt()
test.configurarCantidad(20)
test.configurarRangoTraslacion(-15,15)
test.configurarRangoExpansion(0.5,1.5)
test.configurarRangoRotacion(-20,20)
test.configurarRangoShearing(-0.35,0.35)
test.ejecutar("matrices.txt")
