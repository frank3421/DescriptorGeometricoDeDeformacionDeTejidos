
from ProcesamientoMatrices import ObtenerDatosArchivosOpcion8,ProcesarMatricesArchivoOpcion8
from EntregarColoresMonocromaticos import EntregarColoresMonocromaticos
import numpy as np


class EntregarColoresOpcion8(EntregarColoresMonocromaticos):
    def __init__(self,args:dict,coloresOpciones:dict):
        
        super().__init__(args,coloresOpciones)
        self.obtenerDatosStackReg:ObtenerDatosArchivosOpcion8=ObtenerDatosArchivosOpcion8(args["arregloMatricesArchivos"],self.cantidadFrames-1,args["rutaImagenes"])
        self.intervaloAnisotropiaAcumuladaArbitraria=None
            
    def entregarColores(self)->None:
        self.obtenerDatosStackReg.obtenerDatosArchivos()
        
        coloresImagenes=np.empty(self.cantidadArchivos,dtype=object)
        intervaloAnistotropiasAcumuladas=self.obtenerDatosStackReg.intervalos["anisotropiasAcumuladas"]
        for i in range(self.cantidadArchivos):
            obtenerDatosArchivo:ProcesarMatricesArchivoOpcion8=self.obtenerDatosStackReg.datosStackRegArchivos[i]
            coloresImagen=np.empty(self.cantidadFrames,dtype=object)
            coloresImagen[0]=(255,255,255)
            
            for j in range(1,self.cantidadFrames):
                if obtenerDatosArchivo.pintarBlanco[j-1]==True:
                    color=self.colorErrordeCalculo
                    coloresImagen[j]=color
                else:
                    anisotropiaAcumulada=obtenerDatosArchivo.anisotropiasAcumuladas[j-1]
                    if np.isnan(anisotropiaAcumulada)==False:
                        if (self.intervaloAnisotropiaAcumuladaArbitraria is not None) and self.intervaloAnisotropiaAcumuladaArbitraria[0]>=anisotropiaAcumulada:
                            coloresImagen[j]=self.obtenerColor(intervaloAnistotropiasAcumuladas[0],intervaloAnistotropiasAcumuladas)
                        elif (self.intervaloAnisotropiaAcumuladaArbitraria is not None) and self.intervaloAnisotropiaAcumuladaArbitraria[1]<=anisotropiaAcumulada:
                            coloresImagen[j]=self.obtenerColor(intervaloAnistotropiasAcumuladas[1],intervaloAnistotropiasAcumuladas)
                        else:
                        
                            color=self.obtenerColor(anisotropiaAcumulada,intervaloAnistotropiasAcumuladas)
                            coloresImagen[j]=color
                    else:
                        coloresImagen[j]=None
            coloresImagenes[i]=coloresImagen
        self.coloresOpciones["opcion8"]=coloresImagenes

    def configuracionColoresPorDefecto(self):
        self.cambiarColor("celeste")

    def entregarNombre(self)->str:
        return "opcion8"     