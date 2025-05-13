
from ProcesamientoMatrices import ObtenerDatosArchivosOpcion5,ProcesarMatricesArchivoOpcion5
import numpy as np
from EntregarColoresMonocromaticos import EntregarColoresMonocromaticos


class EntregarColoresOpcion5(EntregarColoresMonocromaticos):
    def __init__(self,args:dict,coloresOpciones:dict):
        
        super().__init__(args,coloresOpciones)
        self.obtenerDatosStackReg:ObtenerDatosArchivosOpcion5=ObtenerDatosArchivosOpcion5(args["arregloMatricesArchivos"],self.cantidadFrames-1,args["rutaImagenes"])
        self.intervaloArbitrarioAnisotropia=None
            
    def entregarColores(self)->None:
        self.obtenerDatosStackReg.obtenerDatosArchivos()
        
        coloresImagenes=np.empty(self.cantidadArchivos,dtype=object)
        intervaloAnisotropias=self.obtenerDatosStackReg.intervalos["anisotropias"]
        
        for i in range(self.cantidadArchivos):
            obtenerDatosArchivo:ProcesarMatricesArchivoOpcion5=self.obtenerDatosStackReg.datosStackRegArchivos[i]
            coloresImagen=np.empty(self.cantidadFrames,dtype=object)
            coloresImagen[0]=(255,255,255)
            for j in range(1,self.cantidadFrames):
                if obtenerDatosArchivo.pintarBlanco[j-1]==True:
                    color=(255,255,255)
                    coloresImagen[j]=color
                else:
                    anisotropia=obtenerDatosArchivo.anisotropias[j-1]
                    if np.isnan(anisotropia)==False:
                        if (self.intervaloArbitrarioAnisotropia is not None) and anisotropia<=self.intervaloArbitrarioAnisotropia[0]:
                            coloresImagen[j]=self.obtenerColor(intervaloAnisotropias[0],intervaloAnisotropias)
                        elif (self.intervaloArbitrarioAnisotropia is not None) and anisotropia>=self.intervaloArbitrarioAnisotropia[1]:
                            coloresImagen[j]=self.obtenerColor(intervaloAnisotropias[1],intervaloAnisotropias)
                        else:
                            color=self.obtenerColor(anisotropia,intervaloAnisotropias)
                            coloresImagen[j]=color
                    else:coloresImagen[j]=None
            coloresImagenes[i]=coloresImagen
        self.coloresOpciones["opcion5"]=coloresImagenes

    def configuracionColoresPorDefecto(self)->None:
        self.cambiarColor("amarillo")
        

    def entregarNombre(self)->str:
        return "opcion5"

        
     