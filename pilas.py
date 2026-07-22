from dataclasses import dataclass
from typing import Optional
from tipo_elemento import TipoElemento

TAMANIO_MAXIMO: int = 100

@dataclass

class Nodo:
    datos: TipoElemento
    siguiente: Optional['Nodo']

class Pila:
    def __init__(self):
        self.tope: Nodo = None

    def __longitud(self):
        i: int = 0
        n: Nodo = self.tope
        while (n != None):
            i += 1
            n = n.siguiente
        return i

    def es_llena(self):
        return (self.__longitud() == TAMANIO_MAXIMO)
    
    def es_vacia(self):
        return self.tope == None

    def apilar(self, elemento: TipoElemento) -> bool:
        if (self.es_llena()):
            return False
        nuevo_nodo: Nodo = Nodo(elemento, self.tope)
        self.tope = nuevo_nodo
        return True
    
    def desapilar(self) -> TipoElemento:
        if (self.es_vacia()):
            return None
        tope_actual: Nodo = self.tope
        elemento: TipoElemento = tope_actual.datos
        self.tope = tope_actual.siguiente

        return elemento
    
    def tope(self) -> TipoElemento:
        if (self.es_vacia()):
            return None
        tope_actual: Nodo = self.tope
        return tope_actual.datos