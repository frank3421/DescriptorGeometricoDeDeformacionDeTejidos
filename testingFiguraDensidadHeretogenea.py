    
from testing import Testing
from Clases import *
import random


class TestingFiguraDensidadHomogenea(Testing):
    def __init__(self,frame:Frame):
        super().__init__(frame)
        self.rangoRotacion=(-20,20)
        self.rangoShearing=(-0.3,0.3)
        self.rangoExpansion=(0.85,1.15)
        self.rangoTraslacion=(-8,8)
        self.leerMatricesTxt=0
    def configuracionesIniciales(self)->None:
        self.configurarRaiz("620x620")
        self.generarFigurasTest()
        self.dibujarFigurasFrame()
        self.añadirFrame()
        self.reiniciarFrame()
        
    
    def generarFigurasTest(self)->None:
        # self.generarFiguraIrregular()
        self.generarCirculo()
        
        for figura in self.frame.figuras:
            intensidad=random.randint(100,255)
            figura.modificarIntensidad(intensidad)


    def aplicarTransformaciones(self)->None:
        with open("matrices.txt","r") as archivo:
            contenido=archivo.read()
            contenido=contenido.split("\n")
            contenido=[x for x in contenido if x]
            listaMatrices=[x.split(",") for x in contenido]
            a=0
            for i in listaMatrices:
                matrizN=np.array([[float(i[0]),float(i[1]),float(i[2])],[float(i[3]),float(i[4]),float(i[5]) ],[0,0,1] ])
                matriz=Matriz()
                matriz.establecerNuevaMatriz(matrizN)
                listaMatrices[a]=matriz
                self.determinantesReales.append(matriz.entregarDeterminante())
                a+=1
        for i in range(19):
            self.aplicarMatrizFigurasFrame(listaMatrices[i])
            self.dibujarFigurasFrame()
            self.añadirFrame()
            with open("centrosFigura.txt","a") as archivo:
                archivo.write(f"{self.frame.figuras[0].entregarPuntoCentral()[0]},{self.frame.figuras[0].entregarPuntoCentral()[1]}\n")
            self.reiniciarFrame()
        if len(self.determinantesReales)!=0:
            with open("determinantesReales.txt","w") as archivo:
                for i in self.determinantesReales:
                    archivo.write(f"{i}\n")
        self.guardarFrames("figurasIntensidadHeterogenea.tif")
    def ejecutarTestPorDefecto(self)->None:
        self.configuracionesIniciales()
        self.aplicarTransformaciones()
        # self.raiz.mainloop()


testTrans=TestingFiguraDensidadHomogenea(Frame(8, (512, 512), 0))
testTrans.leerMatricesTxt=1
testTrans.ejecutarTestPorDefecto()