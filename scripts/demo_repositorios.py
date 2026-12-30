from chamados.dominio.usuario import Usuario
from chamados.dominio.chamado import Chamado
from chamados.dominio.enums import StatusUsuario, Perfil, Prioridade, StatusChamado
from chamados.repositorios.usuario_repository import UsuarioRepository
from chamados.repositorios.chamado_repository import ChamadoRepository
from chamados.infra.database import Database
from chamados.infra.config import Config


class DesfazerDemonstracao(Exception):
    pass


def testar_inserir_usuarios(db):
    usuario = Usuario("Teste Demo", "demorepo@exemplo.com", "hash_fake")

    try:
        with db:
            repo = UsuarioRepository(db)
            novo_id = repo.inserir(usuario)
            print("Id gerado:", novo_id)
            print("Buscado:", repo.buscar_por_id(novo_id))
            raise DesfazerDemonstracao
    except DesfazerDemonstracao: 
        print("Inserção desfeita.")

def testar_atualizar_usuarios(db):
    try:
        with db:
            repo = UsuarioRepository(db)

            usuario = repo.buscar_por_id(2) #faz select de usuario com id 2

            print("Antes:", usuario)
            usuario.desativar() #muda status do usuario

            repo.atualizar(usuario) #atualiza no banco
            print("Depois:", repo.buscar_por_id(2))

            raise DesfazerDemonstracao
            
    except DesfazerDemonstracao:
        print("Atualização desfeita")
    except ValueError:
        print("ID não encontrado")

def testar_atualizar_sem_id_usuarios(db):
    usuario = Usuario("Sem Id", "semid@exemplo.com", "hash_fake")
    try:
        with db:
            UsuarioRepository(db).atualizar(usuario)
            print("ERRO: deveria ter recusado")
    except ValueError as erro:
        print("Recusado:", erro)

def testar_listar_todos_usuarios(db):

    with db:
        repo = UsuarioRepository(db)
        usuarios = repo.listar_todos()
        for usuario in usuarios:
            print(usuario)

def testar_listar_todos_chamados(db):
    with db:
        repo = ChamadoRepository(db)
        chamados = repo.listar_todos()
        for chamado in chamados:
            print(chamado)

def testar_listar_por_solicitante_chamados(db):
    with db:
        repo = ChamadoRepository(db)
        chamados = repo.listar_por_solicitante(id_solicitante=2)
        for chamado in chamados:
            print(chamado)

def testar_inserir_chamados(db):
    chamado = Chamado(2, "Problema de acesso", "problemas de acesso ao site", Prioridade.BAIXA, status=StatusChamado.ABERTO)
    try:
        with db:
            repo = ChamadoRepository(db)
            novo_id = repo.inserir(chamado)
            print("ID gerado: ", novo_id)
            print("-----")
            chamados = repo.listar_todos()
            for chamado in chamados:
                print(chamado)
            raise DesfazerDemonstracao
    except DesfazerDemonstracao:
        print("inserção desfeita")
    
def testar_buscar_por_id_chamados(db):
    with db:
        repo = ChamadoRepository(db)
        chamado = repo.buscar_por_id(5)
        print(chamado)

def testar_atualizar_chamado(db):
    try:
        with db:
            repo = ChamadoRepository(db)
            
            chamado = repo.buscar_por_id(2)

            print("Antes:", chamado)
            chamado.cancelar()

            repo.atualizar(chamado)
            print("Depois:", repo.buscar_por_id(2))

            raise DesfazerDemonstracao
    
    except DesfazerDemonstracao:
        print("Atualização desfeita")

def testar_atualizar_chamado_sem_id(db):
    chamado = Chamado(8, "teste", "teste sem id", prioridade=Prioridade.BAIXA)
    try:
        with db:
            ChamadoRepository(db).atualizar(chamado)
            print("ERRO: deveria ter recusado")
    except ValueError as erro:
        print("Recusado:", erro)

def main():
    db = Database(Config())
    testar_inserir_usuarios(db)
    print("==========")
    testar_listar_todos_chamados(db)
    print("==========")
    testar_atualizar_usuarios(db)
    print("==========")
    testar_atualizar_sem_id_usuarios(db)
    print("==========")
    testar_listar_todos_chamados(db)
    print("==========")
    testar_inserir_chamados(db)
    print("==========")
    testar_listar_por_solicitante_chamados(db)
    print("==========")
    testar_buscar_por_id_chamados(db)
    print("==========")
    testar_atualizar_chamado(db)
    print("==========")
    testar_atualizar_chamado_sem_id(db)

if __name__ == "__main__":
    main()
