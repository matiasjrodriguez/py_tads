from cola_especificacion import ColaEspecificacion
from tipo_elemento import TipoElemento
from typing import Optional
from dataclasses import dataclass

TAMANIO_MAXIMO: int = 100

class ColaPunteros(ColaEspecificacion):
    @dataclass
    class Nodo:
        datos: TipoElemento
        siguiente: Optional['Nodo'] = None

    def __init__(self):
        self.frente: Optional['Nodo'] = None
        self.final: Optional['Nodo'] = None

    def encolar(self, elemento: TipoElemento) -> bool:
        if (es_llena(self)):
            return False

        nodo: Nodo = Nodo(elemento)
        
        if (es_vacia(self)):
            self.frente = nodo
        else:
            self.final.siguiente = nodo

        self.final = nodo
        return True

    def desencolar(self) -> TipoElemento:
        if (es_vacia(self)):
            return None

        nodo: Nodo = self.frente
        elemento: TipoElemento = nodo.datos
        self.frente = nodo.siguiente

        return elemento
        
    def es_vacia(self) -> bool:
        return self.frente is None

    def __longitud(self) -> int:
        i: int = 0
        n: Optional['Nodo'] = self.frente
        while (n is not None):
            i += 1
            n = n.siguiente
        return i

    def es_llena(self) -> bool:
        return __longitud(self) == TAMANIO_MAXIMO

    def recuperar(self) -> TipoElemento:
        x: TipoElemento
        if (es_vacia(self)):
            x = None
        else:
            x = self.frente.datos
        
        return x

def calloc(tamanio: int) -> list:
    memoria = []
    for i in range(tamanio):
        memoria.append(0)
    return memoria

class ColaArreglos(ColaEspecificacion):
    def __init__(self):
        self.valores: list = calloc(TAMANIO_MAXIMO)
        self.frente: int = 0
        self.final: int = 0

    def es_llena(self) -> bool:
        return self.final == TAMANIO_MAXIMO

    def encolar(self, elemento: TipoElemento) -> bool:
        if (es_llena(self)):
            return False
        self.final += 1
        self.valores[self.final] = elemento
        if (es_vacia(self)):
            self.frente = self.final
        return True

    def desencolar(self) -> TipoElemento:
        i: int
        if (es_vacia(self)):
            return None

        elemento: TipoElemento = self.valores[self.frente]
        for i in range(self.frente, self.final)
            self.valores[i] = self.valores[i+1]

        self.cola.final -= 1

        if (self.final < self.frente)
            self.frente = 0
            self.final = 0

        return elemento

    def es_vacia(self) -> bool:
        return (self.frente <= 0)

    def recuperar(self) -> TipoElemento:
        x: TipoElemento
        if (es_vacia(self)):
            x = None
        else:
            x = self.valores[self.frente]

        return x

def paso(posicion: int) -> int:
    return ((posicion % TAMANIO_MAXIMO) + 1)

class ColaCircular(ColaEspecificacion):
    def __init__(self):
        self.valores: list = calloc(TAMANIO_MAXIMO+1)
        self.frente: int = 1
        self.final: int = TAMANIO_MAXIMO

    def encolar(self, elemento: TipoElemento) -> bool:
        if (es_llena(self)):
            return False

        self.final = paso(self.final)
        self.valores[self.final] = elemento
        return True

    def desencolar(self) -> TipoElemento:
        i: int
        if (es_vacia(self)):
            return False
        elemento: TipoElemento = self.valores[self.frente]
        self.frente = paso(self.frente)
        return elemento

    def es_vacia(self) -> bool:
        return (paso(self.final) == self.frente)

    def es_llena(self) -> bool:
        return (paso(paso(self.final)) == self.frente)

    def recuperar(self) -> TipoElemento:
        x: TipoElemento
        if es_vacia(self):
            x = None
        else:
            x = self.valores[self.frente]
        return x