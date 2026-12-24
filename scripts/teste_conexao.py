from chamados.infra.database import Database, ErroDeConexao
from chamados.infra.config import Config, ErroDeConfiguracao

def main():
    try:
        config = Config()
        db = Database(config)

        with db:
            cursor = db.cursor()
            cursor.execute("SELECT VERSION() AS versao")
            linha = cursor.fetchone()
            print(f"Conectado ao MySQL {linha['versao']} no banco '{config.db_name}'.")
            
    except ErroDeConfiguracao as erro:
        print(f"Erro de configuração: {erro}")
        return 1

    except ErroDeConexao as erro:
        print(f"Erro de conexão: {erro}")
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())