import pytest
from chamados.excecoes import DadosInvalidos
from chamados.dominio.usuario import Usuario
from chamados.dominio.enums import Perfil, StatusUsuario

#define modelo sem erros
def criar_usuario(
    nome="Gabriel",
    email="gabriel@email.com",
    senha_hash="hash_fake",
    perfil=Perfil.SOLICITANTE,
    status=StatusUsuario.ATIVO,
):
    return Usuario(nome, email, senha_hash, perfil, status)


# ---------- Criação ----------

def test_cria_usuario_valido():
    usuario = criar_usuario()

    assert usuario.nome == "Gabriel"
    assert usuario.email == "gabriel@email.com"
    assert usuario.senha_hash == "hash_fake"
    assert usuario.perfil == Perfil.SOLICITANTE
    assert usuario.status == StatusUsuario.ATIVO


def test_valores_padrao():
    usuario = Usuario("Gabriel", "gabriel@email.com", "hash_fake")

    assert usuario.perfil == Perfil.SOLICITANTE
    assert usuario.status == StatusUsuario.ATIVO
    assert usuario.id is None
    assert usuario.criado_em is None


# ---------- Nome ----------

@pytest.mark.parametrize("nome", ["", "   ", None, 123])
def test_recusa_nome_vazio_ou_que_nao_e_texto(nome):
    with pytest.raises(DadosInvalidos, match="nome"):
        criar_usuario(nome=nome)


def test_nome_perde_espacos_das_pontas():
    usuario = criar_usuario(nome="  Gabriel  ")
    assert usuario.nome == "Gabriel"


def test_aceita_nome_com_80_caracteres():
    usuario = criar_usuario(nome="a" * 80)
    assert len(usuario.nome) == 80


def test_recusa_nome_com_81_caracteres():
    with pytest.raises(DadosInvalidos, match="80"):
        criar_usuario(nome="a" * 81)


# ---------- E-mail ----------

@pytest.mark.parametrize("email", ["", "   ", None, 123])
def test_recusa_email_vazio_ou_que_nao_e_texto(email):
    with pytest.raises(DadosInvalidos, match="e-mail"):
        criar_usuario(email=email)


def test_recusa_email_sem_arroba():
    with pytest.raises(DadosInvalidos, match="@"):
        criar_usuario(email="gabriel.email.com")


def test_email_fica_sem_espacos_e_em_minusculas():
    usuario = criar_usuario(email="  GABRIEL@Email.com ")
    assert usuario.email == "gabriel@email.com"


def test_aceita_email_com_150_caracteres():
    email = "a" * 140 + "@email.com"
    usuario = criar_usuario(email=email)
    assert len(usuario.email) == 150


def test_recusa_email_com_151_caracteres():
    email = "a" * 141 + "@email.com"
    with pytest.raises(DadosInvalidos, match="150"):
        criar_usuario(email=email)


# ---------- Hash, perfil e status ----------

@pytest.mark.parametrize("senha_hash", ["", "   ", None])
def test_recusa_hash_vazio(senha_hash):
    with pytest.raises(DadosInvalidos, match="senha"):
        criar_usuario(senha_hash=senha_hash)


@pytest.mark.parametrize("perfil", ["ATENDENTE", None, StatusUsuario.ATIVO])
def test_recusa_perfil_que_nao_e_do_enum(perfil):
    with pytest.raises(DadosInvalidos, match="Perfil"):
        criar_usuario(perfil=perfil)


@pytest.mark.parametrize("status", ["ATIVO", None, Perfil.ATENDENTE])
def test_recusa_status_que_nao_e_do_enum(status):
    with pytest.raises(DadosInvalidos, match="Status"):
        criar_usuario(status=status)


# ---------- Desativar e reativar ----------

def test_desativar():
    usuario = criar_usuario()
    usuario.desativar()
    assert usuario.status == StatusUsuario.INATIVO


def test_desativar_duas_vezes_continua_inativo():
    usuario = criar_usuario()
    usuario.desativar()
    usuario.desativar()
    assert usuario.status == StatusUsuario.INATIVO


def test_reativar():
    usuario = criar_usuario(status=StatusUsuario.INATIVO)
    usuario.reativar()
    assert usuario.status == StatusUsuario.ATIVO


# ---------- Proteção ----------

@pytest.mark.parametrize(
    "atributo",
    ["id", "nome", "email", "senha_hash", "perfil", "status", "criado_em"],
)
def test_atributos_sao_so_leitura(atributo):
    usuario = criar_usuario()
    with pytest.raises(AttributeError):
        setattr(usuario, atributo, "outro valor")


def test_repr_nao_mostra_o_hash():
    usuario = criar_usuario(senha_hash="hash_secreto")
    assert "Gabriel" in repr(usuario)
    assert "hash_secreto" not in repr(usuario)