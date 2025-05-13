

import numpy as np
from PIL import Image
from Clases import Matriz
import math
from abc import ABC,abstractmethod
from ErrorMatrizSinTransformacion import ErrorMatrizSinTransformacion
from ErrorCelulaApareciendo import ErrorCelulaApareciendo


#Clase usada a modo de interfaz y clase abstracta. Maneja algunos metodos comunes y es heredada por aquellas clases que se encargan de guardar en un arreglo de arreglos
#los datos de cada track de celulas. 
class ObtenerDatosArchivosStackRegAbs(ABC):
    i=0
    def __init__(self,matrices:np.ndarray[np.ndarray[Matriz]],listaRutaImagenes:list[str],cantidadFramesArchivo:int):
        self.matrices=matrices
        self.listaRutaImagenes=listaRutaImagenes
        self.cantidadFramesArchivo=cantidadFramesArchivo
        self.intervalos:dict=None
    #Función que recopila para cada archivo de celula segmentada los datos lambda1 y luego calcula el maximo y minimo global
    def obtenerDatosArchivos(self)->None:
        cantidadFiguras=len(self.listaRutaImagenes)
        
        for i in range(cantidadFiguras):
            obtenerDatosArchivo=self.datosStackRegArchivos[i]
            obtenerDatosArchivo.obtenerDatos()
        
        self.obtenerPromediosYMinimoMaximo()
        ObtenerDatosArchivosStackRegAbs.i+=1
        
    #Actualiza el minimo y maximo segun el intervalo actual que tiene el minimo y el maximo junto con el dato que es aspirante a minimo o maximo
    def actualizarMinimoMaximo(self,intervalo:float,dato:str)->None:
        if self.intervalos[dato][0]>intervalo[0]:
            self.intervalos[dato][0]=intervalo[0]
        if self.intervalos[dato][1]<intervalo[1]:
            self.intervalos[dato][1]=intervalo[1]
            
    #Funcion que permite obtener los promedios de cada frame asociados a los arreglos de cada track que tienen el o los dato de la opción.  También calcula el minimo
    #y el maximo global considerando todos los frames y todas las segmentaciones de célula
    @abstractmethod
    def obtenerPromediosYMinimoMaximo(self):
        pass
    @abstractmethod
    def obtenerPromedios(self)->list[tuple[str,float]]:
        pass
    @abstractmethod
    def obtenerIntervalos(self)->list[list[float,float]]:
        pass
    @abstractmethod
    def entregarNombre(self)->str:
        pass

#Clase que recopila todos los datos lambda2 de las matrices de transformación de todas las células en cada instante dado.
class ObtenerDatosArchivosOpcion2(ObtenerDatosArchivosStackRegAbs):
    def __init__(self,matrices:np.ndarray[np.ndarray[Matriz]],cantidadFramesArchivo:int,listaRutaImagenes:list[str]):
        super().__init__(matrices,listaRutaImagenes,cantidadFramesArchivo)
        self.datosStackRegArchivos=np.empty(len(self.listaRutaImagenes),dtype=object)
        for i in range(len(self.listaRutaImagenes)):
            imagen=Image.open(listaRutaImagenes[i])
            self.datosStackRegArchivos[i]=ProcesarMatricesArchivoOpcion2(imagen,matrices[i])
        self.promLambda2=np.empty(cantidadFramesArchivo,dtype=float)
        self.intervalos={"lambda2":[10000,-10000]}
    def obtenerPromediosYMinimoMaximo(self):
        cantidadArchivos=len(self.datosStackRegArchivos)
        for i in range(self.cantidadFramesArchivo):
            sumaLambda2=0
            cantidadCelulas=0
            for j in range(cantidadArchivos):
                datosStackRegArchivo:ProcesarMatricesArchivoOpcion2=self.datosStackRegArchivos[j]
                lambda2=datosStackRegArchivo.obtenerLambda2(i)
                if np.isnan(lambda2)==False:
                    cantidadCelulas+=1
                    sumaLambda2+=lambda2
            try:
                self.promLambda2[i]=sumaLambda2/cantidadCelulas
            except ZeroDivisionError as e:
                self.promLambda2[i]=0
        for j in range(cantidadArchivos):
            datosStackRegArchivo:ProcesarMatricesArchivoOpcion2=self.datosStackRegArchivos[j]
            intervaloLocal=datosStackRegArchivo.intervalos["lambda2"]
            self.actualizarMinimoMaximo(intervaloLocal,"lambda2")
            
    def obtenerPromedios(self)->list[str,list[tuple[str,float]]]:
        promedios=[("lambda2",self.promLambda2)]
        return promedios
    def obtenerIntervalos(self)->list[str,list[float,float]]:
        intervalo=self.intervalos["lambda2"]
        resultado=["lambda2",intervalo]
        return resultado
    def entregarNombre(self):
        return "datosOpcion2"
