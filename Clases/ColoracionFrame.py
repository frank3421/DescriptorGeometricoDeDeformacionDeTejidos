
from PIL import Image
import numpy as np


class ColoracionFrame():
    def __init__(self, color:tuple[int,int,int,int],frame:Image,condicionPintado:np.ndarray[bool]):
        self.frame=frame
        self.color=color
        self.condicionPintado=condicionPintado
        
    def colorearFrame(self):
        if self.color is None:
            self.color=(255,255,255)
            
        elif self.color is None:
            self.color=(255,255,255)
            
        frameOriginal=self.frame.convert("RGB")
        
        dataOriginal=np.array(frameOriginal)
        dataFigura=self.condicionPintado
        dataOriginal[dataFigura]=self.color
        
        
        self.frame.paste(Image.fromarray(dataOriginal))
        
        
        
        
