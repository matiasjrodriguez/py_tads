from dataclasses import dataclass
from tipo_elemento import TipoElemento

TAMANIO_MAXIMO: int = 100
NULO: int = -1

@dataclass
class Nodo:
    datos: TipoElemento
    siguiente: int

def calloc() -> list[Nodo]:
    memoria = []
    for i in range(TAMANIO_MAXIMO):
        memoria.append(Nodo(TipoElemento(0), NULO))
    return memoria

class Lista:
    def __init__(self): # l_crear
        self.inicio: int = NULO
        self.libre = 0
        self.cantidad: int = 0
        self.cursor: list[Nodo] = calloc()
        
        #Encadenamiento de libres
        for i in range(TAMANIO_MAXIMO-1): #-2 en C
            self.cursor[i].siguiente = i+1

        self.cursor[TAMANIO_MAXIMO-1].siguiente = NULO #lo dejo por compatibilidad con la cursada en C

    def es_vacia(self) -> bool:
        return self.cantidad == 0

    def es_llena(self) -> bool:
        return self.cantidad == TAMANIO_MAXIMO
    
    def agregar(self, elemento: TipoElemento) -> bool:
        p: int
        q: int
        anteq: int

        if (self.es_llena()):
            return False
        
        p = self.libre
        self.libre = self.cursor[p].siguiente

        self.cursor[p].datos = elemento
        self.cursor[p].siguiente = NULO

        if (self.es_vacia()):
            self.inicio = p
        else:
            q = self.inicio
            while (q != NULO):
                anteq = q
                q = self.cursor[q].siguiente
            self.cursor[anteq].siguiente = p
        self.cantidad += 1
        return True
    
    def borrar(self, clave: int) -> bool:
        if (self.es_vacia()):
            return False
        
        borre: bool = False
        q: int
        p: int = self.inicio

        while ((p != NULO) and (self.cursor[p].datos.clave == clave)):
            q = p
            self.inicio = self.cursor[p].siguiente
            self.cursor[q].siguiente = self.libre
            self.libre = q
            self.cantidad -= 1
            p = self.inicio
            borre = True
        
        qant: int
        p = self.inicio

        while (p != NULO):
            if (self.cursor[p].datos.clave == clave):
                q = p
                self.cursor[qant].siguiente = self.cursor[p].siguiente
                self.cursor[q].siguiente = self.libre
                self.libre = q
                self.cantidad -= 1
                p = qant
                borre = True
            else:
                qant = p
                p = self.cursor[p].siguiente

        return borre
    
    def buscar(self, clave: int) -> TipoElemento:
        p: int = self.inicio
        while (p != NULO):
            if (self.cursor[p].datos.clave == clave):
                return self.cursor[p].datos
            p = self.cursor[p].siguiente
        return None
    
    def insertar(self, elemento: TipoElemento, pos: int) -> bool:
        if (pos > self.cantidad):
            self.agregar(elemento)
            return False
        
        p: int = self.libre
        self.libre = self.cursor[p].siguiente
        self.cursor[p].datos = elemento
        self.cursor[p].siguiente = NULO

        if (pos == 1):
            self.cursor[p].siguiente = self.inicio
            self.inicio = p
        else:
            temp2: int = self.inicio
            for i in range(pos-2):
                temp2 = self.cursor[temp2].siguiente
            self.cursor[p].siguiente = self.cursor[temp2].siguiente
            self.cursor[temp2].siguiente = p
        self.cantidad += 1
        return True
    
    def eliminar(self, pos: int) -> bool:
        p: int
        borre: bool = False
        actual: int = self.inicio

        if (1 <= pos <= self.cantidad):
            if (pos == 1):
                p = actual
                self.inicio = self.cursor[actual].siguiente
                self.cursor[p].siguiente = self.libre
                self.libre = p
                borre = True
            else:
                for i in range(pos - 2):
                    actual = self.cursor[actual].siguiente
                p = self.cursor[actual].siguiente
                self.cursor[actual].siguiente = self.cursor[p].siguiente
                self.cursor[p].siguiente = self.libre
                self.libre = p
                borre = True
            self.cantidad -= 1
        return borre
    
    def recuperar(self, pos: int) -> TipoElemento:
        temp2: int = self.inicio
        for i in range(pos - 1):
            temp2 = self.cursor[temp2].siguiente
        return self.cursor[temp2].datos
    
class Iterador:
    def __init__(self, lista: Lista):
        self.lista = lista
        self.posicion_actual = lista.inicio

    def hay_siguiente(self) -> bool:
        return self.posicion_actual != NULO
    
    def siguiente(self) -> TipoElemento:
        if (self.posicion_actual != NULO):
            actual: TipoElemento = self.lista.cursor[self.posicion_actual].datos
            self.posicion_actual = self.lista.cursor[self.posicion_actual].siguiente
            return actual
        else:
            return None