#Esta clase es la opcion que permite obtener lambda2 de las segmentaciones de celulas junto con sus promedios y maximo y minimo global
class ObtenerDatosArchivosOpcion3(ObtenerDatosArchivosStackRegAbs):
    def __init__(self,matrices:np.ndarray[np.ndarray[Matriz]],cantidadFramesArchivo:int,listaRutaImagenes:list[str]):
        super().__init__(matrices,listaRutaImagenes,cantidadFramesArchivo)
        self.datosStackRegArchivos=np.empty(len(self.listaRutaImagenes),dtype=object)
        for i in range(len(self.listaRutaImagenes)):
            imagen=Image.open(listaRutaImagenes[i])
            self.datosStackRegArchivos[i]=ProcesarMatricesArchivoOpcion3(imagen,matrices[i])
        self.promLambda1=np.empty(cantidadFramesArchivo,dtype=float)
        self.intervalos={"lambda1":[10000,-10000]}
        
    def obtenerPromediosYMinimoMaximo(self):
        cantidadArchivos=len(self.datosStackRegArchivos)
        for i in range(self.cantidadFramesArchivo):
            sumaLambda1=0
            cantidadCelulas=0
            for j in range(cantidadArchivos):
                datosStackRegArchivo:ProcesarMatricesArchivoOpcion3=self.datosStackRegArchivos[j]
                lambda1=datosStackRegArchivo.obtenerLambda1(i)
                if np.isnan(lambda1)==False:
                    cantidadCelulas+=1
                    sumaLambda1+=lambda1
            try:
                self.promLambda1[i]=sumaLambda1/cantidadCelulas
            except ZeroDivisionError as e:
                self.promLambda1[i]=0
                
        for j in range(cantidadArchivos):
            datosStackRegArchivo:ProcesarMatricesArchivoOpcion3=self.datosStackRegArchivos[j]
            intervaloLocal=datosStackRegArchivo.intervalos["lambda1"]
            self.actualizarMinimoMaximo(intervaloLocal,"lambda1")
            
    def obtenerPromedios(self)->list[tuple[str,float]]:
        promedios=[("lambda1",self.promLambda1)]
        return promedios
    def obtenerIntervalos(self)->list[str,list[float,float]]:
        intervalo=self.intervalos["lambda1"]
        resultado=["lambda1",intervalo]
        return resultado
    def entregarNombre(self):
        return "datosOpcion3"

