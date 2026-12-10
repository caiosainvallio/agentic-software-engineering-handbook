from datetime import date, timedelta


def expandir(base):
    mudancas = {(m["serie"], m["origem"]): m for m in base["mudancas"]}
    for s in base["series"]:
        for i in range(s["quantidade"]):
            origem = (date.fromisoformat(s["inicio"]) + timedelta(weeks=i)).isoformat()
            m = mudancas.get((s["serie"], origem), {})
            yield dict(
                serie=s["serie"],
                origem=origem,
                dia=m.get("dia", origem),
                sala=m.get("sala", s["sala"]),
            )


def ordenar(linhas):
    return sorted(linhas, key=lambda r: (r["dia"], r["sala"], r["serie"], r["origem"]))
