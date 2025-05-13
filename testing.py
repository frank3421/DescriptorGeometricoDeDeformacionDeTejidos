#Archivo de testing

from Clases import *
import random



class Testing():
    def __init__(self,frame:Frame):
        self.frame=frame
        self.raiz=tk.Tk()
        self.tablas=TablasVerticales(self.raiz)
        self.frames=[]
        self.contador=2
        self.determinantesReales=[]
    def generarFloatAleatorio(self,rango:Tuple[int,int])->float:
        return random.uniform(rango[0],rango[1])
    def configurarRaiz(self,dimension:str)->None:
        self.raiz.geometry(dimension)

    def agregarFigurasFrame(self,figuras:list[Figura],figuras1:list[Figura])->None:
        try:
            with open("matrices.txt","r") as archivo:
                self.frame.añadirNuevasFiguras(figuras1)
        except Exception as e:
            self.frame.añadirNuevasFiguras(figuras) 
        
    def dibujarFigurasFrame(self)->None:
        self.frame.dibujarFiguras()
        
    def añadirFrame(self)->None:
        self.frames.append(self.frame.obtenerFrame())
        
    def reiniciarFrame(self)->None:
        self.frame.borrarYIniciarFrame()

    def guardarFrames(self,nombre:str)->None:
        self.frames[0].save(nombre, save_all=True, append_images=self.frames[1:], compression="tiff_deflate")  

    def aplicarMatrizFigurasFrame(self,matriz:Matriz)->None:
        self.frame.aplicarMatrizFiguras(matriz)
        
    def colocarMatrizEnTabla(self,matriz:Matriz)->None:
        tablaMatriz = TablaMatriz(self.tablas.obtenerTablasFrame(),self.contador)
        tablaMatriz.colocarMatrizEnTablasVerticales(matriz.entregarMatrizFormatoLista())
        self.contador+=1
    def calcularDeterminanteReal(self,matriz:Matriz)->None:
        self.determinantesReales.append(matriz.entregarDeterminante())
    
    def generarCirculo(self)->None:
        escala=4
        figura1=ParteCirculo(10*escala,10,0,60)
        figura1.establecerPuntos((256,256))
        
        figura2=ParteCirculo(10*escala,10,45,120)
        figura2.establecerPuntos((256,256))
        
        figura3=ParteCirculo(10*escala,10,90,150)
        figura3.establecerPuntos((256,256))
        
        figura4=ParteCirculo(10*escala,10,135,190)
        figura4.establecerPuntos((256,256))
        
        figura5=ParteCirculo(10*escala,10,180,240)
        figura5.establecerPuntos((256,256))
        
        figura6=ParteCirculo(10*escala,10,225,290)
        figura6.establecerPuntos((256,256))
        
        figura7=ParteCirculo(10*escala,10,270,330)
        figura7.establecerPuntos((256,256))
        
        figura8=ParteCirculo(10*escala,10,315,390)
        figura8.establecerPuntos((256,256))
        figuras=[figura1,figura2,figura3,figura4,figura5,figura6,figura7,figura8]
        
        self.frame.añadirNuevasFiguras(figuras)
    
    def generarFiguraIrregular(self)->None:
        escala=4
        
        figura1=ParteCirculo(5*escala,10,0,45)
        figura1.establecerPuntos((256,256))
        
        figura2=ParteCirculo(12*escala,10,45,90)
        figura2.establecerPuntos((256,256))
        
        figura3=ParteCirculo(9*escala,10,90,135)
        figura3.establecerPuntos((256,256))
        
        figura4=ParteCirculo(14*escala,10,135,180)
        figura4.establecerPuntos((256,256))
        
        figura5=ParteCirculo(8*escala,10,180,225)
        figura5.establecerPuntos((256,256))
        
        figura6=ParteCirculo(5*escala,10,225,270)
        figura6.establecerPuntos((256,256))
        
        figura7=ParteCirculo(12*escala,10,270,315)
        figura7.establecerPuntos((256,256))
        
        figura8=ParteCirculo(9*escala,10,315,360)
        figura8.establecerPuntos((256,256))
        
        figuras=[figura1,figura2,figura3,figura4,figura5,figura6,figura7,figura8]
        
        self.frame.añadirNuevasFiguras(figuras)
        