#Esta clase es la opcion que permite obtener la magnitud junto con el sentido de las segmentaciones de celulas junto con sus promedios y maximo y minimo global
class ObtenerDatosArchivosOpcion4(ObtenerDatosArchivosStackRegAbs):
    
    def __init__(self,matrices:np.ndarray[np.ndarray[Matriz]],cantidadFramesArchivo:int,listaRutaImagenes:list[str]):
        super().__init__(matrices,listaRutaImagenes,cantidadFramesArchivo)
        
        self.datosStackRegArchivos=np.empty(len(self.listaRutaImagenes),dtype=object)
        for i in range(len(self.listaRutaImagenes)):
            imagen=Image.open(self.listaRutaImagenes[i])
            self.datosStackRegArchivos[i]=ProcesarMatricesArchivoOpcion4(imagen,matrices[i])
            
        self.promTraslacionesAjustadas=np.empty(cantidadFramesArchivo,dtype=tuple)
        self.promMagnitudes=np.empty(cantidadFramesArchivo,dtype=float)
        self.promAngulos=np.empty(cantidadFramesArchivo,dtype=float)
        self.intervalos={"magnitudes":[10000,-10000]}
    
            
    def obtenerPromediosYMinimoMaximo(self):
        cantidadArchivos=len(self.datosStackRegArchivos)
        for i in range(self.cantidadFramesArchivo):
        
            sumaTraslacion=(0,0)
            sumaAngulo=0
            sumaMagnitud=0
            cantidadCelulas=0
            for j in range(cantidadArchivos):
                
                datosStackRegArchivo:ProcesarMatricesArchivoOpcion4=self.datosStackRegArchivos[j]
                magnitud=datosStackRegArchivo.obtenerMagnitud(i)
                traslacion=datosStackRegArchivo.obtenerTraslacion(i)
                angulo=datosStackRegArchivo.obtenerAngulo(i)
                if np.isnan(magnitud)==False:
                    cantidadCelulas+=1
                    sumaTraslacion=(lambda x:(sumaTraslacion[0]+x[0],sumaTraslacion[1]+x[1]))(traslacion)
                    sumaAngulo+=angulo
                    sumaMagnitud+=magnitud
            try:
                self.promTraslacionesAjustadas[i]=(lambda x:(sumaTraslacion[0]/cantidadCelulas,sumaTraslacion[1]/cantidadCelulas))(sumaTraslacion)
                self.promAngulos[i]=sumaAngulo/cantidadCelulas
                self.promMagnitudes[i]=sumaMagnitud/cantidadCelulas
            except ZeroDivisionError as e:
                self.promTraslacionesAjustadas[i]=0
                self.promAngulos[i]=0
                self.promMagnitudes[i]=0
                
        for j in range(cantidadArchivos):
            datosStackRegArchivo:ProcesarMatricesArchivoOpcion4=self.datosStackRegArchivos[j]
            intervaloLocal=datosStackRegArchivo.intervalos["magnitudes"]
            self.actualizarMinimoMaximo(intervaloLocal,"magnitudes")
    
    def obtenerPromedios(self)->list[tuple[str,float]]:
        promedios=[("tralaciones",self.promTraslacionesAjustadas),("magnitudes",self.promMagnitudes),("angulos",self.promAngulos)]
        return promedios
    def obtenerIntervalos(self)->list[list[float,float]]:
        intervalo=self.intervalos["magnitudes"]
        resultado=["magnitud desplazamiento",intervalo]
        return resultado
    def entregarNombre(self):
        return "datosOpcion4"



#Esta clase es la opcion que permite obtener la anisotropia de las segmentaciones de celulas junto con sus promedios y maximo y minimo global
class ObtenerDatosArchivosOpcion5(ObtenerDatosArchivosStackRegAbs):
    def __init__(self,matrices:np.ndarray[np.ndarray[Matriz]],cantidadFramesArchivo:int,listaRutaImagenes:list[str]):
        super().__init__(matrices,listaRutaImagenes,cantidadFramesArchivo)
        
        self.datosStackRegArchivos=np.empty(len(self.listaRutaImagenes),dtype=object)
        for i in range(len(self.listaRutaImagenes)):
            imagen=Image.open(self.listaRutaImagenes[i])
            self.datosStackRegArchivos[i]=ProcesarMatricesArchivoOpcion5(imagen,matrices[i])
        
        self.promAnisotropias=np.empty(cantidadFramesArchivo,dtype=float)
        
        self.intervalos={"anisotropias":[10000,-10000]}
        
    
    def obtenerPromediosYMinimoMaximo(self):
        cantidadArchivos=len(self.datosStackRegArchivos)
        for i in range(self.cantidadFramesArchivo):
            sumaAnisotropia=0
            cantidadCelulas=0
            for j in range(cantidadArchivos):
                datosStackRegArchivo:ProcesarMatricesArchivoOpcion5=self.datosStackRegArchivos[j]
                anisotropia=datosStackRegArchivo.obtenerAnisotropia(i)
                if np.isnan(anisotropia)==False:
                    cantidadCelulas+=1
                    sumaAnisotropia+=anisotropia
            try:
                self.promAnisotropias[i]=sumaAnisotropia/cantidadCelulas
            except ZeroDivisionError:
                self.promAnisotropias[i]=0
                
        for j in range(cantidadArchivos):
            datosStackRegArchivo:ProcesarMatricesArchivoOpcion5=self.datosStackRegArchivos[j]
            intervaloLocal=datosStackRegArchivo.intervalos["anisotropias"]
            self.actualizarMinimoMaximo(intervaloLocal,"anisotropias")
            
    def obtenerPromedios(self)->list[tuple[str,float]]:
        promedios=[("anisotropias",self.promAnisotropias)]
        return promedios
    def obtenerIntervalos(self)->list[list[float,float]]:
        intervalo=self.intervalos["anisotropias"]
        resultado=["anisotropia",intervalo]
        return resultado
    def entregarNombre(self):
        return "datosOpcion5"


