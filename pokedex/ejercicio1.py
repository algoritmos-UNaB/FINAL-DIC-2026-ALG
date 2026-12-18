"""Ejercicio 1. Entidad del catalogo: Especie."""


class Especie:
    """Especie de la dex.

    Constructor, en este orden: numero, nombre, primario, secundario,
    vitalidad, fuerza, resistencia, rapidez, region.
    secundario puede ser "".
    """

    def __init__(self, numero, nombre, primario, secundario, vitalidad, fuerza, resistencia, rapidez, region):
        raise NotImplementedError

    def __str__(self):
        """Con secundario: '280 Ralts [Psiquico/Hada]'. Sin secundario: '252 Treecko [Planta]'."""
        raise NotImplementedError

    def __eq__(self, otro):
        """Verdadero si otro es una Especie con el mismo numero."""
        raise NotImplementedError

# RESPUESTA:

class Especie
    def __init__(self, numero, nombre, primario, secundario, vitalidad, fuerza, resistencia, rapidez, region):
        self.numero = 334
        self.nombre = Altaria
        self.primario = Dragon
        self.secundario = Volador
        self.vitalidad = 75
        self.fuerza = 70
        self.resistencia = 90
        self.rapidez = 80
        self.region = 3

# TEORIA:
# En este caso la identidad se encuentra en el numero, que se comporta como ID, y por lo tanto no deberia poder cambiar.
# Por otro lado, las estadisticas, el tipo y demas informacion representan el estado del mismo.
