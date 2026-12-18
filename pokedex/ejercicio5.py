"""Ejercicio 5. Pila de acciones."""


class PilaSinElementos(Exception):
    """La pila no tiene elementos."""


class Pila:
    """Pila sobre ListaSimple."""

    def __init__(self):
        raise NotImplementedError

    def empujar(self, dato):
        raise NotImplementedError

    def sacar(self):
        """Si esta vacia, lanza PilaSinElementos."""
        raise NotImplementedError

    def mirar(self):
        """Si esta vacia, lanza PilaSinElementos."""
        raise NotImplementedError

    def sin_elementos(self):
        raise NotImplementedError


class Bitacora:
    """Pila de acciones, cada una un string."""

    def __init__(self):
        raise NotImplementedError

    def registrar(self, accion):
        raise NotImplementedError

    def revertir(self):
        """Devuelve la ultima accion y la saca. Vacia: PilaSinElementos."""
        raise NotImplementedError

    def reciente(self):
        """Devuelve la ultima accion sin sacarla. Vacia: PilaSinElementos."""
        raise NotImplementedError

# RESPUESTA:

from ejercicio4.py import lista_simple

class pilas_sin_elementos(Exception):
    pass 

class fila:

    def __init__(self):
        self._lista = lista_simple()

    def empujar(self, dato):
        self._lista.poner_al_inicio(dato)

    def sacar(self):
        if self._lista.vacia():
            raise pilas_sin_elementos()
        return self._lista.sacar_cabeza()

    def mirar(self):
        if self._lista.vacia():
            raise pilas_sin_elementos
        return self._lista.ver_cabeza()

    def sin_elementos(self):
        return self._lista.vacia()

class bitacora:
    
    def __init__(self):
        self._acciones = pila()
    
    def registrar(self, accion):
        self._acciones.empujar(accion)

    def revertir(self):
        return self._acciones.sacar()

    def reciente(self):
        return self._acciones.mirar()





# TEORIA:
# (responder aca)
