from Clases import * 

from testing import Testing

class TestingFlechas(Testing):
    def __init__(self,frame:Frame):
        super().__init__(frame)
        self.rangoRotacion=(-20,20)
        self.rangoShearing=(-0.3,0.3)
        self.rangoExpansion=(0.85,1.15)
        self.rangoTraslacion=(-8,8)
    def agregarFigurasFrame(self,figuras:list[Figura])->None:
        self.frame.añadirNuevasFiguras(figuras)
    def generarFigurasTest(self)->None:
        figura=Circulo(20,10)
        figura.establecerPuntos((256,256))
        matriz=Matriz()
        matriz.configurarExpansion(3,3)
        matriz.transformacionPuntos(figura)
        self.agregarFigurasFrame([figura])
    
     
    def configuracionesIniciales(self)->None:
        self.configurarRaiz("620x620")
        self.generarFigurasTest()
        self.dibujarFigurasFrame()
        self.añadirFrame()
        self.reiniciarFrame()
    def aplicarTransformaciones(self)->None:
        for i in range(99):
            matriz=Matriz()
            if i==0:
                matriz.configurarTraslacion(20,20)
            elif i==1:
                matriz.configurarTraslacion(-20,-20)
            elif i==2:
                matriz.configurarTraslacion(20,-20)
            elif i==3:
                matriz.configurarTraslacion(-20,20)
            elif i==4:
                matriz.configurarTraslacion(10,0)
            elif i==5:
                matriz.configurarTraslacion(-10,0)
            elif i==6:
                matriz.configurarTraslacion(0,-10)
            elif i==7:
                matriz.configurarTraslacion(0,10) 
            elif i==8:
                matriz.configurarExpansion(2,2)             
            else:           
                expansion=(self.generarFloatAleatorio(self.rangoExpansion),self.generarFloatAleatorio(self.rangoExpansion))
                rotacion=self.generarFloatAleatorio(self.rangoRotacion)
                shearing=(self.generarFloatAleatorio(self.rangoExpansion),self.generarFloatAleatorio(self.rangoExpansion))
                traslacion=(self.generarFloatAleatorio(self.rangoTraslacion),self.generarFloatAleatorio(self.rangoTraslacion))
                matriz=Matriz()
                matriz.configurarExpansion(expansion[0],expansion[1])
                matriz.configurarRotacion(rotacion)
                matriz.configurarShearing(shearing[0],shearing[1])
                matriz.configurarTraslacion(traslacion[0],traslacion[1])

            self.aplicarMatrizFigurasFrame(matriz)
            self.dibujarFigurasFrame()
            crearFlechasExpCons=FlechasConExp(self.frame.figuras[0],self.frame)
            crearFlechasExpCons.crearFlechas(matriz.entregarDeterminante())
            crearFlechasTras=FlechasTras(self.frame.figuras[0],self.frame)
            crearFlechasTras.crearFlechas(matriz)
            self.frame.agregarTexto(matriz)
            self.añadirFrame()  
            self.reiniciarFrame()
            self.colocarMatrizEnTabla(matriz)
        self.guardarFrames("flecha.tif")
    def ejecutarTest(self)->None:
        self.configuracionesIniciales()
        self.aplicarTransformaciones()
        self.raiz.mainloop()
        
        
test=TestingFlechas(Frame(8,(512,512),0))
test.ejecutarTest()
            
        
        
        
