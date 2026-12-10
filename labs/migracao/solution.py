"""Ponte de leitura entre datas civis e encerramentos com instante explícito."""
from datetime import date, datetime, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


def instante(r):
    fim, fuso = r.get("fim"), r.get("fuso")
    if fim is None and fuso is None:
        return None
    if not fim or not fuso:
        raise ValueError("fim e fuso precisam aparecer juntos")
    t = datetime.fromisoformat(fim)
    if t.utcoffset() is None:
        raise ValueError("fim exige deslocamento explícito")
    try:
        zona = ZoneInfo(fuso)
    except (ZoneInfoNotFoundError, ValueError) as erro:
        raise ValueError("fuso desconhecido") from erro
    local = t.astimezone(zona)
    if (local.replace(tzinfo=None) != t.replace(tzinfo=None)
            or local.utcoffset() != t.utcoffset() or local.date().isoformat() != r["data"]):
        raise ValueError("hora, data ou deslocamento incompatível com a instituição")
    return t.astimezone(timezone.utc)


def situacao(registro, agora):
    if agora.utcoffset() is None:
        raise ValueError("instante de consulta sem fuso")
    fim = instante(registro)
    if registro["cancelado"]:
        return "Cancelado"
    if fim is not None:
        venceu = agora.astimezone(timezone.utc) >= fim
    elif registro["data"] is None:
        return "Conferir prazo"
    else:
        hoje = agora.astimezone(ZoneInfo("America/Sao_Paulo")).date()
        venceu = date.fromisoformat(registro["data"]) < hoje
    return "Vencido" if venceu else "No prazo"


def pode_voltar(registros):
    # Qualquer linha com extensão, inclusive cancelada ou incompleta, exige a ponte.
    return all(r.get("fim") is None and r.get("fuso") is None for r in registros)
