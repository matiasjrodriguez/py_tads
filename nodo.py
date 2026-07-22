class NodoArbol:
    def __init__(self, te: TipoElemento):
        self.datos = te
        self.hi = None
        self.hd = None
        self.FE = 0

    def hijoizquierdo(self) -> NodoArbol:
        if (self is None):
            return None
        else:
            return self.hi

    def hijoderecho(self) -> NodoArbol:
        if (self is None):
            return None
        else:
            return self.hd

    def recuperar(self) -> TipoElemento:
        if (self is None):
            return None
        else
            x: TipoElemento = self.datos
            return x