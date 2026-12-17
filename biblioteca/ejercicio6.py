"""Ejercicio 6. Fila de pedidos."""

from ejercicio4 import ListaSimple

class ColaSinElementos(Exception):
    """La cola no tiene elementos."""
pass

class Cola:
    """Cola sobre ListaSimple."""

    def __init__(self):
        raise NotImplementedError
        self._lista = ListaSimple()

    def entrar(self, dato):
        raise NotImplementedError
        self._lista.poner_al_final(dato)

    def salir(self):
        """Si esta vacia, lanza ColaSinElementos."""
        raise NotImplementedError
        if self._lista.vacia():
            raise ColaSinElementos('La cola está vacía.')
        return self._lista.sacar_cabeza()

    def ver_primero(self):
        """Si esta vacia, lanza ColaSinElementos."""
        raise NotImplementedError
        if self._lista.vacia():
            raise ColaSinElementos('La cola está vacía.')
        return self._lista.primero.valor

    def sin_elementos(self):
        raise NotImplementedError
        return self._lista.vacia()


class FilaDePedidos:
    """Cola de Pista."""

    def __init__(self):
        raise NotImplementedError
        self._cola = Cola()

    def pedir(self, pista):
        raise NotImplementedError
        self._cola.entrar(pista)

    def pasar(self):
        """Devuelve la primera pista y la saca. Vacia: ColaSinElementos."""
        raise NotImplementedError
        return self._cola.salir()

    def en_puerta(self):
        """Muestra la primera sin sacarla. Vacia: ColaSinElementos."""
        return self._cola.ver_primero()


# TEORIA:
# No devuelve "Este" porque una cola sigue la disciplina FIFO (First In, First Out), donde el primer 
#elemento ingresado ("Norte") es siempre el primero en salir.
