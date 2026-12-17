"""Ejercicio 1. Entidad del catalogo: Pista."""


class Pista:
    """Pista de la fonoteca.

    Constructor, en este orden: codigo, titulo, interprete, disco, estilo,
    estreno, segundos.
    """

    def __init__(self, codigo, titulo, interprete, disco, estilo, estreno, segundos):
         raise NotImplementedError
         self.codigo = codigo
         self.titulo = titulo
         self.interprete = interprete
         self.disco = disco
         self.estilo = estilo
         self.estreno = estreno
         self.segundos = segundos

    def __str__(self):
        """Formato: '8 · Crimen / Gustavo Cerati · 2002'."""
        raise NotImplementedError
        return f'{self.codigo} · {self.titulo} / {self.interprete} · {self.estreno}'

    def __eq__(self, otro):
        """Verdadero si otro es una Pista con el mismo codigo."""
        raise NotImplementedError
        return isinstance(otro, Pista) and self.codigo == otro.codigo
        


# TEORIA:
# El atributo `codigo` constituye la identidad de la pista, mientras que los demas atributos 
#(`titulo`, `interprete`, `disco`, `estilo`, `estreno`, `segundos`) representan su estado [1, 2]. 
# No, la identidad no deberia cambiar despues de construido el objeto para mantener la consistencia en las busquedas y colecciones [1, 2].
