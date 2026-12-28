from chamados.dominio.enums import Prioridade, StatusChamado
from chamados.excecoes import DadosInvalidos, EdicaoNaoPermitida, TransicaoInvalida
from datetime import datetime

class Chamado():
    _TRANSICOES = {
        "assumir": ([StatusChamado.ABERTO], StatusChamado.EM_ANDAMENTO),
        "cancelar": ([StatusChamado.ABERTO, StatusChamado.EM_ANDAMENTO], StatusChamado.CANCELADO),
        "resolver": ([StatusChamado.EM_ANDAMENTO], StatusChamado.RESOLVIDO),
        "fechar": ([StatusChamado.RESOLVIDO], StatusChamado.FECHADO),
        "reabrir": ([StatusChamado.RESOLVIDO], StatusChamado.EM_ANDAMENTO),
    }
    
    def __init__(self,
                 id_solicitante: int,
                 titulo: str,
                 descricao: str,
                 prioridade: Prioridade,
                 id: int = None,
                 id_atendente: int = None,
                 status:StatusChamado = StatusChamado.ABERTO,
                 aberto_em: datetime = None,
                 atualizado_em: datetime = None
                 ) -> None:
        
        self._id_solicitante = id_solicitante
        self._titulo = self._validar_titulo(titulo)
        self._descricao = self._validar_descricao(descricao)
        self._prioridade = self._validar_prioridade(prioridade)
        self._id = id
        self._id_atendente = id_atendente
        self._status = self._validar_status(status)
        self._aberto_em = aberto_em
        self._atualizado_em = atualizado_em

    @property
    def id_solicitante(self):
        return self._id_solicitante
    
    @property
    def titulo(self):
        return self._titulo
    
    @property
    def descricao(self):
        return self._descricao
    
    @property
    def prioridade(self):
        return self._prioridade
    
    @property
    def id(self):
        return self._id
    
    @property
    def id_atendente(self):
        return self._id_atendente
    
    @property
    def status(self):
        return self._status
    
    @property
    def aberto_em(self):
        return self._aberto_em
    
    @property
    def atualizado_em(self):
        return self._atualizado_em
    

    def _validar_titulo(self, titulo) -> str:
        if not isinstance(titulo, str) or titulo.strip() == "":
            raise DadosInvalidos("O campo de título não pode estar vazio ou só com espaços")
        
        titulo = titulo.strip()
        if len(titulo) > 150:
            raise DadosInvalidos("O conteúdo do campo título não pode conter mais de 150 caracteres")
        return titulo
    
    def _validar_descricao(self, descricao) -> str:
        if not isinstance(descricao, str) or descricao.strip() == "":
            raise DadosInvalidos("O campo de descrição não pode estar vazio ou só com espaços")
        
        return descricao.strip()
    
    def _validar_prioridade(self, prioridade) -> Prioridade:
        if not isinstance(prioridade, Prioridade):
            raise DadosInvalidos("Prioridade inválida")
        return prioridade

    def _validar_status(self, status) -> StatusChamado:
        if not isinstance(status, StatusChamado):
            raise DadosInvalidos("Status inválido")
        return status
    
    def editar(self, titulo, descricao) -> None:
        if self.status != StatusChamado.ABERTO:
            raise EdicaoNaoPermitida("Não é permitido editar chamado que não esteja aberto")

        titulo_novo = self._validar_titulo(titulo)
        desc_novo = self._validar_descricao(descricao)

        self._titulo = titulo_novo
        self._descricao = desc_novo

    def _mudar_status(self, ordem):
        origens, destino = self._TRANSICOES[ordem]
        if self._status not in origens:
            raise TransicaoInvalida(f"Não é possível {ordem} um chamado {self._status.value}.")
        self._status = destino

    def assumir(self, id_atendente):
        if not isinstance(id_atendente, int):
            raise DadosInvalidos("Informe um atendente válido")
        self._mudar_status("assumir")
        self._id_atendente = id_atendente

    def cancelar(self):
        self._mudar_status("cancelar")

    def resolver(self):
        self._mudar_status("resolver")

    def fechar(self):
        self._mudar_status("fechar")

    def reabrir(self):
        self._mudar_status("reabrir")

    def __repr__(self):
        return f"Chamado(id_solicitante={self.id_solicitante}, titulo='{self.titulo}', descricao='{self.descricao}', prioridade={self.prioridade.value}, id={self.id}, id_atendente={self.id_atendente}, status={self.status.value})"
    
    def __str__(self):
        return f"ID do chamado: {self._id}; Título: {self.titulo}; Prioridade: {self.prioridade.value}, Status: {self.status.value}"
    