
from ProcesamientoMatrices import ObtenerDatosArchivosStackRegAbs
import numpy as np
from PIL import ImageDraw,ImageFont
import math

class ColocarDatosOpcion():
    def __init__(self,datos:ObtenerDatosArchivosStackRegAbs,framesOutput:np.ndarray,posicion:list[int,int]):
        self.datos=datos
        self.framesOutput=framesOutput
        self.posicion=posicion
        
         
    def colocarDatos(self):
        promedios=self.datos.obtenerPromedios()
        fuente=ImageFont.load_default()
        intervalo=self.datos.obtenerIntervalos()
        for i in range(len(self.framesOutput)):
            posicion=[self.posicion[0],self.posicion[1]]
            for promedio in promedios:
                colocarTexto=ImageDraw.Draw(self.framesOutput[i])
                nombre=promedio[0]
                valor=promedio[1][i]
                if isinstance(valor,tuple)==True:
                    a=[round(valor[0],2),round(valor[1],2)]
                    texto=f"Promedio {nombre}:{a[0]},{-1*a[1]}"
                else:
                    if nombre=="determinantes" or nombre=="determinantesAcumulados":
                        valor=valor
                    texto=f"Promedio {nombre}:{round(valor,2)}"
                colocarTexto.text(posicion,texto,font=fuente,fill="black")
                posicion=[posicion[0],posicion[1]+10]
            colocarTexto=ImageDraw.Draw(self.framesOutput[i])
            colocarMinimo=ImageDraw.Draw(self.framesOutput[i])
            textoMaximo=f"Maximo {intervalo[0]}: {round(intervalo[1][1],2)}"
            textoMinimo=f"Minimo {intervalo[0]}: {round(intervalo[1][0],2)}"
            colocarTexto.text(posicion,textoMaximo,font=fuente,fill="black")
            posicion=(posicion[0],posicion[1]+10)
            colocarMinimo.text(posicion,textoMinimo,font=fuente,fill="black")
            
