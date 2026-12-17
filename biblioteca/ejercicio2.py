"""Ejercicio 2. Catalogo: Fonoteca."""

from ejercicio1 import pista

class PistaNoEncontrada(Exception):
    """El codigo no esta en la fonoteca."""
    pass


class Fonoteca:
    """Catalogo de pistas. En este ejercicio puede usar un list."""

    def __init__(self):
        raise NotImplementedError
        self._pistas = []

    def incorporar(self, pista):
        """Si el codigo ya estaba, reemplaza ese objeto."""
        raise NotImplementedError
        for i, p in enumerate(self._pistas):
            if p == pista:
                self._pistas[i] = pista
                return
        self._pistas.append(pista)

    def traer(self, codigo):
        """Devuelve la Pista. Si no esta, lanza PistaNoEncontrada."""
        raise NotImplementedError
        for p in self._pistas:
            if p.codigo == codigo:
                return p
        raise PistaNoEncontrada (f'codigo {codigo} no encontrado.' )

    def recorrido(self):
        """Devuelve las pistas en el orden de carga."""
        raise NotImplementedError
        return list(self._pistas)

    def cuantas(self):
        """Devuelve cuantas pistas hay."""
        raise NotImplementedError
        return len(self._pistas)


# TEORIA:
# Quien llama al metodo gana seguridad y claridad en el flujo de ejecucion, 
#evitando fallos silenciosos por AttributeError al asumir que siempre se retorna un objeto Pista.
