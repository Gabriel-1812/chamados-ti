import os
from dotenv import load_dotenv

class Config:
    def __init__(self):
        load_dotenv()

        self.db_host = self._ler("DB_HOST")
        self.db_user = self._ler("DB_USER")
        self.db_password = self._ler("DB_PASSWORD")
        self.db_name = self._ler("DB_NAME")

        porta = self._ler("DB_PORT")
        if not porta.isdigit():
            raise ErroDeConfiguracao(f"DB_PORT precisa ser um número, veio '{porta}'.")
        self.db_port = int(porta)

    def _ler (self, nome):
        valor = os.getenv(nome)
        if not valor:
            raise ErroDeConfiguracao(f"A variável {nome} não está no .env.")
        return valor


class ErroDeConfiguracao(Exception):
    # Classe filha da classe Exception, indica erro pelo nome.
    # Configuração ausente ou inválida no .env.
    """"""