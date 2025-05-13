
import numpy as np
from EscalaColorBarras import EscalaColorBarras
from ErrorColorNoPermitido import ErrorColorNoPermitido


class EscalaColorDivergente(EscalaColorBarras):
    def __init__(self,stackFrames:np.ndarray,altura:int,ancho:int,coloresAdmitidos:list[str]):
        super().__init__(stackFrames,ancho,altura,coloresAdmitidos)
        self.colorMaximo="rojo"
        self.colorMinimo="azul"
        self.funcionColorMaximo=self.generarFuncionColor("rojo")
        self.funcionColorMinimo=self.generarFuncionColor("azul")
            
    def generarEscalaColores(self)->None:
        ancho=self.ancho
        altura=self.altura
        for i in range(ancho):
            centro=altura//2
            for j in range(centro):
                valor=round(0+(j-0)*(255-0)/(centro-0))
                color=self.funcionColorMinimo(valor)
                self.arregloEscalaColores[i][j]=color
            for j in range(centro,altura):
                valor=round(255+(j-centro)*(0-255)/(altura-centro))
                color=self.funcionColorMaximo(valor)
                self.arregloEscalaColores[i][j]=color
                
    def cambiarColorMaximo(self,color:str)->None:
        if color in self.coloresAdmitidos:
            self.colorMaximo=color
            self.funcionColorMaximo=self.generarFuncionColor(color)
        else:
            raise ErrorColorNoPermitido("El color con el que se intenta cambiar no esta permitido")
    def cambiarColorMinimo(self,color:str)->None:
        if color in self.coloresAdmitidos:
            self.colorMinimo=color
            self.funcionColorMinimo=self.generarFuncionColor(color)
        else:
            raise ErrorColorNoPermitido("El color con el que se intenta cambiar no esta permitido")
            
