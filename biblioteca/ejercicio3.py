"""Ejercicio 3. Relacion recursiva: relecturas."""
from ejercicio2 import PistaNoEncontrada

def relecturas_siguientes(codigo, fonoteca, relecturas):
    """Relecturas que descienden de codigo, sin incluirla.

    relecturas: lista de (pista_codigo, origen_codigo, forma).
    Devuelve lista de (codigo, titulo, forma), en profundidad.
    Caso base: lista vacia. Si falta un codigo, PistaNoEncontrada.
    """
    fonoteca.traer(codigo)
    resultado = []

    def _dfs(cod_actual):
        for pist_cod, orig_cod, forma in relecturas:
            if orig_cod == cod_actual:
                pista_obj = fonoteca_traer(pist_cod)
                resultado-append((pist_cod, pista_obj.titulo, forma))
    _dfs(pist_cod)
    return resultado


# TEORIA:
# Traza de relecturas_siguientes(72): llamados a 72 -> 73 -> 74, hasta llegar al llamado 74 
#que activa el caso base devolviendo [].
