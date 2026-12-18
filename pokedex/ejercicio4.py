"""Ejercicio 4. Lista simple y plantel."""


class PlantelCompleto(Exception):
    """El plantel ya tiene 4 especies."""


class Nodo:
    """Nodo de lista simple: valor y proximo."""

    def __init__(self, valor):
        raise NotImplementedError


class ListaSimple:
    """Lista enlazada simple. No usar list de Python por debajo."""

    def __init__(self):
        raise NotImplementedError

    def vacia(self):
        raise NotImplementedError

    def largo(self):
        raise NotImplementedError

    def poner_al_final(self, valor):
        raise NotImplementedError

    def poner_al_inicio(self, valor):
        raise NotImplementedError

    def sacar_cabeza(self):
        """Saca el primer nodo y devuelve su valor."""
        raise NotImplementedError

    def quitar_codigo(self, numero):
        """Quita el primer valor con ese numero. Devuelve True o False."""
        raise NotImplementedError

    def hallar(self, numero):
        """Devuelve el valor o None."""
        raise NotImplementedError

    def __iter__(self):
        raise NotImplementedError


class Plantel:
    """Especies en una ListaSimple. Maximo 4."""

    def __init__(self):
        raise NotImplementedError

    def sumar(self, especie):
        """Inserta al final. El quinto intento lanza PlantelCompleto."""
        raise NotImplementedError

    def sacar(self, numero):
        """Si el numero no esta, lanza EspecieAusente."""
        raise NotImplementedError

    def ocupados(self):
        raise NotImplementedError

    def __iter__(self):
        raise NotImplementedError

# RESPUESTA:

class plantel_completo(Exception):
    pass

class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.proximo = None


class lista_simple:
    def __init__(self):
        self._cabeza = None
        self._cantidad = 0

    def vacia(self):
        return self._cabeza is None

    def largo(self):
        return self._cantidad 

    def poner_al_inicio(self, valor):
        nodo = Nodo(valor)
        nodo.proximo = self._cabeza
        self._cabeza = nodo
        self._cantidad +=1

    def poner_al_final(self, valor):
        nodo = Nodo(valor)
        if self._cabeza is None:
            self._cabeza = nodo
        else:
            actual = self._cabeza
            while actual.proximo is not None:
                actual = actual.proximo
                actual.proximo = nodo
                self._cantidad += 1

    def ver_cabeza(self):
        if self._cabeza is None:
            raise IndexError("lista vacia")
        return self._cabeza.valor
    
    def sacar_cabeza(self):
        if self._cabeza is None:
            raise IndexError("lista vacia")
        nodo = self._cabeza
        self._cabeza = nodo,proximo
        self._cantidad = 1
            return nodo.valor 

    def quitar_codigo(self, numero):
        anterior = None
        actual = self._cabeza
        while actual is not None:
            if actual.valor.numero == numero:
                if anterior is None:
                    self._cabeza = actual.proximo
                else:
                    anterior.proximo = actual.proximo
                    self._cantidad -= 1
                        return True 
                    anterior = actual
                    actual = actual.proximo
                        return False

    def hallar(self, numero):
        actual = self._cabeza
        while actual is not None:
            if actual.valor.numero == numero:
                return actual.valor
            actual = actual.proximo
                return None

def __iter__(self):
    actual = self._cabeza
    while actual is not None:
        yield actual.valor
        actual = actual._proximo
        

class plantel:
    MAXIMO = 4

    def __init__(self):
        self._lista = lista_simple

    def sumar(self, especie):
        if self._lista.largo() >= self.MAXIMO:
            raise plantel_completo(self.MAXIMO) 
            self._lista,poner_al_final(especie)
    
    def sacar(self, numero):
        especie = self._lista.hallar(numero)
            if especie is None:
                raise especie_ausente(numero)
            self._lista.quitar_codigo(numero)
                return especie
    
    def ocupados(self):
        return self._lista.largo()

    def __iter__(self):
        return iter(self._lista)


# TEORIA:
# (responder aca)
