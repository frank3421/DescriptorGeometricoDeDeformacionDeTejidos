
from ProcesamientoMatrices import ObtenerDatosArchivosOpcion6,ProcesarMatricesArchivoOpcion6
from EntregarColoresDivergentes import EntregarColoresDivergentes
import numpy as np


class EntregarColoresOpcion6(EntregarColoresDivergentes):
    def __init__(self,args:dict,coloresOpciones:dict):
        
        super().__init__(args,coloresOpciones)
        self.obtenerDatosStackReg:ObtenerDatosArchivosOpcion6=ObtenerDatosArchivosOpcion6(args["arregloMatricesArchivos"],self.cantidadFrames-1,args["rutaImagenes"])
        self.intervaloArbitrarioDeterminante=None

    def entregarColores(self)->None:
        self.obtenerDatosStackReg.obtenerDatosArchivos()
        
        coloresImagenes=np.empty(self.cantidadArchivos,dtype=object)
        intervaloDeterminantes=self.obtenerDatosStackReg.intervalos["determinantes"]
        
        for i in range(self.cantidadArchivos):
            obtenerDatosArchivo:ProcesarMatricesArchivoOpcion6=self.obtenerDatosStackReg.datosStackRegArchivos[i]
            coloresImagen=np.empty(self.cantidadFrames,dtype=object)
            coloresImagen[0]=(255,255,255)
            
            for j in range(1,self.cantidadFrames):
                if obtenerDatosArchivo.pintarBlanco[j-1]==True:
                    color=self.colorErrordeCalculo
                    coloresImagen[j]=color
                else:
                    determinante=obtenerDatosArchivo.determinantes[j-1]
                    if np.isnan(determinante)==False:
                        if (self.intervaloArbitrarioDeterminante is not None) and self.intervaloArbitrarioDeterminante[0]>=determinante:
                            coloresImagen[j]=self.obtenerColor(intervaloDeterminantes[0],intervaloDeterminantes,1)
                        elif (self.intervaloArbitrarioDeterminante is not None) and self.intervaloArbitrarioDeterminante[1]<=determinante:
                            coloresImagen[j]=self.obtenerColor(intervaloDeterminantes[1],intervaloDeterminantes,1)
                        else: 
                            color=self.obtenerColor(determinante,intervaloDeterminantes,1)
                            coloresImagen[j]=color
                    else: coloresImagen[j]=None
            coloresImagenes[i]=coloresImagen
        self.coloresOpciones["opcion6"]=coloresImagenes
        
    def configuracionColoresPorDefecto(self):
        self.cambiarColorMaximo("amarillo")
        self.cambiarColorMinimo("celeste")
    
    def entregarNombre(self)->str:
        return "opcion6" 