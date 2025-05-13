
from PIL import Image
import numpy as np
from ColoracionFrame import ColoracionFrame

class ColoracionFramesArchivo():
    def __init__(self,coloresFrames:np.ndarray[tuple[int,int,int]],framesOutput:np.ndarray,stackOriginal:Image,
                 datosPad:tuple[tuple[int,int],tuple[int,int]]):
        self.coloresFrames=coloresFrames
        self.stackOriginal=stackOriginal
        self.framesOutput=framesOutput
        self.datosPad=datosPad

    def colorearFrames(self):
        for i in range(len(self.framesOutput)):
            self.stackOriginal.seek(i) 
            
            color=self.coloresFrames[i]
            if color is not None:
                imagenOutput=self.framesOutput[i]
                
                dataOriginal=np.array(self.stackOriginal)
                condicionPintado=np.all(dataOriginal!=[0,0,0],axis=-1)
                condicionPintado=np.pad(condicionPintado,self.datosPad,mode="constant",constant_values=0)
                colorearFrame=ColoracionFrame(color,imagenOutput,condicionPintado)
                colorearFrame.colorearFrame()

    