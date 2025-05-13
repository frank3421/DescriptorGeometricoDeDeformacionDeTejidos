import numpy as np
import os
from natsort import os_sorted
from PIL import Image
from ColoracionFramesArchivo import ColoracionFramesArchivo
from EntregarColores import EntregarColores
from LeerMatricesStackReg import leerArchivoSinSaltosDeLinea,formatearMatrices
from Clases import Matriz
from ErrorNoOpcionesVisualizacion import ErrorNoOpcionesVisualizacion
from EscalaColorDivergente import EscalaColorDivergente
from EscalaColorOpcion4 import EscalaColorOpcion4
from EscalaColorMonocromatica import EscalaColorMonocromatica

import math
from ColocarDatosOpcion import ColocarDatosOpcion


#Esta clase se encarga de ocupar otras clases para generar el resultado deseado.  La funcion principal es colorearFrames la cual hace uso de clases externas y funciones
#internas en los cálculos.  Se requiere que el usuario coloque manualmente la posicion de las escalas de colores dependiendo del cuadrante que se escoja y también 
#se escriban las clases que generan las escalas de color

class ColoracionFramesArchivos():
    
    def __init__(self,carpetaRutaImagenes:str,carpetaRutaMatrices:str,coloresOpciones:list[EntregarColores],
                 cuadrantes:dict,dimensionesFrame:tuple[int,int],cantidadFrames:int,coloresPermitidos:list[str],
                 intervalosArbitrarios:dict,rutaOutput:str)->None:
        self.carpetaRutaImagenes=carpetaRutaImagenes
        self.carpetaRutaMatrices=carpetaRutaMatrices
        self.cuadrantes=cuadrantes  
        self.coloresOpciones:list[EntregarColores]=coloresOpciones
        self.dimensionesFrame=dimensionesFrame
        self.framesOutput=np.empty(cantidadFrames,dtype=object)
        self.cantidadFrames=cantidadFrames
        self.dimensionOutput=None
        self.coloresPermitidos=coloresPermitidos
        self.intervalosArbitrarios=intervalosArbitrarios
        self.rutaOutput=rutaOutput
    
    #Esta función entregar una tupla que tiene dos tuplas en su interior que se ocupa para obtener las dimensiones correctas en el proceso de coloración. Se puede mejorar
    #para que el usuario sea capaz de escoger entre nX2 o 2Xn.  Lo ideal es que las opciones se vayan desplegando en cuadrantes hacia la derecha pero de momento se 
    #despliegan hacia bajo con esta función.
    
    def entregarDatosPad(self,cuadrante:int)->tuple[tuple[int,int],tuple[int,int]]:
        alto=self.dimensionesFrame[1]
        cuadrante=cuadrante-1
        if cuadrante%2==0:
            valor=int(cuadrante//2)
            if len(self.coloresOpciones)==1:
                return ((0,0),(0,0))
            return ((valor*self.dimensionesFrame[1],alto-(valor)*self.dimensionesFrame[1]),(0,self.dimensionesFrame[0]))
        else:
            valor=int(cuadrante//2)
            return ((valor*self.dimensionesFrame[1],alto-(valor)*self.dimensionesFrame[1]),(self.dimensionesFrame[0],0))
    
    #Calcula la dimension que debe tener cada frame del output para que abarque todas las opciones escogidas por el usuario
    def entregarTamañoFramesOutPut(self,cantidadOpciones:int,dimensionFrame:tuple[int,int])->tuple[int,int]:
        if cantidadOpciones<=0:
            raise ErrorNoOpcionesVisualizacion("No se ha ingresado opciones de visualización")
        elif cantidadOpciones==1:
            return (dimensionFrame[0],dimensionFrame[1])
        elif cantidadOpciones==2:
            return (dimensionFrame[0]*2,dimensionFrame[1])
        else:
            return (dimensionFrame[0]*2,dimensionFrame[1]*math.ceil(cantidadOpciones/2))
    
    #Permite crear desde un inicio los frames sobre los que se colorearan los pixeles
    def iniciarFramesOutput(self)->None:
        self.dimensionOutput=self.entregarTamañoFramesOutPut(len(self.coloresOpciones),self.dimensionesFrame)
        for i in range(self.cantidadFrames):
            self.framesOutput[i]=Image.new("RGB",(self.dimensionOutput[0],self.dimensionOutput[1]),(0,0,0))
    
    #Permite leer las matrices de stackReg formateandolas correctamete para que esa información sea guardada en arreglos de clases matrices.  Recorre todos los archivos
    #stackreg y para cada archivo crea su propia arreglo con matrices
    def generarMatricesArchivos(self,listaRutaMatrices)->np.ndarray[np.ndarray[Matriz]]:
        
        arregloMatricesArchivos=np.empty((len(listaRutaMatrices),self.cantidadFrames-1),dtype=object)
        for i in range(len(arregloMatricesArchivos)):
            matricesSinFormatear=leerArchivoSinSaltosDeLinea(self.carpetaRutaMatrices+"/"+listaRutaMatrices[i])
            matricesFormateadas=formatearMatrices(matricesSinFormatear)
            for j in range(self.cantidadFrames-1):
                
                matriz=Matriz()
                matriz.establecerNuevaMatriz(matricesFormateadas[j])
                arregloMatricesArchivos[i][j]=matriz
        return arregloMatricesArchivos
    #Agrega espacios en blanco para colocar las escalas de color
    def agregarEspaciosBlancos(self)->None:
        for i in range(self.cantidadFrames):
            dataOriginal=self.framesOutput[i].convert("RGB")
            dataOriginal=np.array(dataOriginal)
            dataOriginal=np.pad(dataOriginal,((0,0),(0,225),(0,0)),mode="constant",constant_values=255)
            if len(self.coloresOpciones)>=2:
                rellenoBlanco=np.full((225,dataOriginal.shape[0],3),255)
                dataOriginal=np.insert(dataOriginal,self.dimensionesFrame[0],rellenoBlanco,axis=1)
            
            self.framesOutput[i]=Image.fromarray(dataOriginal)
    #Esto coloca los promedios obtenidos de los archivos stackreg en los frames del archivo output.  También escribe los maximos y minimos.
    def colocarDatosOpciones(self,opciones:EntregarColores)->None:
        
        for i in range(len(opciones)):
            cuadrante=self.cuadrantes[opciones[i].entregarNombre()]-1
            ajusteX=0 if cuadrante%2==0 else self.dimensionesFrame[0]+225
            ajusteY=self.dimensionesFrame[1]*(cuadrante//2)
            datosArchivo=opciones[i].entregarDatosArchivos()
            colocarDatosOpcion=ColocarDatosOpcion(datosArchivo,self.framesOutput[1:],[545+ajusteX,315+ajusteY])
            colocarDatosOpcion.colocarDatos()
          
    #Función principal de la clase que maneja la lógica del programa.  Se empieza obteniendo la lista de nombres de los archivos que contienen las células y las matrices.
    #Luego obtiene las matrices de cada archivo que proporciona stackreg.  Tras eso se ocupan las clases EntregarColores para obtener arreglos de colores para poder
    #colorear cada celula en cada instante dado.  Una vez hecha esa recopilación de colores, se procede a colorear los frames del archivo output a partir de los colores
    #y los cuadrantes que tenga cada opcion.  Una vez terminado eso, colocan las escalas de colores y los promedios y minimos para cada opcion.
    def colorearFrames(self):
        
        self.iniciarFramesOutput()
        self.generarArchivoOutput()
        listaNombreMatrices=os.listdir(self.carpetaRutaMatrices)
        os_sorted(listaNombreMatrices)
        listaNombreImagenes=os.listdir(self.carpetaRutaImagenes)
        os_sorted(listaNombreImagenes)

        arregloMatricesArchivos=self.generarMatricesArchivos(listaNombreMatrices)
        rutasImagenes=[self.carpetaRutaImagenes+"/"+rutaImagen for rutaImagen in listaNombreImagenes]
        cantidadTracks=len(listaNombreImagenes)
        
        
        args={"arregloMatricesArchivos":arregloMatricesArchivos,"rutaImagenes": rutasImagenes,
            "cantidadFrames":self.cantidadFrames,"coloresPermitidos":self.coloresPermitidos,"cantidadTracks":cantidadTracks}|self.intervalosArbitrarios
        colores={}
        nombres=[]
        opciones=[]
        i=0
        for opcion in self.coloresOpciones:
            coloracion:EntregarColores=opcion(args,colores)
            coloracion.configuracionColoresPorDefecto()
            coloracion.entregarColores()
            nombres.append(coloracion.entregarNombre())
            opciones.append(coloracion)
            i+=1
                
            
        for i in range(len(self.coloresOpciones)):
            for j in range(len(listaNombreMatrices)):
                coloresArchivo=colores[nombres[i]][j]
                stackOriginal=Image.open(rutasImagenes[j])
                datosPad=self.entregarDatosPad(self.cuadrantes[nombres[i]])
                coloracionFramesArchivo=ColoracionFramesArchivo(coloresArchivo,self.framesOutput,stackOriginal,datosPad)
                coloracionFramesArchivo.colorearFrames()
        self.agregarEspaciosBlancos()
        
        # escalaColorDivergente=EscalaColorDivergente(self.framesOutput,180,90,self.coloresPermitidos)
        # escalaColorDivergente.cambiarColorMaximo("rojo")
        # escalaColorDivergente.cambiarColorMinimo("azul")
        # escalaColorDivergente.agregarEscalaColores((1315,288))
        # escalaColorDivergente.agregarEscalaColores((575,288))
        print("Esta llegando hasta aca")
        escalaColorMono=EscalaColorMonocromatica(self.framesOutput,90,180,self.coloresPermitidos)
        escalaColorMono.cambiarColor("celeste")
        escalaColorMono.agregarEscalaColores((1315,288))
        escalaColorMono.cambiarColor("amarillo")
        escalaColorMono.agregarEscalaColores((581,288))
        
        # escalaColorDivergente.cambiarColorMaximo("verde")
        # escalaColorDivergente.cambiarColorMinimo("purpura")
        # escalaColorDivergente.agregarEscalaColores((1315,800))
        
        # escalaColorDivergente.cambiarColorMaximo("amarillo")
        # escalaColorDivergente.cambiarColorMinimo("celeste")
        # escalaColorDivergente.agregarEscalaColores((581,800))
        
    
        # escalaColorOpcion4=EscalaColorOpcion4(self.framesOutput,190,90)
        # escalaColorOpcion4.agregarEscalaColores((535,105))
        
        # escalaColorOpcion6=EscalaColorOpcion6(self.framesOutput,190,90)
        # escalaColorOpcion6.agregarEscalaColores((1315,288))
        # escalaColorOpcion7=EscalaColorOpcion7(self.framesOutput,180,90)
        # escalaColorOpcion7.agregarEscalaColores((581,800))

        self.colocarDatosOpciones(opciones)
        
    #Guarda los frames Output en la carpeta de destino especificada por el usuario.
    def generarArchivoOutput(self):
        
        self.framesOutput[0].save(self.rutaOutput, save_all=True, append_images=self.framesOutput[1:], compression="tiff_deflate")
                
                
                
                
        
