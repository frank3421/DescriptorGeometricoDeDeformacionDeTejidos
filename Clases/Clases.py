from __future__ import annotations 
from PIL import Image, ImageDraw,ImageFont
from typing import Tuple
import math
import tkinter as tk
from tkinter import ttk
import numpy as np
from ErrorMatrizSinTransformacion import ErrorMatrizSinTransformacion



class TablaMatriz:
    def __init__(self,tablas:tk.Frame,numeroTabla:int):
        self.label = tk.Label(tablas, text=f"Tabla de transformación {numeroTabla}")
        self.label.pack(pady=(10, 0))
        self.tablas=tablas  
        self.tree = ttk.Treeview(tablas, columns=("Col1", "Col2","Col3"), show='headings', height=5)
        self.tree.pack(pady=(0, 10)) 
            
        self.tree.heading("Col1", text="Columna 1")
        self.tree.heading("Col2", text="Columna 2")
        self.tree.heading("Col3", text="Columna 3")
    def colocarMatrizEnTablasVerticales(self,listaDatos:list)->None:
        try:
            for fila in range(2):
                self.tree.insert("", "end", values=(f"{listaDatos[fila][0]}", f"{listaDatos[fila][1]}",f"{listaDatos[fila][2]}"))
        except IndexError as e:
            print("La cantidad de elementos que se le estan dando a la lista es incorrecta:",e)

class TablasVerticales:
    def __init__(self, root):
        self.root = root
        self.root.title("Matrices de transformación")
        
        # Crear un frame principal con scrollbar
        main_frame = tk.Frame(root)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Canvas para contener las tablas
        self.canvas = tk.Canvas(main_frame)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Scrollbar vertical
        scrollbar = tk.Scrollbar(main_frame, orient=tk.VERTICAL, command=self.canvas.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Configuración del canvas para trabajar con el scrollbar
        self.canvas.configure(yscrollcommand=scrollbar.set)
        self.canvas.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))

        # Frame interno para las tablas
        self.tables_frame = tk.Frame(self.canvas)
        self.canvas.create_window((0, 0), window=self.tables_frame, anchor="nw")
        self.cantidadTablas=0

        self.numeroDeTablas=0
    def obtenerTablasFrame(self)->tk.Frame:
        return self.tables_frame
    
    def entregaCantidadTablas(self)->int:
        return self.cantidadTablas
    


class Figura:
    def __init__(self):
        self.puntosFigura=[]
        self.puntoCentral=()
        self.intensidad=255

    def modificarFiguraAleatoriamente(self)->None:
        figura_modificada = []
        for (x, y) in self.entregarPuntosFigura():
            # Aplicamos variaciones aleatorias pequeñas para distorsionar la figura
            variacion_x = np.random.uniform(-7, 7)
            variacion_y = np.random.uniform(-7, 7)
            ruido_x = np.random.normal(0, 1)  # Ruido gaussiano con media 0 y desviación estándar 3
            ruido_y = np.random.normal(0, 1)
            # Añadimos la variación a las coordenadas originales
            figura_modificada.append((x + variacion_x-ruido_x, y + variacion_y+ruido_y))
        self.puntosFigura=figura_modificada
    def establecerPuntos(self,puntos:list[(float,float)])->None:
        self.puntosFigura=puntos
        self.establecerPuntoCentral()
    def entregarPuntosFigura(self)->list[(float,float)]:
        return self.puntosFigura
    def modificarIntensidad(self,nuevoValor:int)->None:
        self.intensidad=nuevoValor
    def entregarIntensidad(self)->int:
        return self.intensidad
    def entregarPuntoCentral(self)->Tuple[float,float]:
        return self.puntoCentral
    def establecerPuntoCentral(self)->None:
        x=0
        y=0
        for punto in self.puntosFigura:
            x+=punto[0]
            y+=punto[1]
        x=x/len(self.puntosFigura)
        y=y/len(self.puntosFigura)
        self.puntoCentral=(x,y)
    def fusionarFiguras(self,figura:Figura)->None:
        self.puntosFigura+=figura.entregarPuntosFigura()
        self.establecerPuntoCentral()

