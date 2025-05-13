from aplicarMatricesPuntosIniciales import formatearMatrices,leerArchivoSinSaltosDeLinea
import numpy as np

class CalcularErrorCuadraticoMedio():
    def __init__(self):
        self.valoresReales=[]
        self.valoresEstimados=[]
        self.errores=[]
        self.modo=None
    def leerDeterminantesReales(self,ruta:str)->None:
        with open(ruta, 'r') as archivo:
            contenido = archivo.read()
            contenido=contenido.split("\n")
            self.valoresReales=[float(x) for x in contenido if x]

    def obtenerDeterminantesStackReg(self,ruta:str)->None:
        matricesNoFormateadas=leerArchivoSinSaltosDeLinea(ruta)
        matricesFormateadas=formatearMatrices(matricesNoFormateadas)
        self.valoresEstimados=[np.linalg.det(x) for x in matricesFormateadas]
    
    def obtenerSumaMatrizStackReg(self,ruta:str)->None:
        matricesNoFormateadas=leerArchivoSinSaltosDeLinea(ruta)
        matricesFormateadas=formatearMatrices(matricesNoFormateadas)
        with open("centrosFigura.txt","r") as centros:
            centros=centros.read()
            centros=centros.split("\n")
            centros=[centro.split(",") for centro in centros]
        for i in range(len(matricesFormateadas)):
            centroX=float(centros[i][0])
            centroY=float(centros[i][1])
            traslacionStackX=matricesFormateadas[i][0][2]
            traslacionStackY=matricesFormateadas[i][1][2]
            centro=np.array([[centroX,centroY]])
            traslacionStackReg=np.array([[traslacionStackX,traslacionStackY]])
            matrizAfin=np.array([[matricesFormateadas[i][0][0],matricesFormateadas[i][0][1]],[matricesFormateadas[i][1][0],matricesFormateadas[i][1][1]]])
            traslacionRectificada=traslacionStackReg.T+matrizAfin@centro.T-centro.T
            t=traslacionRectificada
            m=matricesFormateadas[i]
            if self.modo==0:
                self.valoresEstimados.append(m[0][1]+m[0][1]+m[0][2]+m[1][0]+m[1][1]+m[1][2])
            elif self.modo==2:
                self.valoresEstimados.append(m[0][1]+m[0][1]+t[0][0]+m[1][0]+m[1][1]+t[1][0])
            

    def obtenerSumaMatrizReal(self,ruta:str)->None:
        with open(ruta,"r") as archivo:
            archivo=archivo.read()
            archivo=archivo.split("\n")
            archivo=archivo[:len(archivo)-1]
            
            for matriz in archivo:
                matriz=matriz.split(",")
                
                self.valoresReales.append(float(matriz[0])+float(matriz[1])+float(matriz[2])+float(matriz[3])+float(matriz[4])+float(matriz[5]))

    def diferencias(self)->None:
        self.errores=[self.valoresReales[i]-self.valoresEstimados[i] for i in range(len(self.valoresEstimados))]
    
    def calcularErrorCuadraticoMedio(self)->None:
        errorCuadraticoMedio=0
        for i in range(len(self.errores)):
            errorCuadraticoMedio+=self.errores[i]**2
        errorCuadraticoMedio/=len(self.errores)
        print("Error cuadratico medio: ",errorCuadraticoMedio)  

    def ejecutarCalculoCasoDeterminantes(self,rutaValoresReales:str,rutaValoresEstimados:str,modo:int)->None:
        self.modo=modo 
        if modo==1:   
            self.leerDeterminantesReales(rutaValoresReales)
            self.obtenerDeterminantesStackReg(rutaValoresEstimados)
        else:
            self.obtenerSumaMatrizReal(rutaValoresReales)
            self.obtenerSumaMatrizStackReg(rutaValoresEstimados)
        self.diferencias()
        self.calcularErrorCuadraticoMedio()

    
print("Calculo del RMS con los valores de los determinantes de una figura con intensidad homogenea")
calcularErrorCuadraticoMedioDeterminanteHomo=CalcularErrorCuadraticoMedio()
calcularErrorCuadraticoMedioDeterminanteHomo.ejecutarCalculoCasoDeterminantes("determinantesReales.txt", "matricesStackRegHomogeneas.txt",1)

print("Cálculo del RMS con los valores de los determinantes de una figura con intensidad heterogenea")
calcularErrorCuadraticoMedioDeterminanteHete=CalcularErrorCuadraticoMedio()
calcularErrorCuadraticoMedioDeterminanteHete.ejecutarCalculoCasoDeterminantes("determinantesReales.txt", "matricesStackRegHeterogeneas.txt",1)

print("Cálculo del RMS con los valores de la matriz de una figura con intensidad homogenea y sin el ajuste de la traslación")
calcularErrorCuadraticoMedioMatrizSinAjusteHomo=CalcularErrorCuadraticoMedio()
calcularErrorCuadraticoMedioMatrizSinAjusteHomo.ejecutarCalculoCasoDeterminantes("matrices.txt", "matricesStackRegHomogeneas.txt",0)

print("Cálculo del RMS con los valores de la matriz de una figura con intensidad homogenea y con el ajuste de la traslación")
calcularErrorCuadraticoMedioMatrizConAjusteHomo=CalcularErrorCuadraticoMedio()
calcularErrorCuadraticoMedioMatrizConAjusteHomo.ejecutarCalculoCasoDeterminantes("matrices.txt", "matricesStackRegHomogeneas.txt",2)

print("Cálculo del RMS con los valores de la matriz de una figura con intensidad hetoregenea y sin ajuste de la traslación")
calcularErrorCuadraticoMedioMatrizSinAjusteHete=CalcularErrorCuadraticoMedio()
calcularErrorCuadraticoMedioMatrizSinAjusteHete.ejecutarCalculoCasoDeterminantes("matrices.txt", "matricesStackRegHeterogeneas.txt",0)

print("Cálculo del RMS con los valores de la matriz de una figura con intensidad heterogenea y con ajuste de la traslación")
calcularErrorCuadraticoMedioMatrizConAjusteHete=CalcularErrorCuadraticoMedio()
calcularErrorCuadraticoMedioMatrizConAjusteHete.ejecutarCalculoCasoDeterminantes("matrices.txt", "matricesStackRegHeterogeneas.txt",2)




