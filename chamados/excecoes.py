class ErroDeNegocio(Exception):
    """Regras de negócio foram violadas"""


class DadosInvalidos(ErroDeNegocio):
    """Campo preenchido com valor inválido"""


class TransicaoInvalida(ErroDeNegocio):
    """Mudança de STATUS proibida"""


class EdicaoNaoPermitida(ErroDeNegocio):
    """Não é permitido editar CHAMADO que não está ABERTO"""

