"""Ejercicio 5. Pila de escucha."""


class PilaSinElementos(Exception):
    """La pila no tiene elementos."""
pass

class Pila:
    """Pila sobre ListaSimple."""

    def __init__(self):
        raise NotImplementedError
        self._list = ListaSimple()

    def empujar(self, dato):
        raise NotImplementedError
        self._list.poner_al_inicio(dato)

    def sacar(self):
        """Si esta vacia, lanza PilaSinElementos."""
        raise NotImplementedError
        if self._lista.vacia():
            raise PilaSinElementos('La pila esta vacia')
        return self._lista.sacar_cabeza()

    def mirar(self):
        """Si esta vacia, lanza PilaSinElementos."""
        raise NotImplementedError
        if self._lista.vacia():
            raise PilaSinElementos('La pila esta vacia.')
        return self._lista.primero.valor

    def sin_elementos (self):
        raise NotImplementedError
        return self._list.vacia


class PilaDeEscucha:
    """Pila de Pista."""

    def __init__(self):

        raise NotImplementedError
        self._pila = Pila()

    def escuchar(self, pista):
        raise NotImplementedError
        self._pila.empujar(pista)

    def volver(self):
        """Devuelve la ultima pista y la saca. Vacia: PilaSinElementos."""
        raise NotImplementedError
        return self._pila.sacar()

    def actual(self):
        """Devuelve la ultima pista sin sacarla. Vacia: PilaSinElementos."""
        raise NotImplementedError
        return self._pila.mirar()


# TEORIA:
# En el tope queda "Sol"; esta disciplina se llama LIFO (Last In, First Out).