#Esta clase es la opcion que permite obtener los determinantes de las segmentaciones de celulas junto con sus promedios y maximo y minimo global
class ObtenerDatosArchivosOpcion6(ObtenerDatosArchivosStackRegAbs):
    def __init__(self,matrices:np.ndarray[np.ndarray[Matriz]],cantidadFramesArchivo:int,listaRutaImagenes:list[str]):
        super().__init__(matrices,listaRutaImagenes,cantidadFramesArchivo)
        
        self.datosStackRegArchivos=np.empty(len(self.listaRutaImagenes),dtype=object)
        for i in range(len(self.listaRutaImagenes)):
            imagen=Image.open(self.listaRutaImagenes[i])
            self.datosStackRegArchivos[i]=ProcesarMatricesArchivoOpcion6(imagen,matrices[i])
        
        self.promDeterminantes=np.empty(cantidadFramesArchivo,dtype=float)
        
        self.intervalos={"determinantes":[10000,-10000]}
        
    def obtenerPromediosYMinimoMaximo(self):
        cantidadArchivos=len(self.datosStackRegArchivos)
        for i in range(self.cantidadFramesArchivo):
            sumaDeterminantes=0
            cantidadCelulas=0
            for j in range(cantidadArchivos):
                datosStackRegArchivo:ProcesarMatricesArchivoOpcion6=self.datosStackRegArchivos[j]
                determinante=datosStackRegArchivo.obtenerDeterminante(i)
                if np.isnan(determinante)==False:
                    cantidadCelulas+=1
                    sumaDeterminantes+=determinante
            try:
                self.promDeterminantes[i]=sumaDeterminantes/cantidadCelulas
            except ZeroDivisionError:
                self.promDeterminantes[i]=0
        for j in range(cantidadArchivos):
            datosStackRegArchivo:ProcesarMatricesArchivoOpcion6=self.datosStackRegArchivos[j]
            intervaloLocal=datosStackRegArchivo.intervalos["determinantes"]
            self.actualizarMinimoMaximo(intervaloLocal,"determinantes")
            
    def obtenerPromedios(self)->list[tuple[str,float]]:
        promedios=[("determinantes",self.promDeterminantes)]
        return promedios
    def obtenerIntervalos(self)->list[list[float,float]]:
        intervalo=self.intervalos["determinantes"]
        resultado=["determinantes",intervalo]
        return resultado
    def entregarNombre(self):
        return "datosOpcion6"
    
    
#Esta clase es la opcion que permite obtener lambda2 de las segmentaciones de celulas junto con sus promedios y maximo y minimo global    
class ObtenerDatosArchivosOpcion7(ObtenerDatosArchivosStackRegAbs):
    def __init__(self,matrices:np.ndarray[np.ndarray[Matriz]],cantidadFramesArchivo:int,listaRutaImagenes:list[str]):
        super().__init__(matrices,listaRutaImagenes,cantidadFramesArchivo)
        
        self.datosStackRegArchivos=np.empty(len(self.listaRutaImagenes),dtype=object)
        for i in range(len(self.listaRutaImagenes)):
            imagen=Image.open(self.listaRutaImagenes[i])
            self.datosStackRegArchivos[i]=ProcesarMatricesArchivoOpcion7(imagen,matrices[i])
        
        self.promDeterminantesAcumulados=np.empty(cantidadFramesArchivo,dtype=float)
        
        self.intervalos={"determinantesAcumulados":[10000,-10000]}
        
    def obtenerPromediosYMinimoMaximo(self):
        cantidadArchivos=len(self.datosStackRegArchivos)
        for i in range(self.cantidadFramesArchivo):
            sumaDeterminantesAcumulados=0
            cantidadCelulas=0
            for j in range(cantidadArchivos):
                datosStackRegArchivo:ProcesarMatricesArchivoOpcion7=self.datosStackRegArchivos[j]
                determinanteAcumulado=datosStackRegArchivo.obtenerDeterminanteAcumulado(i)
                if np.isnan(determinanteAcumulado)==False:
                    sumaDeterminantesAcumulados+=determinanteAcumulado
                    cantidadCelulas+=1
            try:
                self.promDeterminantesAcumulados[i]=sumaDeterminantesAcumulados/cantidadCelulas
            except:
                self.promDeterminantesAcumulados[i]=0
        for j in range(cantidadArchivos):
            datosStackRegArchivo:ProcesarMatricesArchivoOpcion7=self.datosStackRegArchivos[j]
            intervaloLocal=datosStackRegArchivo.intervalos["determinantesAcumulados"]
            self.actualizarMinimoMaximo(intervaloLocal,"determinantesAcumulados")
            
    def obtenerPromedios(self)->list[tuple[str,float]]:
        promedios=[("Det. acumulados",self.promDeterminantesAcumulados)]
        return promedios
    def obtenerIntervalos(self)->list[list[float,float]]:
        intervalo=self.intervalos["determinantesAcumulados"]
        resultado=["Det. acumulados",intervalo]
        return resultado
    def entregarNombre(self):
        return "datosOpcion7"
        

