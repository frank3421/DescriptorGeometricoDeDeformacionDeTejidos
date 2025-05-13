import numpy as np
import re

#Esta función se encarga de leer un archivo y entregar el contenido del archivo sin saltos de linea
def leerArchivoSinSaltosDeLinea(ruta:str):
    # Abrir el archivo en modo lectura
    with open(ruta, 'r') as archivo:
        # Leer todo el contenido del archivo
        contenido = archivo.read()
        
        # Eliminar los saltos de línea (\n)
        resultado = contenido.replace('\n', ' ')
    return resultado


#Esta función toma una matriz que esta en formato texto y la convierte en una matriz formato numpy
def transformarMatrizStrANumpy(matriz:str)->np.ndarray:
    matrizLista=matriz.split(",")
    matrizLista=[matrizLista[x] for x in range(0, len(matrizLista)) if matrizLista[x]!=" "]
    matrizLista=[float(matrizLista[i]) for i in range(0,len(matrizLista)) if matrizLista[i]!="" and matrizLista[i]!='  ']
    matrizNumpy=np.array([[matrizLista[x] for x in range(0,3)],[matrizLista[x] for x in range(3,6)],[matrizLista[x] for x in range(6,9)]])
    return matrizNumpy


#Esta funcion se encarga de entregar una lista de matrices numpy con tres dimensiones procesando de manera correcta un
#string que contiene las matrices de transformacion dadas por el programa stackreg modified.
def formatearMatrices(matricesNoFormateadas:str)->list[np.ndarray]:
    matricesSeparadas=re.split(r"localTransform: \d+", matricesNoFormateadas)
    matricesSeparadas=[x for x in matricesSeparadas if x and x!=" "]
    
    listaMatricesNumpy=[transformarMatrizStrANumpy(x) for x in matricesSeparadas]

    return listaMatricesNumpy
