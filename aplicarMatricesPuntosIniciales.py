from typing import Tuple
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

def transformar(input: list[list[np.ndarray]]) -> list[list[Tuple[float, float]]]:
    resultado = []
    for sub_lista in input:  # Itera sobre cada sublista en la lista principal
        lista_puntos = []
        for array in sub_lista:  # Itera sobre cada array dentro de la sublista
            x = array[0][0]  # Extrae el valor de x
            y = array[1][0]  # Extrae el valor de y
            lista_puntos.append((x, y))  # Crea la tupla (x, y) y la agrega a la lista
        resultado.append(lista_puntos)  # Agrega la lista de puntos a la lista final
    return resultado

#Se entrega a la función una lista de puntos y un str que tiene las matrices que tienen que ser formateadas.  La funcion entrega
#una lista de puntos donde cada punto tiene el valor en "x" y en "y"
def aplicacionMatricesPuntosIniciales(puntosIniciales:list[list[Tuple[float,float]]], matrices:str)->list[list[Tuple[float,float]]]:
    puntosIniciales=[list((lambda x: (list(i) + [1] for i in x) )(x)) for x in puntosIniciales]
    print(puntosIniciales)
    puntosArray=np.array(puntosIniciales)
    matricesformateadas=formatearMatrices(matrices)
    resultado=[ [ ((matricesformateadas[i]@puntosArray[i][j].reshape(1,-1).T))[0:2] for j in range(len(puntosArray[i]) ) ] for i in range(len(matricesformateadas)) ]
    resultado=transformar(resultado)

    return resultado



