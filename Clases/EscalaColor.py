

import numpy as np
from abc import ABC,abstractmethod


class EscalaColor(ABC):
    @abstractmethod
    def generarEscalaColores(self)->None:
        pass
    @abstractmethod
    def agregarEscalaColores(self,posicion:tuple[int,int])->None:
        pass