class ObtenerDatosArchivosOpcion8(ObtenerDatosArchivosStackRegAbs):
    def __init__(self,matrices:np.ndarray[np.ndarray[Matriz]],cantidadFramesArchivo:int,listaRutaImagenes:list[str]):
        super().__init__(matrices,listaRutaImagenes,cantidadFramesArchivo)
        
        self.datosStackRegArchivos=np.empty(len(self.listaRutaImagenes),dtype=object)
        for i in range(len(self.listaRutaImagenes)):
            imagen=Image.open(self.listaRutaImagenes[i])
            self.datosStackRegArchivos[i]=ProcesarMatricesArchivoOpcion8(imagen,matrices[i])
        
        self.promAnisotropiasAcumuladas=np.empty(cantidadFramesArchivo,dtype=float)
        
        self.intervalos={"anisotropiasAcumuladas":[10000,-10000]}
        
    def obtenerPromediosYMinimoMaximo(self):
        cantidadArchivos=len(self.datosStackRegArchivos)
        for i in range(self.cantidadFramesArchivo):
            sumaAnisotropiasAcumuladas=0
            cantidadCelulas=0
            for j in range(cantidadArchivos):
                datosStackRegArchivo:ProcesarMatricesArchivoOpcion8=self.datosStackRegArchivos[j]
                determinanteAcumulado=datosStackRegArchivo.obtenerAnisotropiaAcumulada(i)
                if np.isnan(determinanteAcumulado)==False:
                    cantidadCelulas+=1
                    sumaAnisotropiasAcumuladas+=determinanteAcumulado
            try:
                self.promAnisotropiasAcumuladas[i]=sumaAnisotropiasAcumuladas/cantidadCelulas
            except ZeroDivisionError:
                self.promAnisotropiasAcumuladas[i]=0
                
        for j in range(cantidadArchivos):
            datosStackRegArchivo:ProcesarMatricesArchivoOpcion8=self.datosStackRegArchivos[j]
            intervaloLocal=datosStackRegArchivo.intervalos["anisotropiasAcumuladas"]
            self.actualizarMinimoMaximo(intervaloLocal,"anisotropiasAcumuladas")
            
    def obtenerPromedios(self)->list[tuple[str,float]]:
        promedios=[("Anis. acumuladas",self.promAnisotropiasAcumuladas)]
        return promedios
    def obtenerIntervalos(self)->list[list[float,float]]:
        intervalo=self.intervalos["anisotropiasAcumuladas"]
        resultado=["Anis. acumuladas",intervalo]
        return resultado
    def entregarNombre(self):
        return "datosOpcion8"        

class ProcesarMatricesArchivoAbs():
    def __init__(self,imagen:Image,matrices:np.ndarray[Matriz]):
        # matricesNoFormateadas=leerArchivoSinSaltosDeLinea(rutaArchivoMatrices)
        # self.matrices:np.ndarray[Matriz]=np.array([Matriz.establecerNuevaMatriz(matriz) for matriz in formatearMatrices(matricesNoFormateadas)])
        self.matrices=matrices
        
        self.imagen=imagen
        self.cantidadMatrices=len(self.matrices)
        self.pintarBlanco=np.full(self.cantidadMatrices,False,dtype=bool)
    
    def determinarSiHayFigura(self,indice:int)->bool:
        self.imagen.seek(indice)
        self.imagen.convert("RGB")
        dataOriginal=np.array(self.imagen)
        resultado=np.any(np.all(dataOriginal!=np.array([0,0,0]),axis=-1))
        return resultado
    
    def obtenerIndicePrimeraAparicion(self,listaArreglos:list[np.ndarray[float]])->int:
        indice=0
        if self.determinarSiHayFigura(indice)==True:
            return indice
        if self.determinarSiHayFigura(indice+1)==True:
            for i in range(len(listaArreglos)):
                arreglo=listaArreglos[i]
                arreglo[indice]=None
            self.pintarBlanco[indice]=True
            return indice
        indice+=1
        inicio=indice
        for indice in range(inicio,len(self.matrices)):
            matriz:Matriz=self.matrices[indice]
            for i in range(len(listaArreglos)):
                arreglo=listaArreglos[i]
                arreglo[indice]=None
            if matriz.verificarMatrizConTransformacion()==False:
                self.pintarBlanco[indice]=True
                return indice+1
                
                
        
    @abstractmethod
    def obtenerDatos(self):
        pass
    def determinarPintarBlanco(self,nombreValor:str,valor:float)->bool:
        if self.intervaloCorrecto[nombreValor][1]<valor or self.intervaloCorrecto[nombreValor][0]>valor:
            return True
        else:
            return False
            

