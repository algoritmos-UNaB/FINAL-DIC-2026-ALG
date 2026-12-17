"""Ejercicio 4. Lista simple y setlist."""
from ejercicio2 import PistaNoEncontrada

class Nodo:
    """Nodo de lista simple: valor y proximo."""

    def __init__(self, valor):
        raise NotImplementedError
       self.valor = valor
       self.proximo = None


class ListaSimple:
    """Lista enlazada simple. No usar list de Python por debajo."""

    def __init__(self):
        raise NotImplementedError
        self.primero = None
        self._largo = 0

    def vacia(self):
        raise NotImplementedError
        return self.primero is None

    def largo(self):
        raise NotImplementedError
        return self._largo 

    def poner_al_final(self, valor):
        raise NotImplementedError
        nuevo = Nodo(valor)
        nuevo.proximo = self.primero
        self.primero = self.primero.proximo
        self._largo -= 1
        return valor

    def poner_al_inicio(self, valor):
        raise NotImplementedError
        nuevo = Nodo(valor)
        nuevo.proximo = self.primero
        self.primero = nuevo
        self._largo += 1

    def sacar_cabeza(self):
        raise NotImplementedError
        """Saca el primer nodo y devuelve su valor."""
        if self.vacia():
            return None
        valor = self.primero.valor
        self.primero = self.primero.proximo
        self._largo -= 1
        return valor

    def quitar_codigo(self, codigo):
        """Quita el primer valor con ese codigo. Devuelve True o False."""
        raise NotImplementedError
        if self.vacia():
            return False
        if self.primero.valor.codigo == codigo:
            self.primero = self.primero.proximo
            self._largo -= 1
            return True
        actual = self.primero
        while actual.proximo is not None:
            if actual.proximo.valor.codigo == codigo:
                actual.proximo = actual.proximo.proximo
                self._largo -= 1
                return True
            actual = actual.proximo
        return False

    def hallar(self, codigo):
        """Devuelve el valor o None."""
        raise NotImplementedError
        actual = self.primero
        while actual is not None:
            if actual.valor.codigo == codigo:
                return actual.valor
            actual = actual.proximo
        return None

    def __iter__(self):
        raise NotImplementedError
        actual = self.primero
        while actual is not None:
            yield actual.valor
            actual = actual.proximo


class Setlist:
    """Pistas en una ListaSimple. Se puede repetir una pista."""

    def __init__(self):
        raise NotImplementedError
        self._list = ListaSimple()


    def anotar(self, pista):
        """Inserta la pista al final."""
        raise NotImplementedError
        self._list.poner_al_final(pista)

    def retirar(self, codigo):
        """Saca la primera aparicion. Si no esta, PistaNoEncontrada."""
        raise NotImplementedError
        exit = self._list.quitar_codigo(codigo)
        if not exit:
            raise PistaNoEncontrada(f'Codigo {codigo} no esta en el setlist.')

    def cuantas(self):
        raise NotImplementedError
        return self._list.largo()


    def __iter__(self):
        raise NotImplementedError
        return iter(self._list)


# TEORIA:
# La referencia esta en el atributo `proximo` del nodo anterior; se llega a el recorriendo la lista
# desde `primero` hasta encontrar el nodo cuyo `proximo.proximo` sea el nodo objetivo (o None).
