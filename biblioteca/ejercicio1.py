"""Ejercicio 1. Entidad del catalogo: Pista."""



class Pista:
    """Pista de la fonoteca.

    Constructor, en este orden: codigo, titulo, interprete, disco, estilo,
    estreno, segundos.
    """

    def __init__(self, codigo, titulo, interprete, disco, estilo, estreno, segundos):
        raise NotImplementedError

    def __str__(self):
        """Formato: '8 · Crimen / Gustavo Cerati · 2002'."""
        raise NotImplementedError

    def __eq__(self, otro):
        """Verdadero si otro es una Pista con el mismo codigo."""
        raise NotImplementedError


# TEORIA:
# (responder aca)
