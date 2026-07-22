TAMANIO_MAXIMO: int = 100

class ArbolBinario:
    def __init__(self):
        self.raiz = None
        self.cantidad = 0

    def es_vacio(self) -> bool:
        return (self.raiz is None)

    def es_lleno(self) -> bool:
        return (self.cantidad == TAMANIO_MAXIMO)

    def cantidad(self) -> int:
        return self.cantidad

    def es_rama_nula(self, pa: NodoArbol) -> bool:
        return (pa is None)

    def raiz(self) -> NodoArbol:
        return self.raiz

    def establecer_raiz(self, te: TipoElemento) -> NodoArbol:
        if (self.raiz is not None)
            return self.raiz

        na: NodoArbol = NodoArbol(te)
        self.raiz = na
        self.cantidad += 1
        return na

    def conectar_hi(self, pa: NodoArbol, te: TipoElemento) -> NodoArbol:
        if (pa is None):
            return None
        
        if (pa.hi is not None)
            return pa.hi

        na: NodoArbol = NodoArbol(te)
        self.cantidad += 1
        pa.hi = na
        return na

    def conectar_hd(self, pa: NodoArbol, te: TipoElemento) -> NodoArbol:
        if (pa is None):
            return None

        if (pa.hd is not None)
            return pa.hd

        na: NodoArbol = NodoArbol(te)
        self.cantidad += 1
        pa.hd = na
        return na
        