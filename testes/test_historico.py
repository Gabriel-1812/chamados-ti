import pytest
from chamados.excecoes import DadosInvalidos
from chamados.dominio.historico import HistoricoStatus
from chamados.dominio.enums import StatusChamado


#modelo padrão: abertura de um chamado
def criar_historico(
        id_chamado = 24,
        id_usuario_alteracao = 3,
        status_anterior = None,
        status_novo = StatusChamado.ABERTO
):
    return HistoricoStatus(id_chamado, id_usuario_alteracao, status_anterior, status_novo)


#criação

def test_cria_abertura_valida():
    historico = criar_historico()

    assert historico.id_chamado == 24
    assert historico.id_usuario_alteracao == 3
    assert historico.status_anterior is None
    assert historico.status_novo == StatusChamado.ABERTO
    assert historico.id is None
    assert historico.alterado_em is None

def test_cria_mudanca_valida():
    historico = criar_historico(
        status_anterior=StatusChamado.ABERTO,
        status_novo=StatusChamado.EM_ANDAMENTO,
    )

    assert historico.status_anterior == StatusChamado.ABERTO
    assert historico.status_novo == StatusChamado.EM_ANDAMENTO


#recusa

@pytest.mark.parametrize("status", list(StatusChamado))
def test_recusa_anterior_igual_ao_novo(status):
    with pytest.raises(DadosInvalidos, match="igual"):
        criar_historico(status_anterior=status, status_novo=status)

@pytest.mark.parametrize("status_novo", [StatusChamado.EM_ANDAMENTO, StatusChamado.RESOLVIDO, StatusChamado.FECHADO, StatusChamado.CANCELADO])
def test_recusa_abertura_que_nao_seja_aberto(status_novo):
    with pytest.raises(DadosInvalidos, match="ABERTO"):
        criar_historico(status_anterior=None, status_novo=status_novo)

@pytest.mark.parametrize("status_novo", [None, "EM_ANDAMENTO"])
def test_recusa_status_novo_fora_do_enum(status_novo):
    with pytest.raises(DadosInvalidos, match="inválido"):
        criar_historico(status_anterior=StatusChamado.ABERTO, status_novo=status_novo)

def test_recusa_status_anterior_fora_do_enum():
    with pytest.raises(DadosInvalidos, match="inválido"):
        criar_historico(status_anterior="ABERTO", status_novo=StatusChamado.EM_ANDAMENTO)


#proteção

@pytest.mark.parametrize("campo", ["id_chamado", "id_usuario_alteracao", "status_anterior", "status_novo", "id", "alterado_em"])
def test_campos_sao_so_leitura(campo):
    historico = criar_historico()
    with pytest.raises(AttributeError):
        setattr(historico, campo, "outro valor")