

from abc import abstractmethod
from EscalaColor import EscalaColor
from PIL import Image
import numpy as np
from typing import Callable

class EscalaColorBarras(EscalaColor):
    def __init__(self,stackFrames:np.ndarray,ancho:int,altura:int,coloresAdmitidos:list[str]):
        self.stackFrames=stackFrames
        self.arregloEscalaColores=np.empty((ancho,altura),dtype=tuple)
        self.altura=altura
        self.ancho=ancho
        self.coloresAdmitidos=coloresAdmitidos
        
        
    @abstractmethod
    def generarEscalaColores(self)->None:
        pass
    
    def agregarEscalaColores(self,posicion:tuple[int,int])->None:
        self.generarEscalaColores()
        for i in range(len(self.stackFrames)):
            dataOriginal=np.array(self.stackFrames[i])
            for x in range(self.ancho):
                for y in range(self.altura):
                    color=self.arregloEscalaColores[x][y]
                    dataOriginal[posicion[1]-y][x+posicion[0]]=color
            self.stackFrames[i].paste(Image.fromarray(dataOriginal)) 
    @staticmethod      
    def generarFuncionColor(color:str)->Callable[[int],np.ndarray[int]]:
        if color=="azul":
            return lambda x: np.array([x,x,255])
        elif color=="rojo":
            return lambda x:np.array([255,x,x])
        elif color=="verde":
            return lambda x:np.array([x,255,x])
        elif color=="amarillo":
            return lambda x:np.array([255,255,x])
        elif color=="celeste":
            return lambda x:np.array([x,255,255])
        elif color=="purpura":
            r=lambda x:128+(127*x)//255 
            b=lambda x:128+(127*x)//255 
            g=lambda x:x
            return lambda x:np.array([r(x),g(x),b(x)])
        elif color=="naranja":
            r=255
            g=lambda x:165+(x*90)//255
            b=lambda x:(x*255)//255
            return lambda x:np.array([r,g(x),b(x)]) 

