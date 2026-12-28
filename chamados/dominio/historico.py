from dataclasses import dataclass
from datetime import datetime
from chamados.dominio.enums import StatusChamado
from chamados.excecoes import DadosInvalidos

@dataclass(frozen=True)
class HistoricoStatus:
    id_chamado: int
    id_usuario_alteracao: int
    status_anterior: StatusChamado | None
    status_novo: StatusChamado
    id: int = None
    alterado_em:datetime = None

    def __post_init__(self):
        if not isinstance(self.status_novo, StatusChamado):
            raise DadosInvalidos("Status novo inválido.")

        if self.status_anterior is not None and not isinstance(self.status_anterior, StatusChamado):
            raise DadosInvalidos("Status anterior inválido.")
        
        if self.status_anterior == self.status_novo:
            raise DadosInvalidos("O novo status não pode ser igual ao atual.")

        if self.status_anterior is None and self.status_novo != StatusChamado.ABERTO:
            raise DadosInvalidos("Se o status anterior é None o status novo precisa ser ABERTO.")


    