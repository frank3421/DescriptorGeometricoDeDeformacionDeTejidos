

from EntregarColoresDivMono import EntregarColoresDivMono
from ErrorColorNoPermitido import ErrorColorNoPermitido
from EscalaColorBarras import EscalaColorBarras

class EntregarColoresDivergentes(EntregarColoresDivMono):
    
    def __init__(self,args:dict,coloresOpciones:dict):
        super().__init__(args,coloresOpciones)
        self.colorMaximo="rojo"
        self.colorMinimo="azul"
        self.funcionColorMaximo=EscalaColorBarras.generarFuncionColor(self.colorMaximo)
        self.funcionColorMinimo=EscalaColorBarras.generarFuncionColor(self.colorMinimo)
        self.colorErrordeCalculo=(50,50,50)
        
    def cambiarColorMaximo(self,color:str)->None:
        if color in self.coloresPermitidos:
            self.colorMaximo=color
            self.funcionColorMaximo=EscalaColorBarras.generarFuncionColor(self.colorMaximo)
        else:
            raise ErrorColorNoPermitido("El color no es admitido como opcion de coloración")
    
    def cambiarColorMinimo(self,color:str)->None:
        if color in self.coloresPermitidos:
            self.colorMinimo=color
            self.funcionColorMinimo=EscalaColorBarras.generarFuncionColor(self.colorMinimo)
        else:
            raise ErrorColorNoPermitido("El color no es admitido como opcion de coloración")
        
    
    def obtenerColor(self,valor:float,intervaloValor:list[float,float],neutro:float)->tuple[int,int,int]:
        if valor>=1:
            maximo=intervaloValor[1]
            valorNormalizado=round(255+(valor-neutro)*(0-255)/(maximo-neutro))
            color=self.funcionColorMaximo(valorNormalizado)
            return color
        else:
            minimo=intervaloValor[0]
            valorNormalizado=round(0+(valor-minimo)*(255-0)/(neutro-minimo))
            color=self.funcionColorMinimo(valorNormalizado)
            return color
        
    