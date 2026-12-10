"""A função de domínio passa, mas o adaptador perdeu a seleção."""
from agenda.dominio import selecionar


def visiveis(itens, agora, visao):
    return selecionar(itens, agora, "todos")
