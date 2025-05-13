

from ColoracionFramesArchivos import ColoracionFramesArchivos
from EntregarColoresOpcion2 import EntregarColoresOpcion2
from EntregarColoresOpcion3 import EntregarColoresOpcion3
from EntregarColoresOpcion4 import EntregarColoresOpcion4
from EntregarColoresOpcion5 import EntregarColoresOpcion5
from EntregarColoresOpcion6 import EntregarColoresOpcion6
from EntregarColoresOpcion7 import EntregarColoresOpcion7
from EntregarColoresOpcion8 import EntregarColoresOpcion8


#Archivo con el que se puede iniciar la ejecución del programa que da como resultado la coloracion según las opciones solicitadas.  Hay que ingresar la ruta en la que estan 
#los archivos .txt, la ruta que tienes los tracks de células, seleccionar las opciones de color al ingresar a la lista las clases que representan la opcion de color, los 
#cuadrantes en los que quiere uno que este cada opción de color, los colores permitidos de momento son los que estan en la lista colores permitidos, intervalos arbitrarios
#son aquellos intervalos que se pueden ocupar para establecer un maximo y un minimo sobre el cual en caso de que el valor no este en ese intervalo se coloree con el valor
#minimo o maximo.   Tambien hay que colocar las dimensiones del frame que van a tener el archivo tif que se ocupen como input y el numero de frames de los archivos .tif input

rutaCarpetaMatrices="C:/Users\FANB/CarpetaTrabajo/CIMT\Python/VisualizaciónNumeros/MatricesStackReg"
rutaCarpetaImagenes="C:/Users\FANB/CarpetaTrabajo/CIMT\Python/VisualizaciónNumeros/ArchivosTifInput"
rutaOutput="C:/Users/FANB/CarpetaTrabajo/CIMT/Python/VisualizaciónNumeros/ArchivoOpcionesColoracionDivergentes.tif"
opcionesColoreo=[EntregarColoresOpcion5,EntregarColoresOpcion8,EntregarColoresOpcion7]
cuadrantes={"opcion5":1,"opcion8":2,"opcion7":3}
coloresPermitidos=["rojo","amarillo","verde","azul","celeste","naranjo","purpura"]
# intervalosArbitrarios={"intervaloArbitrarioLambda2":[0.5,1.5],"intervaloArbitrarioLambda2":[0.5,1.5],"intervaloArbitrarioMagnitud":[0,10],
#                        "intervaloArbitrarioAnisotropia":[0.3,0.7],"intervaloArbitrarioDeterminante":[0.5,1.5],"intervaloDeterminanteAcumuladoArbitrario":[0.3,3],
#                        "intervaloAnisotropiaAcumuladaArbitraria":[0.3,0.7]}

dimensionesFrame=(512,512)
numeroFrames=51

#Esta clase es la que se encarga de generar el archivo .tif resultado a partir de otras clases donde cada una se encarga de algo en concreto necesario para obtener el output
coloracionFramesArchivos=ColoracionFramesArchivos(rutaCarpetaImagenes,rutaCarpetaMatrices,opcionesColoreo,
                                                  cuadrantes,dimensionesFrame,numeroFrames,coloresPermitidos,{},
                                                  rutaOutput)
coloracionFramesArchivos.colorearFrames()
coloracionFramesArchivos.generarArchivoOutput()