class ProcesarMatricesArchivoOpcion2(ProcesarMatricesArchivoAbs):
    def __init__(self,imagen,matrices:np.ndarray[Matriz]):
        super().__init__(imagen,matrices)
        
        self.lambda2=np.empty(self.cantidadMatrices,dtype=float)
        
        self.intervalos={"lambda2":[10000,-10000]}
        self.intervaloCorrecto={"lambda2":[0,2]}
    
    def obtenerLambda2(self,indice:int)->float:
        return self.lambda2[indice]
    
    def obtenerDatos(self)->None:
        inicio=self.obtenerIndicePrimeraAparicion([self.lambda2])
        for indice in range(inicio,self.cantidadMatrices):
            try:
                matriz:Matriz=self.matrices[indice]
                dicParametrosAfines=matriz.calcularParametrosMatrizAfin()
                
                lambda2=dicParametrosAfines["lambda2"]
                if self.determinarPintarBlanco("lambda2",lambda2):
                    self.pintarBlanco[indice]=True
                else:
                    self.lambda2[indice]=lambda2
                    if self.intervalos["lambda2"][0]>lambda2:
                        self.intervalos["lambda2"][0]=lambda2
                    if self.intervalos["lambda2"][1]<lambda2:
                        self.intervalos["lambda2"][1]=lambda2
            except ErrorMatrizSinTransformacion:
                self.lambda2[indice]=None

class ProcesarMatricesArchivoOpcion3(ProcesarMatricesArchivoAbs):
    def __init__(self,imagen,matrices:np.ndarray[Matriz]):
        super().__init__(imagen,matrices)
        
        self.lambda1=np.empty(self.cantidadMatrices,dtype=float)
        
        self.intervalos={"lambda1":[10000,-10000]}
        self.intervaloCorrecto={"lambda1":[0,2]}
    
    def obtenerLambda1(self,indice:int)->float:
        return self.lambda1[indice]
            
    def obtenerDatos(self)->None:
        inicio=self.obtenerIndicePrimeraAparicion([self.lambda1])
        for indice in range(inicio,self.cantidadMatrices):
            try:
                matriz:Matriz=self.matrices[indice]
                dicParametrosAfines=matriz.calcularParametrosMatrizAfin()
                
                lambda1=dicParametrosAfines["lambda1"]
                if self.determinarPintarBlanco("lambda1",lambda1):
                    self.pintarBlanco[indice]=True
                else:
                    self.lambda1[indice]=lambda1
                    if self.intervalos["lambda1"][0]>lambda1:
                        self.intervalos["lambda1"][0]=lambda1
                    if self.intervalos["lambda1"][1]<lambda1:
                        self.intervalos["lambda1"][1]=lambda1
            except ErrorMatrizSinTransformacion:
                self.lambda1[indice]=None


                    
             
