
from ProcesamientoMatrices import ObtenerDatosArchivosOpcion7,ProcesarMatricesArchivoOpcion7
from EntregarColoresDivergentes import EntregarColoresDivergentes
import numpy as np


class EntregarColoresOpcion7(EntregarColoresDivergentes):
    def __init__(self,args:dict,coloresOpciones:dict):
        
        super().__init__(args,coloresOpciones)
        self.obtenerDatosStackReg:ObtenerDatosArchivosOpcion7=ObtenerDatosArchivosOpcion7(args["arregloMatricesArchivos"],self.cantidadFrames-1,args["rutaImagenes"])
        self.intervaloDeterminanteAcumuladoArbitrario=None

    def entregarColores(self)->None:
        self.obtenerDatosStackReg.obtenerDatosArchivos()
        
        coloresImagenes=np.empty(self.cantidadArchivos,dtype=object)
        intervaloDeterminantesAcumulados=self.obtenerDatosStackReg.intervalos["determinantesAcumulados"]
        
        for i in range(self.cantidadArchivos):
            obtenerDatosArchivo:ProcesarMatricesArchivoOpcion7=self.obtenerDatosStackReg.datosStackRegArchivos[i]
            coloresImagen=np.empty(self.cantidadFrames,dtype=object)
            coloresImagen[0]=(255,255,255)
            
            for j in range(1,self.cantidadFrames):
                if obtenerDatosArchivo.pintarBlanco[j-1]==True:
                    color=self.colorErrordeCalculo
                    coloresImagen[j]=color
                else:
                    
                    determinanteAcumulado=obtenerDatosArchivo.determinantesAcumulados[j-1]
                    if np.isnan(determinanteAcumulado)==False:
                        if (self.intervaloDeterminanteAcumuladoArbitrario is not None) and self.intervaloDeterminanteAcumuladoArbitrario[0]>=determinanteAcumulado:
                            coloresImagen[j]=self.obtenerColor(intervaloDeterminantesAcumulados[0],intervaloDeterminantesAcumulados,1)
                        elif (self.intervaloDeterminanteAcumuladoArbitrario is not None) and self.intervaloDeterminanteAcumuladoArbitrario[1]<=determinanteAcumulado:
                            coloresImagen[j]=self.obtenerColor(intervaloDeterminantesAcumulados[1],intervaloDeterminantesAcumulados,1)
                        else:
                            color=self.obtenerColor(determinanteAcumulado,intervaloDeterminantesAcumulados,1)
                            coloresImagen[j]=color
                    else:
                        coloresImagen[j]=None
            coloresImagenes[i]=coloresImagen
        self.coloresOpciones["opcion7"]=coloresImagenes

    def configuracionColoresPorDefecto(self):
        self.cambiarColorMaximo("verde")
        self.cambiarColorMinimo("purpura")

    def entregarNombre(self)->str:
        return "opcion7"   