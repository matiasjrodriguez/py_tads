from abc import ABC, abstractmethod
from tipo_elemento import TipoElemento

class ColaEspecificacion(ABC):
    @abstractmethod
    def encolar(self, te: TipoElemento) -> bool:
        pass
    
    @abstractmethod
    def desencolar(self) -> TipoElemento:
        pass

    @abstractmethod
    def es_vacia(self) -> bool:
        pass

    @abstractmethod
    def es_llena(self) -> bool:
        pass 

    @abstractmethod
    def recuperar(self) -> TipoElemento:
        pass