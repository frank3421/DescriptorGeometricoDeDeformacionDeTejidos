
from ProcesamientoMatrices import ObtenerDatosArchivosOpcion3,ProcesarMatricesArchivoOpcion3
import numpy as np
from EntregarColoresDivergentes import EntregarColoresDivergentes


class EntregarColoresOpcion3(EntregarColoresDivergentes):
    def __init__(self,args:dict,coloresOpciones:dict):
        
        super().__init__(args,coloresOpciones)
        self.obtenerDatosStackReg:ObtenerDatosArchivosOpcion3=ObtenerDatosArchivosOpcion3(args["arregloMatricesArchivos"],self.cantidadFrames-1,args["rutaImagenes"])
        self.intervaloArbitrarioLambda1=None
            
    
    def entregarColores(self)->None:
        self.obtenerDatosStackReg.obtenerDatosArchivos()
        
        coloresImagenes=np.empty(self.cantidadArchivos,dtype=object)
        intervaloLambda1=self.obtenerDatosStackReg.intervalos["lambda1"]
        
        for i in range(self.cantidadArchivos):
            obtenerDatosArchivo:ProcesarMatricesArchivoOpcion3=self.obtenerDatosStackReg.datosStackRegArchivos[i]
            coloresImagen=np.empty(self.cantidadFrames,dtype=object)
            coloresImagen[0]=(255,255,255)
            
            for j in range(1,self.cantidadFrames):
                if obtenerDatosArchivo.pintarBlanco[j-1]==True:
                    color=self.colorErrordeCalculo
                    coloresImagen[j]=color
                else:
                    lambda1=obtenerDatosArchivo.obtenerLambda1(j-1)
                    if np.isnan(lambda1)==False:
                        if self.intervaloArbitrarioLambda1 is not None and lambda1<=self.intervaloArbitrarioLambda1[0]:
                            coloresImagen[j]=self.obtenerColor(intervaloLambda1[0],intervaloLambda1,1)
                            
                        elif self.intervaloArbitrarioLambda1 is not None and lambda1>=self.intervaloArbitrarioLambda1[1]:
                            coloresImagen[j]=self.obtenerColor(intervaloLambda1[1],intervaloLambda1,1)
                        else:
                            color=self.obtenerColor(lambda1,intervaloLambda1,1)
                            coloresImagen[j]=color
                    else:coloresImagen[j]=color
            coloresImagenes[i]=coloresImagen
        self.coloresOpciones["opcion3"]=coloresImagenes
        
    def configuracionColoresPorDefecto(self)->None:
        self.cambiarColorMaximo("rojo")
        self.cambiarColorMinimo("azul")
        
    def entregarNombre(self)->str:
        return "opcion3"

        
     