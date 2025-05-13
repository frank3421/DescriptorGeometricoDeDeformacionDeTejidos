
import numpy as np
from ProcesamientoMatrices import ObtenerDatosArchivosOpcion4,ProcesarMatricesArchivoOpcion4
import math
from matplotlib.colors import hsv_to_rgb
from EntregarColores import EntregarColores 

"""
Esta clase provee colores que se calculan a partir de la clase ProcesarMatricesArchivosOpcion4.  La idea es que esta clase se le entregue
a ColoracionFramesArchivos.  
"""

class EntregarColoresOpcion4(EntregarColores):
    def __init__(self,args:dict,coloresOpciones:dict):
        
        super().__init__(args,coloresOpciones)
        self.obtenerDatosStackReg:ObtenerDatosArchivosOpcion4=ObtenerDatosArchivosOpcion4(args["arregloMatricesArchivos"],self.cantidadFrames-1,args["rutaImagenes"])
        self.intervaloArbitrarioMagnitud=None
    @staticmethod
    def generarGradiente(tamaño:int,radio:int)->np.ndarray:
        center = tamaño // 2
        y, x = np.ogrid[:tamaño, :tamaño]
        dx, dy = x-center,y-center
        distance = np.sqrt(dx**2+dy**2)
        angle = (np.arctan2(dy, dx) + math.pi) / (2 * math.pi) 

        mask = distance <= radio
        

        hue = np.zeros((tamaño, tamaño))
        hue[mask] = angle[mask]

        brightness=np.zeros((tamaño,tamaño))
        brightness[mask]=0.19607843137254902+(distance[mask]/radio-0)*(1-0.19607843137254902)/(1)
        
        saturation=np.ones((tamaño,tamaño))*mask

        hsv = np.stack((hue, saturation, brightness), axis=-1)
        rgb = hsv_to_rgb(hsv)

        return rgb
    
    def entregarColores(self)->None:
        tamaño=600
        radio=256 
        gradiente=EntregarColoresOpcion4.generarGradiente(tamaño,radio)
        self.obtenerDatosStackReg.obtenerDatosArchivos()
        coloresImagenes=np.empty(self.cantidadArchivos+1,dtype=object)
        intervaloMagnitudes=self.obtenerDatosStackReg.intervalos["magnitudes"]
        
        for i in range(self.cantidadArchivos):
            obtenerDatosArchivo:ProcesarMatricesArchivoOpcion4=self.obtenerDatosStackReg.datosStackRegArchivos[i]
            coloresImagen=np.empty(self.cantidadFrames,dtype=object)
            coloresImagen[0]=(255,255,255)
            
            
            for j in range(1,self.cantidadFrames):
                if obtenerDatosArchivo.pintarBlanco[j-1]==True:
                    color=(255,255,255)
                    coloresImagen[j]=color
                else:
                    magnitud=obtenerDatosArchivo.magnitudes[j-1]
                    if np.isnan(magnitud)==False:
                        if (self.intervaloArbitrarioMagnitud is not None) and self.intervaloArbitrarioMagnitud[0]>=magnitud:
                            magnitudNormalizada=50
                        elif (self.intervaloArbitrarioMagnitud is not None) and self.intervaloArbitrarioMagnitud[1]<=magnitud:
                            magnitudNormalizada=255
                        else:
                            magnitudNormalizada=50+(magnitud-intervaloMagnitudes[0])*(255-50)/(intervaloMagnitudes[1]-intervaloMagnitudes[0])
                        angulo=obtenerDatosArchivo.angulos[j-1]
                        try:
                            x=round(magnitudNormalizada*math.cos(math.radians(angulo)))+300
                            y=round(magnitudNormalizada*math.sin(math.radians(angulo)))+300
                            color=gradiente[-y][x]
                            color=(lambda x:(round(x[0]*255),round(x[1]*255),round(x[2]*255)))(color)
                            coloresImagen[j]=color
                        except:
                            coloresImagen[j]=(0,0,0)
                    else:coloresImagen[j]=None
            coloresImagenes[i]=coloresImagen
        
        self.coloresOpciones["opcion4"]=coloresImagenes
    def configuracionColoresPorDefecto(self):
        pass
    
    def entregarNombre(self)->str:
        return "opcion4"
            
            
                
                
                
                
                
                
            
        
        