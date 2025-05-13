from Clases import *
import math
from typing import Tuple


puntoOriginal=[(2,4),(0,0)]

def printearValoresMatriz(m:Matriz):
    print(f"Los valores de la matriz son [x0:{m.filax0},x1:{m.filax1},x2:{m.filax2}]\n"+
          f"                             [y0:{m.filay0},y1:{m.filay1},y2:{m.filay2}]")

def printearTest(puntoConseguido:Tuple[float,float],puntoEsperado:Tuple[float,float]):
    puntoConseguido=puntoConseguido[0]
    print(f"El valor del punto actualmente es: {puntoConseguido} y el valor esperado es: {puntoEsperado}")

def aplicarRotacion(angulo:float,punto:list[Tuple[float,float]]):
    radianes=math.radians(angulo)
    return (math.cos(radianes)*punto[0][0]-math.sin(radianes)*punto[0][1],math.sin(radianes)*punto[0][0]+math.cos(radianes)*punto[0][1])

def validacionMatriz(mResultado:Matriz,mEsperado):
    printearValoresMatriz(mResultado)
    printearValoresMatriz(mEsperado)


def probarMatrizExpansion(punto:list[(float, float)]):
    matrizExpansion=Matriz()
    m=matrizExpansion
    print("Las coordenadas del punto son", punto[0])
    matrizExpansion.configurarExpansion(2,2)
    printearValoresMatriz(m)
    puntoR=matrizExpansion.transformacionPuntos(punto)
    print(f"Se aplica la matriz")
    printearTest(puntoR,(4,8))
    matrizExpansion.configurarExpansion(1/4,1/4)
    printearValoresMatriz(m)
    puntoR=matrizExpansion.transformacionPuntos(puntoR)
    print(f"Se aplica la matriz")
    printearTest(puntoR,(2.0,4.0))

def probarMatrizRotacion(punto:list[(float, float)]):
    matrizRotacion=Matriz()
    m=matrizRotacion
    print("Las coordenadas del punto son", punto)
    matrizRotacion.configurarRotacion(45)
    printearValoresMatriz(m)
    puntoR=matrizRotacion.transformacionPuntos(punto)
    print(f"Se aplica la matriz")
    printearTest(puntoR,aplicarRotacion(45,punto))
    punto=puntoR
    puntoR=matrizRotacion.transformacionPuntos(punto)
    print(f"Se aplica la matriz")
    printearTest(puntoR,aplicarRotacion(45,punto))
    punto=puntoR
    puntoR=matrizRotacion.transformacionPuntos(punto)
    print(f"Se aplica la matriz")
    printearTest(puntoR,aplicarRotacion(45,punto))
    punto=puntoR
    puntoR=matrizRotacion.transformacionPuntos(punto)
    print(f"Se aplica la matriz")
    printearTest(puntoR,aplicarRotacion(45,punto))
    

def probarMatrizShearing(punto:list[(float, float)]):
    matrizShearing=Matriz()
    m=matrizShearing
    print("Las coordenadas del punto son", punto)
    matrizShearing.configurarShearing(2,0)
    printearValoresMatriz(m)
    print(f"Se aplica la matriz")
    puntoR=matrizShearing.transformacionPuntos(punto)
    printearTest(puntoR,(10,4))
    matrizShearing=Matriz()
    m=matrizShearing
    matrizShearing.configurarShearing(0,2)
    printearValoresMatriz(m)
    puntoR=matrizShearing.transformacionPuntos(punto)
    print(f"Se aplica la matriz")
    printearTest(puntoR,(2,8))
    matrizShearing=Matriz()
    m=matrizShearing
    matrizShearing.configurarShearing(1,1)
    printearValoresMatriz(m)
    puntoR=matrizShearing.transformacionPuntos(punto)
    print(f"Se aplica la matriz")
    printearTest(puntoR,(6,6))

def probarTransformacionesUnicaMatriz():
    radianes=math.radians(45)
    matriz=Matriz()
    matriz.configurarExpansion(2,2)
    matriz.configurarRotacion(45)
    matriz.configurarShearing(3,3)
    matriz.configurarTraslacion(10,11)
    print("La primera matriz es la siguiente")
    printearValoresMatriz(matriz)
    matrizEsperada=Matriz()
    matrizEsperada.filax0=2*math.cos(radianes)
    matrizEsperada.filax1=-math.sin(radianes)*3
    matrizEsperada.filax2=10
    matrizEsperada.filay0=math.sin(radianes)*3
    matrizEsperada.filay1=math.cos(radianes)*2
    matrizEsperada.filay2=11
    print("La segunda matriz es la siguiente")
    printearValoresMatriz(matrizEsperada)



probarMatrizExpansion(puntoOriginal)
probarMatrizRotacion(puntoOriginal)
probarMatrizShearing(puntoOriginal)
probarTransformacionesUnicaMatriz(puntoOriginal)


