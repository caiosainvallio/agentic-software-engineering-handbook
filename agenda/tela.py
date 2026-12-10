"""Adaptador de referência para a lista na tela. A exportação usa o domínio."""
from agenda.dominio import selecionar


def visiveis(itens, agora, visao):
    return selecionar(itens, agora, visao)