class ProcesarMatricesArchivoOpcion4(ProcesarMatricesArchivoAbs):
    def __init__(self,imagen,matrices:np.ndarray[Matriz]):
        
        super().__init__(imagen,matrices)
        
        self.traslacionesAjustadas=np.empty(self.cantidadMatrices,dtype=tuple)
        self.magnitudes=np.empty(self.cantidadMatrices,dtype=float)
        self.angulos=np.empty(self.cantidadMatrices,dtype=float)
        
        self.intervalos={"magnitudes":[10000,-10000]}
        self.intervaloCorrecto={"magnitud":[0,20]}
        
    def obtenerCentro(self,indice:int)->tuple[int,int]:
        self.imagen.seek(indice)
        imagen=self.imagen
        imagen.convert("RGB")
        dataFrame=np.array(imagen)
        r,g,b=dataFrame.T
        condicion=(r!=0)|(g!=0)|(b!=0)
        numeroPixelesPintados=np.count_nonzero(condicion)
        indices=np.where(condicion==True)
        sumaX=np.sum(indices[0])
        sumaY=np.sum(indices[1])
        if numeroPixelesPintados==0:
            raise ErrorCelulaApareciendo("La célula esta apareciendo")
        else:
            centro=(sumaX/numeroPixelesPintados,sumaY/numeroPixelesPintados)
        return centro
    
    def obtenerTraslacion(self,indice):
        return self.traslacionesAjustadas[indice]
    
    def obtenerAngulo(self,indice):
        return self.angulos[indice]
    
    def obtenerMagnitud(self,indice):
        return self.magnitudes[indice]
    
    def obtenerDatos(self)->None:
        for indice in range(self.cantidadMatrices):
            try:
                
                matriz:Matriz=self.matrices[indice]
                if matriz.verificarMatrizConTransformacion()==True:
                    raise ErrorMatrizSinTransformacion("La matriz no produce transformación")
                matriz.ajustarTraslacionMatriz(self.obtenerCentro(indice))
                
                tx=matriz.matriz[0][2]
                ty=matriz.matriz[1][2]
                
                self.traslacionesAjustadas[indice]=(round(tx,3),round(ty,3))
                
                magnitud=round((tx**2+ty**2)**(1/2),3)
                if self.determinarPintarBlanco("magnitud",magnitud):
                    self.pintarBlanco[indice]=True
                else:
                    self.magnitudes[indice]=magnitud
                    inter=self.intervalos["magnitudes"]
                    if magnitud<inter[0]:
                        inter[0]=magnitud
                        
                    if magnitud>inter[1]:
                        inter[1]=magnitud      
                    angulo=round(math.atan2(-ty,tx),3)
                    angulo=math.degrees(angulo)
                    
                    self.angulos[indice]=angulo if angulo>=0 else angulo+360

            except (ErrorMatrizSinTransformacion) as e:
                self.traslacionesAjustadas[indice]=(None,None)
                self.magnitudes[indice]=None
                self.angulos[indice]=None
            except ErrorCelulaApareciendo as e:
                self.traslacionesAjustadas[indice]=(None,None)
                self.magnitudes[indice]=None
                self.angulos[indice]=None
                self.pintarBlanco[indice]=True
                
                
                
            
    
class ProcesarMatricesArchivoOpcion5(ProcesarMatricesArchivoAbs):
    def __init__(self,rutaImagen:str,matrices:np.ndarray[Matriz]):
        
        super().__init__(rutaImagen,matrices)
        self.anisotropias=np.empty(self.cantidadMatrices,dtype=float)
        
        self.intervalos={"anisotropias":[10000,-10000]}
        
    def obtenerAnisotropia(self,indice:int)->float:
        return self.anisotropias[indice]
    
    def obtenerDatos(self)->None:
        inicio=self.obtenerIndicePrimeraAparicion([self.anisotropias])
        for indice in range(inicio,self.cantidadMatrices):
            try:
                matriz:Matriz=self.matrices[indice]
                dicParametrosAfines=matriz.calcularParametrosMatrizAfin()
                
                lambda1=dicParametrosAfines["lambda1"]
                lambda2=dicParametrosAfines["lambda2"]
                

                anisotropia=round((lambda1-lambda2)/(lambda1+lambda2),3)
                self.anisotropias[indice]=anisotropia
                interAnis=self.intervalos["anisotropias"]
                if interAnis[0]>anisotropia:
                    interAnis[0]=anisotropia
                if interAnis[1]<anisotropia:
                    interAnis[1]=anisotropia
            except ErrorMatrizSinTransformacion:
                self.anisotropias[indice]=None

class ProcesarMatricesArchivoOpcion6(ProcesarMatricesArchivoAbs):
    def __init__(self,rutaImagen:str,matrices:np.ndarray[Matriz]):
        
        super().__init__(rutaImagen,matrices)
        self.determinantes=np.empty(self.cantidadMatrices,dtype=float)
        
        self.intervalos={"determinantes":[10000,-10000]}
        self.intervaloCorrecto={"determinante":[0.5,2]}
    def obtenerDeterminante(self,indice:int)->float:
        return self.determinantes[indice]
    
    def obtenerDatos(self)->None:
        inicio=self.obtenerIndicePrimeraAparicion([self.determinantes])
        for indice in range(inicio,self.cantidadMatrices):
            try:
                matriz:Matriz=self.matrices[indice]
                determinante=matriz.entregarDeterminante()
                if determinante<0:
                    determinante=determinante*-1
                if self.determinarPintarBlanco("determinante",determinante):
                    self.pintarBlanco[indice]=True
                else:
                    self.determinantes[indice]=round(determinante,3)
                    if self.intervalos["determinantes"][0]>determinante:
                        self.intervalos["determinantes"][0]=determinante
                    if self.intervalos["determinantes"][1]<determinante:
                        self.intervalos["determinantes"][1]=determinante
            except ErrorMatrizSinTransformacion:
                self.determinantes[indice]=None

    
