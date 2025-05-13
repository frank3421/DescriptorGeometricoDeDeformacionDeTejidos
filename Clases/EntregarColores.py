
from abc import ABC,abstractmethod
from ProcesamientoMatrices import ObtenerDatosArchivosStackRegAbs

class EntregarColores(ABC):
    def __init__(self,args:dict,coloresOpciones:dict):
        self.cantidadFrames=args["cantidadFrames"]
        self.cantidadArchivos=args["cantidadTracks"]
        self.coloresOpciones=coloresOpciones
        self.obtenerDatosStackReg=None
    
    @abstractmethod
    def entregarColores(self)->None:
        pass
    @abstractmethod
    def entregarNombre(self)->str:
        pass
    def entregarDatosArchivos(self)->ObtenerDatosArchivosStackRegAbs:
        return self.obtenerDatosStackReg        
    @abstractmethod
    def configuracionColoresPorDefecto(self)->None:
        pass
        