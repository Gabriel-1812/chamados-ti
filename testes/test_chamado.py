import pytest
from chamados.excecoes import DadosInvalidos, EdicaoNaoPermitida
from chamados.dominio.chamado import Chamado
from chamados.dominio.enums import Prioridade, StatusChamado

#define modelo com parâmetros obrigatórios sem erro

def criar_chamado(
        id_solicitante = 24,
        titulo = "Problema de acesso da rede",
        descricao = "Todos no setor do RH estão com dificuldade para acessar a rede coorporativa.",
        prioridade = Prioridade.ALTA,
        status = StatusChamado.ABERTO
):
    return Chamado(id_solicitante, titulo, descricao, prioridade, status=status)

#criação

def test_cria_chamado_valido():
    chamado = criar_chamado()

    assert chamado.id_solicitante == 24
    assert chamado.titulo == "Problema de acesso da rede"
    assert chamado.descricao == "Todos no setor do RH estão com dificuldade para acessar a rede coorporativa."
    assert chamado.prioridade == Prioridade.ALTA

def test_chamado_valores_padrao():
    chamado = Chamado(8, "Problemas técnicos", "problema no sistema", Prioridade.ALTA)

    assert chamado.id is None
    assert chamado.id_atendente is None
    assert chamado.status == StatusChamado.ABERTO
    assert chamado.aberto_em is None
    assert chamado.atualizado_em is None


#teste de titulo
    
@pytest.mark.parametrize("titulo", ["", "   ", None, 123])
def test_recusa_titulo_vazio_ou_nao_texto(titulo):
    with pytest.raises(DadosInvalidos, match="título"):
        criar_chamado(titulo=titulo)

def teste_titulo_perde_espacos_pontas():
    chamado = criar_chamado(titulo= "      Problema de Acesso    ")
    assert chamado.titulo == "Problema de Acesso"

def test_aceita_titulo_com_150_caracteres():
    chamado = criar_chamado(titulo= "a" * 150)
    assert len(chamado.titulo) == 150

def test_recusa_titulo_com_151_caracteres():
    with pytest.raises(DadosInvalidos, match="150"):
        criar_chamado(titulo = "a" * 151)

#teste de descricao
    
@pytest.mark.parametrize("descricao", ["", "   ", None, 123])
def test_recusa_descricao_vazia_ou_nao_texto(descricao):
    with pytest.raises(DadosInvalidos, match="descrição"):
        criar_chamado(descricao=descricao)

def test_descricao_perde_espacos_pontas():
    chamado = criar_chamado(descricao="   Sala 3 sem rede   ")
    assert chamado.descricao == "Sala 3 sem rede"

#teste de prioridade e status
        
@pytest.mark.parametrize("prioridade", ["ALTA", None, StatusChamado.ABERTO])
def test_recusa_prioridade_fora_do_enum(prioridade):
    with pytest.raises(DadosInvalidos, match="Prioridade"):
        criar_chamado(prioridade=prioridade)

@pytest.mark.parametrize("status", ["ABERTO", None, Prioridade.ALTA])
def test_recusa_status_chamado_fora_do_enum(status):
    with pytest.raises(DadosInvalidos, match="Status"):
        criar_chamado(status=status)


#teste de edição do chamado
        
@pytest.mark.parametrize("status", [StatusChamado.CANCELADO, StatusChamado.EM_ANDAMENTO, StatusChamado.FECHADO, StatusChamado.RESOLVIDO])
def test_recusa_edicao_em_chamado_nao_aberto(status):
    chamado = criar_chamado(status=status)
    with pytest.raises(EdicaoNaoPermitida, match="aberto"):
        chamado.editar("título teste", "descrição teste")

def test_edicao_recusada_nao_altera_nada():
    chamado = criar_chamado(status=StatusChamado.FECHADO)
    with pytest.raises(EdicaoNaoPermitida, match="aberto"):
        chamado.editar("título teste", "descrição teste")
    assert chamado.titulo == "Problema de acesso da rede"
    assert chamado.descricao == "Todos no setor do RH estão com dificuldade para acessar a rede coorporativa."

def test_aceita_edicao_com_dados_bons():
    chamado = criar_chamado()
    chamado.editar("Título de teste", "Descrição de teste")
    assert chamado.titulo == "Título de teste"
    assert chamado.descricao == "Descrição de teste"

def test_edicao_com_descricao_vazia_nao_muda_titulo():
    chamado = criar_chamado()
    with pytest.raises(DadosInvalidos):
        chamado.editar("Título de teste", "   ")
    assert chamado.titulo == "Problema de acesso da rede"

@pytest.mark.parametrize("titulo", ["", "a" * 151])
def test_edicao_recusa_titulo_invalido(titulo):
    chamado = criar_chamado()
    with pytest.raises(DadosInvalidos):
        chamado.editar(titulo, "Descrição nova")
    assert chamado.titulo == "Problema de acesso da rede"


#teste de proteção
@pytest.mark.parametrize("atributo", ["id_solicitante", "titulo", "descricao", "prioridade", "id_atendente", "id", "status", "aberto_em", "atualizado_em"],)
def test_atributos_sao_so_leitura(atributo):
    chamado = criar_chamado()
    with pytest.raises(AttributeError):
        setattr(chamado, atributo, "outro valor")

#teste de exibição
def test_str_mostra_os_dados_principais():
    chamado = Chamado(24, "Sem internet", "Sala 3 sem rede", Prioridade.ALTA, id=7)
    texto = str(chamado)
    assert "7" in texto
    assert "Sem internet" in texto
    assert "Prioridade: ALTA" in texto
    assert "Status: ABERTO" in texto