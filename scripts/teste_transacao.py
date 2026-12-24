from chamados.infra.database import Database, ErroDeConexao
from chamados.infra.config import Config, ErroDeConfiguracao
import mysql.connector


def contar_usuarios_de_teste(db):

    with db:
        cursor = db.cursor()
        cursor.execute("SELECT * FROM usuarios WHERE email LIKE %s", ('teste.transacao%',))
        usuarios = cursor.fetchall()

        return len(usuarios)
    
def cenario_1_falha_no_meio(db):
    try:
        with db:
            cursor = db.cursor()

            cursor.execute("INSERT INTO usuarios (nome, email, senha_hash, perfil) VALUES (%s, %s, %s, %s)",
            ('TESTE 1', 'teste.transacao.1@exemplo.com', 'hash_fake', 'SOLICITANTE'))

            cursor.execute("INSERT INTO usuarios (nome, email, senha_hash, perfil) VALUES (%s, %s, %s, %s)",
            ('Ana Lima', 'ana.lima@exemplo.com', 'hash_fake', 'SOLICITANTE'))

    except mysql.connector.IntegrityError as erro:
        print(f"Erro capturado: {erro.errno} - {erro.msg}")

    print("=== VERIFICAÇÃO 1 ===")
    print("Resultado esperado: 0")
    print(f"Resultado encontrado: {contar_usuarios_de_teste(db)}")

def cenario_2_tudo_certo(db):
    with db:
        cursor = db.cursor()

        cursor.execute("INSERT INTO usuarios (nome, email, senha_hash, perfil) VALUES (%s, %s, %s, %s)",
        ('TESTE 2', 'teste.transacao.2@exemplo.com', 'hash_fake', 'SOLICITANTE'))

        cursor.execute("INSERT INTO usuarios (nome, email, senha_hash, perfil) VALUES (%s, %s, %s, %s)",
        ('TESTE 3', 'teste.transacao.3@exemplo.com', 'hash_fake', 'SOLICITANTE'))

    print("=== VERIFICAÇÃO 2 ===")
    print("Resultado esperado: 2")
    print(f"Resultado encontrado: {contar_usuarios_de_teste(db)}")


def cenario_3_limpeza(db):
    with db:
        cursor = db.cursor()

        cursor.execute("DELETE FROM usuarios WHERE email LIKE %s", ('teste.transacao%',))
    
    print("=== VERIFICAÇÃO 3 ===")
    print("Resultado esperado: 0")
    print(f"Resultado encontrado: {contar_usuarios_de_teste(db)}")

def main():
    try:
        db = Database(Config())
        cenario_1_falha_no_meio(db)
        cenario_2_tudo_certo(db)
        cenario_3_limpeza(db)

    except ErroDeConfiguracao as erro:
        print(f"Erro de configuração: {erro}")
        return 1

    except ErroDeConexao as erro:
        print(f"Erro de conexão: {erro}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())