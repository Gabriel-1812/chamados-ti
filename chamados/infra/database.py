
import mysql.connector
from mysql.connector import errorcode


class ErroDeConexao(Exception):
    """Não foi possível conectar ao banco."""


class Database:
    def __init__(self, config):
        self._config = config
        self._conexao = None

    def __enter__(self):
        if self._conexao is not None:
            raise RuntimeError("Esta Database já está em uso em outro 'with'.")

        self._conexao = self._conectar()
        return self

    def __exit__(self, tipo, erro, rastro):
        try:
            if tipo is None:
                self._conexao.commit()
            else:
                self._conexao.rollback()
        finally:
            self._conexao.close()
            self._conexao = None

    def cursor(self):
        if self._conexao is None:
            raise RuntimeError("Use a Database dentro de um with")
        return self._conexao.cursor(dictionary=True)

    def _conectar(self):
        config = self._config
        try:
            return mysql.connector.connect(
                host=config.db_host,
                port=config.db_port,
                user=config.db_user,
                password=config.db_password,
                database=config.db_name,
                connection_timeout=5,
            )
        except mysql.connector.Error as erro:
            raise ErroDeConexao(self._explicar(erro)) from erro

    def _explicar(self, erro):
        config = self._config

        if erro.errno == errorcode.ER_ACCESS_DENIED_ERROR:
            return "Usuário ou senha do banco incorretos. Confira o .env."

        if erro.errno == errorcode.ER_BAD_DB_ERROR:
            return f"O banco '{config.db_name}' não existe. Rode o sql/00_criar_banco.sql."

        if erro.errno == errorcode.CR_CONN_HOST_ERROR:
            return f"Sem resposta em {config.db_host}:{config.db_port}. O MySQL está ligado?"

        return f"Erro ao conectar no MySQL ({erro.errno}): {erro.msg}"
