import mysql.connector
from mysql.connector import errorcode

from chamados.infra.config import Config, ErroDeConfiguracao


def main() -> int:
    try:
        config = Config()
    except ErroDeConfiguracao as erro:
        print(f"Erro de configuração: {erro}")
        return 1

    try:
        conexao = mysql.connector.connect(
            host=config.db_host,
            port=config.db_port,
            user=config.db_user,
            password=config.db_password,
            database=config.db_name,
            connection_timeout=5,
        )
    except mysql.connector.Error as erro:
        if erro.errno == errorcode.ER_ACCESS_DENIED_ERROR:
            print("Usuário ou senha do banco incorretos. Confira o .env.")
        elif erro.errno == errorcode.ER_BAD_DB_ERROR:
            print(f"O banco '{config.db_name}' não existe. Rode o sql/00_criar_banco.sql.")
        elif erro.errno == errorcode.CR_CONN_HOST_ERROR:
            print(f"Sem resposta em {config.db_host}:{config.db_port}. O MySQL está ligado?")
        else:
            print(f"Erro ao conectar no MySQL ({erro.errno}): {erro.msg}")
        return 1

    try:
        print(f"Conectado ao MySQL {conexao.server_info} no banco '{config.db_name}'.")
    finally:
        conexao.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())