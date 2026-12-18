"""Ejercicio 2. Catalogo: Dex."""


class EspecieAusente(Exception):
    """El numero no esta en la dex."""


class Dex:
    """Catalogo de especies. En este ejercicio puede usar un list."""

    def __init__(self):
        raise NotImplementedError

    def anotar(self, especie):
        """Si el numero ya estaba, reemplaza ese objeto."""
        raise NotImplementedError

    def ficha(self, numero):
        """Devuelve la Especie. Si no esta, lanza EspecieAusente."""
        raise NotImplementedError

    def todas(self):
        """Devuelve las especies en el orden de carga."""
        raise NotImplementedError

    def tamano(self):
        """Devuelve cuantas especies hay."""
        raise NotImplementedError

# RESPUESTA:

class especie_ausente(Exception):
    pass

class pokedex:
    def __init__(self):
        self._especies = []


    def anotar(self, especie):
        for i, existente in enumerate(self._especies):
        if existente.numero == especie.numero:
            self._especie[i] 
                return self._especies.append(especie)


    def ficha(self, numero):
        for especie in self._especies:
            if especie.numero == numero:
                return especie
            raise especie_ausente(numero)

    def  todas(self):
        return list(self._especies)


    def tamano(self):
        return len(self._especies)



    

# TEORIA:
# El beneficio principal de usar excepciones en lugar de recurrir a None es que demanda la atencion,
# y el involucramiento del programador. Esta corta el programa de no ser arreglada, mienstras que el
# None puede pasar desapercibido y continuar causando problemas a futuro.
