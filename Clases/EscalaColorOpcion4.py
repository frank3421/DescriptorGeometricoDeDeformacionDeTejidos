
import numpy as np
from PIL import Image 
from EntregarColoresOpcion4 import EntregarColoresOpcion4
from EscalaColor import EscalaColor


class EscalaColorOpcion4(EscalaColor):
    def __init__(self,stackFrames:np.ndarray,tamaño:int,radio:int):
        self.stackFrames=stackFrames
        self.arregloEscalaColores=None
        self.tamaño=tamaño
        self.radio=radio
        
    def generarEscalaColores(self)->None:
        self.arregloEscalaColores=EntregarColoresOpcion4.generarGradiente(self.tamaño,self.radio)
        
    def agregarEscalaColores(self,posicion:tuple[int,int])->None:
        
        self.generarEscalaColores()
        
        for i in range(len(self.stackFrames)):
            dataOriginal=np.array(self.stackFrames[i])
            
            for x in range(self.tamaño):
                for y in range(self.tamaño):
                    color=self.arregloEscalaColores[y][x]
                    color=(lambda x:[round(x[0]*255),round(x[1]*255),round(x[2]*255)])(color)
                    if color[0]==0 and color[1]==0 and color[2]==0:
                        color[0]=255
                        color[1]=255
                        color[2]=255
                    dataOriginal[posicion[1]+y][x+posicion[0]]=color
            self.stackFrames[i].paste(Image.fromarray(dataOriginal))
                    