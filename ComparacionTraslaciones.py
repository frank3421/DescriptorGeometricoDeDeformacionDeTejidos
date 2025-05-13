from aplicarMatricesPuntosIniciales import leerArchivoSinSaltosDeLinea,formatearMatrices
from PIL import Image
import numpy as np

class ComparacionTraslaciones:
    def __init__(self,rutaArchivo:str)->None:
        self.imagen=Image.open(rutaArchivo)
        self.numeroFrames=self.imagen.n_frames
        self.traslacionesStackReg=[]
        self.traslacionesReales=[]
        self.traslacionesAjustadas=[]
        self.centros=[]
        self.matricesAfin=[]
    
    def calculoCentros(self)->None:
        print("Empieza el cálculo del centro de cada frame")
        for i in range(self.numeroFrames):
            
            self.imagen.seek(i)
            puntos=np.array(self.imagen)
            sumaX=0
            sumaY=0
            ancho,altura=self.imagen.size
            cantidadPuntos=0
            for x in range(ancho):
                for y in range(altura):
                    if not np.array_equal(puntos[y, x], np.array([0, 0, 0])):
                        sumaX+=x
                        sumaY+=y
                        cantidadPuntos+=1
            
            centro=np.array([[sumaX/cantidadPuntos,sumaY/cantidadPuntos]])
            self.centros.append(centro)
            
    def calculoTraslacionesReales(self)->None:
        print("Empieza el calculo de las traslaciones reales")
        for i in range(self.numeroFrames-1):
            self.traslacionesReales.append((self.centros[i+1][0][0]-self.centros[i][0][0],self.centros[i+1][0][1]-self.centros[i][0][1]))
    
    def obtencionValoresStackReg(self)->None:
        print("Empieza la obtencion de las traslaciones y matrices afin de stackreg")
        matricesSinFormatear=leerArchivoSinSaltosDeLinea("matricesStackReg.txt")
        matricesFormateadas=formatearMatrices(matricesSinFormatear)
        for i in range(self.numeroFrames-1):
            traslacionStackReg=np.array([[matricesFormateadas[i][0][2],matricesFormateadas[i][1][2]]])
            matrizAfin=np.array([[matricesFormateadas[i][0][0],matricesFormateadas[i][0][1]],[matricesFormateadas[i][1][0],matricesFormateadas[i][1][1]]])
            self.traslacionesStackReg.append(traslacionStackReg)
            self.matricesAfin.append(matrizAfin)
            
    def obtencionTraslacionesAjustadas(self)->None:
        print("Empieza la obtencion de las traslaciones ajustadas")
        for i in range(self.numeroFrames-1):
            resultado=self.traslacionesStackReg[i].T+self.matricesAfin[i]@self.centros[i].T-self.centros[i].T
            self.traslacionesAjustadas.append((resultado[0][0],resultado[1][0]))
        
    def imprimirResultados(self) -> None:
        contador=1
        with open("resultados.txt","w") as archivo:
            archivo.write("Los resultados son los siguientes\n")
            for i in range(self.numeroFrames-1):
                archivo.write(f"Esta es la traslacion {contador}\n")
                contador+=1
                archivo.write(f"La traslacion real es {self.traslacionesReales[i][0]},{self.traslacionesReales[i][1]}\n")
                archivo.write(f"La traslacion de stackReg es {self.traslacionesStackReg[i][0][0]},{self.traslacionesStackReg[i][0][1]}\n")
                archivo.write(f"La traslacion ajustada es {self.traslacionesAjustadas[i][0]},{self.traslacionesAjustadas[i][1]}\n")
                archivo.write(f"El centro con el que se obtuvo la traslación ajustada es {self.centros[i]}\n")
                archivo.write(f"La matriz afín con la que se obtuvo la traslación ajustada es {self.matricesAfin[i][0][0]},{self.matricesAfin[i][0][1]}\n"+
                              f"                                                              {self.matricesAfin[i][1][0]},{self.matricesAfin[i][1][1]}\n\n")               
            
        print("Los resultados se han guardado en 'resultados.txt'.")
            
            
calculo=ComparacionTraslaciones("1.tif")
calculo.calculoCentros()
calculo.calculoTraslacionesReales()
calculo.obtencionValoresStackReg()
calculo.obtencionTraslacionesAjustadas()
calculo.imprimirResultados()





                        
                        
            
            
            
