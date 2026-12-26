from enum import Enum

class Perfil(Enum):
    ATENDENTE = "ATENDENTE"
    SOLICITANTE = "SOLICITANTE"

class Prioridade(Enum):
    BAIXA = "BAIXA"
    MEDIA = "MEDIA"
    ALTA = "ALTA"

class StatusUsuario(Enum):
    ATIVO = "ATIVO"
    INATIVO = "INATIVO"

class StatusChamado(Enum):
    ABERTO = "ABERTO"
    EM_ANDAMENTO = "EM_ANDAMENTO"
    RESOLVIDO = "RESOLVIDO"
    FECHADO = "FECHADO"
    CANCELADO = "CANCELADO"