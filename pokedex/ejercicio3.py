"""Ejercicio 3. Relacion recursiva: linaje."""


def linaje(numero, dex, vinculos):
    """Especies alcanzables desde numero, sin incluirla.

    vinculos: lista de (desde, hasta).
    Devuelve lista de (numero, nombre), en profundidad.
    Caso base: lista vacia. Si falta un numero, EspecieAusente.
    """
    raise NotImplementedError

# RESPUESTA:

from ejercicio2.py import pokedex, especie_ausente

def linaje(numero, dex, vinculos):
    dex.ficha(numero)
    resultado = []
    for desde, hasta in vinculos:
        if desde == numero:
            destino = dex.ficha(hasta)
            resultado.append (hasta, destino.nombre)
            resultado.extend (linaje(hasta, dex, vinculos))
                return resultado 

# TEORIA:
# 