class Circulo(Figura):
    def __init__(self,radio:float, cantidadPuntos:int):
        super().__init__()
        self.radio=radio
        self.cantidadPuntos=cantidadPuntos-1
    def establecerPuntos(self,posicionInicial:Tuple[int,int])->None:
        for angulo in range(0,360,360//self.cantidadPuntos):
            radians=math.radians(angulo)
            x=posicionInicial[0]+self.radio*math.cos(radians)
            y=posicionInicial[1]+self.radio*math.sin(radians)
            self.puntosFigura.append((x,y))
        self.puntoCentral=(posicionInicial[0],posicionInicial[1])

    def modificarFiguraAleatoriamente(self, *args):
        print("Este metodo no aplica al circulo")

class ParteCirculo(Figura):
    def __init__(self,radio:float, cantidadPuntos:int,anguloInicial:int,anguloFinal:int):
        super().__init__()
        self.radio=radio
        self.cantidadPuntos=cantidadPuntos-1
        self.anguloInicial=anguloInicial
        self.anguloFinal=anguloFinal

    def establecerPuntos(self,posicionInicial:Tuple[int,int])->list[Tuple[float,float]]:
        angulo=self.anguloInicial
        for angulo in range(self.anguloInicial,self.anguloFinal,(self.anguloFinal-self.anguloInicial)//self.cantidadPuntos):
            radianes=math.radians(angulo)
           
            x=posicionInicial[0]+self.radio*math.cos(radianes)
            y=posicionInicial[1]+self.radio*math.sin(radianes)
            self.puntosFigura.append((x,y))
        self.puntoCentral=(posicionInicial[0],posicionInicial[1])
        self.puntosFigura.append(self.puntoCentral)
        return self.puntosFigura
    def modificarFiguraAleatoriamente(self, *args):
        print("Este metodo no aplica al circulo")

class Flecha(Figura):
    def __init__(self):
        super().__init__()
    def establecerPuntosAncha(self)->None:
        p1=(11,12)
        p2=(11,13)
        p3=(7,13)
        p4=(14,15)
        p5=(21,13)
        p6=(17,13)
        p7=(17,12)
        self.puntosFigura=[p1,p2,p3,p4,p5,p6,p7]
        self.establecerPuntoCentral()
        matriz=Matriz()
        matriz.configurarExpansion(5,3)
        matriz.configurarTraslacion(-self.puntoCentral[0],-self.puntoCentral[1])
        matriz.transformacionPuntos(self)
    def establecerPuntosLarga(self)->None:
        p1=(11,10)
        p2=(11,13)
        p3=(10,13)
        p4=(12,15)
        p5=(14,13)
        p6=(13,13)
        p7=(13,10)
        self.puntosFigura=[p1,p2,p3,p4,p5,p6,p7]
        self.establecerPuntoCentral()
        matriz=Matriz()
        matriz.configurarExpansion(5,15)
        matriz.configurarTraslacion(-self.puntoCentral[0],-self.puntoCentral[1])
        matriz.transformacionPuntos(self)
    
    

class FlechasConExp():
    def __init__(self,figura:Figura,frame:Frame)->None:
        self.frame=frame
        self.figura=figura
    def crearFlechas(self,determinante:float)->None:
        pixeles=self.frame.frame.load()
        ancho,alto=self.frame.tamañoImagen
        
        signo=180 if determinante>1 or determinante<-1 else 0
        # print(determinante)
        for i in range(4):
            flecha=Flecha()
            flecha.establecerPuntosAncha()
            x=self.figura.puntoCentral[0]
            y=self.figura.puntoCentral[1]
            if i==0:
                pixel=pixeles[x,y]
                while alto>=15 and pixel!=0:
                    pixel=pixeles[x,y-1]
                    y-=1
                if y>=15:
                    y-=10
                    matriz=Matriz()
                    matriz.configurarRotacion(signo)
                    matriz.configurarTraslacion(x,y)
                    matriz.transformacionPuntos(flecha)
            if i==1:
                pixel=pixeles[x,y]
                while x<=ancho-15 and pixel!=0:
                    pixel=pixeles[x+1,y]
                    x+=1
                if x<=ancho-15:
                    x+=10
                    matriz=Matriz()
                    matriz.configurarTraslacion(x,y)
                    matriz.configurarRotacion(90+signo)
                    matriz.transformacionPuntos(flecha)
            if i==2:
                pixel=pixeles[x,y]
                while y<=alto-15 and pixel!=0:
                    pixel=pixeles[x,y+1]
                    y+=1
                if y<=alto-15:      
                    y+=10
                    matriz=Matriz()
                    matriz.configurarTraslacion(x,y)
                    matriz.configurarRotacion(180+signo)
                    matriz.transformacionPuntos(flecha)
            if i==3:
                pixel=pixeles[x,y]
                while x>=15 and pixel!=0:
                    pixel=pixeles[x-1,y]
                    x-=1
                if x>=15:
                    x-=10
                    matriz=Matriz()
                    matriz.configurarRotacion(-90+signo)
                    matriz.configurarTraslacion(x,y)
                    matriz.transformacionPuntos(flecha)          
            self.frame.dibujarFigura(flecha)
                
                
class FlechasTras():
    def __init__(self,figura:Figura,frame:Frame):
        self.figura=figura
        self.frame=frame
    def crearFlechas(self,matriz:Matriz):
        flecha=Flecha()
        flecha.establecerPuntosLarga()
        ancho,largo=self.frame.tamañoImagen[0],self.frame.tamañoImagen[1]
        x,y=self.figura.puntoCentral[0],self.figura.puntoCentral[1]
        pixeles=self.frame.frame.load()
        
        while y>=60 and pixeles[x,y]!=0:
            y-=1
        if y>=60:
            y-=60
            matriz1=Matriz()
            matriz1.configurarTraslacion(x,y)
            angulo=math.degrees(math.atan2(matriz.filay2,matriz.filax2))-90
            matriz1.configurarRotacion(angulo)
            matriz1.transformacionPuntos(flecha)
            self.frame.dibujarFigura(flecha)
        else:
            y=self.figura.puntoCentral[1]
            while y<=largo-60 and pixeles[x,y]:
                y+=1
            if y<=largo-60:
                y+=60
                matriz1=Matriz()
                matriz1.configurarTraslacion(x,y)
                angulo=math.degrees(math.atan2(matriz.filay2,matriz.filax2))-90
                matriz1.configurarRotacion(angulo)
                matriz1.transformacionPuntos(flecha)
                self.frame.dibujarFigura(flecha)
            else:
                print("No es posible dibujar la flecha de traslacion")
            
        

class Matriz:
    def __init__(self):
        self.matriz=np.array([[1,0,0],[0,1,0],[0,0,1]])
        self.puntoCentral=(0,0)
        self.i=0
        self.lambda1=None
        self.lambda2=None
        self.alfa=None
        self.beta=None
        
    def establecerNuevaMatriz(self,matriz:np.ndarray)->None:
        self.matriz=matriz
    def configurarTraslacion(self,x:float,y:float):
        matriz1=np.array([[1,0,x],[0,1,y],[0,0,1]])
        self.matriz=np.dot(self.matriz,matriz1)

    def configurarRotacion(self,angulo:float):
        radianes=math.radians(angulo)
        
        # self.filax0=self.filax0*math.cos(radianes) if self.filax0!=0 else math.cos(radianes)
        # self.filax1=self.filax1*-math.sin(radianes) if self.filax1!=0 else -math.sin(radianes)
        # self.filay0=self.filay0*math.sin(radianes) if self.filay0!=0 else math.sin(radianes)
        # self.filay1=self.filay1*math.cos(radianes) if self.filay1!=0 else math.cos(radianes)
        matriz1=np.array([[math.cos(radianes),-math.sin(radianes),0],[math.sin(radianes),math.cos(radianes),0],[0,0,1]])
        self.matriz=np.dot(self.matriz,matriz1)

    def configurarShearing(self,x:float,y:float):
        matriz1=np.array([[1,x,0],[y,1,0],[0,0,1]])
        self.matriz=np.dot(self.matriz,matriz1)

    def configurarExpansion(self,x:float,y:float):
        # self.filax0=self.filax0*x
        # self.filay1=self.filay1*y
        matriz1=np.array([[x,0,0],[0,y,0],[0,0,1]])
        self.matriz=np.dot(self.matriz,matriz1)


    def transformacionPunto(self,x:float,y:float)->Tuple[float,float]:
        x-=self.puntoCentral[0]
        y-=self.puntoCentral[1]
        
        # nuevo_x=self.filax0*x+self.filax1*y+self.filax2
        # nuevo_y=self.filay0*x+self.filay1*y+self.filay2
        punto=np.array([x,y,1])
        
        puntoResultado=np.dot(self.matriz,punto)
        
        puntoResultado[0]+=self.puntoCentral[0]
        puntoResultado[1]+=self.puntoCentral[1]
        
        
        return (puntoResultado[0],puntoResultado[1])

    def transformacionPuntos(self,figura:Figura)->None:
        self.puntoCentral=figura.entregarPuntoCentral()
        nuevosPuntos=[self.transformacionPunto(x,y) for x,y in figura.entregarPuntosFigura()]
        nuevoPuntoCentral=self.transformacionPunto(figura.puntoCentral[0],figura.puntoCentral[1])
        figura.puntosFigura=nuevosPuntos
        figura.puntoCentral=nuevoPuntoCentral

    
    def entregarMatrizFormatoLista(self)->list[list[float],list[float]]:
        return [[self.matriz[0,0],self.matriz[0,1],self.matriz[0,2]],[self.matriz[1,0],self.matriz[1,1],self.matriz[1,2]]]

    def entregarMatrizFormatoNumpy(self)->np.array:
        return self.matriz

    def entregarDeterminante(self)->float:
        if self.verificarMatrizConTransformacion()==True:
            raise ErrorMatrizSinTransformacion("la matriz no genera una transformacion")
        return np.linalg.det(self.matriz)
    
    def verificarMatrizConTransformacion(self)->bool:
        if self.matriz[0][0]==1 and self.matriz[0][1]==0 and self.matriz[1][0]==0 and self.matriz[1][1]==1 and self.matriz[0][2]==0 and self.matriz[1][2]==0:
            return True
        else:
            return False
        
    def ajustarTraslacionMatriz(self,centro:Tuple[float,float])->None:  
        self.matriz[0][2]=self.matriz[0][2]+self.matriz[0][0]*centro[0]+self.matriz[0][1]*centro[1]-centro[0]
        self.matriz[1][2]=self.matriz[1][2]+self.matriz[1][0]*centro[0]+self.matriz[1][1]*centro[1]-centro[1]
    
    
    def calcularParametrosMatrizAfin(self)->dict[str,float]:
        if self.verificarMatrizConTransformacion()==True:
            raise ErrorMatrizSinTransformacion("La matriz no genera una transformacion")
        c1=self.matriz[0][0]-self.matriz[1][1]
        c2=self.matriz[0][0]+self.matriz[1][1]
        c3=self.matriz[1][0]-self.matriz[0][1]
        c4=self.matriz[1][0]+self.matriz[0][1]
        
        
        d1=c2**2+c3**2
        d2=c1**2+c4**2
        d3=c3/c2
        d4=c4/c1
        
        
        lambda1=((d1+d2+2*(d1*d2)**0.5)**0.5)/2
        lambda2=((d1+d2-2*(d1*d2)**0.5)**0.5)/2
        beta=2*math.atan(d3)/3
        alfa=math.atan(d4)+beta
        
        self.lambda1=lambda1
        self.lambda2=lambda2
        self.alfa=alfa
        self.beta=beta
        return {"lambda1":lambda1,"lambda2":lambda2,"beta":beta,"alfa":alfa}
    def multiplicarMatrices(self,matriz:Matriz):
        return np.dot(self.matriz,matriz.matriz)



#En esta clase esta contenido una objeto de tipo Image que inicialmente comienza completamente negro
#y tiene metodos para poder colocar una figura, mover esa figura en el espacio y borrar la figura.

class Frame:
    def __init__(self,cantidadBitsPixel: str, tamañoImagen: Tuple[int,int],intensidadPixelesIniciales:int):
        if cantidadBitsPixel!=8:
            raise ValueError("La cantidad de bits por pixel tiene que ser 8")
        self.cantidadBitsPixel=cantidadBitsPixel
        self.tamañoImagen=tamañoImagen
        self.intensidadPixelesIniciales=intensidadPixelesIniciales
        self.frame=Image.new("L",tamañoImagen,0)
        self.figuras:list[Figura]=[]
        self.identificadorFiguras={}
        self.numero=0
    
    def borrarYIniciarFrame(self)->None:
        if self.cantidadBitsPixel!=8:
            raise ValueError("La cantidad de bits por pixel tiene que ser 8")
        self.frame=Image.new("L",self.tamañoImagen,0)

    # def añadirNuevoCirculo(self,cantidadPuntos:list[int],posicionInicial:Tuple[int,int],radio:float)->None:
    #     draw=ImageDraw.Draw(self.frame)
    #     circulo=Circulo(radio,cantidadPuntos)
    #     puntosCirculo=circulo.generarPuntos(posicionInicial)
    #     self.puntosFigura=puntosCirculo
    #     draw.polygon(self.puntosFigura[0:len(self.puntosFigura)-1],outline=255,fill=255)
    

    def añadirNuevaFigura(self,figura:Figura)->None:
        self.figuras.append(figura)
        self.identificadorFiguras[self.numero]=figura
        self.numero+=1

    def añadirNuevasFiguras(self,figuras:list[Figura]):
        for figura in figuras:
            self.añadirNuevaFigura(figura)


    def dibujarFiguras(self)->None:
        draw=ImageDraw.Draw(self.frame)
        for figura in self.figuras:
            draw.polygon(figura.entregarPuntosFigura(),outline=figura.entregarIntensidad(),fill=figura.entregarIntensidad())
            
    def dibujarFigura(self,figura:Figura)->None:
        draw=ImageDraw.Draw(self.frame)
        draw.polygon(figura.entregarPuntosFigura(),outline=figura.entregarIntensidad(),fill=figura.entregarIntensidad())    

    def aplicarMatrizFiguras(self,matriz:Matriz)->None:
        for figura in self.figuras:
            matriz.transformacionPuntos(figura)

    def agregarTexto(self,matriz:Matriz):
        determinante=matriz.entregarDeterminante()
        draw=ImageDraw.Draw(self.frame)
        font = ImageFont.truetype("./ARIAL.TTF", 10)
        if determinante>1:
            mensaje1=f"El area de la figura crecio un {(determinante-1)*100}%"
        elif determinante==1:
            mensaje1="El area de la figura no ha cambiado"
        elif determinante<1:
            mensaje1=f"El area de la figura decrecio un {(1-determinante)*100}%"
        
        draw.text((10,10),mensaje1,(255),font=font)
        x=matriz.filax2
        y=matriz.filay2
        angulo=math.atan2(y,x)
        mensaje2=f"La figura se traslado con un angulo {-math.degrees(angulo)} grados"
        draw.text((10,20),mensaje2,(255),font=font)
        
    
    def obtenerFrame(self)->Image: 
        return self.frame
    
    def obtenerFiguras(self)->list[Figura]:
        return self.figuras


# matriz=Matriz()
# matriz.establecerNuevaMatriz(np.array([[-414.84321858,-603.454981933,1],[2225.110825625,1234.546762027,1],[0,0,1]]))
# print(matriz.matriz)
# matriz.calcularParametrosMatrizAfin()
# lambda1=matriz.lambda1
# lambda2=matriz.lambda2
# print("lambda1 es ",lambda1)
# print("lambda2 es ",lambda2)
# anisotropia=(lambda1-lambda2)/(lambda1+lambda2)
# print("la anisotropia esta dando",anisotropia)

