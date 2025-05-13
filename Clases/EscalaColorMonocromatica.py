
from EscalaColorBarras import EscalaColorBarras
import numpy as np
from ErrorColorNoPermitido import ErrorColorNoPermitido

class EscalaColorMonocromatica(EscalaColorBarras):
    def __init__(self,stackFrames:np.ndarray,ancho:int,altura:int,coloresAdmitidos:list[str]):
        super().__init__(stackFrames,ancho,altura,coloresAdmitidos)
        self.color="amarillo"
        self.funcionColor=self.generarFuncionColor(self.color)
        
    def generarEscalaColores(self)->None:
        ancho=self.ancho
        altura=self.altura
        for i in range(ancho):
            for j in range(altura):
                valor=round(255+(j-0)*(0-255)/(altura-0))
                color=self.funcionColor(valor)
                self.arregloEscalaColores[i][j]=color
    def cambiarColor(self,color:str):
        if color in self.coloresAdmitidos:
            self.color=color
            self.funcionColor=self.generarFuncionColor(color)
        else:
            raise ErrorColorNoPermitido("El color que se ha escogido no está contemplado en el programa")
        