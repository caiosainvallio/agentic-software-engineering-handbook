"""Referência para montar uma cópia resolvida. Reutiliza a expansão do projeto inicial."""

from expansao import expandir, ordenar


def painel(base):
    excluidas = {(c["serie"], c["data"]) for c in base["cancelamentos"]}
    return ordenar(
        r for r in expandir(base) if (r["serie"], r["origem"]) not in excluidas
    )


portaria = painel
