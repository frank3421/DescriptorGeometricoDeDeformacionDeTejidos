
from testing import Testing
from Clases import *
import os

class TestingFiguraDensidadHomogenea(Testing):
    def __init__(self,frame:Frame):
        super().__init__(frame)
        self.rangoRotacion=(-20,20)
        self.rangoShearing=(-0.3,0.3)
        self.rangoExpansion=(0.85,1.15)
        self.rangoTraslacion=(-8,8)
        self.leerMatricesTxt=0
    def configuracionesIniciales(self)->None:
        self.configurarRaiz("620x620")
        self.generarFigurasTest()
        self.dibujarFigurasFrame()
        self.añadirFrame()
        self.reiniciarFrame()
    def generarFigurasTest(self)->None:
        self.generarCirculo()
        # self.generarFiguraIrregular()

    def aplicarTransformaciones(self)->None:
        with open("matrices.txt","r") as archivo:
            contenido=archivo.read()
            contenido=contenido.split("\n")
            contenido=[x for x in contenido if x]
            listaMatrices=[x.split(",") for x in contenido]
            a=0
            for i in listaMatrices:
                matrizN=np.array([[float(i[0]),float(i[1]),float(i[2])],[float(i[3]),float(i[4]),float(i[5]) ],[0,0,1] ])
                matriz=Matriz()
                matriz.establecerNuevaMatriz(matrizN)
                listaMatrices[a]=matriz
                self.determinantesReales.append(matriz.entregarDeterminante())
                a+=1
        for i in range(19):
            
            self.aplicarMatrizFigurasFrame(listaMatrices[i])
            self.dibujarFigurasFrame()
            self.añadirFrame()
            self.reiniciarFrame()
        if len(self.determinantesReales)!=0:
            with open("determinantesReales.txt","w") as archivo:
                for i in self.determinantesReales:
                    archivo.write(f"{i}\n")
        self.guardarFrames("figurasIntensidadHomogenea.tif")
    def ejecutarTestPorDefecto(self)->None:
        self.configuracionesIniciales()
        self.aplicarTransformaciones()
        # self.raiz.mainloop()


testTrans=TestingFiguraDensidadHomogenea(Frame(8, (512, 512), 0))
testTrans.leerMatricesTxt=0
testTrans.ejecutarTestPorDefecto()





# # Tamaño de la imagen (ancho x alto)
# tamañoImagen = (512, 512)

# # Crear los frames
# frames = []

# # Creación clase frame
# frame = Frame(8, tamañoImagen, 0)
# # Creación de tabla vertical
# raiz = tk.Tk()
# tablas = TablasVerticales(raiz)
# raiz.geometry("620x620")

# # Añadir círculo inicial
# # circulo=Circulo(30,10)
# # puntosCirculo=circulo.establecerPuntos((174,423))

# # circulo=Circulo(10,30)
# # circulo.establecerPuntos((204.0,423.0))
# # puntosCirculo=circulo.entregarPuntosFigura()
# # print(circulo.entregarPuntosFigura())

# figuras=[]

# figura0=ParteCirculo(30,10,0,90)
# figura0.establecerPuntos((174,423))
# figura0.modificarIntensidad(255)

# figura1=ParteCirculo(30,10,90,180)
# figura1.establecerPuntos((174,423))
# figura1.modificarIntensidad(255)

# figura2=ParteCirculo(30,10,180,270) 
# figura2.establecerPuntos((174,423))
# figura2.modificarIntensidad(255) 

# figura3=ParteCirculo(30,10,270,360) 
# figura3.establecerPuntos((174,423))
# figura3.modificarIntensidad(255)
# figuras.append(figura0)
# figuras.append(figura1)
# figuras.append(figura2)
# figuras.append(figura3)

# frame.añadirNuevasFiguras(figuras)
# frame.dibujarFiguras()
# frames.append(frame.obtenerFrame())
# frame.borrarYIniciarFrame()


# # Lista de matrices de transformación y descripciones
# transformaciones = [
#     ("Shearing", (0.2, 0)),
#     ("Shearing", (0, 0.3)),
#     ("Rotación", 20),
#     ("Rotación", -20),
#     ("Expansión", (0.9, 0.9)),
#     ("Expansión", (0.9, 0.9)),
#     ("Expansión", (0.9, 0.9)),
#     ("Expansión", (1.1, 1.1)),
# ]
# # Aplicar transformaciones a los frames
# for i, trans in enumerate(transformaciones):
    
#     tipo = trans[0]
#     matriz = Matriz()

#     if tipo == "Traslación":
#         x, y = trans[1]
#         matriz.configurarTraslacion(x, y)
#     elif tipo == "Shearing":
#         x, y = trans[1]
#         matriz.configurarShearing(x, y)
#     elif tipo == "Rotación":
#         angulo = trans[1]
#         matriz.configurarRotacion(angulo)
#     elif tipo == "Expansión":
#         x, y = trans[1]
#         matriz.configurarExpansion(x, y)
#     elif tipo =="TodasTransformaciones":
#         matriz.configurarTraslacion(trans[1][0][0],trans[1][0][1])
#         matriz.configurarRotacion(trans[1][1])
#         matriz.configurarShearing(trans[1][2][0],trans[1][2][1])
#         matriz.configurarExpansion(trans[1][3][0],trans[1][3][1])



#     frame.aplicarMatrizFiguras(matriz)
#     frame.dibujarFiguras()
#     frames.append(frame.obtenerFrame())
#     frame.borrarYIniciarFrame()
#     tablaMatriz = TablaMatriz(tablas.obtenerTablasFrame(),contador)
#     tablaMatriz.colocarMatrizEnTablasVerticales(matriz.entregarMatrizFormatoLista())
#     contador+=1
# # Guardar los frames en un archivo tiff
# frames[0].save("figurasMatricesOriginales.tif", save_all=True, append_images=frames[1:], compression="tiff_deflate")

# # Despliega una ventana en la que están las tablas que representan las matrices de transformación
# raiz.mainloop()
