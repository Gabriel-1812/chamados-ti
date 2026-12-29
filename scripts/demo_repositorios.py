from chamados.dominio.usuario import Usuario
from chamados.dominio.enums import StatusUsuario, Perfil
from chamados.repositorios.usuario_repository import UsuarioRepository
from chamados.infra.database import Database
from chamados.infra.config import Config


class DesfazerDemonstracao(Exception):
    pass


def testar_inserir(db):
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

def testar_atualizar(db):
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

def testar_atualizar_sem_id(db):
    usuario = Usuario("Sem Id", "semid@exemplo.com", "hash_fake")
    try:
        with db:
            UsuarioRepository(db).atualizar(usuario)
            print("ERRO: deveria ter recusado")
    except ValueError as erro:
        print("Recusado:", erro)

def testar_listar_todos(db):

    with db:
        repo = UsuarioRepository(db)
        usuarios = repo.listar_todos()
        for usuario in usuarios:
            print(usuario)


def main():
    db = Database(Config())
    testar_inserir(db)
    print("==========")
    testar_listar_todos(db)
    print("==========")
    testar_atualizar(db)
    print("==========")
    testar_atualizar_sem_id(db)

if __name__ == "__main__":
    main()
