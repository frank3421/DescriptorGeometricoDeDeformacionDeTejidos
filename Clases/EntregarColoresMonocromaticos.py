

from EntregarColoresDivMono import EntregarColoresDivMono
from ErrorColorNoPermitido import ErrorColorNoPermitido
from EscalaColorBarras import EscalaColorBarras

class EntregarColoresMonocromaticos(EntregarColoresDivMono):
    
    def __init__(self,args:dict,coloresOpciones:dict):
        
        super().__init__(args,coloresOpciones)
        self.color="amarillo"
        self.funcionColor=EscalaColorBarras.generarFuncionColor(self.color)
        self.colorErrordeCalculo=(255,255,255)

    def cambiarColor(self,color:str)->None:
        if color in self.coloresPermitidos:
            self.color=color
            self.funcionColor=EscalaColorBarras.generarFuncionColor(color)
        else: 
            raise ErrorColorNoPermitido("El color no es admitido como opción de coloración")
        
    def obtenerColor(self,valor:int,interValor:list[float,float])->tuple[int,int,int]:
        valorNormalizado=round(255+(valor-interValor[0])*(0-255)/(interValor[1]-interValor[0]))
        color=self.funcionColor(valorNormalizado)
        return color
        
    