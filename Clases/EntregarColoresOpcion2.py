
from ProcesamientoMatrices import ObtenerDatosArchivosOpcion2,ProcesarMatricesArchivoOpcion2
import numpy as np
from EntregarColoresDivergentes import EntregarColoresDivergentes


class EntregarColoresOpcion2(EntregarColoresDivergentes):
    def __init__(self,args:dict,coloresOpciones:dict):
        
        super().__init__(args,coloresOpciones)
        self.obtenerDatosStackReg:ObtenerDatosArchivosOpcion2=ObtenerDatosArchivosOpcion2(args["arregloMatricesArchivos"],self.cantidadFrames-1,args["rutaImagenes"])
        self.intervaloArbitrarioLambda2=None
            
    
    def entregarColores(self)->None:
        self.obtenerDatosStackReg.obtenerDatosArchivos()
        
        coloresImagenes=np.empty(self.cantidadArchivos,dtype=object)
        intervalolambda2=self.obtenerDatosStackReg.intervalos["lambda2"]
        
        for i in range(self.cantidadArchivos):
            obtenerDatosArchivo:ProcesarMatricesArchivoOpcion2=self.obtenerDatosStackReg.datosStackRegArchivos[i]
            coloresImagen=np.empty(self.cantidadFrames,dtype=object)
            coloresImagen[0]=(255,255,255)
            
            for j in range(1,self.cantidadFrames):
                if obtenerDatosArchivo.pintarBlanco[j-1]==True:
                    color=self.colorErrordeCalculo
                    coloresImagen[j]=color
                else:
                    lambda2=obtenerDatosArchivo.obtenerLambda2(j-1)
                    if np.isnan(lambda2)==False:
                        if (self.intervaloArbitrarioLambda2 is not None) and lambda2<=self.intervaloArbitrarioLambda2[0]:
                            coloresImagen[j]=self.obtenerColor(intervalolambda2[0],intervalolambda2,1)
                        elif (self.intervaloArbitrarioLambda2 is not None) and lambda2>=self.intervaloArbitrarioLambda2[1]:
                            coloresImagen[j]=self.obtenerColor(intervalolambda2[1],intervalolambda2,1)
                        else:
                            color=self.obtenerColor(lambda2,intervalolambda2,1)
                            coloresImagen[j]=color
                    else:
                        coloresImagen[j]=None
            coloresImagenes[i]=coloresImagen
        self.coloresOpciones["opcion2"]=coloresImagenes
        
    def configuracionColoresPorDefecto(self)->None:
        self.cambiarColorMaximo("rojo")
        self.cambiarColorMinimo("azul")
    
    def entregarNombre(self)->str:
        return "opcion2"