class ProcesarMatricesArchivoOpcion7(ProcesarMatricesArchivoAbs):
    def __init__(self,rutaImagen:str,matrices:np.ndarray[Matriz]):
        
        super().__init__(rutaImagen,matrices)
        self.determinantesAcumulados=np.empty(self.cantidadMatrices,dtype=float)
        
        self.intervalos={"determinantesAcumulados":[10000,-10000]}
        self.intervaloCorrecto={"determinante":[0.5,2]}
    def obtenerDeterminanteAcumulado(self,indice:int)->float:
        return self.determinantesAcumulados[indice]
    
    def obtenerDatos(self)->None:
        matrizAcumulada:Matriz=Matriz()
        inicio=self.obtenerIndicePrimeraAparicion([self.determinantesAcumulados])
        for indice in range(inicio,self.cantidadMatrices):
            try:
                matrizActual:Matriz=self.matrices[indice]
                determinante=matrizActual.entregarDeterminante()
                if self.determinarPintarBlanco("determinante",determinante):
                    self.pintarBlanco[indice]=True
                else:
                    matrizAcumulada.matriz=matrizAcumulada.multiplicarMatrices(matrizActual)
                    determinanteAcumulado=matrizAcumulada.entregarDeterminante()
                    if determinanteAcumulado<0:determinanteAcumulado=determinanteAcumulado*-1
                    self.determinantesAcumulados[indice]=round(determinanteAcumulado,3)
                    if self.intervalos["determinantesAcumulados"][0]>determinanteAcumulado:
                        self.intervalos["determinantesAcumulados"][0]=determinanteAcumulado
                    if self.intervalos["determinantesAcumulados"][1]<determinanteAcumulado:
                        self.intervalos["determinantesAcumulados"][1]=determinanteAcumulado
            except ErrorMatrizSinTransformacion:
                self.determinantesAcumulados[indice]=None
                

            
            
            
class ProcesarMatricesArchivoOpcion8(ProcesarMatricesArchivoAbs):
    def __init__(self,rutaImagen:str,matrices:np.ndarray[Matriz]):
        
        super().__init__(rutaImagen,matrices)
        self.anisotropiasAcumuladas=np.empty(self.cantidadMatrices,dtype=float)
        
        self.intervalos={"anisotropiasAcumuladas":[10000,-10000]}
    def obtenerAnisotropiaAcumulada(self,indice:int)->float:
        return self.anisotropiasAcumuladas[indice]
    
    def obtenerDatos(self)->None:
        matrizAcumulada:Matriz=Matriz()
        inicio=self.obtenerIndicePrimeraAparicion([self.anisotropiasAcumuladas])
        for indice in range(inicio,self.cantidadMatrices):
            try:
                matrizActual:Matriz=self.matrices[indice]
                matrizAcumulada.matriz=matrizAcumulada.multiplicarMatrices(matrizActual)
                dicParametrosAfines=matrizAcumulada.calcularParametrosMatrizAfin()
                lambda1=dicParametrosAfines["lambda1"]
                lambda2=dicParametrosAfines["lambda2"]
                anisotropiaAcumulada=round((lambda1-lambda2)/(lambda1+lambda2),3)
                self.anisotropiasAcumuladas[indice]=anisotropiaAcumulada
                
                if self.intervalos["anisotropiasAcumuladas"][0]>anisotropiaAcumulada:
                    self.intervalos["anisotropiasAcumuladas"][0]=anisotropiaAcumulada
                if self.intervalos["anisotropiasAcumuladas"][1]<anisotropiaAcumulada:
                    self.intervalos["anisotropiasAcumuladas"][1]=anisotropiaAcumulada
            except ErrorMatrizSinTransformacion:
                self.anisotropiasAcumuladas[indice]=None
                
                

            
        
        