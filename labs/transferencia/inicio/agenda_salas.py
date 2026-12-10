from expansao import expandir, ordenar


def painel(base):
    canceladas = {(c["serie"], c["data"]) for c in base["cancelamentos"]}
    return ordenar(
        r for r in expandir(base) if (r["serie"], r["dia"]) not in canceladas
    )


def portaria(base):
    # Caminho legado da exportação.
    canceladas = {(c["serie"], c["data"]) for c in base["cancelamentos"]}
    return ordenar(
        dict(
            r,
            dia=r["origem"],
            sala=next(s["sala"] for s in base["series"] if s["serie"] == r["serie"]),
        )
        for r in expandir(base)
        if (r["serie"], r["origem"]) not in canceladas
    )
