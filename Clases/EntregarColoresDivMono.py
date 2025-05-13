

from EntregarColores import EntregarColores
from abc import abstractmethod

class EntregarColoresDivMono(EntregarColores):
    def __init__(self,args:dict,coloresOpciones:dict):
        
        super().__init__(args,coloresOpciones)
        self.coloresPermitidos=args["coloresPermitidos"]
        