"""Ejercicio 6. Turnera."""


class ColaSinElementos(Exception):
    """La cola no tiene elementos."""


class Cola:
    """Cola sobre ListaSimple."""

    def __init__(self):
        raise NotImplementedError

    def entrar(self, dato):
        raise NotImplementedError

    def salir(self):
        """Si esta vacia, lanza ColaSinElementos."""
        raise NotImplementedError

    def ver_primero(self):
        """Si esta vacia, lanza ColaSinElementos."""
        raise NotImplementedError

    def sin_elementos(self):
        raise NotImplementedError


class Turnera:
    """Cola de Especie."""

    def __init__(self):
        raise NotImplementedError

    def formar(self, especie):
        raise NotImplementedError

    def atender(self):
        """Devuelve la que espera hace mas tiempo y la saca. Vacia: ColaSinElementos."""
        raise NotImplementedError

    def en_espera(self):
        """La muestra sin sacarla. Vacia: ColaSinElementos."""
        raise NotImplementedError

# RESPUESTA 

class cola_sin_elementos(Exception):
    pass

class cola:
    def __init__(self):
        self._lista = lista_simple

    def entrar(self, dato):
        self._lista.poner_al_final(dato)

    def salir(self):
        if self._lista.vacia():
            raise cola_sin_elementos()
        return self._lista.sacar_cabeza()

    def ver_primero(self):
        if self,_lista.vacia():
            raise cola_sin_elementos()
        return self._lista.ver_cabeza()

    def sin_elementos(self):
        return self._lista.vacia()

class turnera:
    def __init__(self):
        self._cola = cola()
    
    def formar(self, especie):
        self._cola.entrar(especie)

    def atender(self):
        return self._cola.salir()

    def en_espera(self):
        return self._cola.ver_primero()

# TEORIA:
# (responder aca)
